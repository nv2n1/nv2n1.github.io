---
title: "gammu-smsd-tables(7)"
name: "gammu-smsd-tables"
section: "7"
letter: "g"
url: "/docs/linux/man/7-gammu-smsd-tables/"
description: "gammu-smsd-tables – description of tables for database backends of gammu-smsd(1)"
---

<p>gammu-smsd-tables – description of tables for database backends of <a href="/docs/linux/man/1-gammu-smsd/">gammu-smsd</a>(1)</p>
<p>The backends themselves are described in their sections, this document describes general database structure and required tables.</p>
<p>More SMS daemons can share single database. If you do not specify PhoneID in their configuration, all are treated equally and you have no guarantee which one sends outgoing message. If you configure PhoneID and use it when inserting message to the <b>outbox</b> table (gammu-smsd-inject does this), each SMS daemon will have separate outbox queue. See also Multiple modems.</p>
<p><b>Note:</b></p> <p>SQL scripts to create all needed tables for most databases are included in Gammu documentation docs/sql &lt;https://github.com/gammu/gammu/tree/master/docs/sql&gt;.</p><h2>RECEIVING OF MESSAGES</h2>
<p>Received messages are stored in inbox table.</p> <h2>TRANSMITTING OF MESSAGES</h2>
<p>Transmitted messages are read from table outbox and possible subsequent parts of the same message from outbox_multipart.</p> <h2>DESCRIPTION OF TABLES</h2> <h3>gammu</h3>
<p>Table holding single field <b>Version</b> - version of a database schema. See History of database structure for details what has changed.</p> <h3>inbox</h3>
<p>Table where received messages will be stored.</p>
<p>Fields description:</p> <dl> 
<dt><b><b>UpdatedInDB</b> (timestamp)</b></dt> 
<dd>when somebody (daemon, user, etc.) updated it</dd> 
<dt><b><b>ReceivingDateTime</b> (timestamp)</b></dt> 
<dd>when SMS was received</dd> 
<dt><b><b>InsertIntoDB</b> (timestamp)</b></dt> 
<dd>Time when SMSD stored this physical part. SMSD uses the first part's value to preserve multipart grouping deadlines across restarts.</dd> 
<dt><b><b>Text</b> (text)</b></dt> 
<dd>encoded SMS text (for all SMS)</dd> 
<dt><b><b>SenderNumber</b> (varchar(20))</b></dt> 
<dd>decoded SMS sender number</dd> 
<dt><b><b>Coding</b> (enum('Default_No_Compression', 'Unicode_No_Compression', '8bit', 'Default_Compression', 'Unicode_Compression'))</b></dt> 
<dd>SMS text coding</dd> 
<dt><b><b>UDH</b> (text)</b></dt> 
<dd>encoded User Data Header text</dd> 
<dt><b><b>SMSCNumber</b> (varchar(20))</b></dt> 
<dd>decoded SMSC number</dd> 
<dt><b><b>Class</b> (integer)</b></dt> 
<dd>SMS class or -1 (0 is flash SMS, 1 is normal one, 127 is USSD)</dd> 
<dt><b><b>TextDecoded</b> (varchar(160))</b></dt> 
<dd>decoded SMS text (for Default Alphabet/Unicode SMS)</dd> 
<dt><b><b>ID</b> (integer unsigned)</b></dt> 
<dd>Physical SMS part identifier (for using with external applications)</dd> 
<dt><b><b>MessageID</b> (integer unsigned)</b></dt> 
<dd>Logical message identifier, using the <b>ID</b> of the first stored physical part. All physical parts of one multipart message have the same value, including parts delivered through separate callbacks within <b>MultipartTimeout</b>. For a single-part message, this is the same as <b>ID</b>.</dd> 
<dt><b><b>SequencePosition</b> (integer)</b></dt> 
<dd>Position of this physical SMS within the logical message, starting at 1.</dd> 
<dt><b><b>PartCount</b> (integer)</b></dt> 
<dd>Number of physical SMS parts expected for the logical message. This can be greater than the number of stored rows when an incomplete multipart message is processed after a timeout.</dd> 
<dt><b><b>RecipientID</b> (text)</b></dt> 
<dd>which Gammu daemon has added it</dd> 
<dt><b><b>Processed</b> (enum('false', 'true'))</b></dt> 
<dd>you can use for marking, whether SMS was processed or not</dd> 
<dt><b><b>Status</b> (integer)</b></dt> 
<dd>Status of incoming message. Currently only used for <b>Class</b> 127 (USSD) messages with following meaning:</dd>
</dl> <dl> 
<dt><b><b>1</b></b></dt> 
<dd>Unknown status.</dd> 
<dt><b><b>2</b></b></dt> 
<dd>No action is needed, maybe network initiated USSD.</dd> 
<dt><b><b>3</b></b></dt> 
<dd>Reply is expected.</dd> 
<dt><b><b>4</b></b></dt> 
<dd>USSD dialog terminated.</dd> 
<dt><b><b>5</b></b></dt> 
<dd>Another client replied.</dd> 
<dt><b><b>6</b></b></dt> 
<dd>Operation not supported.</dd> 
<dt><b><b>7</b></b></dt> 
<dd>Network timeout.</dd>
</dl>
<p>Added in version 1.38.5.</p>
<h3>outbox</h3>
<p>Messages enqueued for sending should be placed in this table. If message is multipart, subsequent parts are stored in table outbox_multipart.</p>
<p>Fields description:</p> <dl> 
<dt><b><b>UpdatedInDB</b> (timestamp)</b></dt> 
<dd>when somebody (daemon, user, etc.) updated it</dd> 
<dt><b><b>InsertIntoDB</b> (timestamp)</b></dt> 
<dd>when message was inserted into database</dd> 
<dt><b><b>SendingDateTime</b> (timestamp)</b></dt> 
<dd>set it to some value, when want to force sending after some planned time</dd> 
<dt><b><b>SendBefore</b> (time)</b></dt> 
<dd>Send message before specified time, can be used to limit messages from being sent in night. Default value is 23:59:59 <p>Added in version 1.29.90.</p>  </dd> 
<dt><b><b>SendAfter</b> (time)</b></dt> 
<dd>Send message after specified time, can be used to limit messages from being sent in night. Default value is 00:00:00 <p>Added in version 1.29.90.</p>  </dd> 
<dt><b><b>SendDays</b> (integer)</b></dt> 
<dd>Bit mask of weekdays when the message can be sent. Monday is 1, Tuesday is 2, Wednesday is 4, Thursday is 8, Friday is 16, Saturday is 32 and Sunday is 64. Add the values to allow several days. The default value 127 allows every day and 0 prevents sending. <p>The weekday is evaluated in the local timezone of the SMSD process.</p> </dd> 
<dt><b><b>Text</b> (text)</b></dt> 
<dd>SMS text encoded using hex values in proper coding. If you want to use TextDecoded field, keep this NULL (or empty).</dd> 
<dt><b><b>DestinationNumber</b> (varchar(20))</b></dt> 
<dd>recipient number</dd> 
<dt><b><b>Coding</b> (enum('Default_No_Compression', 'Unicode_No_Compression', '8bit', 'Default_Compression', 'Unicode_Compression'))</b></dt> 
<dd>SMS text coding</dd> 
<dt><b><b>UDH</b> (text)</b></dt> 
<dd>User Data Header encoded using hex values which will be used for constructing the message. Without this, message will be sent as plain text.</dd> 
<dt><b><b>Class</b> (integer)</b></dt> 
<dd>SMS class or -1 (0 is normal SMS, 1 is flash one, 127 is USSD)</dd> 
<dt><b><b>TextDecoded</b> (varchar(160))</b></dt> 
<dd>SMS text in &quot;human readable&quot; form</dd> 
<dt><b><b>ID</b> (integer unsigned)</b></dt> 
<dd>SMS/SMS sequence ID <p>Please note that this number has to be unique also for sentitems table, so reusing message IDs might not be a good idea.</p> </dd> 
<dt><b><b>MultiPart</b> (enum('false','true'))</b></dt> 
<dd>info, whether there are more SMS from this sequence in outbox_multipart</dd> 
<dt><b><b>RelativeValidity</b> (integer)</b></dt> 
<dd>SMS relative validity like encoded using GSM specs</dd> 
<dt><b><b>SenderID</b> (text)</b></dt> 
<dd>which SMSD instance should send this one sequence, see <b>PhoneID</b> and Multiple modems. If blank, first SMSD who sees this message first will process it.</dd> 
<dt><b><b>SendingTimeOut</b> (timestamp)</b></dt> 
<dd>used by SMSD instance for own targets</dd> 
<dt><b><b>DeliveryReport</b> (enum('default','yes','no'))</b></dt> 
<dd>when default is used, Delivery Report is used or not according to SMSD instance settings; yes forces Delivery Report.</dd> 
<dt><b><b>CreatorID</b> (text)</b></dt> 
<dd>identification of program created the message</dd> 
<dt><b><b>Retries</b> (integer)</b></dt> 
<dd>number of attempted retries when sending this message</dd> 
<dt><b><b>Priority</b> (integer)</b></dt> 
<dd>priority of message, messages with higher priority are processed first</dd> 
<dt><b><b>Status</b> (enum('SendingOK', 'SendingOKNoReport', 'SendingError', 'DeliveryOK', 'DeliveryFailed', 'DeliveryPending', 'DeliveryUnknown', 'Error', 'Reserved'))</b></dt> 
<dd>Status of message sending. SendingError means that phone failed to send the message, Error indicates some other error while processing message.</dd>
</dl> <dl> 
<dt><b><b>SendingOK</b></b></dt> 
<dd>Message has been sent, waiting for delivery report.</dd> 
<dt><b><b>SendingOKNoReport</b></b></dt> 
<dd>Message has been sent without asking for delivery report.</dd> 
<dt><b><b>SendingError</b></b></dt> 
<dd>Sending has failed.</dd> 
<dt><b><b>DeliveryOK</b></b></dt> 
<dd>Delivery report arrived and reported success.</dd> 
<dt><b><b>DeliveryFailed</b></b></dt> 
<dd>Delivery report arrived and reports failure.</dd> 
<dt><b><b>DeliveryPending</b></b></dt> 
<dd>Delivery report announced pending deliver.</dd> 
<dt><b><b>DeliveryUnknown</b></b></dt> 
<dd>Delivery report reported unknown status.</dd> 
<dt><b><b>Error</b></b></dt> 
<dd>Some other error happened during sending (usually bug in SMSD).</dd> 
<dt><b><b>Reserved</b></b></dt> 
<dd>Initial value, meaning the status has not been set.</dd>
</dl>
<p>Added in version 1.38.5.</p>

