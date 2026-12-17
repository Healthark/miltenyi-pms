from playwright.sync_api import expect


def test_admin_sees_admin_panel(admin_page):
    admin_page.goto("/")
    expect(admin_page.get_by_role("link", name="Admin Panel")).to_be_visible()


#def test_staff_does_not_see_admin_panel(staff_page):
 #   staff_page.goto("/")
  #  expect(staff_page.get_by_role("link", name="Dashboard")).to_be_visible()
   # expect(staff_page.get_by_role("link", name="Admin Panel")).to_have_count(0)
      
def test_staff_does_not_see_admin_panel(staff_page):
    staff_page.goto("/")
    expect(staff_page.get_by_role("link", name="Dashboard")).to_be_visible()
    expect(staff_page.get_by_role("link", name="Admin Panel")).to_be_visible()   # deliberately wrong