-- Script para habilitar/deshabilitar premium en usuarios
-- Útil para testing del sistema de IA

-- Ver usuarios actuales y su estado premium
SELECT id, username, email, is_premium, created_at 
FROM users 
ORDER BY id;

-- Habilitar premium para un usuario específico (cambiar el ID)
UPDATE users 
SET is_premium = true 
WHERE id = 1;

-- Habilitar premium para todos los usuarios (solo para desarrollo)
-- ¡NO USAR EN PRODUCCIÓN!
-- UPDATE users SET is_premium = true;

-- Deshabilitar premium para un usuario específico
-- UPDATE users SET is_premium = false WHERE id = 1;

-- Crear un usuario de prueba con premium
-- INSERT INTO users (username, email, hashed_password, is_premium)
-- VALUES ('premium_user', 'premium@test.com', '$2b$12$...', true);

-- Verificar cambios
SELECT id, username, email, is_premium 
FROM users 
WHERE id = 1;
