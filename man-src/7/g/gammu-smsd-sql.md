---
title: "gammu-smsd-sql(7)"
name: "gammu-smsd-sql"
section: "7"
letter: "g"
url: "/docs/linux/man/7-gammu-smsd-sql/"
description: "gammu-smsd-sql – gammu-smsd(1) backend using SQL abstraction layer to use any supported database as a message storage"
---

<p>gammu-smsd-sql – <a href="/docs/linux/man/1-gammu-smsd/">gammu-smsd</a>(1) backend using SQL abstraction layer to use any supported database as a message storage</p> <h2>DESCRIPTION</h2>
<p>SQL service stores all its data in database. It can use one of these SQL backends (configuration option <b>Driver</b> in smsd section):</p> <ul> <li><b>native_mysql</b> for MySQL Backend</li> <li><b>native_pgsql</b> for PostgreSQL Backend</li> <li><b>odbc</b> for ODBC Backend</li> <li></li>
</ul> <dl> 
<dt><b>drivers supported by DBI for DBI Backend, which include:</b></dt> 

</dl> <ul> <li><b>sqlite3</b> - for SQLite 3</li> <li><b>mysql</b> - for MySQL</li> <li><b>pgsql</b> - for PostgeSQL</li> <li><b>freetds</b> - for MS SQL Server or Sybase</li>
</ul>
<h2>SQL CONNECTION PARAMETERS</h2>
<p>Common for all backends:</p> <ul> <li><b>User</b> - user connecting to database</li> <li><b>Password</b> - password for connecting to database</li> <li><b>Host</b> - database host or data source name</li> <li><b>Database</b> - database name</li> <li><b>Driver</b> - <b>native_mysql</b>, <b>native_pgsql</b>, <b>odbc</b> or DBI one</li> <li><b>SQL</b> - SQL dialect to use</li>
</ul><p>Specific for DBI:</p> <ul> <li><b>DriversPath</b> - path to DBI drivers</li> <li><b>DBDir</b> - sqlite/sqlite3 directory with database</li>
</ul><p><b>See also:</b></p> <p>The variables are fully described in Gammu Configuration File documentation.</p><h2>TABLES</h2>
<p>Added in version 1.37.1.</p>

