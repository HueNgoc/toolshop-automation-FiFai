# BUG_REPORT - Toolshop BUGGY

Artifact: `report-buggy` from [GitHub Actions run #46913537266](https://github.com/HueNgoc/toolshop-automation-FiFai/actions/runs/46913537266), branch `feature/LyHue-sprint3`, commit `d065278`.

Environment: Toolshop BUGGY (`sprint5-with-bugs`), Chromium, Python 3.12.16, GitHub Actions Ubuntu runner; UI `http://localhost:4200`, API `http://localhost:8091`, `ROUTE_PREFIX=/#`.

PROD comparison: the same Actions run shows the Chromium, Firefox, and WebKit `test` matrix jobs completed successfully. The BUGGY job reported 11 failed tests and 1 setup error. The run page is the available PROD status evidence; PROD per-test reports were not included in the supplied artifact.

| Code | Feature | Severity | Detected by | Summary |
|---|---|---|---|---|
| BUG-001 | Product search API | Medium | `test_search_api_returns_only_matching_names[wrench]` | Search results include names that do not contain “wrench”. |
| BUG-002 | Cart API | High | `test_cart_add_product_quantity_two_is_stored` (fixture setup) | `POST /carts` returns 404 instead of creating a cart. |
| BUG-003 | Cart pricing | High | `test_cart_line_price_equals_unit_price_times_quantity` | Quantity 2 at `$12.58` displays a `$00.00` line total instead of `$25.16`. |
| BUG-004 | Cart navigation | Medium | `test_cart_continue_shopping_returns_to_home` | The cart page has no Continue Shopping control. |
| BUG-005 | Login validation | Medium | `test_login_empty_form_shows_required_errors` | Submitting an empty login form shows “Invalid email or password” rather than required-field errors. |
| BUG-006 | Empty catalog state | Medium | `test_home_with_empty_product_list_shows_no_results` | An empty products response leaves the catalog without an empty-state message. |

## BUG-001

- **Feature:** Product search API
- **Title:** Search for `wrench` returns products that do not match the query
- **Severity:** Medium
- **Detected by:** `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[wrench]`
- **Environment:** Toolshop BUGGY, API `http://localhost:8091`, CI run #46913537266.
- **Steps to reproduce:**
  1. Send `GET /products/search?q=wrench` to the BUGGY API.
  2. Inspect the `data` product names in the response.
- **Expected:** Every returned product name contains `wrench` (case-insensitive).
- **Actual:** The response contains `Adjustable Wrench`, `Angled Spanner`, `Phillips Screwdriver`, and `Circular Saw`; three returned names do not contain `wrench`.
- **Evidence:** Screenshot was not generated for this API test. Trace: `test-results/tests-api-test-products-api-py-test-search-api-returns-only-matching-names-wrench/trace.zip` in artifact `report-buggy`.
- **Notes:** No other failing test in this artifact identifies this search response issue.

## BUG-002

- **Feature:** Cart API
- **Title:** Creating a cart through `POST /carts` returns 404
- **Severity:** High
- **Detected by:** `tests/api/test_carts_api.py::test_cart_add_product_quantity_two_is_stored` (fixture `new_cart` fails before the test body runs)
- **Environment:** Toolshop BUGGY, API `http://localhost:8091`, CI run #46913537266.
- **Steps to reproduce:**
  1. Send `POST /carts` to the BUGGY API.
  2. Inspect the HTTP status and response body.
- **Expected:** HTTP 201 and a newly created cart with an ID.
- **Actual:** HTTP 404 with body `{"message":"Resource not found"}`.
- **Evidence:** Screenshot was not generated for this API fixture failure. Trace: `test-results/tests-api-test-carts-api-py-test-cart-add-product-quantity-two-is-stored/trace.zip` in artifact `report-buggy`.
- **Notes:** This API failure and BUG-003 concern separate observed behavior; the artifact does not establish a shared cause.

## BUG-003

- **Feature:** Cart pricing
- **Title:** Cart line total is zero for a quantity of two
- **Severity:** High
- **Detected by:** `tests/ui/test_products.py::test_cart_line_price_equals_unit_price_times_quantity[chromium]`
- **Environment:** Toolshop BUGGY, Chromium, UI `http://localhost:4200/#/checkout`, CI run #46913537266.
- **Steps to reproduce:**
  1. Open the product catalog and select `Hammer`.
  2. Set quantity to 2 and add it to the cart.
  3. Open the cart.
- **Expected:** With the displayed unit price `$12.58`, the line total is `$25.16`.
- **Actual:** The cart displays unit price `$12.58`, quantity `2`, and line total `$00.00`. The cart summary displays `$25.16`.
- **Evidence:** [Screenshot](screenshots/BUG-003.png); trace: `test-results/tests-ui-test-products-py-test-cart-line-price-equals-unit-price-times-quantity-chromium/trace.zip` in artifact `report-buggy`.
- **Notes:** The same test also compares the cart summary to the line total; it fails first on the zero line total.

## BUG-004

- **Feature:** Cart navigation
- **Title:** Cart page does not provide Continue Shopping
- **Severity:** Medium
- **Detected by:** `tests/ui/test_products.py::test_cart_continue_shopping_returns_to_home[chromium]`
- **Environment:** Toolshop BUGGY, Chromium, UI `http://localhost:4200/#/checkout`, CI run #46913537266.
- **Steps to reproduce:**
  1. Add `Hammer` to the cart.
  2. Open the cart page.
  3. Look for the Continue Shopping control.
- **Expected:** A Continue Shopping control is available and returns to the product grid when clicked.
- **Actual:** The captured cart view shows `Proceed to checkout` but no Continue Shopping control. The test's click on `data-test="continue-shopping"` timed out after 30 seconds.
- **Evidence:** [Screenshot](screenshots/BUG-004.png); trace: `test-results/tests-ui-test-products-py-test-cart-continue-shopping-returns-to-home-chromium/trace.zip` in artifact `report-buggy`.
- **Notes:** No other failing test in this artifact identifies this missing cart control.

## BUG-005

- **Feature:** Login form validation
- **Title:** Empty login submission does not show required-field errors
- **Severity:** Medium
- **Detected by:** `tests/ui/test_products.py::test_login_empty_form_shows_required_errors[chromium]`
- **Environment:** Toolshop BUGGY, Chromium, UI `http://localhost:4200/#/auth/login`, CI run #46913537266.
- **Steps to reproduce:**
  1. Open the login page.
  2. Leave email and password blank.
  3. Click Login.
- **Expected:** Required-field errors for email and password are displayed.
- **Actual:** The screenshot shows both fields blank and the message `Invalid email or password`; the required-field errors are absent.
- **Evidence:** [Screenshot](screenshots/BUG-005.png); trace: `test-results/tests-ui-test-products-py-test-login-empty-form-shows-required-errors-chromium/trace.zip` in artifact `report-buggy`.
- **Notes:** `test_logged_in_page_shows_user_menu` also ends on the login page with `Invalid email or password`, but its API-created account/session setup needs human verification before treating it as a separate confirmed bug.

## BUG-006

- **Feature:** Empty catalog state
- **Title:** Empty product list has no user-facing empty-state message
- **Severity:** Medium
- **Detected by:** `tests/ui/test_network.py::test_home_with_empty_product_list_shows_no_results[chromium]`
- **Environment:** Toolshop BUGGY, Chromium, UI `http://localhost:4200/#/`, CI run #46913537266.
- **Steps to reproduce:**
  1. Open the product catalog.
  2. Return HTTP 200 with an empty products page (`data: []`, `total: 0`).
  3. Inspect the product-results area.
- **Expected:** The catalog explains that no products were found and displays no product cards.
- **Actual:** The trace confirms an HTTP 200 empty products response. The screenshot shows no product cards and no empty-state message in the results area.
- **Evidence:** [Screenshot](screenshots/BUG-006.png); trace: `test-results/tests-ui-test-network-py-test-home-with-empty-product-list-shows-no-results-chromium/trace.zip` in artifact `report-buggy`.
- **Notes:** This differs from a search with zero matches, which does show a `0 products found` message in this BUGGY build. No other failing test in this artifact identifies the empty-catalog state.

## Không tính

| Failing test | Classification | Reason |
|---|---|---|
| `tests/bdd/test_product_search.py::test_search_for_a_product_that_does_not_exist` | Test wrong / UI text difference | The page shows `0 products found for 'zzz-no-such-tool'`; the test requires the exact text `There are no products found.` The observed page is in a zero-results state. |
| `tests/ui/test_products.py::test_search_unknown_keyword_shows_no_results_message[chromium]` | Test wrong / UI text difference | Same zero-results wording difference as the BDD test; counted once as one cause, not as a product search bug. |
| `tests/ui/test_products.py::test_price_slider_filters_products[chromium]` | Test wrong / BUGGY implementation difference | The test fails because it requires HTTP method `QUERY`; the request is `GET`. The page object's source comment explicitly documents `GET /products?...` for BUGGY and `QUERY /products` for PROD. |
| `tests/ui/test_products.py::test_contact_accepts_empty_attachment[chromium]` | Test wrong / invalid test data | The screenshot shows `Subject is required` and `Message must be minimal 50 characters`; the test supplies a message shorter than 50 characters. Its generic `get_by_role("alert")` success locator also resolves to multiple validation alerts. This run does not establish whether empty attachments are accepted. |
| `tests/ui/test_products.py::test_logged_in_page_shows_user_menu[chromium]` | Environment/data difference; needs human verification | The fixture's UI login ends on the login page with `Invalid email or password`. The artifact does not establish whether this comes from the BUGGY UI login flow, API-created user compatibility, or saved auth state. Do not count separately from BUG-005 without reproducing with a known-valid account. |
| `tests/ui/test_products.py::test_footer_github_link_opens_new_tab[chromium]` | Test wrong / locator mismatch | The click timed out waiting for a locator requiring a specific `footer a[href*=...]`. Other captured BUGGY pages show footer text and a GitHub repo link, so the failure does not prove the link is absent or broken. |

No remaining failure was classified as a site-slow issue. The Continue Shopping timeout is counted as BUG-004 because the screenshot shows the expected control is absent, rather than merely late.

API test failures in BUG-001 and BUG-002 produced traces but no `test-failed-1.png` files in the supplied artifact. No replacement screenshots were created.