<dl> 
<dt><b><b>StatusCode</b> (integer)</b></dt> 
<dd>GSM status code <p>Added in version 1.38.5.</p>  </dd>
</dl><h3>outbox_multipart</h3>
<p>Data for outgoing multipart messages.</p>
<p>Fields description:</p> <dl> 
<dt><b><b>ID</b> (integer unsigned)</b></dt> 
<dd>the same meaning as values in outbox table</dd> 
<dt><b><b>Text</b> (text)</b></dt> 
<dd>the same meaning as values in outbox table</dd> 
<dt><b><b>Coding</b> (enum('Default_No_Compression', 'Unicode_No_Compression', '8bit', 'Default_Compression', 'Unicode_Compression'))</b></dt> 
<dd>the same meaning as values in outbox table</dd> 
<dt><b><b>UDH</b> (text)</b></dt> 
<dd>the same meaning as values in outbox table</dd> 
<dt><b><b>Class</b> (integer)</b></dt> 
<dd>the same meaning as values in outbox table</dd> 
<dt><b><b>TextDecoded</b> (varchar(160))</b></dt> 
<dd>the same meaning as values in outbox table</dd> 
<dt><b><b>ID</b> (integer unsigned)</b></dt> 
<dd>the same meaning as values in outbox table</dd> 
<dt><b><b>SequencePosition</b> (integer)</b></dt> 
<dd>info, what is SMS number in SMS sequence (start at 2, first part is in outbox table).</dd> 
<dt><b><b>Status</b> (enum('SendingOK', 'SendingOKNoReport', 'SendingError', 'DeliveryOK', 'DeliveryFailed', 'DeliveryPending', 'DeliveryUnknown', 'Error', 'Reserved'))</b></dt> 
<dd>Status of message sending. SendingError means that phone failed to send the message, Error indicates some other error while processing message.</dd>
</dl> <dl> 
<dt><b><b>SendingOK</b></b></dt> 
<dd>Message has been sent, waiting for delivery report.</dd> 
<dt><b><b>SendingOKNoReport</b></b></dt> 
<dd>Message has been sent without asking for delivery report.</dd> 
<dt><b><b>SendingError</b></b></dt> 
<dd>Sending has failed.</dd> 
<dt><b><b>DeliveryOK</b></b></dt> 
<dd>Delivery report arrived and reported success.</dd> 
<dt><b><b>DeliveryFailed</b></b></dt> 
<dd>Delivery report arrived and reports failure.</dd> 
<dt><b><b>DeliveryPending</b></b></dt> 
<dd>Delivery report announced pending deliver.</dd> 
<dt><b><b>DeliveryUnknown</b></b></dt> 
<dd>Delivery report reported unknown status.</dd> 
<dt><b><b>Error</b></b></dt> 
<dd>Some other error happened during sending (usually bug in SMSD).</dd> 
<dt><b><b>Reserved</b></b></dt> 
<dd>Initial value, meaning the status has not been set.</dd>
</dl>
<p>Added in version 1.38.5.</p>

