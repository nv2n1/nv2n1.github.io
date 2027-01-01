---
title: "yaz-ztest(8)"
name: "yaz-ztest"
section: "8"
letter: "y"
url: "/docs/linux/man/8-yaz-ztest/"
description: "yaz-ztest – Z39.50/SRU Test Server"
---

<p>yaz-ztest – Z39.50/SRU Test Server</p> <h2>SYNOPSIS</h2>
<pre><code>application [-install] [-installa] [-remove] [-a file] [-v level] [-l file] [-u uid] [-c config] [-f vconfig] [-C fname] [-t minutes] [-k kilobytes] [-K] [-d daemon] [-w dir] [-p pidfile] [-r kilobytes] [-ziDSTV1] [listener-spec...]</code></pre><h2>DESCRIPTION</h2>
<p><b>yaz-ztest</b> is a Z39.50/SRU test server that uses the YAZ generic front-end server (GFS) API. The server acts as a real Z39.50/SRU server but does not use a database. It returns a random hit count and returns a subset of a few built-in records.</p>
<p>The <i>listener-spec</i> consists of a transport mode followed by a colon, followed by a listener address. The transport mode is either tcp, unix, or ssl.</p>
<p>For TCP and SSL, an address has the form:</p>
 <pre>    hostname | IP-number [ : portnumber ]
   </pre> <p>For UNIX local socket, the address is the filename of the local socket.</p> <h2>OPTIONS</h2>
<p>-a <i>file</i></p>
<p>Specify a file for dumping PDUs (for diagnostic purposes). The special name - (dash) sends output to stderr.</p>
<p>-S</p>
<p>Don't fork or make threads on connection requests. This is good for debugging, but not recommended for real operation: Although the server is asynchronous and non-blocking, it can be nice to keep a software malfunction (okay then, a crash) from affecting all current users.</p>
<p>-1</p>
<p>Like -S but after one session the server exits. This mode is for debugging <i>only</i>.</p>
<p>-T</p>
<p>Operate the server in threaded mode. The server creates a thread for each connection rather than fork a process. Only available on UNIX systems that offer POSIX threads.</p>
<p>-s</p>
<p>Use the SR protocol (obsolete).</p>
<p>-z</p>
<p>Use the Z39.50 protocol (default). This option and -s complement each other. You can use both multiple times on the same command line, between listener-specifications (see below). This way, you can set up the server to listen for connections in both protocols concurrently, on different local ports.</p>
<p>-l <i>file</i></p>
<p>The logfile.</p>
<p>-c <i>config</i></p>
<p>A user option that serves as a specifier for some sort of configuration, usually a filename. The argument to this option is transferred to member configname of the statserv_options_block.</p>
<p>-f <i>vconfig</i></p>
<p>This specifies an XML file that describes one or more YAZ frontend virtual servers.</p>
<p>-C <i>fname</i></p>
<p>Sets SSL certificate file name for server (PEM).</p>
<p>-v <i>level</i></p>
<p>The log level. Use a comma-separated list of members of the set {fatal,debug,warn,log,malloc,all,none}.</p>
<p>-u <i>uid</i></p>
<p>Set user ID. Sets the real UID of the server process to that of the given user. It's useful if you aren't comfortable with having the server run as root, but you need to start it as such to bind a privileged port.</p>
<p>-w <i>dir</i></p>
<p>The server changes to this directory before listening to incoming connections. This option is useful when the server is operating from the inetd daemon (see -i).</p>
<p>-p <i>pidfile</i></p>
<p>Specifies that the server should write its Process ID to the file given by <i>pidfile</i>. A typical location would be /var/run/yaz-ztest.pid.</p>
<p>-i</p>
<p>Use this to make the the server run from the inetd server (UNIX only).</p>
<p>-D</p>
<p>Use this to make the server put itself in the background and run as a daemon. If neither -i nor -D is given, the server starts in the foreground.</p>
<p>-install</p>
<p>Use this to install the server as an NT service (Windows NT/2000/XP only). Control the server by going to the Services in the Control Panel.</p>
<p>-installa</p>
<p>Use this to install the server as an NT service and mark it as &quot;auto-start. Control the server by going to the Services in the Control Panel.</p>
<p>-remove</p>
<p>Use this to remove the server from the NT services (Windows NT/2000/XP only).</p>
<p>-t <i>minutes</i></p>
<p>Idle session timeout, in minutes.</p>
<p>-k <i>size</i></p>
<p>Maximum record size/message size, in kilobytes.</p>
<p>-K</p>
<p>Forces no-keepalive for HTTP sessions. By default GFS will keep sessions alive for HTTP 1.1 sessions (as defined by the standard). Using this option will force GFS to close the connection for each operation.</p>
<p>-r <i>size</i></p>
<p>Maximum size of log file before rotation occurs, in kilobytes. Default size is 1048576 k (=1 GB).</p>
<p>-d <i>daemon</i></p>
<p>Set name of daemon to be used in hosts access file. See <b><a href="/docs/linux/man/5-hosts_access/">hosts_access</a></b>(5) and <b><a href="/docs/linux/man/8-tcpd/">tcpd</a></b>(8).</p>
<p>-m <i>time-format</i></p>
<p>Sets the format of time-stamps in the log-file. Specify a string in the input format to strftime().</p>
<p>-V</p>
<p>Display YAZ version and exit.</p> <h2>TESTING</h2>
<p><b>yaz-ztest</b> normally returns a random hit count between 0 and 24. However, if a query term includes leading digits, then the integer value of that term is used as hit count. This allows testers to return any number of hits. <b>yaz-ztest</b> includes 24 MARC records for testing. Hit counts exceeding 24 will make <b>yaz-ztest</b> return the same record batch over and over. So record at position 1, 25, 49, etc. are equivalent.</p>
<p>For XML, if no element set is given or element has value &quot;marcxml&quot;, MARCXML is returned (each of the 24 dummy records converted from ISO2709 to XML). For element set OP, then OPAC XML is returned.</p>
<p>yaz-ztest may also return predefined XML records (for testing). This is enabled if YAZ_ZTEST_XML_FETCH environment variable is defined. A record is fetched from a file (one record per file). The path for the filename is <i>F</i><i>E</i>.<i>d</i>.xml where <i>F</i> is the YAZ_ZTEST_XML_FETCH value (possibly empty), <i>E</i> is element-set, <i>d</i> is record position (starting from 1).</p>
<p>The following databases are honored by <b>yaz-ztest</b>: Default, slow and db.* (all databases with prefix &quot;db&quot;). Any other database will make <b>yaz-ztest</b> return diagnostic 109: &quot;Database unavailable&quot;.</p>
<p>Options for search may be included in the form or URL get arguments included as part of the Z39.50 database name. The following database options are present: search-delay, present-delay, fetch-delay and seed.</p>
<p>The former, delay type options, specify a fake delay (sleep) that <b>yaz-ztest</b> will perform when searching, presenting, fetching records respectively. The value of the delay may either be a fixed floating point value which specifies the delay in seconds. Alternatively the value may be given as two floating point numbers separated by colon, which will make <b>yaz-ztest</b> perform a random sleep between the first and second number.</p>
<p>The database parameter seed takes an integer as value. This will call srand with this integer to ensure that the random behavior can be re-played.</p>
<p>Suppose we want searches to take between 0.1 and 0.5 seconds and a fetch to take 0.2 second. To access test database Default we'd use: Default?search-delay=0.1:0.5&amp;fetch-delay=0.2.</p> <h2>GFS CONFIGURATION AND VIRTUAL HOSTS</h2>
<p>The Virtual hosts mechanism allows a YAZ front-end server to support multiple back-ends. A back-end is selected on the basis of the TCP/IP binding (port+listening address) and/or the virtual host.</p>
<p>A back-end can be configured to execute in a particular working directory. Or the YAZ front-end may perform CQL to RPN conversion, thus allowing traditional Z39.50 back-ends to be offered as a SRW/SRU service. SRW/SRU Explain information for a particular back-end may also be specified.</p>
<p>For the HTTP protocol, the virtual host is specified in the Host header. For the Z39.50 protocol, the virtual host is specified as in the Initialize Request in the OtherInfo, OID 1.2.840.10003.10.1000.81.1.</p>