<p>You can customize name of all tables in the <b>[tables]</b> &lt;#section-[tables]&gt;. The SQL queries will reflect this, so it's enough to change table name in this section.</p> <dl> 
<dt><b>gammu</b></dt> 
<dd>Name of the gammu table.</dd>
</dl><dl> 
<dt><b>inbox</b></dt> 
<dd>Name of the inbox table.</dd>
</dl><dl> 
<dt><b>sentitems</b></dt> 
<dd>Name of the sentitems table.</dd>
</dl><dl> 
<dt><b>outbox</b></dt> 
<dd>Name of the outbox table.</dd>
</dl><dl> 
<dt><b>outbox_multipart</b></dt> 
<dd>Name of the outbox_multipart table.</dd>
</dl><dl> 
<dt><b>phones</b></dt> 
<dd>Name of the phones table.</dd>
</dl><p>You can change any table name using these:</p> 
<pre>[tables]
inbox = special_inbox
</pre>
<h2>SQL QUERIES</h2>
<p>Almost all queries are configurable. You can edit them in <b>[sql]</b> &lt;#section-[sql]&gt; section. There are several variables used in SQL queries. We can separate them into three groups:</p> <ul> <li>phone specific, which can be used in every query, see Phone Specific Parameters</li> <li>SMS specific, which can be used in queries which works with SMS messages, see SMS Specific Parameters</li> <li>query specific, which are numeric and are specific only for given query (or set of queries), see Configurable queries</li>
</ul><h3>Phone Specific Parameters</h3> <dl> 
<dt><b><b>%I</b></b></dt> 
<dd>IMEI of phone</dd> 
<dt><b><b>%S</b></b></dt> 
<dd>SIM IMSI</dd> 
<dt><b><b>%P</b></b></dt> 
<dd>PHONE ID (hostname)</dd> 
<dt><b><b>%N</b></b></dt> 
<dd>client name (eg. Gammu 1.12.3)</dd> 
<dt><b><b>%O</b></b></dt> 
<dd>network code</dd> 
<dt><b><b>%M</b></b></dt> 
<dd>network name</dd>
</dl><h3>SMS Specific Parameters</h3> <dl> 
<dt><b><b>%R</b></b></dt> 
<dd>remote number [1]</dd> 
<dt><b><b>%C</b></b></dt> 
<dd>delivery datetime</dd> 
<dt><b><b>%e</b></b></dt> 
<dd>delivery status on receiving or status error on sending</dd> 
<dt><b><b>%t</b></b></dt> 
<dd>message reference</dd> 
<dt><b><b>%d</b></b></dt> 
<dd>receiving datetime for received sms</dd> 
<dt><b><b>%E</b></b></dt> 
<dd>encoded text of SMS</dd> 
<dt><b><b>%c</b></b></dt> 
<dd>SMS coding (ie 8bit or UnicodeNoCompression)</dd> 
<dt><b><b>%F</b></b></dt> 
<dd>sms centre number</dd> 
<dt><b><b>%u</b></b></dt> 
<dd>UDH header</dd> 
<dt><b><b>%x</b></b></dt> 
<dd>class</dd> 
<dt><b><b>%T</b></b></dt> 
<dd>decoded SMS text</dd> 
<dt><b><b>%A</b></b></dt> 
<dd>CreatorID of SMS (sending sms)</dd> 
<dt><b><b>%V</b></b></dt> 
<dd>relative validity</dd>
</dl><dl> 
<dt>[1]</dt> 
<dd>Sender number for received messages (insert to inbox or delivery notifications), destination otherwise.</dd>
</dl> <h2>CONFIGURABLE QUERIES</h2>
<p>All configurable queries can be set in <b>[sql]</b> &lt;#section-[sql]&gt; section. Sequence of rows in selects are mandatory.</p>
<p>All default queries noted here are noted for MySQL. Actual time and time addition are selected for default queries during initialization.</p> <dl> 
<dt><b>delete_phone</b></dt> 
<dd>Deletes phone from database. <p>Default value:</p> </dd>
</dl> 
<pre>DELETE FROM phones WHERE IMEI = %I
</pre>
<dl> 
<dt><b>insert_phone</b></dt> 
<dd>Inserts phone to database. <p>Default value:</p> </dd>
</dl> 
<pre>INSERT INTO phones (IMEI, IMSI, ID, NetCode, NetName, Send, Receive,
                    InsertIntoDB, TimeOut, Client, Battery, Signal)
VALUES (%I, %S, %P, %O, %M, %1, %2, NOW(),
        (NOW() + INTERVAL 70 SECOND) + 0, %N, -1, -1)
