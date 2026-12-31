---
title: "gammu-smsd-pgsql(7)"
name: "gammu-smsd-pgsql"
section: "7"
letter: "g"
url: "/docs/linux/man/7-gammu-smsd-pgsql/"
description: "gammu-smsd-pgsql – gammu-smsd(1) backend using PostgreSQL database server as a message storage"
---

<p>gammu-smsd-pgsql – <a href="/docs/linux/man/1-gammu-smsd/">gammu-smsd</a>(1) backend using PostgreSQL database server as a message storage</p> <h2>DESCRIPTION</h2>
<p>PGSQL backend stores all data in a PostgreSQL &lt;https://www.postgresql.org/&gt; database server, which parameters are defined by configuration (see SMSD Configuration File for description of configuration options).</p>
<p>For tables description see SMSD Database Structure.</p>
<p>This backend is based on SQL Service.</p> <h2>CONFIGURATION</h2>
<p>Before running gammu-smsd you need to create necessary tables in the database, which is described below.</p>
<p>The configuration file then can look like:</p> 
<pre>[smsd]
service = sql
driver = native_pgsql
host = localhost
</pre>
<p><b>See also:</b></p> <p>SMSD Configuration File</p><h2>CREATING TABLES FOR POSTGRESQL</h2>
<p>SQL script for creating tables in PostgreSQL database:</p> 
<pre>--
-- Database: &quot;smsd&quot;
--
-- CREATE USER &quot;smsd&quot; WITH NOCREATEDB NOCREATEUSER;
-- CREATE DATABASE &quot;smsd&quot; WITH OWNER = &quot;smsd&quot; ENCODING = 'UTF8';
-- \connect &quot;smsd&quot; &quot;smsd&quot;
-- COMMENT ON DATABASE &quot;smsd&quot; IS 'Gammu SMSD Database';
-- --------------------------------------------------------
--
-- Function declaration for updating timestamps
--
CREATE EXTENSION IF NOT EXISTS plpgsql;
CREATE OR REPLACE FUNCTION update_timestamp() RETURNS trigger AS $update_timestamp$
  BEGIN
    NEW.&quot;UpdatedInDB&quot; := LOCALTIMESTAMP(0);
    RETURN NEW;
  END;
