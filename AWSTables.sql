#DROP database CSE596;

CREATE DATABASE CSE596;
USE CSE596;

CREATE TABLE NylasAccounts
(
Email VARCHAR(500) NOT NULL,
Token VARCHAR(500) NOT NULL,
UserName VARCHAR(500),
AuthorizedStatus VARCHAR(500) DEFAULT 'TRUE' NOT NULL,
LastMessageId VARCHAR(500) DEFAULT '0' NOT NULL,
PRIMARY KEY (Email)
);

CREATE TABLE Users
(
Email VARCHAR(500) NOT NULL,
UserName VARCHAR(500),
PRIMARY KEY (Email)
);

CREATE TABLE Messages
(
`Id` VARCHAR(500) NOT NULL,
`Subject` VARCHAR(500),
PRIMARY KEY (Id)
);

CREATE TABLE Messages_To
(
`MessageId` VARCHAR(100) NOT NULL,
`Email` VARCHAR(100) NOT NULL,
PRIMARY KEY (MessageId,Email),
FOREIGN KEY (MessageId) REFERENCES Messages(Id),
FOREIGN KEY (Email) REFERENCES Users(Email)
); 

CREATE TABLE Messages_From
(
`MessageId` VARCHAR(100) NOT NULL,
`Email` VARCHAR(100) NOT NULL,
PRIMARY KEY (MessageId,Email),
FOREIGN KEY (MessageId) REFERENCES Messages(Id),
FOREIGN KEY (Email) REFERENCES Users(Email)
); 

CREATE TABLE Messages_Cc
(
`MessageId` VARCHAR(100) NOT NULL,
`Email` VARCHAR(100) NOT NULL,
PRIMARY KEY (MessageId,Email),
FOREIGN KEY (MessageId) REFERENCES Messages(Id),
FOREIGN KEY (Email) REFERENCES Users(Email)
); 

CREATE TABLE Messages_Bcc
(
`MessageId` VARCHAR(100) NOT NULL,
`Email` VARCHAR(100) NOT NULL,
PRIMARY KEY (MessageId,Email),
FOREIGN KEY (MessageId) REFERENCES Messages(Id),
FOREIGN KEY (Email) REFERENCES Users(Email)
); 


CREATE TABLE `Connection`
(
`User1` VARCHAR(100) NOT NULL,
`User2` VARCHAR(100) NOT NULL,
`Count` INT DEFAULT '1' NOT NULL,
`RelationType` VARCHAR(100) NOT NULL,
PRIMARY KEY (User1, User2),
FOREIGN KEY (User1) REFERENCES Users(Email),
FOREIGN KEY (User2) REFERENCES Users(Email)
);

DELIMITER $$
CREATE TRIGGER UniqueUser
BEFORE INSERT ON Users
FOR EACH ROW
BEGIN
IF EXISTS(SELECT Email FROM Users WHERE Email = New.Email)
THEN
SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'User Exists';
END IF;
END $$
DELIMITER ;




#connections
SELECT User1,User2,Count,RelationType from `Connection` where `User1` = 'fordemo596@outlook.com' union
SELECT User2,User1,Count,RelationType from `Connection` where `User2` = 'fordemo596@outlook.com';


#Incoming
SELECT Id, `Subject`, Messages_From.Email as Sender, Messages_To.Email as Receiver  
from Messages 
JOIN Messages_To ON Messages.Id = Messages_To.MessageId 
join Messages_From on Messages.Id = Messages_From.MessageId 
where Messages_To.Email = 'fordemo596@outlook.com';

#outgoing
SELECT Id, `Subject`, Messages_From.Email as Sender, Messages_To.Email as Receiver  
from Messages 
JOIN Messages_To ON Messages.Id = Messages_To.MessageId 
join Messages_From on Messages.Id = Messages_From.MessageId 
where Messages_From.Email = 'fordemo596@outlook.com';






#DROP database CSE596;
#DROP TABLE NylasAccounts

#Drop table `Connection`;
#DROP TABLE Messages_To;
#DROP TABLE Messages_From;
#DROP TABLE Messages_Cc;
#DROP TABLE Messages_Bcc;
#DROP TABLE Messages;
#Drop table Users;



#SELECT * FROM NylasAccounts
#SELECT * from Users;
#SELECT * from Messages;
#SELECT * from Messages_To;
#SELECT * from Messages_From;
#SELECT * from Messages_Cc;
#SELECT * from Messages_Bcc;
#SELECT * from `Connection`;

#UPDATE `Connection` SET count = '4' WHERE User2 = "patelbob596@outlook.com";
#UPDATE NylasAccounts SET LastMessageId = '0' WHERE Email = "fordemo596@outlook.com";
#UPDATE NylasAccounts SET LastMessageId = '0' WHERE Email = "roundrobin420@outlook.com";
