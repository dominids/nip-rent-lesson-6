import pytest
from src.manager import Manager
from src.models import Parameters

#suma do zapłaty przez wszystkich najemców powinna być równa sumie do zapłaty dla mieszkania
def test_tenant_settlements_sum():
    params = Parameters()
    manager = Manager(params)

    apartment_settlement = manager.get_settlement("apart-polanka", year=2025, month=1)
    
    assert apartment_settlement is not None
    
    tenant_settlements = manager.create_tenants_settlements(apartment_settlement)
    
    assert tenant_settlements is not None
    assert len(tenant_settlements) > 0, "Should have at least one tenant settlement"
    
    total_tenants_due = sum(ts.total_due_pln for ts in tenant_settlements)
    assert total_tenants_due == apartment_settlement.total_due_pln, \
        f"Sum of tenant settlements ({total_tenants_due}) should equal " \
        f"apartment settlement total ({apartment_settlement.total_due_pln})"

#sprawdzenie czy kazdy najemca płaci równą część sumy do zapłaty dla mieszkania
def test_tenant_settlements_distribution():
    params = Parameters()
    manager = Manager(params)
    
    apartment_settlement = manager.get_settlement("apart-polanka", year=2025, month=1)
    assert apartment_settlement is not None
    
    tenant_settlements = manager.create_tenants_settlements(apartment_settlement)
    assert tenant_settlements is not None
    assert len(tenant_settlements) > 0
    
    expected_per_tenant = apartment_settlement.total_due_pln / len(tenant_settlements)
    
    for tenant_settlement in tenant_settlements:
        assert tenant_settlement.total_due_pln == expected_per_tenant, \
            f"Tenant {tenant_settlement.tenant} should pay {expected_per_tenant}, " \
            f"but pays {tenant_settlement.total_due_pln}"


#-------------------1. Lista Dłużników:---------------------

#sprawdzenie czy metoda get_debtors zwraca pustą listę, gdy nie ma dłużników
def test_get_debtors_no_debtors():
    params = Parameters()
    manager = Manager(params)
    
    debtors = manager.get_debtors("apart-polanka", year=2025, month=1)
    
    assert isinstance(debtors, list)
    assert len(debtors) == 0

#sprawdzenie czy metoda get_debtors z pliku manager zwraca listę z nazwami dluznikow
def test_get_debtors_with_invalid_month():
    params = Parameters()
    manager = Manager(params)
    
    with pytest.raises(ValueError):
        manager.get_debtors("apart-polanka", year=2025, month=13)
    
    with pytest.raises(ValueError):
        manager.get_debtors("apart-polanka", year=2025, month=0)

#sprawdzenie czy metoda get_debtors z pliku manager zwraca pustą listę, gdy mieszkanie nie istnieje
def test_get_debtors_nonexistent_apartment():
    params = Parameters()
    manager = Manager(params)
    
    debtors = manager.get_debtors("nonexistent-apartment", year=2025, month=1)
    
    assert debtors == []

#-------------------5. Alarm o Braku Rozliczeń (Missing Bills):---------------------

#sprawdzenie czy metoda find_apartments_without_bills z pliku manager zwraca False, gdy istnieją rachunki dla mieszkania
def test_find_apartments_without_bills_existing_bills():
    params = Parameters()
    manager = Manager(params)
    
    has_no_bills = manager.find_apartments_without_bills("apart-polanka", year=2025, month=1)
    
    assert has_no_bills is False

#sprawdzenie czy metoda find_apartments_without_bills z pliku manager zwraca True, gdy nie ma rachunków dla mieszkania
def test_find_apartments_without_bills_missing_bills():
    params = Parameters()
    manager = Manager(params)
    
    has_no_bills = manager.find_apartments_without_bills("apart-polanka", year=2025, month=2)
    
    assert has_no_bills is True

#sprawdzenie czy metoda find_apartments_without_bills z pliku manager zwraca False, gdy podany jest zly miesiąc
def test_find_apartments_without_bills_invalid_month():
    params = Parameters()
    manager = Manager(params)
    
    with pytest.raises(ValueError):
        manager.find_apartments_without_bills("apart-polanka", year=2025, month=13)
    
    with pytest.raises(ValueError):
        manager.find_apartments_without_bills("apart-polanka", year=2025, month=0)

#sprawdzenie czy metoda find_apartments_without_bills z pliku manager zwraca False, gdy mieszaknie nie ma rachunkow
def test_find_apartments_without_bills_nonexistent_apartment():
    params = Parameters()
    manager = Manager(params)
    
    has_no_bills = manager.find_apartments_without_bills("nonexistent-apartment", year=2025, month=1)
    
    assert has_no_bills is False

