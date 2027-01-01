---
title: "gammu-smsd-odbc(7)"
name: "gammu-smsd-odbc"
section: "7"
letter: "g"
url: "/docs/linux/man/7-gammu-smsd-odbc/"
description: "gammu-smsd-odbc – gammu-smsd(1) backend using ODBC abstraction layer to use any supported database as a message storage"
---

<p>gammu-smsd-odbc – <a href="/docs/linux/man/1-gammu-smsd/">gammu-smsd</a>(1) backend using ODBC abstraction layer to use any supported database as a message storage</p> <h2>DESCRIPTION</h2>
<p>Added in version 1.29.92.</p>

<p>ODBC backend stores all data in any database supported by ODBC &lt;https://en.wikipedia.org/wiki/Open_Database_Connectivity&gt;, which parameters are defined by configuration (see SMSD Configuration File for description of configuration options).</p>
<p>For tables description see SMSD Database Structure.</p>
<p>This backend is based on SQL Service.</p> <h2>SUPPORTED DRIVERS</h2>
<p>On Microsoft Windows, Gammu uses native ODBC, on other platforms, unixODBC &lt;http://www.unixodbc.org/&gt; can be used.</p> <h2>LIMITATIONS</h2>
<p>Due to limits of the ODBC interface, Gammu can not reliably detect which SQL engine it is connected to.</p>
<p>In most cases this can be solved by setting <b>SQL</b> setting to correct dialect.</p>
<p>If that fails, you can also tweak the SQL queries to work in used SQL server, see SQL Queries for more details. Still you should set <b>SQL</b> to closest matching SQL dialect.</p> <h2>CONFIGURATION</h2>
<p>Before running gammu-smsd you need to create necessary tables in the database. You can use examples given in database specific backends parts of this manual to do that.</p>
<p>You specify data source name (DSN) as <b>Host</b> in SMSD Configuration File. The data source is configured depending on your platform.</p>
<p><b>Note:</b></p> <p>Please remember that SMSD might be running in different context than your user (separate account on Linux or as as service on Windows), so the ODBC DSN needs to be configured as system wide in this case (system DSN on Windows or in global configuration on Linux).</p><p>On Microsoft Windows, you can find instructions on Microsoft website: &lt;https://support.microsoft.com/kb/305599&gt;</p>
<p>For unixODBC this is documented in the user manual: &lt;http://www.unixodbc.org/doc/UserManual/&gt;</p> <h2>CREATING TABLES</h2>
<p>Prior to starting SMSD you have to create tables it will use. Gammu ships SQL scripts for several databases to do that:</p> <ul> <li>Creating tables for MySQL</li> <li>Creating tables for PostgreSQL</li> <li>Creating tables for SQLite</li> <li>Oracle</li>
</ul><h3>Oracle</h3>
<p>Use the Oracle schema shipped with Gammu:</p> 
<pre>--
-- Database tables for Gammu SMSD on Oracle Database
--
-- Oracle treats empty strings as NULL, so text columns which can contain an
-- empty SMSD value are nullable even where other database schemas use NOT NULL.
--
WHENEVER SQLERROR EXIT SQL.SQLCODE
BEGIN
  FOR object_to_drop IN (
    SELECT object_name
      FROM user_objects
     WHERE object_type = 'TABLE'
       AND object_name IN (
         'GAMMU', 'INBOX', 'OUTBOX', 'OUTBOX_MULTIPART', 'PHONES', 'SENTITEMS'
       )
  ) LOOP
    EXECUTE IMMEDIATE
      'DROP TABLE ' || DBMS_ASSERT.SIMPLE_SQL_NAME(object_to_drop.object_name) ||
      ' CASCADE CONSTRAINTS PURGE';
  END LOOP;
  FOR object_to_drop IN (
    SELECT object_name
      FROM user_objects
     WHERE object_type = 'SEQUENCE'
       AND object_name IN ('INBOX_ID_SEQ', 'OUTBOX_ID_SEQ')
  ) LOOP
    EXECUTE IMMEDIATE
      'DROP SEQUENCE ' || DBMS_ASSERT.SIMPLE_SQL_NAME(object_to_drop.object_name);
  END LOOP;
