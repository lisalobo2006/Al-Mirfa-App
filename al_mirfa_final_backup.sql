CREATE DATABASE  IF NOT EXISTS `al_mirfa` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;
USE `al_mirfa`;
-- MySQL dump 10.13  Distrib 8.0.43, for Win64 (x86_64)
--
-- Host: localhost    Database: al_mirfa
-- ------------------------------------------------------
-- Server version	8.0.43

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `checkpoints`
--

DROP TABLE IF EXISTS `checkpoints`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `checkpoints` (
  `id` varchar(32) NOT NULL,
  `name` varchar(100) NOT NULL,
  `qr_token` varchar(100) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `qr_token` (`qr_token`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `checkpoints`
--

LOCK TABLES `checkpoints` WRITE;
/*!40000 ALTER TABLE `checkpoints` DISABLE KEYS */;
INSERT INTO `checkpoints` VALUES ('adventure','Adventure Activities','9He58pT6qofLOoPY0AjKE9lwb62oQ7Fl'),('beach','Beach','N4qLsaFOUL5by2jbF0OgannLYV-YI1nT'),('cafe','Cafe','ckZMGxLAGlDHOmOga6e7WeZOPs-MVnvt'),('camel','Camel Riding','lgfY4jBjTH5XgofJb6R4G-jQz0YEdG8u'),('camp','Camping & Stargazing','jRYziTeihDiD-i0BXe7uUr5kycU918HU'),('desertcamp','Desert Camping','YkknZ8Hs9GCxEw5tckKchu6Fqpvwn__v'),('fish','Fishing & Crabbing','GABFehp1ADCYFsB6QeKLwBaXfn7Bm7j0'),('glamp','Bab Al Nojoum','SVtK67TXDg06C_9bF2d3vNifhN2TlcJa'),('harvest','Pearl Harvesting','GkBmap4uIarTOaEGuM0Xgx9UqWD9iezW'),('mangroves','Al Mugheirah Bay','k36Bo5tm5j-Rmop4mwF6l7ELaiywiGCs'),('market','Modern Fish Market','vXqJXd_zizHNK-nZm0NJe3nRBXWAH5DD'),('pearls','Pearl Sellers','ikyWtHYCgCXvMjqA_g7TGJOjOvgwaWY3'),('port','Al Mirfa Port','FxfVZEukWXYKlhgKFDPcGhRpgWQi4Fp_'),('reef','Coral Reefs','MK2nfF7MZ-FEQqmk5T5yNWEgHgzqgJ3a'),('restaurant','Restaurant','CC5tXjPmhr4oS5LPgKOD1zX0UqSv6GC-'),('water','Water Sports','W2aXIASP1vN9otaDsZeY9zFn_CTlhlKo');
/*!40000 ALTER TABLE `checkpoints` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `login_history`
--

DROP TABLE IF EXISTS `login_history`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `login_history` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` bigint NOT NULL,
  `logged_in_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `login_history_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=19 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `login_history`
--

LOCK TABLES `login_history` WRITE;
/*!40000 ALTER TABLE `login_history` DISABLE KEYS */;
INSERT INTO `login_history` VALUES (9,2,'2026-12-14 07:06:36'),(14,2,'2026-12-14 08:05:48'),(15,2,'2026-12-14 14:28:12'),(16,2,'2026-12-15 07:12:46'),(17,2,'2026-12-15 08:04:47'),(18,2,'2026-12-15 08:06:55');
/*!40000 ALTER TABLE `login_history` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `rewards`
--

DROP TABLE IF EXISTS `rewards`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `rewards` (
  `user_id` bigint NOT NULL,
  `reward_key` varchar(40) NOT NULL,
  `unlocked_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `redeemed_at` timestamp NULL DEFAULT NULL,
  `reward_day` date NOT NULL,
  PRIMARY KEY (`user_id`,`reward_key`,`reward_day`),
  CONSTRAINT `rewards_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `rewards`
--

LOCK TABLES `rewards` WRITE;
/*!40000 ALTER TABLE `rewards` DISABLE KEYS */;
INSERT INTO `rewards` VALUES (2,'4','2026-12-15 06:28:14','2026-12-15 08:06:33','2026-12-15'),(2,'level-3','2026-12-14 14:33:06','2026-12-14 14:36:04','2026-12-14'),(2,'place-adventure','2026-12-14 07:17:12','2026-12-14 08:35:26','2026-12-14'),(2,'place-camel','2026-12-14 14:33:06','2026-12-15 06:30:08','2026-12-14'),(2,'place-camel','2026-12-15 06:28:02','2026-12-15 06:30:21','2026-12-15'),(2,'place-desertcamp','2026-12-15 06:28:14','2026-12-15 06:30:29','2026-12-15'),(2,'place-port','2026-12-14 08:10:07','2026-12-14 08:27:35','2026-12-14');
/*!40000 ALTER TABLE `rewards` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(60) NOT NULL,
  `email` varchar(254) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (2,'Tania','t.h@gmail.com','scrypt:32768:8:1$lekXpFMsj0ngO7PE$a4940b3df75a36538a69e5d302ee6999102590e32817e032e73ab6874892eff2240813d093c1b97b07044c2217f985f7978f64dc0e7de907df460b221d3060d9','2026-12-14 07:06:36');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `visits`
--

DROP TABLE IF EXISTS `visits`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `visits` (
  `user_id` bigint NOT NULL,
  `checkpoint_id` varchar(32) NOT NULL,
  `visited_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `visit_day` date NOT NULL,
  PRIMARY KEY (`user_id`,`checkpoint_id`,`visit_day`),
  KEY `checkpoint_id` (`checkpoint_id`),
  CONSTRAINT `visits_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  CONSTRAINT `visits_ibfk_2` FOREIGN KEY (`checkpoint_id`) REFERENCES `checkpoints` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `visits`
--

LOCK TABLES `visits` WRITE;
/*!40000 ALTER TABLE `visits` DISABLE KEYS */;
INSERT INTO `visits` VALUES (2,'adventure','2026-12-14 07:48:53','0000-00-00'),(2,'adventure','2026-12-14 07:17:12','2026-12-14'),(2,'camel','2026-12-14 14:33:06','2026-12-14'),(2,'camel','2026-12-15 06:28:02','2026-12-15'),(2,'desertcamp','2026-12-15 06:28:14','2026-12-15'),(2,'port','2026-12-14 08:10:07','2026-12-14');
/*!40000 ALTER TABLE `visits` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `vouchers`
--

DROP TABLE IF EXISTS `vouchers`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vouchers` (
  `code` char(8) NOT NULL,
  `user_id` bigint NOT NULL,
  `reward_key` varchar(40) NOT NULL,
  `reward_day` date NOT NULL,
  `expires_at` datetime NOT NULL,
  PRIMARY KEY (`code`),
  UNIQUE KEY `one_voucher_per_reward` (`user_id`,`reward_key`,`reward_day`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `vouchers`
--

LOCK TABLES `vouchers` WRITE;
/*!40000 ALTER TABLE `vouchers` DISABLE KEYS */;
INSERT INTO `vouchers` VALUES ('33996612',2,'place-desertcamp','2026-12-15','2026-12-15 06:40:24'),('59948772',2,'place-port','2026-12-14','2026-12-14 08:37:26'),('61610664',2,'place-camel','2026-12-15','2026-12-15 06:40:16'),('75125833',2,'level-3','2026-12-14','2026-12-14 14:43:28'),('79992824',2,'4','2026-12-15','2026-12-15 08:15:35'),('82357699',2,'place-adventure','2026-12-14','2026-12-14 08:44:44'),('94559443',2,'place-camel','2026-12-14','2026-12-15 06:38:49');
/*!40000 ALTER TABLE `vouchers` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-12-15 12:59:57
