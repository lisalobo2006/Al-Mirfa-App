USE al_mirfa;
SELECT id,name,email,created_at FROM users;
SELECT u.id,u.name,l.logged_in_at FROM login_history l JOIN users u ON u.id=l.user_id ORDER BY l.logged_in_at DESC;
SELECT c.name,COUNT(v.user_id) AS unique_visitors FROM checkpoints c LEFT JOIN visits v ON c.id=v.checkpoint_id GROUP BY c.id,c.name ORDER BY unique_visitors DESC;
SELECT reward_key,COUNT(*) AS unlocked,COUNT(redeemed_at) AS redeemed FROM rewards GROUP BY reward_key;
SELECT DATE(visited_at) AS visit_day,COUNT(*) AS stamps FROM visits GROUP BY DATE(visited_at) ORDER BY visit_day;
