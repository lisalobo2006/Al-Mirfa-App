-- Run ONCE as MySQL administrator, with app and admin server stopped.
-- Back up al_mirfa first. Existing timestamps assumed UTC (v2.10).
USE al_mirfa;
SET time_zone = '+00:00';
ALTER TABLE visits ADD COLUMN visit_day DATE NULL;
UPDATE visits SET visit_day=DATE(DATE_ADD(visited_at, INTERVAL 4 HOUR));
ALTER TABLE visits MODIFY visit_day DATE NOT NULL, DROP PRIMARY KEY, ADD PRIMARY KEY(user_id,checkpoint_id,visit_day);
ALTER TABLE rewards ADD COLUMN reward_day DATE NULL;
UPDATE rewards SET reward_day=DATE(DATE_ADD(unlocked_at, INTERVAL 4 HOUR));
ALTER TABLE rewards MODIFY reward_day DATE NOT NULL, DROP PRIMARY KEY, ADD PRIMARY KEY(user_id,reward_key,reward_day);