END;
/
CREATE TABLE gammu (
  Version NUMBER(5) DEFAULT 0 NOT NULL PRIMARY KEY
);
INSERT INTO gammu (Version) VALUES (18);
CREATE SEQUENCE inbox_ID_seq START WITH 1 INCREMENT BY 1
  MAXVALUE 9223372036854775807 NOCACHE;
CREATE TABLE inbox (
  UpdatedInDB TIMESTAMP(0) DEFAULT CURRENT_TIMESTAMP NOT NULL,
  ReceivingDateTime TIMESTAMP(0) DEFAULT CURRENT_TIMESTAMP NOT NULL,
  InsertIntoDB TIMESTAMP(0) DEFAULT CURRENT_TIMESTAMP NOT NULL,
  Text CLOB,
  SenderNumber VARCHAR2(20 CHAR),
  Coding VARCHAR2(255 CHAR) DEFAULT 'Default_No_Compression' NOT NULL,
  UDH CLOB,
  SMSCNumber VARCHAR2(20 CHAR),
  Class NUMBER(10) DEFAULT -1 NOT NULL,
  TextDecoded CLOB,
  ID NUMBER(19) NOT NULL PRIMARY KEY,
  MessageID NUMBER(19) DEFAULT 0 NOT NULL,
  SequencePosition NUMBER(10) DEFAULT 1 NOT NULL,
  PartCount NUMBER(10) DEFAULT 1 NOT NULL,
  RecipientID VARCHAR2(255 CHAR),
  Processed NUMBER(1) DEFAULT 0 NOT NULL,
  Status NUMBER(10) DEFAULT -1 NOT NULL,
  CONSTRAINT inbox_coding_check CHECK (Coding IN
    ('Default_No_Compression','Unicode_No_Compression','8bit','Default_Compression','Unicode_Compression')),
  CONSTRAINT inbox_id_check CHECK (ID BETWEEN 0 AND 9223372036854775807),
  CONSTRAINT inbox_message_id_check CHECK (MessageID BETWEEN 0 AND 9223372036854775807),
  CONSTRAINT inbox_processed_check CHECK (Processed IN (0, 1))
);
CREATE INDEX inbox_message ON inbox(MessageID, SequencePosition);
CREATE INDEX inbox_insert ON inbox(InsertIntoDB);
CREATE OR REPLACE TRIGGER inbox_biu
BEFORE INSERT OR UPDATE ON inbox
FOR EACH ROW
BEGIN
  IF INSERTING AND :NEW.ID IS NULL THEN
    SELECT inbox_ID_seq.NEXTVAL INTO :NEW.ID FROM dual;
  END IF;
  IF UPDATING THEN
    :NEW.UpdatedInDB := CURRENT_TIMESTAMP;
  END IF;
END;
/
CREATE SEQUENCE outbox_ID_seq START WITH 1 INCREMENT BY 1
  MAXVALUE 9223372036854775807 NOCACHE;