</pre>
<p>The shown 70-second expiry uses the default 60-second <b>StatusFrequency</b> plus a ten-second grace period. The generated default query follows the configured frequency. Custom queries should provide an equivalent expiry interval.</p>
<p>Query specific parameters:</p> <dl> 
<dt><b><b>%1</b></b></dt> 
<dd>enable send (yes or no) - configuration option Send</dd> 
<dt><b><b>%2</b></b></dt> 
<dd>enable receive (yes or no) - configuration option Receive</dd>
</dl>
<dl> 
<dt><b>save_inbox_sms_select</b></dt> 
<dd>Select message for update delivery status. <p>Default value:</p> </dd>
</dl> 
<pre>SELECT ID, Status, SendingDateTime, DeliveryDateTime, SMSCNumber FROM sentitems
WHERE DeliveryDateTime IS NULL AND SenderID = %P AND TPMR = %t AND DestinationNumber = %R
</pre>
<dl> 
<dt><b>save_inbox_sms_update_delivered</b></dt> 
<dd>Update message delivery status if message was delivered. <p>Default value:</p> </dd>
</dl> 
<pre>UPDATE sentitems SET DeliveryDateTime = %C, Status = %1, StatusError = %e WHERE ID = %2 AND TPMR = %t
</pre>
<p>Query specific parameters:</p> <dl> 
<dt><b><b>%1</b></b></dt> 
<dd>delivery status returned by GSM network</dd> 
<dt><b><b>%2</b></b></dt> 
<dd>ID of message</dd>
</dl>
<dl> 
<dt><b>save_inbox_sms_update</b></dt> 
<dd>Update message if there is an delivery error. <p>Default value:</p> </dd>
</dl> 
<pre>UPDATE sentitems SET Status = %1, StatusError = %e WHERE ID = %2 AND TPMR = %t
</pre>
<p>Query specific parameters:</p> <dl> 
<dt><b><b>%1</b></b></dt> 
<dd>delivery status returned by GSM network</dd> 
<dt><b><b>%2</b></b></dt> 
<dd>ID of message</dd>
</dl>
<dl> 
<dt><b>save_inbox_sms_insert</b></dt> 
<dd>Insert received message. <p>Default value:</p> </dd>
</dl> 
<pre>INSERT INTO inbox (ReceivingDateTime, InsertIntoDB, Text, SenderNumber, Coding,
SMSCNumber, UDH, Class, TextDecoded, RecipientID, Status, MessageID,
SequencePosition, PartCount, Processed)
VALUES (%d, NOW(), %E, %R, %c, %F, %u, %x, %T, %P, %e, %1, %2, %3, %4)
</pre>
<p>Query specific parameters:</p> <dl> 
<dt><b><b>%1</b></b></dt> 
<dd>logical message identifier, or 0 until the first physical row ID is known</dd> 
<dt><b><b>%2</b></b></dt> 
<dd>sequence position of this physical part</dd> 
<dt><b><b>%3</b></b></dt> 
<dd>expected number of physical parts</dd> 
<dt><b><b>%4</b></b></dt> 
<dd>initial processed state; received rows are staged as processed until their logical message identifier is finalized</dd>
</dl>
<p>Custom queries must store the database server's current timestamp in <b>InsertIntoDB</b> so incomplete multipart groups can be restored without extending their original timeout.</p><dl> 
<dt><b>save_inbox_sms_update_metadata</b></dt> 
<dd>Finalize the logical message identifier and multipart metadata, then publish the received physical message to inbox consumers. <p>Default value:</p> </dd>
</dl> 
<pre>UPDATE inbox SET MessageID = %1, SequencePosition = %2, PartCount = %3,
Processed = %5 WHERE ID = %4
</pre>
<p>Query specific parameters:</p> <dl> 
<dt><b><b>%1</b></b></dt> 
<dd>ID of the first stored physical part of the logical message</dd> 
<dt><b><b>%2</b></b></dt> 
<dd>sequence position of this physical part</dd> 
<dt><b><b>%3</b></b></dt> 
<dd>expected number of physical parts</dd> 
<dt><b><b>%4</b></b></dt> 
<dd>ID of this physical part</dd> 
<dt><b><b>%5</b></b></dt> 
<dd>final processed state; false publishes the completed row</dd>
</dl>
<dl> 
<dt><b>restore_inbox_groups</b></dt> 
<dd>Restore incomplete multipart groups after SMSD restarts. The default query selects recently inserted multipart rows for the current phone, including earlier rows sharing their logical message identifier. SMSD discards complete and expired groups after reading the result. <p>The selected columns must remain in the documented order. The final column is the row age in seconds, calculated by the database so that restoration does not depend on the SMSD host and database server sharing a timezone.</p> <p>Default value:</p> </dd>
</dl> 
<pre>SELECT MessageID, SenderNumber, SMSCNumber, UDH, SequencePosition,
PartCount, TIMESTAMPDIFF(SECOND, InsertIntoDB, NOW()) FROM inbox WHERE
PartCount &gt; 1 AND RecipientID = %P AND MessageID IN (SELECT MessageID
FROM inbox WHERE PartCount &gt; 1 AND RecipientID = %P AND
InsertIntoDB &gt;= NOW() - INTERVAL 600 SECOND)
ORDER BY InsertIntoDB ASC, ID ASC
</pre>
<dl> 
<dt><b>update_received</b></dt> 
<dd>Update statistics after receiving message. <p>Default value:</p> </dd>
</dl> 
<pre>UPDATE phones SET Received = Received + 1 WHERE IMEI = %I
</pre>
<dl> 
<dt><b>refresh_send_status</b></dt> 
<dd>Update messages in outbox. <p>Default value:</p> </dd>
</dl> 
<pre>UPDATE outbox SET SendingTimeOut = (NOW() + INTERVAL 60 SECOND) + 0
WHERE ID = %1 AND (SendingTimeOut &lt; NOW() OR SendingTimeOut IS NULL)
</pre>
<p>The default query calculates sending timeout based on <b>LoopSleep</b> value.</p>
<p>Query specific parameters:</p> <dl> 
<dt><b><b>%1</b></b></dt> 
<dd>ID of message</dd>
</dl>
<dl> 
<dt><b>find_outbox_sms_id</b></dt> 
<dd>Find sms messages for sending. <p>Default value:</p> </dd>
</dl> 
<pre>SELECT ID, InsertIntoDB, SendingDateTime, SenderID FROM outbox
WHERE SendingDateTime &lt; NOW() AND SendingTimeOut &lt;  NOW() AND
SendBefore &gt;= CURTIME() AND SendAfter &lt;= CURTIME() AND
(SendDays &amp; %2) 0 AND
( SenderID is NULL OR SenderID = '' OR SenderID = %P )
ORDER BY Priority DESC, InsertIntoDB ASC LIMIT %1
</pre>
<p>Query specific parameters:</p> <dl> 
<dt><b><b>%1</b></b></dt> 
<dd>limit of sms messages sended in one walk in loop</dd> 
<dt><b><b>%2</b></b></dt> 
<dd>bit mask for the current weekday in the SMSD process local timezone, using Monday as 1 through Sunday as 64</dd>
</dl>
<p>Custom queries need to use <b>%2</b> to enforce the outbox <b>SendDays</b> restriction. The default bitwise expression is adapted to the configured SQL dialect.</p><dl> 
<dt><b>find_outbox_body</b></dt> 
<dd>Select body of message. <p>Default value:</p> </dd>
</dl> 
<pre>SELECT Text, Coding, UDH, Class, TextDecoded, ID, DestinationNumber, MultiPart,
RelativeValidity, DeliveryReport, CreatorID FROM outbox WHERE ID=%1
</pre>
<p>Query specific parameters:</p> <dl> 
<dt><b><b>%1</b></b></dt> 
<dd>ID of message</dd>
</dl>
<dl> 
<dt><b>find_outbox_multipart</b></dt> 
<dd>Select remaining parts of sms message. <p>Default value:</p> </dd>
</dl> 
<pre>SELECT Text, Coding, UDH, Class, TextDecoded, ID, SequencePosition
FROM outbox_multipart WHERE ID=%1 AND SequencePosition=%2
</pre>
<p>Query specific parameters:</p> <dl> 
<dt><b><b>%1</b></b></dt> 
<dd>ID of message</dd> 
<dt><b><b>%2</b></b></dt> 
<dd>Number of multipart message</dd>
</dl>
<dl> 
<dt><b>find_sent_item</b></dt> 
<dd>Find an existing sent message before transmission. SMSD uses this to reconcile messages which were written to <b>sentitems</b> but not removed from <b>outbox</b>, for example when the daemon stopped between these two operations. <p>The selected columns and their order are mandatory. SMSD compares the stored message identity and payload with the outbox message. A matching successfully sent message is skipped; a different message using the same ID is left in the outbox and reported as a conflict.</p> <p>Default value:</p> </dd>
</dl> 
<pre>SELECT Text, Coding, UDH, Class, TextDecoded, DestinationNumber,
InsertIntoDB, RelativeValidity, CreatorID, Status
FROM sentitems WHERE ID=%1 AND SequencePosition=%2
</pre>
<p>Query specific parameters:</p> <dl> 
<dt><b><b>%1</b></b></dt> 
<dd>ID of message</dd> 
<dt><b><b>%2</b></b></dt> 
<dd>Number of multipart message</dd>
</dl>
<dl> 
<dt><b>delete_outbox</b></dt> 
<dd>Remove messages from outbox after threir successful send. <p>Default value:</p> </dd>
</dl> 
<pre>DELETE FROM outbox WHERE ID=%1
</pre>
<p>Query specific parameters:</p> <dl> 
<dt><b><b>%1</b></b></dt> 
<dd>ID of message</dd>
</dl>
<dl> 
<dt><b>delete_outbox_multipart</b></dt> 
<dd>Remove messages from outbox_multipart after threir successful send. <p>Default value:</p> </dd>
</dl> 
<pre>DELETE FROM outbox_multipart WHERE ID=%1
</pre>
<p>Query specific parameters:</p> <dl> 
<dt><b><b>%1</b></b></dt> 
<dd>ID of message</dd>
</dl>
<dl> 
<dt><b>create_outbox</b></dt> 
<dd>Create message (insert to outbox). <p>Default value:</p> </dd>
</dl> 
<pre>INSERT INTO outbox (CreatorID, SenderID, DeliveryReport, MultiPart,
InsertIntoDB, Text, DestinationNumber, RelativeValidity, Coding, UDH, Class,
TextDecoded) VALUES (%1, %P, %2, %3, NOW(), %E, %R, %V, %c, %u, %x, %T)
</pre>
<p>Query specific parameters:</p> <dl> 
<dt><b><b>%1</b></b></dt> 
<dd>creator of message</dd> 
<dt><b><b>%2</b></b></dt> 
<dd>delivery status report - yes/default</dd> 
<dt><b><b>%3</b></b></dt> 
<dd>multipart - FALSE/TRUE</dd> 
<dt><b><b>%4</b></b></dt> 
<dd>Part (part number)</dd> 
<dt><b><b>%5</b></b></dt> 
<dd>ID of message</dd>
</dl>
<dl> 
<dt><b>create_outbox_multipart</b></dt> 
<dd>Create message remaining parts. <p>Default value:</p> </dd>
</dl> 
<pre>INSERT INTO outbox_multipart (SequencePosition, Text, Coding, UDH, Class,
TextDecoded, ID) VALUES (%4, %E, %c, %u, %x, %T, %5)
</pre>
<p>Query specific parameters:</p> <dl> 
<dt><b><b>%1</b></b></dt> 
<dd>creator of message</dd> 
<dt><b><b>%2</b></b></dt> 
<dd>delivery status report - yes/default</dd> 
<dt><b><b>%3</b></b></dt> 
<dd>multipart - FALSE/TRUE</dd> 
<dt><b><b>%4</b></b></dt> 
<dd>Part (part number)</dd> 
<dt><b><b>%5</b></b></dt> 
<dd>ID of message</dd>
</dl>
<dl> 
<dt><b>add_sent_info</b></dt> 
<dd>Insert to sentitems. <p>Default value:</p> </dd>
</dl> 
<pre>INSERT INTO sentitems (CreatorID,ID,SequencePosition,Status,SendingDateTime,
SMSCNumber, TPMR, SenderID,Text,DestinationNumber,Coding,UDH,Class,TextDecoded,
InsertIntoDB,RelativeValidity)
VALUES (%A, %1, %2, %3, NOW(), %F, %4, %P, %E, %R, %c, %u, %x, %T, %5, %V)
</pre>
<p>Query specific parameters:</p> <dl> 
<dt><b><b>%1</b></b></dt> 
<dd>ID of sms message</dd> 
<dt><b><b>%2</b></b></dt> 
<dd>part number (for multipart sms)</dd> 
<dt><b><b>%3</b></b></dt> 
<dd>message state (SendingError, Error, SendingOK, SendingOKNoReport)</dd> 
<dt><b><b>%4</b></b></dt> 
<dd>message reference (TPMR)</dd> 
<dt><b><b>%5</b></b></dt> 
<dd>time when inserted in db</dd>
</dl>
<dl> 
<dt><b>update_sent</b></dt> 
<dd>Update sent statistics after sending message. <p>Default value:</p> </dd>
</dl> 
<pre>UPDATE phones SET Sent= Sent + 1 WHERE IMEI = %I
</pre>
<dl> 
<dt><b>refresh_phone_status</b></dt> 
<dd>Update phone status (battery, signal, and network). <p>Default value:</p> </dd>
</dl> 
<pre>UPDATE phones SET TimeOut = (NOW() + INTERVAL 70 SECOND) + 0,
Battery = %1, Signal = %2, NetCode = %O, NetName = %M
WHERE IMEI = %I
</pre>
<p>The expiry interval is generated from <b>StatusFrequency</b> plus a ten-second grace period, as described for <b>insert_phone</b>. Custom queries should keep <b>TimeOut</b> valid through the next refresh.</p>
<p>Query specific parameters:</p> <dl> 
<dt><b><b>%1</b></b></dt> 
<dd>battery percent</dd> 
<dt><b><b>%2</b></b></dt> 
<dd>signal percent</dd>
</dl>
<dl> 
<dt><b>update_retries</b></dt> 
<dd>Update number of retries for outbox message. The interval can be configured by <b>RetryTimeout</b>.</dd>
</dl> 
<pre>UPDATE outbox SET SendngTimeOut = (NOW() + INTERVAL 600 SECOND) + 0,
Retries = %2 WHERE ID = %1
</pre>
<p>Query specific parameters:</p> <dl> 
<dt><b><b>%1</b></b></dt> 
<dd>message ID</dd> 
<dt><b><b>%2</b></b></dt> 
<dd>number of retries</dd>
</dl>
<h2>Author</h2>
<p>Michal Čihař &lt;michal@cihar.com&gt;</p> <h2>Copyright</h2>
<p>2009-2015, Michal Čihař &lt;michal@cihar.com&gt;</p>
