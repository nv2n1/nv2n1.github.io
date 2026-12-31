---
title: "gammu-smsdrc(5)"
name: "gammu-smsdrc"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gammu-smsdrc/"
description: "gammu-smsdrc – gammu-smsd(1) configuration file"
---

<p>gammu-smsdrc – <a href="/docs/linux/man/1-gammu-smsd/">gammu-smsd</a>(1) configuration file</p> <h2>DESCRIPTION</h2>
<p>gammu-smsd reads configuration from a config file. It's location can be specified on command line, otherwise default path <b>/etc/gammu-smsdrc</b> is used.</p>
<p>This file use ini file syntax, see INI file format.</p>
<p>Configuration file of gammu-smsd consists of at least two sections - <b>[gammu]</b> &lt;#section-[gammu]&gt; and <b>[smsd]</b>. For SQL Service you can also use <b>[sql]</b> and <b>[tables]</b>.</p>
<p>The <b>[gammu]</b> &lt;#section-[gammu]&gt; section is configuration of a phone connection and is same as described in Gammu Configuration File with the only exception that <b>LogFile</b> is ignored and common logging for gammu library and SMS daemon is used. However the <b>LogFormat</b> directive still configures how much messages gammu emits.</p> <dl> 
<dt><b>[smsd]</b></dt> 
<dd>The <b>[smsd]</b> section configures SMS daemon itself, which are described in following subsections. First general parameters of SMS daemon are listed and then specific parameters for storage backends.</dd>
</dl><dl> 
<dt><b>[include_numbers]</b></dt> 
<dd>List of numbers from which accept messages, see Message filtering.</dd>
</dl><dl> 
<dt><b>[exclude_numbers]</b></dt> 
<dd>List of numbers from which reject messages, see Message filtering.</dd>
</dl><dl> 
<dt><b>[include_smsc]</b></dt> 
<dd>List of SMSC numbers from which accept messages, see Message filtering.</dd>
</dl><dl> 
<dt><b>[exclude_smsc]</b></dt> 
<dd>List of SMSC numbers from which reject messages, see Message filtering.</dd>
</dl><dl> 
<dt><b>[sql]</b></dt> 
<dd>Configure SQL queries used by SQL Service, you usually don't have to modify them. <p><b>See also:</b></p> </dd>
</dl> <p>Configurable queries</p><dl> 
<dt><b>[tables]</b></dt> 
<dd>Configure SQL table names used by SQL Service, you usually don't have to modify them. <p><b>See also:</b></p> </dd>
</dl> <p>Tables</p><h2>GENERAL PARAMETERS OF SMS DAEMON</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>SMSD service to use, one of following choices:</dd>
</dl> <dl> 
<dt><b><b>FILES</b></b></dt> 
<dd>Stores messages in files, see Files backend for details.</dd> 
<dt><b><b>NULL</b></b></dt> 
<dd>Does not store messages at all, see Null Backend for details.</dd> 
<dt><b><b>SQL</b></b></dt> 
<dd>Stores messages in SQL database, see SQL Service for details, choose database type to use by <b>Driver</b>. <p>Added in version 1.28.93.</p>  </dd> 
<dt><b><b>MYSQL</b></b></dt> 
<dd>Deprecated since version 1.28.93: Use <b>Service</b> = <b>SQL</b> and <b>Driver</b> = <b>native_mysql</b> instead.  <p>Compatibility option for older configuration files, stores messages in MySQL database, see MySQL Backend for details.</p> </dd> 
<dt><b><b>PGSQL</b></b></dt> 
<dd>Deprecated since version 1.28.93: Use <b>Service</b> = <b>SQL</b> and <b>Driver</b> = <b>native_pgsql</b> instead.  <p>Compatibility option for older configuration files, stores messages in PostgreSQL database, see PostgreSQL Backend for details.</p> </dd> 
<dt><b><b>DBI</b></b></dt> 
<dd>Deprecated since version 1.28.93: Use <b>Service</b> = <b>SQL</b> and <b>Driver</b> = DBI driver instead.  <p>Compatibility option for older configuration files, stores messages in any database supported by libdbi, see DBI Backend for details.</p> </dd>
</dl>
<p><b>Note:</b></p> <p>Availability of backends depends on platform and compile time configuration.</p><dl> 
<dt><b>PIN</b></dt> 
<dd>PIN for SIM card. This is optional, but you should set it if your phone after power on requires PIN.</dd>
</dl><dl> 
<dt><b>NetworkCode</b></dt> 
<dd>Network personalisation password. This is optional, but some phones require it after power on.</dd>
</dl><dl> 
<dt><b>PhoneCode</b></dt> 
<dd>Phone lock password. This is optional, but some phones require it after power on.</dd>
</dl><dl> 
<dt><b>LogFile</b></dt> 
<dd>File where SMSD actions are being logged. You can also use special value <b>syslog</b> which will send all messages to syslog daemon. On Windows another special value <b>eventlog</b> exists, which will send logs to Windows Event Log. <p>If you run SMSD as a system daemon (or service), it is recommended to use absolute path to log file as startup directory might be different than you expect.</p> <p>Default is to provide no logging.</p> <p><b>Note:</b></p> </dd>
</dl> <p>For logging to Windows Event Log, it is recommended to install Event Log source by invoking <b>gammu-smsd -e</b> (this is automatically done during installation of Gammu).</p><dl> 
<dt><b>LogFacility</b></dt> 
<dd>Facility to use on logging backends which support it (currently only syslog). One of following chouces:</dd>
</dl> <ul> <li><b>DAEMON</b> (default)</li> <li><b>USER</b></li> <li><b>LOCAL0</b></li> <li><b>LOCAL1</b></li> <li><b>LOCAL2</b></li> <li><b>LOCAL3</b></li> <li><b>LOCAL4</b></li> <li><b>LOCAL5</b></li> <li><b>LOCAL6</b></li> <li><b>LOCAL7</b></li>
</ul>
<p>Added in version 1.30.91.</p>
<dl> 
<dt><b>DebugLevel</b></dt> 
<dd>Debug level for SMSD. The integer value should be sum of all flags you want to enable.</dd>
</dl> <dl> 
<dt><b>1</b></dt> 
<dd>enables basic debugging information</dd> 
<dt><b>2</b></dt> 
<dd>enables logging of SQL queries of service backends</dd> 
<dt><b>4</b></dt> 
<dd>enables logging of gammu debug information</dd>
</dl>
<p>Generally to get as much debug information as possible, use 255.</p>
<p>Default is 0, what should mean no extra information.</p><dl> 
<dt><b>CommTimeout</b></dt> 
<dd>How many seconds should SMSD wait after there is no message in outbox before scanning it again. <p>Default is 30.</p> </dd>
</dl><dl> 
<dt><b>SendTimeout</b></dt> 
<dd>Shows how many seconds SMSD should wait for network answer during sending sms. If nothing happen during this time, sms will be resent. <p>Default is 30.</p> </dd>
</dl><dl> 
<dt><b>MaxRetries</b></dt> 
<dd>How many times will SMSD try to resend message if sending fails. This is tracked per message and currently supported only with SQL backends. <p>Default is 1.</p> </dd>
</dl><dl> 
<dt><b>RetryTimeout</b></dt> 
<dd>How long to wait before resending failed message (needs to be enabled by <b>MaxRetries</b>). <p>Is used in <b>update_retries</b>.</p> <p>Default is 600.</p> </dd>
</dl><dl> 
<dt><b>ReceiveFrequency</b></dt> 
<dd>The number of seconds between testing for received SMSes, when the phone is busy sending SMSes. Normally a test for received SMSes is done every <b>CommTimeout</b> seconds and after each sent SMS. <p>Default is 15.</p> </dd>
</dl><dl> 
<dt><b>StatusFrequency</b></dt> 
<dd>The number of seconds between refreshing phone status (battery, signal) stored in shared memory and possibly in service backends. Use 0 to disable. <p>With the default SQL queries, the phone record expires ten seconds after the next refresh is due.</p> <p>You might want to increase this for higher throughput.</p> <p>Default is 60.</p> </dd>
</dl><dl> 
<dt><b>LoopSleep</b></dt> 
<dd>The number of seconds how long will SMSD sleep before checking for some activity. Please note that setting this to higher value than 1 will have effects to other time based configurations, because they will be effectively rounded to multiply of this value. <p>Setting this to 0 disables sleeping. Please note this might cause Gammu to consume quite a lot of CPU power as it will effectively do busy loop.</p> <p>This sleep is utilized only if the main loop (sending and receiving messages) takes less than defined time. For example if you set LoopSleep to 5 seconds and sending messages take 10 seconds, no sleep will be done in the iteration which is sending messages. Also the sleep time is lowered by the already processed time.</p> <p>Default is 1.</p> </dd>
</dl><dl> 
<dt><b>MultipartTimeout</b></dt> 
<dd>The number of seconds how long will SMSD wait for all parts of multipart message. If all parts won't arrive in time, parts will be processed as separate messages. <p>Default is 600 (10 minutes).</p> </dd>
</dl><dl> 
<dt><b>CheckSecurity</b></dt> 
<dd>Whether to check if phone wants to enter PIN. <p>Default is 1 (enabled).</p> </dd>
</dl><dl> 
<dt><b>HangupCalls</b></dt> 
<dd>Added in version 1.34.0.  <p>Whether to automatically hangup any incoming calls.</p> <p>Default is 0 (disabled).</p> </dd>
</dl><dl> 
<dt><b>CheckBattery</b></dt> 
<dd>Whether to check phone battery state periodically. <p>Default is 1 (enabled).</p> </dd>
</dl><dl> 
<dt><b>CheckSignal</b></dt> 
<dd>Whether to check signal level periodically. <p>Default is 1 (enabled).</p> </dd>
</dl><dl> 
<dt><b>CheckNetwork</b></dt> 
<dd>Added in version 1.37.90.  <p>Whether to check network status periodically.</p> <p>If phone is reported to be not on the network, SMSD tries to power it on.</p> <p>Default is 1 (enabled).</p> </dd>
</dl><dl> 
<dt><b>ResetFrequency</b></dt> 
<dd>The number of seconds between performing a preventive soft reset in order to minimize the cases of hanging phones e.g. Nokia 5110 will sometimes freeze to a state when only after unmounting the battery the phone will be functional again. <p>Default is 0 (not used).</p> </dd>
</dl><dl> 
<dt><b>HardResetFrequency</b></dt> 
<dd>Added in version 1.28.92.  <p><b>Warning:</b></p> </dd>
</dl> <p>For some phones hard reset means deleting all data in it. Use <b>ResetFrequency</b> instead, unless you know what you are doing.</p><p>The number of seconds between performing a preventive hard reset in order to minimize the cases of hanging phones.</p>
<p>Default is 0 (not used).</p><dl> 
<dt><b>DeliveryReport</b></dt> 
<dd>Whether delivery reports should be used, one of <b>no</b>, <b>log</b>, <b>sms</b>.</dd>
</dl> <dl> 
<dt><b><b>log</b></b></dt> 
<dd>one line log entry,</dd> 
<dt><b><b>sms</b></b></dt> 
<dd>store in inbox as a received SMS</dd> 
<dt><b><b>no</b></b></dt> 
<dd>no delivery reports</dd>
</dl>
<p>Default is <b>no</b>.</p><dl> 
<dt><b>DeliveryReportDelay</b></dt> 
<dd>Delay in seconds how long is still delivery report considered valid. This depends on brokenness of your network (delivery report should have same timestamp as sent message). Increase this if delivery reports are not paired with sent messages. <p>Default is 600 (10 minutes).</p> </dd>
</dl><dl> 
<dt><b>PhoneID</b></dt> 
<dd>String with info about phone used for sending/receiving. This can be useful if you want to run several SMS daemons (see Multiple modems). <p>When you set PhoneID, all messages (including injected ones) will be marked by this string (stored as SenderID in the database) and it allows more SMS daemons to share a single database.</p> <p>SMSD daemon will in such case send outbox messages only with matching or empty SenderID.</p> <p>This option has actually no effect with Files backend.</p> </dd>
</dl><dl> 
<dt><b>SMSC</b></dt> 
<dd>Added in version 1.36.2.  <p>SMSC number to use for sending messages if not specified in the message (see options of gammu-smsd-inject).</p> <p>In most cases you don't need this settings as Gammu tries to read correct SMSC from phone, but sometimes this fails (try <b>gammu getsmsc</b>).</p> </dd>
</dl><dl> 
<dt><b>RunOnReceive</b></dt> 
<dd>Executes a program after receiving message. <p>The configured command can include any number of parameters. On POSIX systems it is executed through the shell, so special characters in the configured command need to be escaped accordingly. Identifiers of received messages are passed as separate literal arguments and are not interpreted as shell syntax. The identifiers depend on the service backend; typically they are IDs of inserted rows for database backends or file names for file based backends.</p> <p>On Windows, arguments containing command processor metacharacters, variable expansion characters, or control characters are rejected and the hook is not started. This prevents caller-controlled values from being interpreted when a configured command invokes <b>cmd.exe</b> or a batch file. This restriction applies to all <b>RunOn</b> directives.</p> <p>Gammu SMSD waits for the script to terminate. If you make some time consuming there, it will make SMSD not receive new messages. However to limit breakage from this situation, the waiting time is limited to two minutes. After this time SMSD will continue in normal operation and might execute your script again.</p> <p>The process has available lot of information about received message in environment, check RunOnReceive Directive for more details.</p> </dd>
</dl><dl> 
<dt><b>RunOnFailure</b></dt> 
<dd>Added in version 1.28.93.  <p>Executes a program on failure.</p> <p>This can be used to proactively react on some failures or to interactively detect failure of sending message.</p> <p>The program will receive an optional literal argument, which can currently be either <b>INIT</b> (meaning failure during phone initialization) or a message ID, which indicates an error while sending the message.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Message details from <b>RunOnReceive</b> are not passed to the command. The <b>PHONE_ID</b> variable is still available.</p><dl> 
<dt><b>RunOnSent</b></dt> 
<dd>Added in version 1.36.4.  <p>Executes a program after sending message.</p> <p>The program will receive an optional literal argument containing a message ID and an environment with message details as described in RunOnReceive Directive.</p> </dd>
</dl><dl> 
<dt><b>RunOnIncomingCall</b></dt> 
<dd>Added in version 1.38.5.  <p>Executes a program after cancelling incoming call.</p> <p>The program will receive a literal argument containing the phone number of the call. The <b>PHONE_ID</b> variable identifies the receiving SMSD instance. This requires <b>HangupCalls</b> to be enabled.</p> </dd>
</dl><dl> 
<dt><b>IncludeNumbersFile</b></dt> 
<dd>File with list of numbers which are accepted by SMSD. The file contains one number per line, blank lines are ignored. The file is read at startup and is reread only when configuration is being reread. See Message filtering for details.</dd>
</dl><dl> 
<dt><b>ExcludeNumbersFile</b></dt> 
<dd>File with list of numbers which are not accepted by SMSD. The file contains one number per line, blank lines are ignored. The file is read at startup and is reread only when configuration is being reread. See Message filtering for details.</dd>
</dl><dl> 
<dt><b>IncludeSMSCFile</b></dt> 
<dd>File with list of SMSC numbers which are accepted by SMSD. The file contains one number per line, blank lines are ignored. The file is read at startup and is reread only when configuration is being reread. See Message filtering for details.</dd>
</dl><dl> 
<dt><b>ExcludeSMSCFile</b></dt> 
<dd>File with list of SMSC numbers which are not accepted by SMSD. The file contains one number per line, blank lines are ignored. The file is read at startup and is reread only when configuration is being reread. See Message filtering for details.</dd>
</dl><dl> 
<dt><b>BackendRetries</b></dt> 
<dd>How many times will SMSD backend retry operation. <p>The implementation on different backends is different, for database backends it generally means how many times it will try to reconnect to the server.</p> <p>Default is 10.</p> </dd>
</dl><dl> 
<dt><b>Send</b></dt> 
<dd>Added in version 1.28.91.  <p>Whether to enable sending of messages.</p> <p>Default is True.</p> </dd>
</dl><dl> 
<dt><b>Receive</b></dt> 
<dd>Added in version 1.28.91.  <p>Whether to enable receiving of messages.</p> <p>Default is True.</p> </dd>
</dl><h2>DATABASE BACKENDS OPTIONS</h2>
<p>All DBI, ODBC, MYSQL and PGSQL backends (see MySQL Backend, ODBC Backend, PostgreSQL Backend, DBI Backend for their documentation) supports same options for configuring connection to a database:</p> <dl> 
<dt><b>User</b></dt> 
<dd>User name used for connection to a database.</dd>
</dl><dl> 
<dt><b>Password</b></dt> 
<dd>Password used for connection to a database.</dd>
</dl><dl> 
<dt><b>Host</b></dt> 
<dd>Database server address. It can also contain port or socket path after semicolon, for example <b>localhost:/path/to/socket</b> or <b>192.168.1.1:8000</b>. <p>For ODBC this is used as Data source name.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Some database servers differentiate usage of <b>localhost</b> (to use local socket) and <b>127.0.0.1</b> (to use locat TCP/IP connection). Please make sure your SMSD settings match the database server ones.</p><p>Added in version 1.28.92.</p>
<dl> 
<dt><b>PC</b></dt> 
<dd>Deprecated since version 1.28.92: Please use <b>Host</b> instead.  <p>Synonym for <b>Host</b>, kept for backwards compatibility.</p> </dd>
</dl><dl> 
<dt><b>Database</b></dt> 
<dd>Name of database (or schema) to use and where SMSD can find it's tables. <p>Please note that you should create tables in this database before using gammu-smsd. SQL files for creating needed tables are included in documentation for individual database backends: MySQL Backend, ODBC Backend, PostgreSQL Backend, DBI Backend</p> </dd>
</dl><dl> 
<dt><b>SkipSMSCNumber</b></dt> 
<dd>When you send sms from some SMS centers you can have delivery reports from other SMSC number. You can set here number of this SMSC used by you and Gammu will not check it's number during assigning reports to sent SMS.</dd>
</dl><dl> 
<dt><b>Driver</b></dt> 
<dd>SQL driver to use, Gammu supports several native drivers and generic interface using ODBC and DBI. Availability of the backends depends on compile time options. <p>Available drivers:</p> <p><b>odbc</b></p> </dd>
</dl> <p>Connects to the database using ODBC, see ODBC Backend.</p><p><b>native_mysql</b></p> <p>Stores messages in MySQL database, see MySQL Backend for details.</p><p><b>native_pgsql</b></p> <p>Stores messages in PostgreSQL database, see PostgreSQL Backend for details.</p><p><b>db2</b>, <b>firebird</b>, <b>freetds</b>, <b>ingres</b>, <b>msql</b>, <b>mysql</b>, <b>oracle</b>, <b>pgsql</b>, <b>sqlite</b>, <b>sqlite3</b></p> <p>Stores messages using DBI library in given backend. You need to have installed appropriate DBI driver to make it work. See DBI Backend for details.</p><dl> 
<dt><b>SQL</b></dt> 
<dd>SQL dialect to use. This is specially useful with ODBC Backend where SMSD does not know which server it is actually talking to. <p>Possible values:</p> </dd>
</dl> <ul> <li><b>mysql</b> - MySQL</li> <li><b>pgsql</b> - PostgreSQL</li> <li><b>sqlite</b> - SQLite</li> <li><b>mssql</b> - Microsoft SQL Server</li> <li><b>sybase</b> - Sybase</li> <li><b>access</b> - Microsoft Access</li> <li><b>oracle</b> - Oracle</li> <li><b>odbc</b> - Generic ODBC</li>
</ul>
<p>Added in version 1.28.93.</p>