<dl> 
<dt><b><b>StatusCode</b> (integer)</b></dt> 
<dd>GSM status code <p>Added in version 1.38.5.</p>  </dd>
</dl><h3>phones</h3>
<p>Information about connected phones. This table is periodically refreshed and you can get information such as battery or signal level from here.</p>
<p>Fields description:</p> <dl> 
<dt><b><b>ID</b> (text)</b></dt> 
<dd>PhoneID value</dd> 
<dt><b><b>UpdatedInDB</b> (timestamp)</b></dt> 
<dd>when this record has been updated</dd> 
<dt><b><b>InsertIntoDB</b> (timestamp)</b></dt> 
<dd>when this record has been created (when phone has been connected)</dd> 
<dt><b><b>TimeOut</b> (timestamp)</b></dt> 
<dd>when this record expires. With the default SQL queries, this is ten seconds after the next <b>StatusFrequency</b> refresh is due. A record with a value older than the database server's current time indicates a stale SMSD phone heartbeat.</dd> 
<dt><b><b>Send</b> (boolean)</b></dt> 
<dd>indicates whether SMSD is sending messages, depends on configuration directive <b>Send</b></dd> 
<dt><b><b>Receive</b> (boolean)</b></dt> 
<dd>indicates whether SMSD is receiving messages, depends on configuration directive <b>Receive</b></dd> 
<dt><b><b>IMEI</b> (text)</b></dt> 
<dd>IMEI of phone</dd> 
<dt><b><b>IMSI</b> (text)</b></dt> 
<dd>SIM IMSI</dd> 
<dt><b><b>NetCode</b> (text)</b></dt> 
<dd>code of the network the phone is registered to</dd> 
<dt><b><b>NetName</b> (text)</b></dt> 
<dd>name of the network the phone is registered to</dd> 
<dt><b><b>Client</b> (text)</b></dt> 
<dd>client name, usually string Gammu with version</dd> 
<dt><b><b>Battery</b> (integer)</b></dt> 
<dd>battery level in percent (or -1 if unknown)</dd> 
<dt><b><b>Signal</b> (integer)</b></dt> 
<dd>signal level in percent (or -1 if unknown)</dd> 
<dt><b><b>Sent</b> (integer)</b></dt> 
<dd>Number of sent SMS messages since the SQL service created this phone record. The default SQL queries recreate the record when SMSD starts.</dd> 
<dt><b><b>Received</b> (integer)</b></dt> 
<dd>Number of received SMS messages since the SQL service created this phone record. The default SQL queries recreate the record when SMSD starts.</dd>
</dl><h3>sentitems</h3>
<p>Log of sent messages (and unsent ones with error code). Also if delivery reports are enabled, message state is updated after receiving delivery report.</p>
<p>Fields description:</p> <dl> 
<dt><b><b>UpdatedInDB</b> (timestamp)</b></dt> 
<dd>when somebody (daemon, user, etc.) updated it</dd> 
<dt><b><b>InsertIntoDB</b> (timestamp)</b></dt> 
<dd>when message was inserted into database</dd> 
<dt><b><b>SendingDateTime</b> (timestamp)</b></dt> 
<dd>when message has been sent</dd> 
<dt><b><b>DeliveryDateTime</b> (timestamp)</b></dt> 
<dd>Time of receiving delivery report (if it has been enabled).</dd> 
<dt><b><b>Status</b> (enum('SendingOK', 'SendingOKNoReport', 'SendingError', 'DeliveryOK', 'DeliveryFailed', 'DeliveryPending', 'DeliveryUnknown', 'Error'))</b></dt> 
<dd>Status of message sending. SendingError means that phone failed to send the message, Error indicates some other error while processing message.</dd>
</dl> <dl> 
<dt><b><b>SendingOK</b></b></dt> 
<dd>Message has been sent, waiting for delivery report.</dd> 
<dt><b><b>SendingOKNoReport</b></b></dt> 
<dd>Message has been sent without asking for delivery report.</dd> 
<dt><b><b>SendingError</b></b></dt> 
<dd>Sending has failed.</dd> 
<dt><b><b>DeliveryOK</b></b></dt> 
<dd>Delivery report arrived and reported success.</dd> 
<dt><b><b>DeliveryFailed</b></b></dt> 
<dd>Delivery report arrived and reports failure.</dd> 
<dt><b><b>DeliveryPending</b></b></dt> 
<dd>Delivery report announced pending deliver.</dd> 
<dt><b><b>DeliveryUnknown</b></b></dt> 
<dd>Delivery report reported unknown status.</dd> 
<dt><b><b>Error</b></b></dt> 
<dd>Some other error happened during sending (usually bug in SMSD).</dd>
</dl>
<dl> 
<dt><b><b>StatusError</b> (integer)</b></dt> 
<dd>Status of delivery from delivery report message, codes are defined in GSM specification 03.40 section 9.2.3.15 (TP-Status).</dd> 
<dt><b><b>Text</b> (text)</b></dt> 
<dd>SMS text encoded using hex values</dd> 
<dt><b><b>DestinationNumber</b> (varchar(20))</b></dt> 
<dd>decoded destination number for SMS</dd> 
<dt><b><b>Coding</b> (enum('Default_No_Compression', 'Unicode_No_Compression', '8bit', 'Default_Compression', 'Unicode_Compression'))</b></dt> 
<dd>SMS text coding</dd> 
<dt><b><b>UDH</b> (text)</b></dt> 
<dd>User Data Header encoded using hex values</dd> 
<dt><b><b>SMSCNumber</b> (varchar(20))</b></dt> 
<dd>decoded number of SMSC, which sent SMS</dd> 
<dt><b><b>Class</b> (integer)</b></dt> 
<dd>SMS class or -1 (0 is normal SMS, 1 is flash one, 127 is USSD)</dd> 
<dt><b><b>TextDecoded</b> (varchar(160))</b></dt> 
<dd>SMS text in &quot;human readable&quot; form</dd> 
<dt><b><b>ID</b> (integer unsigned)</b></dt> 
<dd>SMS ID</dd> 
<dt><b><b>SenderID</b> (text)</b></dt> 
<dd>which SMSD instance sent this one sequence, see <b>PhoneID</b></dd> 
<dt><b><b>SequencePosition</b> (integer)</b></dt> 
<dd>SMS number in SMS sequence</dd> 
<dt><b><b>TPMR</b> (integer)</b></dt> 
<dd>Message Reference like in GSM specs</dd> 
<dt><b><b>RelativeValidity</b> (integer)</b></dt> 
<dd>SMS relative validity like encoded using GSM specs</dd> 
<dt><b><b>CreatorID</b> (text)</b></dt> 
<dd>copied from CreatorID from outbox table</dd> 
<dt><b><b>StatusCode</b> (integer)</b></dt> 
<dd>GSM status code <p>Added in version 1.38.5.</p>  </dd>
</dl><h2>HISTORY OF DATABASE STRUCTURE</h2>
<p><b>Note:</b></p> <p>Testing versions (see Versioning) do not have to keep same table structure as final releases. Below mentioned versions are for informational purposes only, you should always use stable versions in production environment.</p><p>History of schema versions:</p>
<p>18</p> <ul> <li>Added <b>InsertIntoDB</b>, <b>MessageID</b>, <b>SequencePosition</b> and <b>PartCount</b> fields to inbox.</li> <li>Added <b>SendDays</b> field to outbox.</li>
</ul>
<p>When upgrading an existing database, initialize <b>MessageID</b> to <b>ID</b> and <b>InsertIntoDB</b> to the migration time for existing rows. Historical multipart relationships cannot be reconstructed reliably from the concatenation reference alone. Add <b>SendDays</b> with a default value of 127 so existing queued messages remain eligible every day.</p>
<p>17</p> <ul> <li>Added <b>Status</b> field to outbox and outbox_multipart.</li> <li>Added <b>StatusCode</b> field to sentitems, outbox and outbox_multipart.</li> <li>Added <b>Status</b> field to inbox.</li>
</ul>
<p>Changed in version 1.38.5.</p>

