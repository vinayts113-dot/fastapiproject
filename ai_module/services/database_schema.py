DB_SCHEMA="""

CREATE TABLE `env_items_in_stores` (
   `env_item_id` int NOT NULL AUTO_INCREMENT,
   `active` bit(1) NOT NULL,
   `author` varchar(255) DEFAULT NULL,
   `available_books` int DEFAULT NULL,
   `created_by` int DEFAULT NULL,
   `created_date` datetime(6) DEFAULT NULL,
   `created_username` varchar(255) DEFAULT NULL,
   `edition` varchar(255) DEFAULT NULL,
   `hsncode` varchar(255) DEFAULT NULL,
   `is_loose` bit(1) DEFAULT NULL,
   `isbn_code` varchar(255) DEFAULT NULL,
   `item_assigment_name` varchar(255) NOT NULL,
   `item_description` varchar(255) DEFAULT NULL,
   `item_id` int DEFAULT NULL,
   `item_serial_no` varchar(255) DEFAULT NULL,
   `ledger_id` int DEFAULT NULL,
   `make` varchar(255) DEFAULT NULL,
   `measure_id` int DEFAULT NULL,
   `modified_by` int DEFAULT NULL,
   `modified_date` datetime(6) DEFAULT NULL,
   `modified_username` varchar(255) DEFAULT NULL,
   `opening_balance` double DEFAULT NULL,
   `publisher_details` varchar(255) DEFAULT NULL,
   `reference_code` varchar(255) DEFAULT NULL,
   `scrap` double DEFAULT NULL,
   `scrap_remarks` varchar(255) DEFAULT NULL,
   `scrap_uom` varchar(255) DEFAULT NULL,
   `size` varchar(255) DEFAULT NULL,
   `stock_type_id` int DEFAULT NULL,
   `title_of_book` varchar(255) DEFAULT NULL,
   `total_available_in_stores` int DEFAULT NULL,
   `total_issued` int DEFAULT NULL,
   `yr_of_publish` int DEFAULT NULL,
   `gender` varchar(255) DEFAULT NULL,
   `purchase_value` double DEFAULT NULL,
   PRIMARY KEY (`env_item_id`),
   UNIQUE KEY `UK_lbgrvkn8okjays3igu9d1g39v` (`item_assigment_name`),
   KEY `idx_env_items_item_env` (`item_id`,`env_item_id`),
   KEY `idx_env_items` (`item_id`),
   KEY `idx_env_item_id` (`env_item_id`)
 ) ENGINE=InnoDB AUTO_INCREMENT=505 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci

CREATE TABLE `mba_receipts` (
   `mba_receipts_id` int NOT NULL AUTO_INCREMENT,
   `active` bit(1) DEFAULT NULL,
   `amount` double DEFAULT NULL,
   `created_by` int DEFAULT NULL,
   `created_date` datetime(6) DEFAULT NULL,
   `created_username` varchar(255) DEFAULT NULL,
   `financial_year_id` int DEFAULT NULL,
   `modified_by` int DEFAULT NULL,
   `modified_date` datetime(6) DEFAULT NULL,
   `modified_username` varchar(255) DEFAULT NULL,
   `receipt` int DEFAULT NULL,
   `receipt_date` varchar(255) DEFAULT NULL,
   `remarks` varchar(255) DEFAULT NULL,
   `student_id` int DEFAULT NULL,
   `type` varchar(255) DEFAULT NULL,
   `uniform_id` int DEFAULT NULL,
   `auid` varchar(255) DEFAULT NULL,
   `fee_admission_category_short_name` varchar(255) DEFAULT NULL,
   PRIMARY KEY (`mba_receipts_id`),
   UNIQUE KEY `unique_receipt` (`financial_year_id`,`receipt`)
 ) ENGINE=InnoDB AUTO_INCREMENT=35400 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci


 CREATE TABLE `mba_receipt_details` (
   `mba_receipt_details_id` int NOT NULL AUTO_INCREMENT,
   `active` bit(1) DEFAULT NULL,
   `basecost` double DEFAULT NULL,
   `cgst` double DEFAULT NULL,
   `cgst_amt` double DEFAULT NULL,
   `cost` double DEFAULT NULL,
   `created_by` int DEFAULT NULL,
   `created_date` datetime(6) DEFAULT NULL,
   `created_username` varchar(255) DEFAULT NULL,
   `env_item_id` int DEFAULT NULL,
   `financial_year_id` int DEFAULT NULL,
   `gst` double DEFAULT NULL,
   `modified_by` int DEFAULT NULL,
   `modified_date` datetime(6) DEFAULT NULL,
   `modified_username` varchar(255) DEFAULT NULL,
   `quantity` int DEFAULT NULL,
   `receipt` int DEFAULT NULL,
   `receipt_amount` double DEFAULT NULL,
   `sgst` double DEFAULT NULL,
   `sgst_amt` double DEFAULT NULL,
   `student_id` int DEFAULT NULL,
   `totalcost` double DEFAULT NULL,
   PRIMARY KEY (`mba_receipt_details_id`)
 ) ENGINE=InnoDB AUTO_INCREMENT=153794 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci


 CREATE TABLE `mba_issue_details` (
   `mba_issue_details_id` int NOT NULL AUTO_INCREMENT,
   `active` bit(1) DEFAULT NULL,
   `auid` varchar(255) DEFAULT NULL,
   `balance` int DEFAULT NULL,
   `created_by` int DEFAULT NULL,
   `created_date` datetime(6) DEFAULT NULL,
   `created_username` varchar(255) DEFAULT NULL,
   `env_item_id` int DEFAULT NULL,
   `financial_year_id` int DEFAULT NULL,
   `fixedqty` int DEFAULT NULL,
   `issue_status` varchar(255) DEFAULT NULL,
   `issued_by` int DEFAULT NULL,
   `issued_date` varchar(255) DEFAULT NULL,
   `modified_by` int DEFAULT NULL,
   `modified_date` datetime(6) DEFAULT NULL,
   `modified_username` varchar(255) DEFAULT NULL,
   `package_env_item_id` int DEFAULT NULL,
   `quantity` int DEFAULT NULL,
   `receipt_id` int DEFAULT NULL,
   `student_ack` int DEFAULT NULL,
   `student_id` int DEFAULT NULL,
   `type` varchar(255) DEFAULT NULL,
   `uniform_id` int DEFAULT NULL,
   PRIMARY KEY (`mba_issue_details_id`),
   KEY `idx_mba_issue_student` (`student_id`),
   KEY `idx_mba_issue_item` (`env_item_id`)
 ) ENGINE=InnoDB AUTO_INCREMENT=104745 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci


 


"""

