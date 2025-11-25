-- MySQL dump 10.13  Distrib 8.0.43, for Win64 (x86_64)
--
-- Host: localhost    Database: physiotherapy_clinic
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
-- Table structure for table `consultation_details`
--

DROP TABLE IF EXISTS `consultation_details`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `consultation_details` (
  `form_id` varchar(10) NOT NULL,
  `appointment_id` varchar(10) DEFAULT NULL,
  `symptoms` text,
  `diagnosis` text,
  `treatment_plan` text,
  `follow_up_required` varchar(10) DEFAULT NULL,
  `therapist_comments` text,
  PRIMARY KEY (`form_id`),
  KEY `appointment_id` (`appointment_id`),
  CONSTRAINT `consultation_details_ibfk_1` FOREIGN KEY (`appointment_id`) REFERENCES `appointment` (`appointment_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `consultation_details`
--

LOCK TABLES `consultation_details` WRITE;
/*!40000 ALTER TABLE `consultation_details` DISABLE KEYS */;
INSERT INTO `consultation_details` VALUES ('F801','A301','Back pain, stiffness','Lumbar strain','Stretching, Ultrasound','Yes','Shows positive progress'),('F802','A302','Knee pain','Ligament strain','Rest, Ice, Compression','Yes','Needs follow-up in 2 weeks'),('F803','A303','Shoulder pain','Frozen shoulder','Therapeutic exercises','No','Condition stable'),('F804','A304','Leg weakness','Nerve compression','Physiotherapy sessions','Yes','Improving gradually'),('F805','A305','Speech delay','Developmental delay','Speech therapy','No','Needs long-term therapy');
/*!40000 ALTER TABLE `consultation_details` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-11-25  8:28:08
