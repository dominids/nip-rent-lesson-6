import pytest
from src.manager import Manager
from src.models import Parameters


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