TBL_RELATIONSHIPS="""


RELATIONSHIPS:

Join Conditions (ALL conditions are mandatory): 
Table: mba_receipts->mba_receipt_details
mba_receipts.student_id=mba_receipt_details.student_id and
mba_receipts.financial_year_id=mba_receipt_details.financial_year_id and
mba_receipts.receipt=mba_receipt_details.receipt

Join Conditions (ALL conditions are mandatory): 
Table: mba_receipts->mba_issue_details
mba_receipts.receipt=mba_issue_details.receipt_id and
mba_receipts.financial_year_id=mba_issue_details.financial_year_id and
mba_receipts.student_id=mba_issue_details.student_id


Join Conditions (ALL conditions are mandatory): 
Table: mba_receipt_details->env_items_in_stores
mba_receipt_details.env_item_id=env_items_in_stores.env_item_id


Join Conditions (ALL conditions check): 
Table: mba_receipt_details->mba_issue_details
mba_receipt_details.env_item_id=mba_issue_details.package_env_item_id and
mba_receipt_details.financial_year_id=mba_issue_details.financial_year_id and
mba_receipt_details.student_id=mba_issue_details.student_id 

mba_receipt_details.receipt=mba_issue_details.receipt_id

mba_issue_details.env_item_id=env_items_in_stores.env_item_id

"""