<p>16</p> <ul> <li>Removed unused <b>daemons</b>, <b>pbk</b> and <b>pbk_groups</b> tables.</li> <li>Added primary key to the <b>gammu</b> table.</li> <li>Added <b>Priority</b> field to the outbox.</li> <li>Added <b>IMSI</b> field to the phones.</li>
</ul>
<p>Changed in version 1.37.90.</p>

<p>15</p> <p>Added <b>Retries</b> field to the outbox.</p><p>Changed in version 1.36.7.</p>

<p>14</p> <p>Added <b>NetCode</b> and <b>NetName</b> fields.</p><p>Changed in version 1.34.0.</p>

<dl> 
<dt><b>13</b></dt> 
<dd>Added <b>SendBefore</b> and <b>SendAfter</b> fields. <p>Changed in version 1.29.90.</p>  <p>Also PostgreSQL fields are now case sensitive (same as other backends).</p> <p>Changed in version 1.29.93.</p>  </dd> 
<dt><b>12</b></dt> 
<dd>the changes only affect MySQL structure changing default values for timestamps from <b>0000-00-00 00:00:00</b> to <b>CURRENT_TIMESTAMP()</b> by using triggers, to update to this version, just execute triggers definition at the end of SQL file. <p>Changed in version 1.28.94.</p>  </dd> 
<dt><b>11</b></dt> 
<dd>all fields for storing message text are no longer limited to 160 chars, but are arbitrary length text fields. <p>Changed in version 1.25.92.</p>  </dd> 
<dt><b>10</b></dt> 
<dd><b>DeliveryDateTime</b> is now NULL when message is not delivered, added several indexes <p>Changed in version 1.22.95.</p>  </dd> 
<dt><b>9</b></dt> 
<dd>added sent/received counters to phones table <p>Changed in version 1.22.93.</p>  </dd> 
<dt><b>8</b></dt> 
<dd>Signal and battery state are now stored in database. <p>Changed in version 1.20.94.</p>  </dd> 
<dt><b>7</b></dt> 
<dd>Added <b>CreatorID</b> to several tables. <p>Changed in version 1.07.00.</p>  </dd> 
<dt><b>6</b></dt> 
<dd>Many fields in outbox can now be NULL. <p>Changed in version 1.06.00.</p>  </dd> 
<dt><b>5</b></dt> 
<dd>Introduced daemons table and various other changes. <p>Changed in version 1.03.00.</p>  </dd> 
<dt><b>3</b></dt> 
<dd>Introduced phones table and various other changes. <p>Changed in version 0.98.0.</p>  </dd>
</dl><h2>EXAMPLES</h2> <h3>Creating tables</h3>
<p>SQL scripts to create all needed tables for most databases are included in Gammu documentation docs/sql &lt;https://github.com/gammu/gammu/tree/master/docs/sql&gt;.</p>
<p>For example to create SQLite tables, issue following command:</p> 
<pre>sqlite3 smsd.db &lt; docs/sql/sqlite.sql
</pre>
<h3>Injecting a message using SQL</h3>
<p>To send a message, you can either use gammu-smsd-inject, which does all the magic for you, or you can insert the message manually. The simplest example is short text message:</p> 
<pre>INSERT INTO outbox (
    DestinationNumber,
    TextDecoded,
    CreatorID,
    Coding
) VALUES (
    '800123465',
    'This is a SQL test message',
    'Program',
    'Default_No_Compression'
);
</pre>
<p>Please note usage of <b>TextDecoded</b> field, for <b>Text</b> field, you would have to hex encode the unicode text:</p> 
<pre>INSERT INTO outbox (
    DestinationNumber,
    Text,
    CreatorID,
    Coding
) VALUES (
    '800123465',
    '005400680069007300200069007300200061002000530051004c002000740065007300740020006d006500730073006100670065',
    'Program',
    'Default_No_Compression'
);
</pre>
<h3>Injecting long message using SQL</h3>
<p>Inserting multipart messages is a bit more tricky, you need to construct also UDH header and store it hexadecimally written into UDH field. Unless you have a good reason to do this manually, use gammu-smsd-inject, C library (<b>SMSD_InjectSMS()</b>) or Python library (<b>gammu.smsd.SMSD.InjectSMS()</b>).</p>
<p>For long text message, the UDH starts with <b>050003</b> followed by byte as a message reference (you can put any hex value there, but it should be <b>different</b> <b>for each message</b>, <b>D3</b> in following example), byte for number of messages (<b>02</b> in example, it should be unique for each message you send to same phone number) and byte for number of current message (<b>01</b> for first message, <b>02</b> for second, etc.).</p>
<p>In most cases, the mutltipart message has to be class 1.</p>
<p>For example long text message of two parts could look like following:</p> 
<pre>INSERT INTO outbox (
    CreatorID,
    MultiPart,
    DestinationNumber,
    UDH,
    TextDecoded,
    Coding,
    Class
) VALUES (
    'Gammu 1.23.91',
    'true',
    '123465',
    '050003D30201',
    'Mqukqirip ya konej eqniu rejropocejor hugiygydewl tfej nrupxujob xuemymiyliralj. Te tvyjuh qaxumur ibewfoiws zuucoz tdygu gelum L ejqigqesykl kya jdytbez',
    'Default_No_Compression',
    1
)
INSERT INTO outbox_multipart (
    SequencePosition,
    UDH,
    Class,
    TextDecoded,
    ID,
    Coding,
    Class
) VALUES (
    2,
    '050003D30202',
    'u xewz qisubevumxyzk ufuylehyzc. Nse xobq dfolizygqysj t bvowsyhyhyemim ovutpapeaempye giuuwbib.',
    &lt;ID_OF_INSERTED_RECORD_IN_OUBOX_TABLE&gt;,
    'Default_No_Compression',
    1
)
</pre>
<p><b>Note:</b></p> <p>Adding UDH means that you have less space for text, in above example you can use only 153 characters in single message.</p><h2>Author</h2>
<p>Michal Čihař &lt;michal@cihar.com&gt;</p> <h2>Copyright</h2>
<p>2009-2015, Michal Čihař &lt;michal@cihar.com&gt;</p>
