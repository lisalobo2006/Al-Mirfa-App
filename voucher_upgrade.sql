USE al_mirfa;
CREATE TABLE IF NOT EXISTS vouchers (
 code CHAR(8) PRIMARY KEY,
 user_id BIGINT NOT NULL,
 reward_key VARCHAR(40) NOT NULL,
 reward_day DATE NOT NULL,
 expires_at DATETIME NOT NULL,
 UNIQUE KEY one_voucher_per_reward (user_id,reward_key,reward_day)
) ENGINE=InnoDB;
