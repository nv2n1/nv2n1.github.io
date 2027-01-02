---
title: "opendkim(8)"
name: "opendkim"
section: "8"
letter: "o"
url: "/docs/linux/man/8-opendkim/"
description: "opendkim – DKIM signing and verifying filter for MTAs"
---

<p><b>opendkim</b> - DKIM signing and verifying filter for MTAs</p> <h2>SYNOPSIS</h2>
<pre><code>opendkim [-A] [-b modes] [-c canon] [-d domain[,...]] [-D] [-e name] [-f] [-F time] [-k keyfile] [-l] [-L min] [-n] [-o hdrlist] [-p socketspec] [-P pidfile] [-Q] [-r] [-s selector] [-S signalg] [-t testfiles] [-T secs] [-u userid[:group]] [-v] [-V] [-W] [-x configfile] [-X]</code></pre><h2>DESCRIPTION</h2>
<p><b>opendkim</b> implements the <b>DKIM</b> standard for signing and verifying e-mail messages on a per-domain basis.</p>
<p><b>opendkim</b> uses the <i>milter</i> interface, originally distributed as part of version 8.11 of <b>sendmail(8),</b> to provide DKIM signing and/or verifying service for mail transiting a milter-aware MTA.</p>
<p>Most, if not all, of the command line options listed below can also be set using a configuration file. See the <i>-x</i> option for details.</p> <h2>DATA SETS</h2>
<p>Many of the command line and configuration file parameters will refer to a &quot;dataset&quot; as their values. This refers to a string that either contains the list of desirable values, or to a file that contains them, or (if enabled at compile time) a database containing the data.</p>
<p>Some data sets require that the value contain more than one entry. How this is done depends on which data set type is used.</p>
<p>Which type is used depends on the format of the specification string. Note that not all of these are necessarily supported for all installations; most of them depend on the availability of a particular third-party library at compile time.</p>
<p>In particular:</p>
<dl> 
<dt><i>a)</i></dt> 
<dd>If the string begins with &quot;file:&quot;, then the remainder of the string is presumed to refer to a flat file that contains elements of the data set, one per line. If a line contains whitespace-separated values, then the line is presumed to define a key and its corresponding value. Blank lines are ignored, and the hash (&quot;#&quot;) character denotes the start of a comment. If a value contains multiple entries, the entries should be separated by colons.</dd> 
<dt><i>b)</i></dt> 
<dd>If the string begins with &quot;refile:&quot;, then the remainder of the string is presumed to specify a file that contains a set of patterns, one per line, and their associated values. The pattern is taken as the start of the line to the first whitespace, and the portion after that whitespace is taken as the value to be used when that pattern is matched. Patterns are simple wildcard patterns, matching all text except that the asterisk (&quot;*&quot;) character is considered a wildcard. If a value contains multiple entries, the entries should be separated by colons.</dd> 
<dt><i>c)</i></dt> 
<dd>If the string begins with &quot;db:&quot; and the program was compiled with Sleepycat DB support, then the remainder of the string is presumed to identify a Sleepycat database containing keys and corresponding values. These may be used only to test for membership in the data set, or for storing keys and corresponding values. If a value contains multiple entries, the entries should be separated by colons.</dd> 
<dt><i>d)</i></dt> 
<dd>If the string begins with &quot;dsn:&quot; and the OpenDKIM library was compiled to support that database type, then the remainder of the string is a Data Store Name describing the type, location parameters and access credentials for an ODBC or SQL database. The DSN is of the form: <p>backend://[user[:pwd]@][port+]host/dbase[/key=value[?...]]</p> <p>where <i>backend</i> is the name of a supported backend database mechanism (e.g. &quot;mysql&quot;), <i>user</i> and <i>password</i> are optional login credentials for the database, <i>port</i> and <i>host</i> describe the destination of a TCP connection to connect to that database, <i>dbase</i> is the name of the database to be accessed, and the <i>key=value</i> pairs must specify at least &quot;table&quot;, &quot;keycol&quot; and &quot;datacol&quot; values specifying the name of the table, the name of the column to consider as the key, and the name(s) of the column(s) to be considered as the values (separated by commas). For example (all in one line):</p> <p>mysql:://dbuser:dbpass@3306+dbhost/odkim/table=macros <br/> ?keycol=host?datacol=v1,v2</p> <p>defines a MySQL database listening at port 3306 on host &quot;dbhost&quot;; the userid &quot;dbuser&quot; and password &quot;dbpass&quot; should be used to access the database; the database name is &quot;odkim&quot;, and the data are in columns &quot;host&quot; (the keys) and &quot;v1&quot; and &quot;v2&quot; (the values) inside table &quot;macros&quot;. This example would thus return two values when a match is found.</p> <p>The key may also include a &quot;filter&quot; value which will be included in all generated SQL as an AND clause after the WHERE clause that declares the search criteria. For example, given the above DSN specification with an additional &quot;filter&quot; value of &quot;ID &gt; 1000&quot;, the generated SQL for a query for &quot;foo&quot; would look like so:</p> <p>SELECT v1,v2 FROM macros WHERE host = 'foo' AND ID &gt; 1000</p> <p>No value within the DSN may contain any of the six punctuation characters (&quot;:&quot;, &quot;/&quot;, &quot;@&quot;, &quot;+&quot;, &quot;?&quot; and &quot;=&quot;) used to delimit portions of the DSN. To include such characters within a value, encode them in quoted-printable style (e.g., &quot;=20&quot; will be translated into a single space character). Encoding of spaces is also advised.</p> </dd> 
<dt><i>e)</i></dt> 
<dd>If the string begins with &quot;ldap:&quot;, &quot;ldaps:&quot; or &quot;ldapi:&quot;, it is presumed to be a space-separated set of one or more LDAP URLs that identify a set of servers to be queried. The first one should be a full RFC4516 LDAP URL indicating a base DN template and optional scope, filter and attribute names to use in queries. When constructing a DN template or filter, the special tokens &quot;$d&quot; and &quot;$D&quot; are replaced with the key being queried and the key broken into components, separated at &quot;.&quot; characters, each component preceded by &quot;dc=&quot; and followed by &quot;,&quot; (so &quot;example.com&quot; would become &quot;dc=example,dc=com&quot;). If a data set requires multiple values to be returned, the appropriate attribute names should be given in the correct order to satisfy such requests.</dd> 
<dt><i>f)</i></dt> 
<dd>If the string begins with &quot;lua:&quot;, it is presumed to refer to a file that contains a Lua script to be executed whenever a query is performed. The key for the query is placed in a global variable called &quot;query&quot;, which the called script can then access. The script may return any number of values as required for the type of query being performed.</dd> 
<dt><i>g)</i></dt> 
<dd>If the string begins with &quot;memcache:&quot;, it is presumed to refer to a memory cache database provided by <b>memcached.</b> The remainder of the string is a comma-separated list of hosts to which query attempts should be made, each optionally followed by &quot;:&quot; and a port number; that list must be followed by a slash (&quot;/&quot;) character and a string that will be used to prefix queries send to the cache. For example: <p>memcache:localhost,otherhost/keyname</p> <p>This would use either &quot;localhost&quot; or &quot;otherhost&quot; to conduct queries, and all strings sent to the dataset will be prefixed with &quot;keyname:&quot;.</p> </dd> 
<dt><i>h)</i></dt> 
<dd>If the string contains none of these prefixes but ends with &quot;.db&quot;, it is presumed to be a Sleepycat DB as described above (if support for same is compiled in).</dd> 
<dt><i>i)</i></dt> 
<dd>If the string contains none of these prefixes but starts with a slash (&quot;/&quot;) character, it is presumed to be a flat file as described above.</dd> 
<dt><i>j)</i></dt> 
<dd>If the string begins with &quot;csl:&quot;, the string is treated as a comma-separated list as described in m) below.</dd> 
<dt><i>k)</i></dt> 
<dd>If the string begins with &quot;erlang:&quot;, it is presumed to refer to a function called to be made to the specified distributed Erlang node(s). The specification is of the form <p>erlang:node@host[,...]:cookie:module:function</p> <p>where <i>node[,...]</i> is a list of comma-separated erlang nodes, <i>cookie</i> is the cookie for the known nodes of the distributed Erlang setup, <i>module</i> is the name of the Erlang module where the function to be called resides, <i>function</i> is the name of the Erlang function to be called. For example, (all in one line):</p> <p>erlang:mynode@myhost,myothernode@myotherhost: <br/> chocolate:dkim:lookup</p> <p>will join the distributed Erlang setup connecting to either &quot;mynode@myhost&quot; or &quot;myothernode@myotherhost&quot; (connections to nodes are tried in order) using &quot;chocolate&quot; as the cookie, and use the function &quot;dkim:lookup/1&quot; for lookups.</p> </dd> 
<dt><i>l)</i></dt> 
<dd>If the string begins with &quot;mdb:&quot;, it refers to a directory that contains a memory database, as provided by libmdb from OpenLDAP.</dd> 
<dt><i>m)</i></dt> 
<dd>In any other case, the string is presumed to be a comma-separated list. Elements in the list are either simple data elements that are part of the set or, in the case of an entry of the form &quot;x=y&quot;, are stored as key-value pairs as described above.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><i>-A</i></dt> 
<dd>Automatically re-start on failures. Use with caution; if the filter fails instantly after it starts, this can cause a tight <i><a href="/docs/linux/man/2-fork/">fork</a>(2)</i> loop. This can be mitigated using some values in the configuration file to limit restarting. See <i>opendkim.conf(5).</i></dd> 
<dt><i>-b modes</i></dt> 
<dd>Selects operating modes. <i>modes</i> is a concatenation of characters that indicate which mode(s) of operation are desired. Valid modes are <i>s</i> (signer) and <i>v</i> (verifier). The default is <i>sv</i> except in test mode (see <i>-t</i> below) in which case the default is <i>v.</i></dd> 
<dt><i>-c canon</i></dt> 
<dd>Selects the canonicalization method(s) to be used when signing messages. When verifying, the message's DKIM-Signature: header specifies the canonicalization method. The recognized values are <i>relaxed</i> and <i>simple</i> as defined by the DKIM specification. The default is <i>simple.</i> The value may include two different canonicalizations separated by a slash (&quot;/&quot;) character, in which case the first will be applied to the headers and the second to the body.</dd> 
<dt><i>-d dataset</i></dt> 
<dd>A set of domains whose mail should be signed by this filter. Mail from other domains will be verified rather than being signed.</dd> 
<dt><i>-D</i></dt> 
<dd>Sign subdomains of those listed by the <i>-d</i> option as well as the actual domains.</dd> 
<dt><i>-e name</i></dt> 
<dd>Extracts the value of <i>name</i> from the configuration file (if any).</dd> 
<dt><i>-f</i></dt> 
<dd>Normally <i>opendkim</i> forks and exits immediately, leaving the service running in the background. This flag suppresses that behaviour so that it runs in the foreground.</dd> 
<dt><i>-F time</i></dt> 
<dd>Specifies a fixed time to use when generating signatures. Ignored unless also used in conjunction with <i>-t</i> (see below). The time must be expressed in the usual UNIX <i>time_t</i> (seconds since epoch) format.</dd> 
<dt><i>-k keyfile</i></dt> 
<dd>Gives the location of a PEM-formatted private key to be used for signing all messages. Ignored if a configuration file is referenced that defines a KeyTable.</dd> 
<dt><i>-l</i></dt> 
<dd>Log via calls to <i><a href="/docs/linux/man/3-syslog/">syslog</a>(3)</i> any interesting activity.</dd> 
<dt><i>-L min[%+]</i></dt> 
<dd>Instructs the verification code to fail messages for which a partial signature was received. There are three possible formats: <i>min</i> indicating at least <i>min</i> bytes of the message must be signed (or if the message is smaller than <i>min</i> then all of it must be signed); <i>min%</i> requiring that at least <i>min</i> percent of the received message must be signed; and <i>min+</i> meaning there may be no more than <i>min</i> bytes of unsigned data appended to the message for it to be considered valid.</dd> 
<dt><i>-n</i></dt> 
<dd>Parse the configuration file and command line arguments, reporting any errors found, and then exit. The exit value will be 0 if the filter would start up without complaint, or non-zero otherwise.</dd> 
<dt><i>-o dataset</i></dt> 
<dd>Specifies a list of headers that should be omitted when generating signatures. If an entry in the list names any header which is mandated by the DKIM specification, the entry is ignored. A set of headers is listed in the DKIM specification as &quot;SHOULD NOT&quot; be signed; the default list for this parameter contains those headers (Return-Path, Received, Comments, Keywords, Bcc, Resent-Bcc and DKIM-Signature). To omit no headers, simply use the string &quot;-&quot; (or any string that will match no headers).</dd> 
<dt><i>-p socketspec</i></dt> 
<dd>Specifies the socket that should be established by the filter to receive connections from <i>sendmail(8)</i> in order to provide service. <i>socketspec</i> is in one of two forms: <i>local:path</i> which creates a UNIX domain socket at the specified <i>path,</i> or <i>inet:port[@host]</i> or <i>inet6:port[@host]</i> which creates a TCP socket on the specified <i>port</i> using the requested protocol family. If the <i>host</i> is not given as either a hostname or an IP address, the socket will be listening on all interfaces. A literal IP address must be enclosed in square brackets. If neither socket type is specified, <i>local</i> is assumed, meaning the parameter is interpreted as a path at which the socket should be created. This parameter is mandatory either here or in the configuration file.</dd> 
<dt><i>-P pidfile</i></dt> 
<dd>Specifies a file into which the filter should write its process ID at startup.</dd> 
<dt><i>-Q</i></dt> 
<dd>Query test mode. The filter will read two lines from standard input, one containing a database description to be opened and one containing a string of the form &quot;q/n&quot; where &quot;q&quot; is the query to be performed and &quot;n&quot; is the number of fields to be retrieved.</dd> 
<dt><i>-r</i></dt> 
<dd>Checks all messages for compliance with RFC5322 header count requirements. Non-compliant messages are rejected.</dd> 
<dt><i>-s selector</i></dt> 
<dd>Defines the name of the selector to be used when signing messages. See the <b>DKIM</b> specification for details.</dd> 
<dt><i>-S signalg</i></dt> 
<dd>Selects the signing algorithm to use when generating signatures. Use 'opendkim -V' to see the list of supported algorithms. The default is <i>rsa-sha256</i> if it is available, otherwise it will be <i>rsa-sha1.</i>  </dd> 
<dt><i>-t testfiles</i></dt> 
<dd>Evaluates (verifies) one or more RFC5322-formatted message found in <i>testfiles</i> and exits. The value of <i>testfiles</i> should be a comma-separated list of one or more filenames, one of which may be &quot;-&quot; if the message should be read from standard input.</dd> 
<dt><i>-T secs</i></dt> 
<dd>Sets the DNS timeout in seconds. A value of 0 causes an infinite wait. The default is 5. Ignored if not using an asynchronous resolver package. See also the NOTES section below.</dd> 
<dt><i>-u userid[:group]</i></dt> 
<dd>Attempts to be come the specified <i>userid</i> before starting operations. The process will be assigned all of the groups and primary group ID of the named <i>userid</i> unless an alternate <i>group</i> is specified. See the FILE PERMISSIONS section for more information.</dd> 
<dt><i>-v</i></dt> 
<dd>Increase verbose output during test mode (see <i>-t</i> above). May be specified more than once to request increasing amounts of output.</dd> 
<dt><i>-V</i></dt> 
<dd>Print the version number and supported canonicalization and signature algorithms, and then exit without doing anything else.</dd> 
<dt><i>-W</i></dt> 
<dd>If logging is enabled (see <i>-l</i> above), issues very detailed logging about the logic behind the filter's decision to either sign a message or verify it. The &quot;W&quot; stands for &quot;Why?!&quot; since the logic behind the decision is non-trivial and can be confusing to administrators not familiar with its operation. A description of how the decision is made can be found in the OPERATION section of this document. This causes a large increase in the amount of log data generated for each message, so it should be limited to debugging use and not enabled for general operation.</dd> 
<dt><i>-x configfile</i></dt> 
<dd>Read the named configuration file. See the <i>opendkim.conf(5)</i> man page for details. Values in the configuration file are overridden when their equivalents are provided on the command line until a configuration reload occurs. The OPERATION section describes how reloads are triggered. The default is to read a configuration file from <i>/etc/opendkim.conf</i> if one exists, or otherwise to apply defaults to all values.</dd> 
<dt><i>-X</i></dt> 
<dd>Tolerates configuration file items that have been internally marked as &quot;deprecated&quot;. Normally when a configuration file item is removed from the package, it is flagged in this way for at least one full release cycle. The presence of a deprecated configuration file item typically causes the filter to return an error and refuse to start. Setting this flag will allow the filter to start and a warning is logged. In some future release when the item is removed completely, a different error results, and it will not be possible to start the filter. Use of this flag is NOT RECOMMENDED; it could effectively hide a major configuration change with serious security implications.</dd>
</dl> <h2>OPERATION</h2>
<p>A message will be verified unless it conforms to the signing criteria, which are: (1) the domain on the From: address (if present) must be listed by the <i>-d</i> command line switch or the <i>Domain</i> configuration file setting, and (2) (a) the client connecting to the MTA must have authenticated, or (b) the client connecting to the MTA must be listed in the file referenced by the <i>InternalHosts</i> configuration file setting (or be in the default list for that option), or (c) the client must be connected to a daemon port named by the <i>MTAs</i> configuration file setting, or (d) the MTA must have set one or more macros matching the criteria set by the <i>MacroList</i> configuration file setting.</p>
<p>For (a) above, the test is whether or not the MTA macro &quot;{auth_type}&quot; is set and contains any non-empty value. This means the MTA must pass the value of that macro to the filter before or during the end-of-header (EOH) phase in order for its value to be tested. Check your MTA's configuration documentation for details.</p>
<p>For (1) above, other header fields may be selected using the SenderHeaders configuration file setting. See <i>opendkim.conf(5)</i> for more information.</p>
<p>When signing a message, a <i>DKIM-Signature:</i> header will be prepended to the message. The signature is computed using the private key provided. You must be running a version of <i>sendmail(8)</i> recent enough to be able to do header prepend operations (8.13.0 or later).</p>
<p>When verifying a message, an <i>Authentication-Results:</i> header will be prepended to indicate the presence of a signature and whether or not it could be validated against the body of the message using the public key advertised by the sender's nameserver. The value of this header can be used by mail user agents to sort or discard messages that were not signed or could not be verified.</p>
<p>Upon receiving SIGUSR1, if the filter was started with a configuration file, it will be re-read and the new values used. Note that any command line overrides provided at startup time will be lost when this is done. Also, the following configuration file values (and their corresponding command line items, if any) are not reloaded through this process: AutoRestart (-A), AutoRestartCount, AutoRestartRate, Background, MilterDebug, PidFile (-P), POPDBFile, Quarantine (-q), QueryCache, Socket (-p), StrictTestMode, TestPublicKeys, UMask, UserID (-u). The filter does not automatically check the configuration file for changes and reload.</p> <h2>MTA MACROS</h2>
<p><b>opendkim</b> makes use of three MTA-provided macros, plus any demanded by configuration. The basic three are: &quot;i&quot; (the envelope ID, also known as the job ID or the queue ID), which is used for logging; &quot;daemon_name&quot; (the symbolic name given to the MTA instance that accepted the connection), which is used when performing tests against any &quot;MTAs&quot; setting used; and &quot;auth_type&quot;, which is used to determine whether or not the SMTP client authenticated to the MTA. If the MTA does not provide them to <b>opendkim</b> then it is not able to apply their corresponding tests or do useful logging. Consult your MTA documentation to determine how to adjust your its configuration if some or all of these are not available.</p> <h2>FILE PERMISSIONS</h2>
<p>When the filter is started as the superuser and the UserID (-u) setting is used, the filter gives up its root privileges by changing to the specified user after the following steps are taken: (1) the configuration file (if any) is loaded; (2) if the KeyFile (-k) setting is used, that key is loaded into memory; (3) all data sets in the configuration file are opened, and those that are based on flat files are also read into memory; and (4) if ChangeRootDirectory is set, the process root is changed to that directory. This means on configuration reload, the filter will not be accessing these files or the configuration file as the superuser (and possibly from a different root), and any key files referenced by the KeyTable will also be accessed by the new user.</p>
<p>Thus, keys referenced by the KeyTable must always be accessible for read by the unprivileged user. Also, run-time reloads are not possible if any of the other files will not be readable by the unprivileged user.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variable(s) can be used to adjust the behaviour of this filter:</p>
<dl> 
<dt><i>DKIM_TMPDIR</i></dt> 
<dd>The directory to use when creating temporary files. The default is <i>/tmp.</i></dd>
</dl> <h2>NOTES</h2>
<p>When using DNS timeouts (see the <i>-T</i> option above), be sure not to use a timeout that is larger than the timeout being used for interaction between <i>sendmail</i> and the filter. Otherwise, the MTA could abort a message while waiting for a reply from the filter, which in turn is still waiting for a DNS reply.</p>
<p>The POP authentication database is expected to be a Sleepycat DB file (formerly known as a Berkeley DB) in hash format with keys containing the IP address in text form without a terminating NULL. The values of these records are not checked; only the existence of such records is of interest. The filter will attempt to establish a shared lock on the database before reading from it, so any programs which write to the database should keep their lock use to a minimum or else this filter will appear to hang while waiting for the lock operation to complete.</p>
<p>Features that involve specification of IPv4 addresses or CIDR blocks will use the <i><a href="/docs/linux/man/3-inet_addr/">inet_addr</a>(3)</i> function to parse that information. Users should be familiar with the way that function handles the non-trivial cases (for example, &quot;192.0.2/24&quot; and &quot;192.0.2.0/24&quot; are not the same thing).</p> <h2>EXIT STATUS</h2>
<p>Filter exit status codes are selected according to <i>sysexits(3).</i></p> <h2>HISTORY</h2>
<p>DKIM is an amalgam of Yahoo!'s <b>DomainKeys</b> proposal, and Cisco's <b>Internet Identified Mail</b> (IIM) proposal.</p> <h2>VERSION</h2>
<p>This man page covers version 2.11.0 of <i>opendkim.</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2008, Sendmail, Inc. and its suppliers. All rights reserved.</p>
<p>Copyright (c) 2009-2013, 2015, The Trusted Domain Project. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><i>opendkim.conf(5), sendmail(8)</i></p>
<p>Sendmail Operations Guide</p>
<p>RFC5321 - Simple Mail Transfer Protocol</p>
<p>RFC5322 - Internet Messages</p>
<p>RFC5451 - Message Header Field for Indicating Message Authentication Status</p>
<p>RFC6008 - Authentication-Results Registration for Differentiating among Cryptographic Results</p>
<p>RFC6376 - DomainKeys Identified Mail</p>
