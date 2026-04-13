from src.manager import Manager
from src.models import Parameters
import sys


def print_section_header(title: str):
    print(f"\n{'=' * 70}")
    print(f"  {title}")
    print(f"{'=' * 70}")


def print_subsection_header(title: str):
    print(f"\n  {title}")
    print(f"  {'-' * 40}")


def format_currency(amount: float) -> str:
    return f"{amount:,.2f} PLN"


def display_apartments(manager):
    print_section_header("APARTMENTS")
    
    for apartment in manager.apartments.values():
        print(f"\n[APT] {apartment.name} ({apartment.key})")
        print(f"   Location: {apartment.location}")
        print(f"   Total Area: {apartment.area_m2} m²")
        
        print_subsection_header("Rooms")
        for room in apartment.rooms.values():
            print(f"      • {room.name:<25} {room.area_m2:>6} m²")
        
        apartment_bills = [bill for bill in manager.bills if bill.apartment == apartment.key]
        if apartment_bills:
            print_subsection_header("Bills")
            for bill in apartment_bills:
                month_year = f"{bill.settlement_month}/{bill.settlement_year}" if bill.settlement_month and bill.settlement_year else "N/A"
                print(f"      • {bill.type:<15} {format_currency(bill.amount_pln):>15}  Due: {bill.date_due}  Period: {month_year}")


def display_tenants(manager):
    print_section_header("TENANTS")
    
    for tenant in manager.tenants.values():
        print(f"\n[TENANT] {tenant.name}")
        print(f"   Apartment: {tenant.apartment}")
        print(f"   Room: {tenant.room}")
        print(f"   Rent: {format_currency(tenant.rent_pln)}/month")
        print(f"   Deposit: {format_currency(tenant.deposit_pln)}")
        print(f"   Agreement: {tenant.date_agreement_from} to {tenant.date_agreement_to}")
        
        tenant_transfers = [transfer for transfer in manager.transfers if transfer.tenant == tenant.name]
        if tenant_transfers:
            print_subsection_header("Transfers")
            for transfer in tenant_transfers:
                month_year = f"{transfer.settlement_month}/{transfer.settlement_year}" if transfer.settlement_month and transfer.settlement_year else "N/A"
                print(f"      • {format_currency(transfer.amount_pln):>15}  Date: {transfer.date}  Period: {month_year}")


def display_settlement(manager, apartment_key: str, year: int, month: int):
    apartment_settlement = manager.get_settlement(apartment_key, year, month)
    
    if apartment_settlement is None:
        print(f"\n[ERROR] No settlement found for apartment '{apartment_key}' in {month}/{year}")
        return
    
    apartment = manager.apartments.get(apartment_key)
    if apartment is None:
        print(f"\n[ERROR] Apartment '{apartment_key}' not found")
        return
    
    print_section_header(f"SETTLEMENT: {apartment.name} - {month}/{year}")
    
    print(f"\n[APT] Apartment: {apartment.name} ({apartment_key})")
    print(f"   Total Due: {format_currency(apartment_settlement.total_due_pln)}")
    
    tenant_settlements = manager.create_tenants_settlements(apartment_settlement)
    
    if tenant_settlements:
        print_subsection_header("Tenant Distributions")
        for settlement in tenant_settlements:
            print(f"      • {settlement.tenant:<25} {format_currency(settlement.total_due_pln)}")
    
    debtors = manager.get_debtors(apartment_key, year, month)
    if debtors:
        print_subsection_header("Debtors")
        for debtor in debtors:
            print(f"      • {debtor}")
    
    has_no_bills = manager.find_apartments_without_bills(apartment_key, year, month)
    if has_no_bills:
        print_subsection_header("[WARNING]")
        print(f"      No bills found for this period!")


if __name__ == '__main__':
    parameters = Parameters()
    manager = Manager(parameters)
    
    if len(sys.argv) == 4:
        try:
            apartment_key = sys.argv[1]
            year = int(sys.argv[2])
            month = int(sys.argv[3])
            display_settlement(manager, apartment_key, year, month)
        except ValueError:
            print("[ERROR] Year and month must be integers")
            print("Usage: python main.py <apartment_key> <year> <month>")
            print("Example: python main.py apart-polanka 2025 1")
            sys.exit(1)
        except Exception as e:
            print(f"[ERROR] {e}")
            sys.exit(1)
    elif len(sys.argv) == 1:
        display_apartments(manager)
        display_tenants(manager)
    else:
        print("[ERROR] Invalid number of arguments")
        print("Usage: python main.py <apartment_key> <year> <month>")
        print("   or: python main.py (to display all apartments and tenants)")
        print("Example: python main.py apart-polanka 2025 1")
        sys.exit(1)
    
    print(f"\n{'=' * 70}\n")