$update_timestamp$ LANGUAGE plpgsql;
-- --------------------------------------------------------
--
-- Sequence declarations for tables' primary keys
--
--CREATE SEQUENCE inbox_ID_seq;
--CREATE SEQUENCE outbox_ID_seq;
--CREATE SEQUENCE outbox_multipart_ID_seq;
--CREATE SEQUENCE sentitems_ID_seq;
-- --------------------------------------------------------
--
-- Index declarations for tables' primary keys
--
--CREATE UNIQUE INDEX inbox_pkey ON inbox USING btree (&quot;ID&quot;);
--CREATE UNIQUE INDEX outbox_pkey ON outbox USING btree (&quot;ID&quot;);
--CREATE UNIQUE INDEX outbox_multipart_pkey ON outbox_multipart USING btree (&quot;ID&quot;);
--CREATE UNIQUE INDEX sentitems_pkey ON sentitems USING btree (&quot;ID&quot;);
-- --------------------------------------------------------
--
-- Table structure for table &quot;gammu&quot;
--
CREATE TABLE gammu (
  &quot;Version&quot; smallint NOT NULL DEFAULT 0 PRIMARY KEY
);
--
-- Dumping data for table &quot;gammu&quot;
--
INSERT INTO gammu (&quot;Version&quot;) VALUES (18);
-- --------------------------------------------------------
--
-- Table structure for table &quot;inbox&quot;
--
CREATE TABLE inbox (
  &quot;UpdatedInDB&quot; timestamp(0) WITHOUT time zone NOT NULL DEFAULT LOCALTIMESTAMP(0),
  &quot;ReceivingDateTime&quot; timestamp(0) WITHOUT time zone NOT NULL DEFAULT LOCALTIMESTAMP(0),
  &quot;InsertIntoDB&quot; timestamp(0) WITHOUT time zone NOT NULL DEFAULT LOCALTIMESTAMP(0),
  &quot;Text&quot; text NOT NULL,
  &quot;SenderNumber&quot; varchar(20) NOT NULL DEFAULT '',
  &quot;Coding&quot; varchar(255) NOT NULL DEFAULT 'Default_No_Compression',
  &quot;UDH&quot; text NOT NULL,
  &quot;SMSCNumber&quot; varchar(20) NOT NULL DEFAULT '',
  &quot;Class&quot; integer NOT NULL DEFAULT -1,
  &quot;TextDecoded&quot; text NOT NULL DEFAULT '',
  &quot;ID&quot; serial PRIMARY KEY,
  &quot;MessageID&quot; integer NOT NULL DEFAULT 0,
  &quot;SequencePosition&quot; integer NOT NULL DEFAULT 1,
  &quot;PartCount&quot; integer NOT NULL DEFAULT 1,
  &quot;RecipientID&quot; text NOT NULL,
  &quot;Processed&quot; boolean NOT NULL DEFAULT FALSE,
  &quot;Status&quot; integer NOT NULL DEFAULT -1,
  CHECK (&quot;Coding&quot; IN
  ('Default_No_Compression','Unicode_No_Compression','8bit','Default_Compression','Unicode_Compression'))
);
CREATE INDEX inbox_message ON inbox(&quot;MessageID&quot;, &quot;SequencePosition&quot;);
CREATE INDEX inbox_insert ON inbox(&quot;InsertIntoDB&quot;);
--
-- Dumping data for table &quot;inbox&quot;
--
-- --------------------------------------------------------
--
-- Create trigger for table &quot;inbox&quot;
--
CREATE TRIGGER update_timestamp BEFORE UPDATE ON inbox FOR EACH ROW EXECUTE PROCEDURE update_timestamp();
-- --------------------------------------------------------
--
-- Table structure for table &quot;outbox&quot;
--
CREATE TABLE outbox (
  &quot;UpdatedInDB&quot; timestamp(0) WITHOUT time zone NOT NULL DEFAULT LOCALTIMESTAMP(0),
  &quot;InsertIntoDB&quot; timestamp(0) WITHOUT time zone NOT NULL DEFAULT LOCALTIMESTAMP(0),
  &quot;SendingDateTime&quot; timestamp NOT NULL DEFAULT LOCALTIMESTAMP(0),
  &quot;SendBefore&quot; time NOT NULL DEFAULT '23:59:59',
  &quot;SendAfter&quot; time NOT NULL DEFAULT '00:00:00',
  &quot;SendDays&quot; integer NOT NULL DEFAULT 127,
  &quot;Text&quot; text,
  &quot;DestinationNumber&quot; varchar(20) NOT NULL DEFAULT '',
  &quot;Coding&quot; varchar(255) NOT NULL DEFAULT 'Default_No_Compression',
  &quot;UDH&quot; text,
  &quot;Class&quot; integer DEFAULT -1,
  &quot;TextDecoded&quot; text NOT NULL DEFAULT '',
  &quot;ID&quot; serial PRIMARY KEY,
  &quot;MultiPart&quot; boolean NOT NULL DEFAULT FALSE,
  &quot;RelativeValidity&quot; integer DEFAULT -1,
  &quot;SenderID&quot; varchar(255),
  &quot;SendingTimeOut&quot; timestamp(0) WITHOUT time zone NOT NULL DEFAULT LOCALTIMESTAMP(0),
  &quot;DeliveryReport&quot; varchar(10) DEFAULT 'default',
  &quot;CreatorID&quot; text NOT NULL,
  &quot;Retries&quot; integer DEFAULT 0,
  &quot;Priority&quot; integer DEFAULT 0,
  &quot;Status&quot; varchar(255) NOT NULL DEFAULT 'Reserved',
  &quot;StatusCode&quot; integer NOT NULL DEFAULT -1,
  CHECK (&quot;Coding&quot; IN
  ('Default_No_Compression','Unicode_No_Compression','8bit','Default_Compression','Unicode_Compression')),
  CHECK (&quot;DeliveryReport&quot; IN ('default','yes','no')),
  CHECK (&quot;Status&quot; IN
  ('SendingOK','SendingOKNoReport','SendingError','DeliveryOK','DeliveryFailed','DeliveryPending',
  'DeliveryUnknown','Error','Reserved'))
);
CREATE INDEX outbox_date ON outbox(&quot;SendingDateTime&quot;, &quot;SendingTimeOut&quot;);
CREATE INDEX outbox_sender ON outbox(&quot;SenderID&quot;);
--
-- Dumping data for table &quot;outbox&quot;
--
-- --------------------------------------------------------
--
-- Create trigger for table &quot;outbox&quot;
--
CREATE TRIGGER update_timestamp BEFORE UPDATE ON outbox FOR EACH ROW EXECUTE PROCEDURE update_timestamp();
-- --------------------------------------------------------
--
-- Table structure for table &quot;outbox_multipart&quot;
--
CREATE TABLE outbox_multipart (
  &quot;Text&quot; text,
  &quot;Coding&quot; varchar(255) NOT NULL DEFAULT 'Default_No_Compression',
  &quot;UDH&quot; text,
  &quot;Class&quot; integer DEFAULT -1,
  &quot;TextDecoded&quot; text DEFAULT NULL,
  &quot;ID&quot; serial,
  &quot;SequencePosition&quot; integer NOT NULL DEFAULT 1,
  &quot;Status&quot; varchar(255) NOT NULL DEFAULT 'Reserved',
  &quot;StatusCode&quot; integer NOT NULL DEFAULT -1,
  PRIMARY KEY (&quot;ID&quot;, &quot;SequencePosition&quot;),
  CHECK (&quot;Coding&quot; IN
  ('Default_No_Compression','Unicode_No_Compression','8bit','Default_Compression','Unicode_Compression')),
  CHECK (&quot;Status&quot; IN
  ('SendingOK','SendingOKNoReport','SendingError','DeliveryOK','DeliveryFailed','DeliveryPending',
  'DeliveryUnknown','Error','Reserved'))
);
--
-- Dumping data for table &quot;outbox_multipart&quot;
--
-- --------------------------------------------------------
--
-- Table structure for table &quot;phones&quot;
--
CREATE TABLE phones (
  &quot;ID&quot; text NOT NULL,
  &quot;UpdatedInDB&quot; timestamp(0) WITHOUT time zone NOT NULL DEFAULT LOCALTIMESTAMP(0),
  &quot;InsertIntoDB&quot; timestamp(0) WITHOUT time zone NOT NULL DEFAULT LOCALTIMESTAMP(0),
  &quot;TimeOut&quot; timestamp(0) WITHOUT time zone NOT NULL DEFAULT LOCALTIMESTAMP(0),
  &quot;Send&quot; boolean NOT NULL DEFAULT 'no',
  &quot;Receive&quot; boolean NOT NULL DEFAULT 'no',
  &quot;IMEI&quot; varchar(35) PRIMARY KEY NOT NULL,
  &quot;IMSI&quot; varchar(35) NOT NULL,
  &quot;NetCode&quot; varchar(10) DEFAULT 'ERROR',
  &quot;NetName&quot; varchar(35) DEFAULT 'ERROR',
  &quot;Client&quot; text NOT NULL,
  &quot;Battery&quot; integer NOT NULL DEFAULT -1,
  &quot;Signal&quot; integer NOT NULL DEFAULT -1,
  &quot;Sent&quot; integer NOT NULL DEFAULT 0,
  &quot;Received&quot; integer NOT NULL DEFAULT 0
);
--
-- Dumping data for table &quot;phones&quot;
--
-- --------------------------------------------------------
--
-- Create trigger for table &quot;phones&quot;
--
CREATE TRIGGER update_timestamp BEFORE UPDATE ON phones FOR EACH ROW EXECUTE PROCEDURE update_timestamp();
-- --------------------------------------------------------
--
-- Table structure for table &quot;sentitems&quot;
--
CREATE TABLE sentitems (
  &quot;UpdatedInDB&quot; timestamp(0) WITHOUT time zone NOT NULL DEFAULT LOCALTIMESTAMP(0),
  &quot;InsertIntoDB&quot; timestamp(0) WITHOUT time zone NOT NULL DEFAULT LOCALTIMESTAMP(0),
  &quot;SendingDateTime&quot; timestamp(0) WITHOUT time zone NOT NULL DEFAULT LOCALTIMESTAMP(0),
  &quot;DeliveryDateTime&quot; timestamp(0) WITHOUT time zone NULL,
  &quot;Text&quot; text NOT NULL,
  &quot;DestinationNumber&quot; varchar(20) NOT NULL DEFAULT '',
  &quot;Coding&quot; varchar(255) NOT NULL DEFAULT 'Default_No_Compression',
  &quot;UDH&quot; text NOT NULL,
  &quot;SMSCNumber&quot; varchar(20) NOT NULL DEFAULT '',
  &quot;Class&quot; integer NOT NULL DEFAULT -1,
  &quot;TextDecoded&quot; text NOT NULL DEFAULT '',
  &quot;ID&quot; serial,
  &quot;SenderID&quot; varchar(255) NOT NULL,
  &quot;SequencePosition&quot; integer NOT NULL DEFAULT 1,
  &quot;Status&quot; varchar(255) NOT NULL DEFAULT 'SendingOK',
  &quot;StatusError&quot; integer NOT NULL DEFAULT -1,
  &quot;TPMR&quot; integer NOT NULL DEFAULT -1,
  &quot;RelativeValidity&quot; integer NOT NULL DEFAULT -1,
  &quot;CreatorID&quot; text NOT NULL,
  &quot;StatusCode&quot; integer NOT NULL DEFAULT -1,
  CHECK (&quot;Status&quot; IN
  ('SendingOK','SendingOKNoReport','SendingError','DeliveryOK','DeliveryFailed','DeliveryPending',
  'DeliveryUnknown','Error')),
  CHECK (&quot;Coding&quot; IN
  ('Default_No_Compression','Unicode_No_Compression','8bit','Default_Compression','Unicode_Compression')),
  PRIMARY KEY (&quot;ID&quot;, &quot;SequencePosition&quot;)
);
CREATE INDEX sentitems_date ON sentitems(&quot;DeliveryDateTime&quot;);
CREATE INDEX sentitems_tpmr ON sentitems(&quot;TPMR&quot;);
CREATE INDEX sentitems_dest ON sentitems(&quot;DestinationNumber&quot;);
CREATE INDEX sentitems_sender ON sentitems(&quot;SenderID&quot;);
--
-- Dumping data for table &quot;sentitems&quot;
--
-- --------------------------------------------------------
--
-- Create trigger for table &quot;sentitems&quot;
--
CREATE TRIGGER update_timestamp BEFORE UPDATE ON sentitems FOR EACH ROW EXECUTE PROCEDURE update_timestamp();
</pre>
<p><b>Note:</b></p> <p>You can find the script in <b>docs/sql/pgsql.sql</b> as well.</p><h2>UPGRADING TABLES</h2>
<p>The easiest way to upgrade database structure is to backup old one and start with creating new one based on example above.</p>
<p>For upgrading existing database, you can use changes described in History of database structure and then manually update <b>Version</b> field in <b>gammu</b> table.</p> <h2>Author</h2>
<p>Michal Čihař &lt;michal@cihar.com&gt;</p> <h2>Copyright</h2>
<p>2009-2015, Michal Čihař &lt;michal@cihar.com&gt;</p>