<p><br/>
<b>Note</b>
</p><p>Not all Z39.50 clients allow the VHOST information to be set. For those, the selection of the back-end must rely on the TCP/IP information alone (port and address).</p>
 <p>The YAZ front-end server uses XML to describe the back-end configurations. Command-line option -f specifies filename of the XML configuration.</p>
<p>The configuration uses the root element yazgfs. This element includes a list of listen elements, followed by one or more server elements.</p>
<p>The listen describes listener (transport end point), such as TCP/IP, Unix file socket or SSL server. Content for a listener:</p>
<p>CDATA (required)</p>
<p>The CDATA for the listen element holds the listener string, such as tcp:@:210, tcp:server1:2100, etc.</p>
<p>attribute id (optional)</p>
<p>Identifier for this listener. This may be referred to from server sections.</p>

<p><br/>
<b>Note</b>
</p><p>We expect more information to be added for the listen section in a future version, such as CERT file for SSL servers.</p>
 <p>The server describes a server and the parameters for this server type. Content for a server:</p>
<p>attribute id (optional)</p>
<p>Identifier for this server. Currently not used for anything, but it might be for logging purposes.</p>
<p>attribute listenref (optional)</p>
<p>Specifies one or more listeners for this server. Each server ID is separated by a comma. If this attribute is not given, the server is accessible from all listeners. In order for the server to be used for real, however, the virtual host must match if specified in the configuration.</p>
<p>element config (optional)</p>
<p>Specifies the server configuration. This is equivalent to the config specified using command line option -c.</p>
<p>element directory (optional)</p>
<p>Specifies a working directory for this backend server. If specified, the YAZ frontend changes current working directory to this directory whenever a backend of this type is started (backend handler bend_start), stopped (backend handler hand_stop) and initialized (bend_init).</p>
<p>element host (optional)</p>
<p>Specifies the virtual host for this server. If this is specified a client <i>must</i> specify this host string in order to use this backend.</p>
<p>element cql2rpn (optional)</p>
<p>Specifies a filename that includes CQL to RPN conversion for this backend server. See ???. If given, the backend server will only &quot;see&quot; a Type-1/RPN query.</p>
<p>element ccl2rpn (optional)</p>
<p>Specifies a filename that includes CCL to RPN conversion for this backend server. See ???. If given, the backend server will only &quot;see&quot; a Type-1/RPN query.</p>
<p>element stylesheet (optional)</p>
<p>Specifies the stylesheet reference to be part of SRU HTTP responses when the client does not specify one. If none is given, then if the client does not specify one, then no stylesheet reference is part of the SRU HTTP response.</p>
<p>element client_query_charset (optional)</p>
<p>If specified, a conversion from the character set given to UTF-8 is performed by the generic frontend server. It is only executed for Z39.50 search requests (SRU/Solr are assumed to be UTF-8 encoded already).</p>
<p>element docpath (optional)</p>
<p>Specifies a path for local file access using HTTP. All URLs with a leading prefix (/ excluded) that matches the value of docpath are used for file access. For example, if the server is to offer access in directory xsl, the docpath would be xsl and all URLs of the form http://host/xsl will result in a local file access.</p>
<p>element explain (optional)</p>
<p>Specifies SRW/SRU ZeeRex content for this server. Copied verbatim to the client. As things are now, some of the Explain content seem redundant because host information, etc. is also stored elsewhere.</p>
<p>element maximumrecordsize (optional)</p>
<p>Specifies maximum record size/message size, in bytes. This value also serves as the maximum size of <i>incoming</i> packages (for Record Updates etc). It's the same value as that given by the -k option.</p>
<p>element retrievalinfo (optional)</p>
<p>Enables the retrieval facility to support conversions and specifications of record formats/types. See ??? for more information.</p>
<p>The XML below configures a server that accepts connections from two ports, TCP/IP port 9900 and a local UNIX file socket. We name the TCP/IP server public and the other server internal.</p>
 <pre>  
 &lt;yazgfs&gt;
  &lt;listen id=&quot;public&quot;&gt;tcp:@:9900&lt;/listen&gt;
  &lt;listen id=&quot;internal&quot;&gt;unix:/var/tmp/socket&lt;/listen&gt;
  &lt;server id=&quot;server1&quot;&gt;
    &lt;host&gt;server1.mydomain&lt;/host&gt;
    &lt;directory&gt;/var/www/s1&lt;/directory&gt;
    &lt;config&gt;config.cfg&lt;/config&gt;
  &lt;/server&gt;
  &lt;server id=&quot;server2&quot; listenref=&quot;public,internal&quot;&gt;
    &lt;host&gt;server2.mydomain&lt;/host&gt;
    &lt;directory&gt;/var/www/s2&lt;/directory&gt;
    &lt;config&gt;config.cfg&lt;/config&gt;
    &lt;cql2rpn&gt;../etc/pqf.properties&lt;/cql2rpn&gt;
    &lt;explain xmlns=&quot;http://explain.z3950.org/dtd/2.0/&quot;&gt;
      &lt;serverInfo&gt;
        &lt;host&gt;server2.mydomain&lt;/host&gt;
        &lt;port&gt;9900&lt;/port&gt;
        &lt;database&gt;a&lt;/database&gt;
      &lt;/serverInfo&gt;
    &lt;/explain&gt;
  &lt;/server&gt;
  &lt;server id=&quot;server3&quot; listenref=&quot;internal&quot;&gt;
    &lt;directory&gt;/var/www/s3&lt;/directory&gt;
    &lt;config&gt;config.cfg&lt;/config&gt;
  &lt;/server&gt;
 &lt;/yazgfs&gt;
 </pre> <p>There are three configured backend servers. The first two servers, &quot;server1&quot; and &quot;server2&quot;, can be reached by both listener addresses. &quot;server1&quot; is reached by all (two) since no listenref attribute is specified. &quot;server2&quot; is reached by the two listeners specified. In order to distinguish between the two, a virtual host has been specified for each server in the host elements.</p>
<p>For &quot;server2&quot; elements for CQL to RPN conversion is supported and explain information has been added (a short one here to keep the example small).</p>
<p>The third server, &quot;server3&quot; can only be reached via listener &quot;internal&quot;.</p> <h2>FILES</h2>
<p>yaz-&lt;version&gt;/ztest/yaz-ztest.c</p>
<p>yaz-&lt;version&gt;/include/yaz/backend.h</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-yaz/">yaz</a></b>(7) <b>yaz-log</b>(7)</p> <h2>AUTHORS</h2>
<p><b>Index Data</b></p>