<p><b>See also:</b></p> <p>You can also completely customize SQL queries used as described in SQL Queries.</p><dl> 
<dt><b>DriversPath</b></dt> 
<dd>Path, where DBI drivers are stored, this usually does not have to be set if you have properly installed drivers.</dd>
</dl><dl> 
<dt><b>DBDir</b></dt> 
<dd>Database directory for some (currently only sqlite) DBI drivers. Set here path where sqlite database files are stored.</dd>
</dl><h3>Files backend options</h3>
<p>The FILES backend accepts following configuration options. See Files backend for more detailed service backend description. Please note that all path should contain trailing path separator (/ on Unix systems):</p> <dl> 
<dt><b>InboxPath</b></dt> 
<dd>Where the received SMSes are stored. <p>Default is current directory.</p> </dd>
</dl><dl> 
<dt><b>OutboxPath</b></dt> 
<dd>Where SMSes to be sent should be placed. <p>Default is current directory.</p> </dd>
</dl><dl> 
<dt><b>SentSMSPath</b></dt> 
<dd>Where the transmitted SMSes are placed, if same as <b>OutboxPath</b> transmitted messages are deleted. <p>Default is to delete transmitted messages.</p> </dd>
</dl><dl> 
<dt><b>ErrorSMSPath</b></dt> 
<dd>Where SMSes with error in transmission is placed. <p>Default is same as <b>SentSMSPath</b>.</p> </dd>
</dl><dl> 
<dt><b>InboxFormat</b></dt> 
<dd>The format in which the SMS will be stored: <b>detail</b>, <b>unicode</b>, <b>standard</b>.</dd>
</dl> <dl> 
<dt><b><b>detail</b></b></dt> 
<dd>format used for message backup by Gammu Utility, see SMS Backup Format.</dd> 
<dt><b><b>unicode</b></b></dt> 
<dd>message text stored in unicode (UTF-16)</dd> 
<dt><b><b>standard</b></b></dt> 
<dd>message text stored in system charset</dd>
</dl>
<p>The <b>standard</b> and <b>unicode</b> settings do not apply for 8-bit messages, which are always written raw as they are received with extension .bin.</p>
<p>Default is <b>standard</b>.</p>
<p><b>Note:</b></p> <p>In <b>detail</b> format, all message parts are stored into single file, for all others each message part is saved separately.</p><dl> 
<dt><b>OutboxFormat</b></dt> 
<dd>The format in which messages created by gammu-smsd-inject will be stored, it accepts same values as InboxFormat. <p>Default is <b>detail</b> if Gammu is compiled in with backup functions, <b>unicode</b> otherwise.</p> </dd>
</dl><dl> 
<dt><b>TransmitFormat</b></dt> 
<dd>The format for transmitting the SMS: <b>auto</b>, <b>unicode</b>, <b>7bit</b>. <p>This option is used only if <b>OutboxFormat</b> is not set to <b>detail</b>. In such case encoding specified in the message is used (you can specify it to gammu-smsd-inject).</p> <p>Default is <b>auto</b>.</p> </dd>
</dl><h2>MESSAGE FILTERING</h2>
<p>SMSD allows one to process only limited subset of incoming messages. You can define filters for sender number in <b>[include_numbers]</b> and <b>[exclude_numbers]</b> sections or using <b>IncludeNumbersFile</b> and <b>ExcludeNumbersFile</b> directives.</p>
<p>If <b>[include_numbers]</b> section exists, all values (keys are ignored) from it are used as allowed phone numbers and no other message is processed. On the other side, in <b>[exclude_numbers]</b> you can specify numbers which you want to skip.</p>
<p>Lists from both sources are merged together. If there is any number in include list, only include list is used and only messages in this list are being accepted. If include list is empty, exclude list can be used to ignore messages from some numbers. If both lists are empty, all messages are accepted.</p>
<p>Similar filtering rules can be used for SMSC number filtering, they just use different set of configuration options - <b>[include_smsc]</b> and <b>[exclude_smsc]</b> sections or <b>IncludeSMSCFile</b> and <b>ExcludeSMSCFile</b> directives.</p> <h2>EXAMPLES</h2>
<p>There is more complete example available in Gammu documentation. Please note that for simplicity following examples do not include <b>[gammu]</b> &lt;#section-[gammu]&gt; section, you can look into Gammu Configuration File for some examples how it can look like.</p> <h3>Files service</h3>
<p>SMSD configuration file for FILES backend could look like:</p> 
<pre>[smsd]
Service = files
PIN = 1234
LogFile = syslog
InboxPath = /var/spool/sms/inbox/
OutboxPath = /var/spool/sms/outbox/
SentSMSPath = /var/spool/sms/sent/
ErrorSMSPath = /var/spool/sms/error/
</pre>
<h3>MySQL service</h3>
<p>If you want to use MYSQL backend, you will need something like this:</p> 
<pre>[smsd]
Service = sql
Driver = native_mysql
PIN = 1234
LogFile = syslog
User = smsd
Password = smsd
PC = localhost
Database = smsd
</pre>
<h3>DBI service using SQLite</h3>
<p>For DBI Backend backend, in this particular case SQLite:</p> 
<pre>[smsd]
Service = sql
Driver = sqlite3
DBDir = /var/lib/sqlite3
Database = smsd.db
</pre>
<h3>ODBC service using MySQL</h3>
<p>For ODBC Backend backend, in this particular case using DSN <b>smsd</b> server:</p> 
<pre>[smsd]
Service = sql
Driver = odbc
Host = smsd
</pre>
<p>The DSN definition (in <b>~/.odbc.ini</b> on UNIX) for using MySQL server would look like:</p> 
<pre>[smsd]
Description         = MySQL
Driver              = MySQL
Server              = 127.0.0.1
Database            = smsd
Port                =
Socket              =
Option              =
Stmt                =
[smsdsuse]
Driver              = MySQL ODBC 3.51.27r695 Driver
DATABASE            = smsd
SERVER              = 127.0.0.1
</pre>
<h3>Numbers filtering</h3>
<p>Process only messages from 123456 number:</p> 
<pre>[include_numbers]
number1 = 123456
</pre>
<p>Do not process messages from evil number 666:</p> 
<pre>[exclude_numbers]
number1 = 666
</pre>
<h3>Debugging</h3>
<p>Enabling debugging:</p> 
<pre>[smsd]
debuglevel = 255
logfile = smsd.log
</pre>
<h3>Multiple modems</h3>
<p>You can run any number of SMSD instances and they can even share same backend database. For routing the messages, you need to set different <b>PhoneID</b> for each instance and set <b>SenderID</b> column in outbox table.</p>
<p>Following example shows configuration for two modems, but you can have any number of SMSD instances. The only limitation is performance of your hardware, especially if all modems are connected using USB.</p>
<p>Configuration for first SMSD:</p> 
<pre>[gammu]
device = /dev/ttyACM0
connection = at
[smsd]
Service = sql
Driver = native_mysql
PIN = 1234
LogFile = syslog
User = smsd
Password = smsd
PC = localhost
Database = smsd
PhoneID = first
</pre>
<p>Configuration for second SMSD:</p> 
<pre>[gammu]
device = /dev/ttyACM1
connection = at
[smsd]
Service = sql
Driver = native_mysql
PIN = 1234
LogFile = syslog
User = smsd
Password = smsd
PC = localhost
Database = smsd
PhoneID = second
</pre>
<p>You can then start two separate instances of SMSD:</p> 
<pre>gammu-smsd -c /path/to/first-smsdrc
gammu-smsd -c /path/to/second-smsdrc
</pre>
<h2>Author</h2>
<p>Michal Čihař &lt;michal@cihar.com&gt;</p> <h2>Copyright</h2>
<p>2009-2015, Michal Čihař &lt;michal@cihar.com&gt;</p>
