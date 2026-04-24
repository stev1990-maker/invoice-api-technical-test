INSERT INTO invoices (
  invoice_number, client_name, client_document, issue_date, due_date,
  currency, subtotal, tax, total, status, created_at
) VALUES
('INV-2026-0001', 'Banco Ejemplo S.A.', '900123456-7', '2026-04-23', '2026-05-23', 'COP', 1000000, 190000, 1190000, 'registered', CURRENT_TIMESTAMP),
('INV-2026-0002', 'Banco Ejemplo S.A.', '900123456-7', '2026-04-24', '2026-05-24', 'COP', 2500000, 475000, 2975000, 'registered', CURRENT_TIMESTAMP),
('INV-2026-0003', 'Cliente Industrial SAS', '800555444-1', '2026-04-24', '2026-05-30', 'COP', 500000, 95000, 595000, 'registered', CURRENT_TIMESTAMP);