CREATE TABLE outbox (
  UpdatedInDB TIMESTAMP(0) DEFAULT CURRENT_TIMESTAMP NOT NULL,
  InsertIntoDB TIMESTAMP(0) DEFAULT CURRENT_TIMESTAMP NOT NULL,
  SendingDateTime TIMESTAMP(0) DEFAULT CURRENT_TIMESTAMP NOT NULL,
  SendBefore VARCHAR2(8 CHAR) DEFAULT '23:59:59' NOT NULL,
  SendAfter VARCHAR2(8 CHAR) DEFAULT '00:00:00' NOT NULL,
  SendDays NUMBER(3) DEFAULT 127 NOT NULL,
  Text CLOB,
  DestinationNumber VARCHAR2(20 CHAR),
  Coding VARCHAR2(255 CHAR) DEFAULT 'Default_No_Compression' NOT NULL,
  UDH CLOB,
  Class NUMBER(10) DEFAULT -1,
  TextDecoded CLOB,
  ID NUMBER(19) NOT NULL PRIMARY KEY,
  MultiPart NUMBER(1) DEFAULT 0 NOT NULL,
  RelativeValidity NUMBER(10) DEFAULT -1,
  SenderID VARCHAR2(255 CHAR),
  SendingTimeOut TIMESTAMP(0) DEFAULT CURRENT_TIMESTAMP,
  DeliveryReport VARCHAR2(10 CHAR) DEFAULT 'default',
  CreatorID VARCHAR2(255 CHAR),
  Retries NUMBER(10) DEFAULT 0,
  Priority NUMBER(10) DEFAULT 0,
  Status VARCHAR2(255 CHAR) DEFAULT 'Reserved' NOT NULL,
  StatusCode NUMBER(10) DEFAULT -1 NOT NULL,
  CONSTRAINT outbox_coding_check CHECK (Coding IN
    ('Default_No_Compression','Unicode_No_Compression','8bit','Default_Compression','Unicode_Compression')),
  CONSTRAINT outbox_delivery_check CHECK (DeliveryReport IN ('default','yes','no')),
  CONSTRAINT outbox_id_check CHECK (ID BETWEEN 0 AND 9223372036854775807),
  CONSTRAINT outbox_multipart_check CHECK (MultiPart IN (0, 1)),
  CONSTRAINT outbox_status_check CHECK (Status IN
    ('SendingOK','SendingOKNoReport','SendingError','DeliveryOK','DeliveryFailed','DeliveryPending',
     'DeliveryUnknown','Error','Reserved'))
);
CREATE INDEX outbox_date ON outbox(SendingDateTime, SendingTimeOut);
CREATE INDEX outbox_sender ON outbox(SenderID);
CREATE OR REPLACE TRIGGER outbox_biu
BEFORE INSERT OR UPDATE ON outbox
FOR EACH ROW
BEGIN
  IF INSERTING AND :NEW.ID IS NULL THEN
    SELECT outbox_ID_seq.NEXTVAL INTO :NEW.ID FROM dual;
  END IF;
  IF UPDATING THEN
    :NEW.UpdatedInDB := CURRENT_TIMESTAMP;
  END IF;
END;
/
CREATE TABLE outbox_multipart (
  Text CLOB,
  Coding VARCHAR2(255 CHAR) DEFAULT 'Default_No_Compression' NOT NULL,
  UDH CLOB,
  Class NUMBER(10) DEFAULT -1,
  TextDecoded CLOB,
  ID NUMBER(19) DEFAULT 0 NOT NULL,
  SequencePosition NUMBER(10) DEFAULT 1 NOT NULL,
  Status VARCHAR2(255 CHAR) DEFAULT 'Reserved' NOT NULL,
  StatusCode NUMBER(10) DEFAULT -1 NOT NULL,
  PRIMARY KEY (ID, SequencePosition),
  CONSTRAINT outbox_mp_coding_check CHECK (Coding IN
    ('Default_No_Compression','Unicode_No_Compression','8bit','Default_Compression','Unicode_Compression')),
  CONSTRAINT outbox_mp_id_check CHECK (ID BETWEEN 0 AND 9223372036854775807),
  CONSTRAINT outbox_mp_status_check CHECK (Status IN
    ('SendingOK','SendingOKNoReport','SendingError','DeliveryOK','DeliveryFailed','DeliveryPending',
     'DeliveryUnknown','Error','Reserved'))
);
CREATE TABLE phones (
  ID VARCHAR2(255 CHAR),
  UpdatedInDB TIMESTAMP(0) DEFAULT CURRENT_TIMESTAMP NOT NULL,
  InsertIntoDB TIMESTAMP(0) DEFAULT CURRENT_TIMESTAMP NOT NULL,
  TimeOut TIMESTAMP(0) DEFAULT CURRENT_TIMESTAMP NOT NULL,
  Send VARCHAR2(3 CHAR) DEFAULT 'no' NOT NULL,
  Receive VARCHAR2(3 CHAR) DEFAULT 'no' NOT NULL,
  IMEI VARCHAR2(35 CHAR) NOT NULL PRIMARY KEY,
  IMSI VARCHAR2(35 CHAR),
  NetCode VARCHAR2(10 CHAR) DEFAULT 'ERROR',
  NetName VARCHAR2(35 CHAR) DEFAULT 'ERROR',
  Client VARCHAR2(255 CHAR),
  Battery NUMBER(10) DEFAULT -1 NOT NULL,
  Signal NUMBER(10) DEFAULT -1 NOT NULL,
  Sent NUMBER(10) DEFAULT 0 NOT NULL,
  Received NUMBER(10) DEFAULT 0 NOT NULL,
  CONSTRAINT phones_send_check CHECK (Send IN ('yes','no')),
  CONSTRAINT phones_receive_check CHECK (Receive IN ('yes','no'))
);
CREATE OR REPLACE TRIGGER phones_bu
BEFORE UPDATE ON phones
FOR EACH ROW
BEGIN
  :NEW.UpdatedInDB := CURRENT_TIMESTAMP;
END;
/
CREATE TABLE sentitems (
  UpdatedInDB TIMESTAMP(0) DEFAULT CURRENT_TIMESTAMP NOT NULL,
  InsertIntoDB TIMESTAMP(0) DEFAULT CURRENT_TIMESTAMP NOT NULL,
  SendingDateTime TIMESTAMP(0) DEFAULT CURRENT_TIMESTAMP NOT NULL,
  DeliveryDateTime TIMESTAMP(0),
  Text CLOB,
  DestinationNumber VARCHAR2(20 CHAR),
  Coding VARCHAR2(255 CHAR) DEFAULT 'Default_No_Compression' NOT NULL,
  UDH CLOB,
  SMSCNumber VARCHAR2(20 CHAR),
  Class NUMBER(10) DEFAULT -1 NOT NULL,
  TextDecoded CLOB,
  ID NUMBER(19) DEFAULT 0 NOT NULL,
  SenderID VARCHAR2(255 CHAR),
  SequencePosition NUMBER(10) DEFAULT 1 NOT NULL,
  Status VARCHAR2(255 CHAR) DEFAULT 'SendingOK' NOT NULL,
  StatusError NUMBER(10) DEFAULT -1 NOT NULL,
  TPMR NUMBER(10) DEFAULT -1 NOT NULL,
  RelativeValidity NUMBER(10) DEFAULT -1 NOT NULL,
  CreatorID VARCHAR2(255 CHAR),
  StatusCode NUMBER(10) DEFAULT -1 NOT NULL,
  PRIMARY KEY (ID, SequencePosition),
  CONSTRAINT sentitems_id_check CHECK (ID BETWEEN 0 AND 9223372036854775807),
  CONSTRAINT sentitems_status_check CHECK (Status IN
    ('SendingOK','SendingOKNoReport','SendingError','DeliveryOK','DeliveryFailed','DeliveryPending',
     'DeliveryUnknown','Error')),
  CONSTRAINT sentitems_coding_check CHECK (Coding IN
    ('Default_No_Compression','Unicode_No_Compression','8bit','Default_Compression','Unicode_Compression'))
);
CREATE INDEX sentitems_date ON sentitems(DeliveryDateTime);
CREATE INDEX sentitems_tpmr ON sentitems(TPMR);
CREATE INDEX sentitems_dest ON sentitems(DestinationNumber);
CREATE INDEX sentitems_sender ON sentitems(SenderID);
CREATE OR REPLACE TRIGGER sentitems_bu
BEFORE UPDATE ON sentitems
FOR EACH ROW
BEGIN
  :NEW.UpdatedInDB := CURRENT_TIMESTAMP;
END;
/
COMMIT;
</pre>
<p>The same script is installed with the other SQL examples as <b>docs/sql/oracle.sql</b>.</p>
<p>Gammu passes UTF-8 through the ANSI ODBC interface, so configure the Oracle client used by SMSD for the <b>AL32UTF8</b> character set:</p> 
<pre>export NLS_LANG=.AL32UTF8
</pre>
<p>Set this in the environment of the SMSD service, not only in an interactive shell.</p> <h2>EXAMPLE</h2>
<p>Example configuration:</p> 
<pre>[smsd]
service = sql
driver = odbc
host = dsn_of_your_database
sql = sql_variant_to_use
user = username
password = password
</pre>
<p><b>See also:</b></p> <p>SMSD Configuration File</p><h2>Author</h2>
<p>Michal Čihař &lt;michal@cihar.com&gt;</p> <h2>Copyright</h2>
<p>2009-2015, Michal Čihař &lt;michal@cihar.com&gt;</p>
