---
title: "pound(8)"
name: "pound"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pound/"
description: "pound – HTTP/HTTPS reverse-proxy and load-balancer"
---

<p>pound – HTTP/HTTPS reverse-proxy and load-balancer</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>pound</b></dt> 
<dd>[<b>-FVcehv</b>] [<b>-W [</b><b>no-]</b><i>FEATURE</i>] [<b>-f </b><i>CONF-FILE</i>] [<b>-p </b><i>PID-FILE</i>]</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>Pound</b> is a reverse-proxy load balancing server. It accepts requests from HTTP/HTTPS clients and distributes them to one or more Web servers (<i>backends</i>). These requests may be passed to backends as plain HTTP or re-encrypted as HTTPS.</p>
<p>If more than one backend server is defined, <b>pound</b> chooses one of them randomly, based on the requested balancing algorithm and backend priorities. By default, <b>pound</b> keeps track of associations between clients and backend servers (sessions).</p> <h2>GENERAL PRINCIPLES</h2>
<p>In general <b>pound</b> needs three types of objects defined in order to function: <i>listeners</i>, <i>services</i> and <i>backends</i>.</p>
<dl> 
<dt><b>Listeners</b></dt> 
<dd>A <i>listener</i> is a definition of how <b>pound</b> receives requests from the clients (browsers). Listeners of two types are supported: regular HTTP listeners and HTTPS listeners. In the simplest case, a listener must define the address and port to listen on, with additional requirements for HTTPS listeners.</dd> 
<dt><b>Services</b></dt> 
<dd>A <i>service</i> routes requests to backends. Services may be defined within a listener or in global scope. When a request is received, <b>pound</b> attempts to match it to each service in turn, starting with the services defined in the listener itself and, if needed, continuing with those defined at the global level. Services may define their own conditions as to which requests they can answer: typically this involves certain URLs (e.g. images only, or a certain path) or specific headers (such as the Host header). A service may also define a <i>session</i> mechanism: if so, future requests from a given client will always be answered by the same <i>backend</i>.</dd> 
<dt><b>Backends</b></dt> 
<dd><i>Backends</i> define where to obtain the content requested. Most often, they refer to &quot;real&quot; web servers and define how to contact them.</dd>
<dd>Several types of backends are defined:</dd></dl> <dl> 
<dt><i>Regular backend</i></dt> 
<dd>Regular backends are the most often used type of backends and the <i>raison d'etre</i> of <b>pound</b>. A regular backend passes received requests to a backend server, waits for it to respond and sends the response back to the requesting client.</dd> 
<dt><i>Emergency backend</i></dt> 
<dd>A special case of regular backend which will be used only if all other regular backends fail to respond.</dd> 
<dt><i>Redirect backend</i></dt> 
<dd>A redirect backend responds to each request with a redirect response. See <b>Redirect</b>, below.</dd> 
<dt><i>ACME backend</i></dt> 
<dd>A special backend designed to handle ACME challenges. Backends of this type are used to handle HTTP-01 authorization when re-issuing <i>LetsEncrypt</i> certificates.</dd>
<dd>See the <b>ACME</b> section below.</dd></dl>
<dl> 
<dt><i>Error backend</i></dt> 
<dd>The error backend creates and returns a predefined HTTP status response.</dd> 
<dt><i>Static file backend</i></dt> 
<dd>This backend responds with a contents of a disk file.</dd>
<dd>Multiple regular or emergency backends may be defined within a service, in which case <b>pound</b> will balance the load between the available backends.</dd> 
 
<dd>Two types of load-balancing strategies are implemented: random balancing (default), and interleaved weighted round-robin balancing.</dd> 
 
<dd>If a regular backend fails to respond, it will be considered &quot;dead&quot;, in which case <b>pound</b> will stop sending requests to it. Dead backends are periodically checked for availability, and once they respond again they are &quot;resurrected&quot; and requests are sent again their way. If no backends are available (none were defined, or all are &quot;dead&quot;), then <b>pound</b> will reply with &quot;503 Service Unavailable&quot;, without checking additional services.</dd> 
 
<dd>Normally, <b>pound</b> communicates with its backends via plain HTTP. It is, however, possible to use HTTPS as well.</dd></dl>
<p>A working <b>pound</b> configuration may define multiple listeners and services. They can be identified either by 0-based ordinal number within the configuration (or, for services, within the listener) or by their symbolic name. Backends are identified by their ordinal number within the service.</p> <h2>REQUEST BALANCING</h2>
<p><i>Load balancing strategy</i> defines algorithm used to distribute incoming requests between multiple regular backends. Each backend is assigned a <i>priority</i> -- a positive number indicating its relative weight among other backends. The share of requests a backend handles can be estimated as:</p> <pre><b>Pi / S(P)</b>,
</pre> <p>where <b>Pi</b> is priority of the backend with index <b>i</b>, and <b>S(P)</b> is sum of all priorities.</p>
<p>Two balancing strategies are implemented:</p>
<dl> 
<dt><b>Weighted Random Balancing</b></dt> 
<dd>This is the default strategy. The backend to use for each request is determined at random taking into account backend priorities, so that backends with numerically greater priorities have proportionally greater chances of being selected than the ones with lesser priorities.</dd> 
<dt><b>Interleaved Weighted Round Robin Balancing</b></dt> 
<dd>This strategy cycles over all active backends, considering each one in its turn. An integer ordinal number is assigned to each round, which is incremented (modulo number of backends) each time a new round is started. A backend is assigned a request only if its priority is greater than the round number.</dd>
<dd>This strategy offers several advantages compared with the previous one. First, it results in a more even distribution of the requests. Secondly, the resulting distribution is predictable.</dd></dl>
<p>Within each <b>Service</b>, multiple backends are grouped in <i>balancer groups</i>. Each such group is assigned a unique integer <i>priority</i>, which defines the order in which the groups are tried. When selecting a backend, a group with the numerically lesser priority is selected and a suitable backend is looked up among backends defined in the group, using one of the balancing strategies discussed above. If no backend can be selected (e.g. all backends are unavailable), next group is tried. The process continues until either a backend is chosen or the list of balancer groups is exhausted.</p>
<p>By default, backends declared using the <b>Backend</b> keyword are assigned to the balancer group 0. These are backends used during normal operation. Backends declared using the <b>Emergency</b> keyword are assigned to the balancer group 65535. These backends form a pull of <i>high availability</i> backends, which will be tried only if all of the normal backends fail.</p>
<p>More backend groups can be added using dynamic backends, discussed below.</p> <h2>WORKER MODEL</h2>
<p>Each incoming connection is assigned to a specific <i>worker</i>, i.e. a thread in the running program. This worker processes all requests that arrive via that connection. The number of running workers is controlled by three configuration parameters. <b>WorkerMinCount</b> defines the minimum number of workers that should always be running (5, by default). Another parameter, <b>WorkerMaxCount</b> sets the upper limit on the number of running workers (it defaults to 128).</p>
<p>At each given moment, a worker can be in one of two states: <i>idle</i> or <i>active</i> (handling a connection). If an incoming connection arrives when all running workers are active, and total number of workers is less than <b>WorkerMaxCount</b>, a new worker is started and the new connection is handed to it. If the number of active workers has already reached maximum, the new connection is added to the <i>connection</i> <i>queue</i>, where it will wait for a worker to become available to process it. If the queue becomes full as well, the program stops accepting new connections until at least one worker becomes available again.</p>
<p>The third parameter, <b>WorkerIdleTimeout</b>, specifies maximum time a thread is allowed to spend in the <i>idle</i> state. If a worker remains idle longer than that and total number of workers is greater than the allotted minimum (<b>WorkerMinCount</b>), the idle worker is terminated.</p>
<p>The capacity of the connection queue is computed so as to accept as many connection requests as is permitted by the current system limit on the open files. It can also be set using the <b>ConnectionQueueSize</b> configuration directive.</p> <h2>OPTIONS</h2>
<p>The following command line options are available:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Check only: <b>pound</b> will exit immediately after parsing the configuration file. This may be used for running a quick syntax check before actually activating a server.</dd> 
<dt><b>-e</b></dt> 
<dd>Log to standard error (standard output for <b>LOG_DEBUG</b> and <b>LOG_INFO</b> severity levels). Both standard streams are set to line buffering mode. This option implies <i>foreground mode</i> (<b>-F</b>) and overrides the <i>LogLevel</i> configuration setting.</dd> 
<dt><b>-F</b></dt> 
<dd>Foreground mode. The program will not detach from the controlling terminal and will remain in foreground after startup. This overrides the <b>Daemon</b> configuration setting. The log stream (syslog facility or stderr) requested in the configuration remains in effect. See also the <b>-e</b> option, above.</dd> 
<dt><b>-f</b> <i>FILE</i></dt> 
<dd>Location of the configuration file (see below for a full description of the format). Default is <i>$sysconfdir/pound.cfg</i>, where <i>$sysconfdir</i> stands for the system configuration directory, as determined at build time. Most often it is either <i>/usr/local/etc</i>, or <i>/etc</i>.</dd> 
<dt><b>-h</b></dt> 
<dd>Print short command line usage summary and exit.</dd> 
<dt><b>-p</b> pid_file</dt> 
<dd>Location of the PID file. <b>Pound</b> will write its own PID into this file. Normally this is used for shell scripts that control starting and stopping of the daemon. See the description of <b>PIDFile</b> statement in the <b>GLOBAL DIRECTIVES</b> section below, for a detailed discussion of this file.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode: during startup, error messages will be sent to stderr (stdout for <b>LOG_DEBUG</b> and <b>LOG_INFO</b> severity levels). If <b>pound</b> was configured to log to syslog, error diagnostics will be duplicated there as well. After startup the configuration settings take effect.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version: <b>pound</b> will exit immediately after printing the current version, licensing terms, and configuration flags.</dd> 
<dt><b>-W [</b><b>no-]</b><i>FEATURE</i></dt> 
<dd>Enable or disable (if prefixed with <b>no-</b>) additional <b>pound</b> features. As of this version, the following <i>FEATURE</i>s are implemented:</dd>
</dl> <dl> 
<dt>[<b>no-</b>]<b>warn-deprecated</b></dt> 
<dd>Warn if any deprecated statements are used in configuration file.</dd> 
<dt>[<b>no-</b>]<b>dns</b></dt> 
<dd>Resolve host names found in configuration file. This is the default. You can disable it if your configuration file refers to backends only by their IP addresses, in order to suppress potentially lengthy network host address lookups.</dd> 
<dt><b>no-include-dir</b></dt> 
<dd>Don't set the include directory to the system configuration directory. This means that each relative filename used in arguments to the directives in the configuration file will be looked up in the current working directory. This feature is useful mainly in testsuite.</dd> 
<dt><b>include-dir=</b><i>DIR</i></dt> 
<dd>Override the default include directory setting. Set it to <i>DIR</i>. See the discussion of the <b>IncludeDir</b> directive in section <b>GLOBAL DIRECTIVES</b>, below.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>Each line in the file is considered a complete configuration directive. Empty lines and comments are ignored. Comments are introduced with a <b>#</b> sign and extend to the end of line on which it appears.</p>
<p>There are three types of directives: <b>global</b> directives (they affect the settings for the entire program instance), <b>listener</b> directives (they define which requests <b>pound</b> will listen for), and <b>service</b> directives (they affect only a specific group of requests).</p>
<p>In general, a directive consists of a <i>keyword</i> and one or more <i>values</i>, separated by any amount of whitespace. Leading and trailing whitespace is ignored. Keywords are case-insensitive. A <i>value</i> can be:</p>
<dl> 
<dt><i>Numeric</i></dt> 
<dd>A decimal number.</dd> 
<dt><i>Boolean</i></dt> 
<dd>The words <b>yes</b>, <b>true</b>, <b>on</b>, or <b>1</b> indicating <i>true</i>, and <b>no</b>, <b>false</b>, <b>off</b>, or <b>0</b> indicating <i>false</i>. All words are case-insensitive.</dd> 
<dt><i>String</i></dt> 
<dd>Any sequence of characters between double-quotes. A backslash is treated as an escape character: if it is followed by a double-quote or another backslash, it is removed and the character after it is read literally. If it is followed by any other character, a warning message is printed.</dd> 
<dt><i>Identifier</i></dt> 
<dd>A sequence of characters starting with an ASCII letter and consisting of letters, digits and underscores.</dd> 
<dt><i>IP address</i></dt> 
<dd>An IPv4 or IPv6 address in numeric form, or a hostname.</dd>
</dl>
<p>Unless specified otherwise, directives may appear in any order.</p> <h2>GLOBAL DIRECTIVES</h2>
<p>Global directives may appear anywhere at the top level within the configuration file, although it is customary for them to be at the start.</p> <h3>Program settings</h3>
<dl> 
<dt><b>Daemon</b> <i>bool</i></dt> 
<dd>Instructs <b>pound</b> to run in the foreground (if <i>false</i>) or as a daemon (if <i>true</i>). By default <b>pound</b> runs as a daemon (i.e. detaches itself from the controlling terminal and continues operating in the background). By setting this directive to <i>false</i> you can force <b>pound</b> to work like a regular process. See also <b>-F</b> and <b>-e</b> options, above.</dd> 
<dt><b>Balancer</b> <b>random</b> | <b>iwrr</b></dt> 
<dd>Defines the load-balancing strategy to use. Possible arguments are: <b>random</b>, to use weighted random balancing algorithm, and <b>iwrr</b>, meaning interleaved weighted round robin balancing. See <b>REQUEST BALANCING</b>, above, for a detailed discussion of these balancing strategies.</dd>
<dd>The <b>Balancer</b> statement in the global scope applies to all <b>Service</b> directives that don't contain <b>Balancer</b> definitions of their own.</dd></dl>
<dl> 
<dt><b>Constant</b> &quot;<i>NAME</i>&quot; [<i>OPTIONS</i>] [&quot;<i>VALUE</i>&quot;]</dt> 
<dd>Defines a <i>configuration constant</i> for use in string expansions and Lua code. <i>NAME</i> gives the name of the constant. Either <i>OPTIONS</i> or <i>VALUE</i> must be given, but not both.</dd>
<dd>If <i>OPTIONS</i> are not given, <i>VALUE</i> supplies the value for the constant. Otherwise, the value is assigned as described in the table below:</dd></dl> <dl> 
<dt><b>-file</b> &quot;<i>FILENAME</i>&quot;</dt> 
<dd>Use contents of the file &quot;<i>FILENAME</i>&quot;. The contents is treated as an opaque binary string. The file is read exactly once, at program startup.</dd> 
<dt><b>-filewatch</b> &quot;<i>FILENAME</i>&quot;</dt> 
<dd>Same as <b>-file</b>, except that <i>FILENAME</i> is monitored for changes during the runtime. Whenever the file changes, it will be re-read, and the constant will be updated, without the need to restart the program.</dd> 
<dt><b>-trim</b></dt> 
<dd>Used with one of the above, instructs <b>pound</b> to treat <i>FILENAME</i> as a plain text file, and remove from its contents all trailing whitespace characters, i.e. horizontal tabulation (ASCII 9), newline (ASCII 10), vertical tabulation (ASCII 11), form feed (ASCII 12), carriage return (ASCII 13), and space (ASCII 32).</dd>
</dl> <dl> 
<dt><b>ConnectionQueueSize</b> &quot;<i>N</i>&quot;</dt> 
<dd>Set the capacity of the incoming connection queue.</dd>
<dd>The default value is computed as a function of <i>WorkerMaxCount</i> and the system limit on open file descriptors. See the description in <b>WORKER MODEL ,</b> and that of the <b>ReserveFD</b> statement, below.</dd></dl>
<dl> 
<dt><b>Control</b> &quot;<i>pathname</i>&quot;</dt> 
<dd>Set the control socket path. See the <b>Control socket</b> section below, for a detailed description of this feature.</dd> 
<dt><b>IgnoreCase</b> <i>bool</i></dt> 
<dd>Ignore letter case when doing regex matching (default: <i>false</i>). This directive sets the default for the following service matching directives: <b>URL</b>, <b>Path</b>, <b>QueryParam</b>, <b>Query</b>, <b>StringMatch</b>, as well as for the <b>DeleteHeader</b> modification directive. Its value can be overridden for specific services.</dd>
<dd>This statement is deprecated and will be removed in future versions. Please, use the <b>-icase</b> option to the service matching directive instead. See the discussion of <i>options</i> in <b>Service Matching Directives</b> section below.</dd></dl>
<dl> 
<dt><b>LineBufferSize</b> <i>N</i></dt> 
<dd>Sets the line buffer size. Line buffer is used when reading request line, backend response status line, and header fields in both requests and responses. Thus, this value limits the maximum length allowed for these parts of HTTP messages. By default, it is set to the internal buffer size (4096 bytes, configurable at compile time using the <b>--with-maxbuf</b> option). It cannot be set to a value less than that default.</dd> 
<dt><b>PIDFile</b> &quot;<i>filename</i>&quot;</dt> 
<dd>Sets the name of the file where to store program PID. It can be overridden by the <b>-p</b> command line option.</dd>
<dd><i>Notice</i> the following:</dd></dl> <dl> 
<dt>1.</dt> 
<dd>When running with a supervisor, this file holds PID of the supervisor process. Otherwise, it holds PID of the main <b>pound</b> process. This means it is always suitable for signalling the program using the traditional <b>kill `cat filename`</b> technique.</dd> 
<dt>2.</dt> 
<dd>Before shutting down, <b>pound</b> removes this file. However, this may not be possible if it switches to privileges of another user after startup (i.e. at least one of <b>User</b> or <b>Group</b> are set in the configuration file) and the file is stored in a directory whose permissions forbid write access for that user.</dd>
</dl> <dl> 
<dt><b>RegexType posix</b> | <b>pcre</b> | <b>perl</b></dt> 
<dd>Sets the type of regular expressions to use in request matching statements. <b>posix</b> selects POSIX extended regular expressions and <b>pcre</b> or <b>perl</b> select Perl-compatible regular expressions. The latter requires compile-time support. The selected regular expression type remains in effect until next <b>RegexType</b> statement or end of the configuration file, whichever occurs first.</dd> 
<dt><b>ReserveFD</b> [<b>-worker</b>] <i>N</i></dt> 
<dd>Reserve <i>N</i> additional file descriptors for the purpose of computing the capacity of the incoming connection queue. If the <b>-worker</b> option is given, increases number of file descriptors per worker thread (default value: 2). Otherwise, increases number of reserved global descriptors (default value: 3).</dd> 
<dt><b>Supervisor</b> <i>bool</i></dt> 
<dd>When running in daemon mode, start a <i>supervisor</i> process first. This process will monitor the subordinate <b>pound</b> process, restarting it if it fails.</dd> 
<dt><b>Threads</b> <i>N</i></dt> 
<dd>This statement, retained for backward compatibility with previous versions of <b>pound</b>, is equivalent to:</dd>
</dl> <pre>WorkerMinCount <i>N</i>
WorkerMaxCount <i>N</i>
</pre> <dl> 
<dt><b>WorkerIdleTimeout</b> <i>SEC</i></dt> 
<dd>Sets idle timeout for a worker thread. Default is 30 seconds. See the section <b>WORKER MODEL</b> above for a detailed discussion.</dd> 
<dt><b>WorkerMinCount</b> <i>N</i></dt> 
<dd>Sets minimum number of worker threads that must always be running. The default is 5. See the section <b>WORKER MODEL</b> above for a detailed discussion.</dd> 
<dt><b>WorkerMaxCount</b> <i>N</i></dt> 
<dd>Sets maximum number of worker threads. The default is 128. See the section <b>WORKER MODEL</b> above for a detailed discussion.</dd> 
<dt><b>WorkerStackSize</b> <i>N</i></dt> 
<dd>Sets worker stack size, in bytes. The default size is 262144.</dd>
</dl> <h3>Privilege selection</h3>
<dl> 
<dt><b>User</b> &quot;<i>user_name</i>&quot;</dt> 
<dd>Specify the user <b>pound</b> will run as (must be defined in the system user database).</dd> 
<dt><b>Group</b> &quot;<i>group_name</i>&quot;</dt> 
<dd>Specify the group <b>pound</b> will run as (must be defined in the system group database).</dd> 
<dt><b>RootJail</b> &quot;<i>directory</i>&quot;</dt> 
<dd>Specify the directory that <b>pound</b> will chroot to at runtime.</dd>
</dl> <h3>SSL engine settings</h3>
<dl> 
<dt><b>SSLEngine</b> &quot;<i>name</i>&quot;</dt> 
<dd>Use an OpenSSL hardware acceleration card called <i>name</i>. Available only if OpenSSL-engine is installed on your system.</dd>
</dl> <h3>Logging</h3>
<dl> 
<dt><b>Anonymise</b></dt> 
<dd>(alternative spelling <b>Anonymize</b> also accepted) Replace the last byte of the client address with 0 for logging purposes. Default: log the client address in full.</dd> 
<dt><b>LogFacility</b> <i>ident</i></dt> 
<dd>Specify the log facility to use. <i>Ident</i> is one of the following: <b>auth</b>, <b>authpriv</b>, <b>cron</b>, <b>daemon</b>, <b>ftp</b>, <b>kern</b>, <b>lpr</b>, <b>mail</b>, <b>news</b>, <b>syslog</b>, <b>user</b>, <b>uucp</b>, <b>local0</b> through <b>local7</b>. The default value is <b>daemon</b>. Using a <b>-</b> (dash) for the facility name causes <b>pound</b> to log to stdout/stderr.</dd> 
<dt><b>LogFormat</b> &quot;<i>name</i>&quot; &quot;<i>format_def</i>&quot;</dt> 
<dd>Define HTTP log format. <i>Name</i> is a string uniquely identifying this format. <i>Format_def</i> is the format string definition. See below, section <b>REQUEST LOGGING</b>, for a detailed description.</dd> 
<dt><b>LogLevel</b> <i>n</i></dt> 
<dd>Specify the logging level using built-in format indices: 0 for no logging, 1 (default) for regular logging, 2 for extended logging (show chosen backend server as well), 3 for Apache-like format (Combined Log Format with Virtual Host), 4 (same as 3 but without the virtual host information) and 5 (same as 3 but with information about the <b>Service</b> and <b>Backend</b> used). This value can be overridden for specific listeners.</dd>
<dd>See below, section <b>REQUEST LOGGING</b>, for a detailed description.</dd></dl>
<dl> 
<dt><b>LogLevel</b> &quot;<i>name</i>&quot;</dt> 
<dd>Select a named format for logging HTTP requests. <i>Name</i> can be either one of five built-in format names (<b>null</b>, <b>regular</b>, <b>extended</b>, <b>vhost_combined</b>, <b>combined</b>, or <b>detailed</b>), corresponding to the numeric indices discussed above, or a format name defined earlier via the <b>LogFormat</b> directive. See section <b>REQUEST LOGGING</b>, for a detailed discussion.</dd> 
<dt><b>LogTag</b> &quot;<i>string</i>&quot;</dt> 
<dd>Sets the string to tag log messages with. This is used when log output goes to syslog. Default is the name with which <b>pound</b> was started.</dd> 
<dt><b>ForwardedHeader</b> <i>name</i></dt> 
<dd>Defines the name of the HTTP header that carries the list of proxies the request has passed through. It is used to report the originator IP address when logging. See the description of <b>%a</b> specifier in <b>REQUEST LOGGING</b>. The default is <b>X-Forwarded-For</b>.</dd> 
<dt><b>TrustedIP</b></dt> 
<dd>Defines a list of <i>trusted proxy</i> IP addresses, which is used to determine the originator IP. See the description of <b>%a</b> specifier in <b>REQUEST LOGGING</b>, for a detailed discussion.</dd>
<dd>This statement is a special form of <b>ACL</b> statement, described below. It can appear as an <i>anonymous ACL</i> (<i>section</i>), <i>file reference</i>, or as an <i>ACL reference</i>. In anonymous ACL form, it is followed by a list of one or more CIDRs each appearing on a separate line. The <b>End</b> keyword terminates the statement, e.g.:</dd></dl> <pre>TrustedIP
  &quot;127.0.0.1/8&quot;
  &quot;10.16.0.0/16&quot;
End
</pre> <dl> 
 
<dd>In file reference form, the statement is:</dd>
</dl> <pre>TrustedIP -file &quot;<i>filename</i>&quot;
</pre><p>or</p><pre>TrustedIP -filewatch &quot;<i>filename</i>&quot;
</pre> <dl> 
 
<dd>and the list of IP addresses is read from file <i>filename</i>. When used with <b>-filewatch</b>, the file will be watched for changes and reloaded when such occur.</dd> 
 
<dd>In ACL reference form, this statement takes single argument, the name of the access control list defined earlier using the <b>ACL</b> statement, e.g.</dd>
</dl> <pre>TrustedIP &quot;proxy_addresses&quot;
</pre> <h3>Timeouts</h3>
<dl> 
<dt><b>Alive</b> <i>n</i></dt> 
<dd>Specify how often <b>pound</b> will check for resurrected backend hosts (default: 30 seconds). In general, it is a good idea to set this as low as possible - it will find resurrected hosts faster. However, if you set it too low it will consume resources - so beware.</dd> 
<dt><b>Client</b> <i>n</i></dt> 
<dd>Specify for how long <b>pound</b> will wait for a client request (default: 10 seconds). After this long has passed without the client sending any data <b>pound</b> will close the connection. Set it higher if your clients time-out on a slow network or over-loaded server, or lower it down if you start getting DOS attacks or run into problems with IE clients. This value can be overridden for specific listeners.</dd> 
<dt><b>ConnTO</b> <i>n</i></dt> 
<dd>How long should <b>pound</b> wait for a connection to the backend (in seconds). Default: the <b>TimeOut</b> value. This value can be overridden for specific backends.</dd> 
<dt><b>Grace</b> <i>n</i></dt> 
<dd>How long should <b>pound</b> continue to answer existing connections after a receiving a INT or HUP signal (default: 30 seconds). The configured listeners are closed immediately. You can bypass this behaviour by stopping <b>pound</b> with a TERM or QUIT signal, in which case the program exits without any delay.</dd> 
<dt><b>TimeOut</b> <i>n</i></dt> 
<dd>How long should <b>pound</b> wait for a response from the backend (in seconds). Default: 15 seconds. This value can be overridden for specific backends.</dd> 
<dt><b>WSTimeOut</b> <i>n</i></dt> 
<dd>How long should <b>pound</b> wait for data from either backend or client in a connection upgraded to a WebSocket (in seconds). Default: 600 seconds. This value can be overridden for specific backends.</dd> 
<dt><b>WatcherTTL </b><i>N</i></dt> 
<dd>If conditions with <b>-filewatch</b> flag are used, and the underlying operating system doesn't provide file system monitoring API (<b>inotify</b> or <b>kqueue</b>), this directive defines the interval between two successive checks of file modification times.</dd>
</dl> <h3>Header manipulation</h3>
<dl> 
<dt><b>CombineHeaders</b> ... <b>End</b></dt> 
<dd>Declare names of the headers that can appear multiple times in a message, and that should be combined into one value. Header names must appear one per line between <b>CombineHeaders</b> and <b>End</b>.</dd>
<dd>See the section <b>MULTI-VALUE HEADERS</b>, for a detailed discussion of this feature.</dd></dl>
<dl> 
<dt><b>HeaderOption</b> <i>opt</i>...</dt> 
<dd>Sets default options for header addition. <i>opt</i> is one of: <b>none</b> to disable additional headers, <b>forwarded</b> to enable adding <b>X-Forwarded-For</b>, <b>X-Forwarded-Proto</b>, and <b>X-Forwarded-Port</b> headers, and <b>ssl</b> to enable passing information about SSL certificates in various <b>X-SSL-*</b> headers. The option may be prefixed with <b>no-</b> in which case it disables the corresponding header group. The default is</dd>
</dl>
<p><b>HeaderOption forwarded ssl</b></p>
<dl> 
 
<dd>This setting can be overridden on a per-listener basis. See the description of <b>HeaderOption</b> directive in <b>HTTP Listener</b> section, and section <b>BUILT-IN HEADERS</b>, for a detailed discussion of various header modification directives and their effect.</dd>
</dl> <h3>File inclusion</h3>
<dl> 
<dt><b>IncludeDir</b> &quot;<i>dir</i>&quot;</dt> 
<dd>Sets the <i>include directory</i>. This is the directory where <i>pound</i> looks for relative file names that appear in other configuration directives (e.g. <i>Include</i>). The default value is the system configuration directory as set at compile time (you can check its value in the output of <b>pound -V</b>). This initial value can be changed in the command line using the <b>-W include-dir=</b><i>name</i> option or reset to the current working directory using the <b>-W no-include-dir</b> option (see the discussion of <b>-W</b> below).</dd>
<dd>The directory set by <b>IncludeDir</b> statement remains in effect until next <b>IncludeDir</b> statement is encountered, or end of input, whichever occurs first.</dd></dl>
<dl> 
<dt><b>Include</b> &quot;<i>file</i>&quot;</dt> 
<dd>Include the file as though it were part of the configuration file. If <i>file</i> is a relative file name, it will be looked in the <i>include</i> <i>directory</i> (see above). If <i>file</i> is a shell globbing pattern (<b><a href="/docs/linux/man/7-glob/">glob</a></b>(7)), all regular files matching that pattern will be included. The list or files will be sorted lexicographically.</dd>
<dd>This directive is allowed both at topmost level and in any subsections of the configuration file.</dd></dl> <h3>Access control lists</h3>
<dl> 
<dt><b>ACL</b> &quot;<i>name</i>&quot;</dt> 
<dd>Define a <i>named access control list</i> (<i>ACL</i>). An ACL is a list of network addresses in CIDR notation, one address per line, terminated with an <b>End</b> directive on a line by itself. E.g.:</dd>
</dl> <pre>ACL &quot;secure&quot;
   &quot;192.0.2.0/26&quot;
   &quot;203.0.113.0/24&quot;
End
</pre> <dl> 
 
<dd>The <b>Include</b> directive is allowed within <b>ACL</b>.</dd> 
 
<dd>Named ACLs can be used in <b>Service</b> definitions to make services available from certain IP addresses only.</dd>
</dl><dl> 
<dt><b>ACL</b> &quot;<i>name</i>&quot; <b>-file</b> &quot;<i>filename</i>&quot;</dt> 
<dd>Same as above, but reads ACL definition from file <i>filename</i>. The name is taken relative to the <b>IncludeDir</b> directory, unless it starts with a slash.</dd>
<dd>The ACL file should contain one CIDR per line. Empty lines and comments are allowed.</dd></dl>
<dl> 
<dt><b>ACL</b> &quot;<i>name</i>&quot; <b>-filewatch</b> &quot;<i>filename</i>&quot;</dt> 
<dd>Same as above, but <i>filename</i> will be watched for changes during the runtime. Once a change is detected, the file will be reloaded and the ACL updated.</dd>
<dd>If possible, this uses OS-specific API (<b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7), on GNU/Linux and <b>kqueue</b>(7) on *BSD systems). On systems that don't provide such an API the file will be checked for changes periodically. The interval between two successive checks is defined by the <b>WatcherTTL</b> setting.</dd></dl> <h3>Detached conditions</h3>
<pre><b>Condition </b>&quot;<i>NAME</i>&quot;
    ...
<b>End</b>
</pre>
<p>Saves away a set of conditional statements for further evaluation. Ellipsis represents a sequence of conditional statements as described in section <i>Service Matching Directives</i>. The detached condition can be used where a normal conditional is allowed, using the following construct:</p>

<pre><b>Eval </b>&quot;<i>NAME</i>&quot;
</pre>
<p>Detached conditions are evaluated at most once. Result of evaluation is cached and used by all subsequent <b>Eval</b> statements that refer to the same <i>NAME</i>.</p> <h3>Control socket</h3>
<p><b>Pound</b> can be instructed to listen for management requests, which will allow you to obtain information about the running instance, change state of configured listeners, services, and backends, etc. These requests may be issued by using the <b><a href="/docs/linux/man/8-poundctl/">poundctl</a></b>(8) utility.</p>
<p>Usually, a UNIX socket is used to communicate with the management interface. It is configured via the <b>Control</b> statement. This statement has two forms. In <i>inline</i> form, it takes a single argument, specifying the name of the UNIX socket file to create and listen on. For example:</p>

<pre>Control &quot;/run/pound.sock&quot;
</pre>
<p>The file will be owned by the user that started <b>pound</b> (normally root) and will have mode 0600.</p>
<p>The block form allows you to specify file mode and, to certain extent, the socket file ownership:</p>

<pre>Control
    Socket &quot;/run/pound.sock&quot;
    Mode 660
    ChangeOwner true
End
</pre>
<p>The substatements are:</p>
<dl> 
<dt><b>Socket <i>filename</i></b></dt> 
<dd>Specifies the name of the socket file to use. This is the only mandatory statement in the block form.</dd> 
<dt><b>Mode <i>octal</i></b></dt> 
<dd>Sets the mode of the socket file.</dd> 
<dt><b>ChangeOwner <i>bool</i></b></dt> 
<dd>This statement takes effect if at least one of <b>User</b> or <b>Group</b> global statements is used. When set to <b>true</b> it will change the owner of the socket file to that specified by those two statements.</dd>
</dl>
<p>It is also possible to have <b>pound</b> listen for management requests on an INET or INET6 address. See description of the <b>Control</b> statement in section <b>Backend definitions</b>, below.</p> <h2>HTTP Listener</h2>
<p>An HTTP listener defines an address and port that <b>pound</b> will listen on for HTTP requests. The listener declaration begins with the keyword <b>ListenHTTP</b> on a separate line. The keyword may be followed by a quoted string supplying listener name. This name is a unique label that identifies the listener.</p>
<p>All configuration directives enclosed between <b>ListenHTTP</b> and <b>End</b> are specific to a single HTTP listener. At the very least you must specify IP address and, optionally, port for each listener. The following directives are available:</p>
<dl> 
<dt><b>Address</b> <i>address</i></dt> 
<dd>The address that <b>pound</b> will listen on. This can be a numeric IP address, or a full pathname of a UNIX socket. If neither this directive nor <b>SocketFrom</b> (see below) is given, <i>::0</i> is assumed.</dd> 
<dt><b>Port</b> <i>port</i></dt> 
<dd>The port number or service name that <b>pound</b> will listen on. If not given, default port number is assumed, i.e. 80, for <b>ListenHTTP</b>, and 443, for <b>ListenHTTPS</b> (see below).</dd> 
<dt><b>SocketFrom</b> &quot;<i>pathname</i>&quot;</dt> 
<dd>Read the socket to listen on from the UNIX socket given as argument. If this parameter is supplied, neither <b>Address</b> nor <b>Port</b> may be used. This directive is intended for testing <b>pound</b>.</dd> 
<dt><b>xHTTP</b> <i>n</i></dt> 
<dd>Defines which HTTP verbs are accepted. The possible values are:</dd>
<dd><b>0</b> (default) accept only standard HTTP requests (GET, POST, HEAD).</dd> 
 
<dd><b>1</b> additionally allow extended HTTP requests (PUT, PATCH, DELETE).</dd> 
 
<dd><b>2</b> additionally allow standard WebDAV verbs (LOCK, UNLOCK, PROPFIND, PROPPATCH, SEARCH, MKCOL, MOVE, COPY, OPTIONS, TRACE, MKACTIVITY, CHECKOUT, MERGE, REPORT).</dd> 
 
<dd><b>3</b> additionally allow MS extensions WebDAV verbs (SUBSCRIBE, UNSUBSCRIBE, NOTIFY, BPROPFIND, BPROPPATCH, POLL, BMOVE, BCOPY, BDELETE, CONNECT).</dd></dl>
<dl> 
<dt><b>Client</b> <i>n</i></dt> 
<dd>Override the global <i>Client</i> time-out value.</dd> 
<dt><b>CheckURL</b> &quot;<i>pattern</i>&quot;</dt> 
<dd>Define a pattern that must be matched by each request sent to this listener. A request that does not match is considered to be illegal. By default <b>pound</b> accepts all requests (i.e. the pattern is &quot;.*&quot;), but you are free to limit it to something more reasonable. Please note that this applies only to the request path - <b>pound</b> will still check that the request is syntactically correct.</dd> 
<dt><b>Constant</b> &quot;<i>NAME</i>&quot; [<i>OPTIONS</i>] [&quot;<i>VALUE</i>&quot;]</dt> 
<dd>Defines a <i>configuration constant</i> for use in string expansions and Lua code. See <b>Constant</b> in section <b>GLOBAL DIRECTIVES</b>, for a detailed discussion of its arguments and their meaning.</dd>
<dd>Per-listener constants augment global ones. If the name of a per-listener constant coincides with the name of a globally defined one, the former overrides the latter for all services defined in that listener.</dd></dl>
<dl> 
<dt><b>ErrorFile</b> <i>NNN</i> &quot;<i>filename</i>&quot;</dt> 
<dd>Read the content to be returned along with the HTTP status code <i>NNN</i> from the file <i>filename</i>. The file will be read exactly once, at the program startup.</dd>
<dd>The file can begin with one or more HTTP headers, separated from the actual body with an empty line (i.e., two newline characters). These headers will be returned along with the response. This can be used, in particular, to change the response content type, which is <b>text/html</b> by default.</dd> 
 
<dd>Allowed values for <i>NNN</i> are: <b>400</b>, <b>401</b>, <b>404</b>, <b>405</b>, <b>413</b>, <b>414</b>, <b>500</b>, <b>501</b>, <b>503</b>.</dd></dl>
<dl> 
<dt><b>Err</b><i>NNN</i> &quot;<i>filename</i>&quot;</dt> 
<dd>This statement is equivalent to</dd>
<dd> <pre>ErrorFile <i>NNN</i> &quot;<i>filename</i>&quot;
    </pre> </dd> 
 
<dd>See above for the allowed values of <i>NNN</i>.</dd> 
 
<dd>This form is provided for compatibility with previous versions of the program. It will be removed in future releases.</dd></dl>
<dl> 
<dt><b>RewriteErrors</b> <i>bool</i></dt> 
<dd>If <i>bool</i> is <b>true</b>, this enables backend error response rewriting, i.e. replacing the content of error responses returned by a regular backend with a custom error text defined by the <b>ErrorFile</b> statement. See <b>ERROR RESPONSE REWRITING</b>, for a detailed discussion of this feature.</dd>
<dd>The same statement can also appear in <b>Service</b> block, in which case it overrides the settings of the listener.</dd></dl>
<dl> 
<dt><b>LineBufferSize</b> <i>N</i></dt> 
<dd>Sets the line buffer size. Line buffer is used when reading request line, backend response status line, and header fields in both requests and responses. The default is inherited from the global setting.</dd> 
<dt><b>MaxRequest</b> <i>n</i></dt> 
<dd>Maximum allowed size of incoming request. All requests will be limited to these many bytes. If a request contains more data than allowed, an error 413 is returned. Default: unlimited.</dd> 
<dt><b>MaxURI</b> <i>n</i></dt> 
<dd>Maximum allowed length of an URI. If the URI of a request is longer than <i>n</i> bytes, an error 414 is returned. Default: unlimited.</dd> 
<dt><b>RewriteLocation</b> 0|1|2</dt> 
<dd>If set to 1, force <b>pound</b> to change the <b>Location:</b> and <b>Content-location:</b> headers in responses. If they point to the backend itself or to the listener (but with the wrong protocol), the response will be changed to show the virtual host in the request. Default: 1 (active). If the value is set to 2, only the backend address is compared; this is useful for redirecting a request to an HTTPS listener on the same server as the HTTP listener.</dd> 
<dt><b>RewriteDestination</b> <i>bool</i></dt> 
<dd>If set to <i>true</i>, force <b>pound</b> to change the <b>Destination:</b> header in requests. The header is changed to point to the backend itself with the correct protocol. Default: <i>false</i>.</dd> 
<dt><b>LogLevel</b> <i>n</i></dt> 
<dd>Log HTTP requests using built-in format <i>n</i>. This statement configures logging specific for this listener, overriding the global <b>LogLevel</b> setting. See <b>REQUEST LOGGING</b>, for a detailed discussion.</dd> 
<dt><b>LogLevel</b> &quot;<i>name</i>&quot;</dt> 
<dd>Select a named format for logging HTTP requests. <i>Name</i> can be either one of five built-in format names (<b>null</b>, <b>regular</b>, <b>extended</b>, <b>vhost_combined</b>, <b>combined</b>, or <b>detailed</b>), or a format name defined earlier via the <b>LogFormat</b> directive.</dd>
<dd>This statement configures logging specific for this listener, overriding the global <b>LogLevel</b> setting. See section <b>REQUEST LOGGING</b>, for a detailed discussion.</dd></dl>
<dl> 
<dt><b>ForwardedHeader</b> <i>name</i></dt> 
<dd>Defines the name of the HTTP header that carries the list of proxies the request has passed through. It is used to report the originator IP address when logging. See the description of <b>%a</b> specifier in <b>REQUEST LOGGING</b>. This statement overrides the <b>ForwardedHeader</b> directive from the global scope.</dd>
<dd>The default is <b>X-Forwarded-For</b>.</dd></dl>
<dl> 
<dt><b>TrustedIP</b></dt> 
<dd>Defines a list of <i>trusted proxy</i> IP addresses, which is used to determine the originator IP. See the description of <b>%a</b> specifier in <b>REQUEST LOGGING</b>, for a detailed discussion.</dd>
<dd>This statement overrides the <b>TrustedIP</b> directive from the global scope.</dd></dl>
<dl> 
<dt><b>Service</b> [ &quot;<i>name</i>&quot; ]</dt> 
<dd>This defines a private service (see below for service definition syntax). This service will be used only by this listener. Optional <i>name</i> supplies the label, that can be used in <b><a href="/docs/linux/man/8-poundctl/">poundctl</a></b>(8) requests to identify the service. This label must be unique among all services within the enclosing listener, or, for global services, within the configuration.</dd> 
<dt><b>ACME</b> &quot;<i>directory</i>&quot;</dt> 
<dd>Serve ACME challenge requests from the given <i>directory</i>. See section <b>ACME</b> below.</dd> 
<dt><b>HeaderOption</b> <i>opt</i>...</dt> 
<dd>Modifies global header addition options for this listener. Global options are set by the <b>HeaderOption</b> directive in the global scope and default to <b>forwarded ssl</b>. <i>opt</i> is one of:</dd>
</dl> <dl> 
<dt><b>all</b></dt> 
<dd>Enable all additional headers.</dd> 
<dt><b>none</b></dt> 
<dd>Disable all additional headers.</dd> 
<dt><b>forwarded</b></dt> 
<dd>Enable adding <b>X-Forwarded-For</b>, <b>X-Forwarded-Proto</b>, and <b>X-Forwarded-Port</b> headers.</dd> 
<dt><b>ssl</b></dt> 
<dd>Enable passing information about SSL certificates in various <b>X-SSL-*</b> headers.</dd>
<dd>Each option except <b>none</b> can be prefixed with <b>no-</b> to revert its meaning.</dd> 
 
<dd>For example, to disable adding the <b>X-SSL-*</b> headers for a listener, one would use:</dd></dl>
<p><b>HeaderOption no-ssl</b></p>
<dl> 
 
<dd>See the description of <b>HeaderOption</b> directive in <b>GLOBAL</b> <b>DIRECTIVES</b> section, and section <b>BUILT-IN HEADERS</b>, for a detailed discussion of various header modification directives and their effect.</dd>
</dl> <h3>String expansion</h3>
<p>Some of the statements described below take as their arguments string values that undergo several <i>expansions</i> before use. These expansions are as follows:</p>
<dl> 
<dt><b>Backreference expansion</b></dt> 
<dd>Backreference is a construct that refers to a <i>parenthesized</i> <i>group</i> within a regular expression matched by one of service matching directives (see the section <b>Service Matching Directives</b>, below). During backreference expansion, each occurrence of such construct in a string is replaced with the actual value of that parenthesized group.</dd>
<dd>Syntactically a backreference can take two forms. The construct <b>$</b><i>N</i> (where <i>N</i> is a decimal number) refers to <i>N</i>th parenthesized subexpression of the most recently matched statement, and <b>$</b><i>N</i><b>(</b><i>M</i><b>)</b> refers to <i>N</i>th parenthesized subexpression of <i>M</i>th recently matched statement. Numbering of subexpressions starts at 1 (<b>$0</b> refers to the entire matching string). Numbering of matched statements starts at 0.</dd> 
 
<dd>Conditional statements can also be tagged using the <b>-tag</b><i> T </i> option. When referring to a subexpression in such a statement, the form <b>$</b><i>N</i><b>(</b><i>T</i><b>)</b> can be used.</dd> 
 
<dd>For example, given the following statements</dd> 
 
<dd> <pre>Host -tag &quot;host&quot; -re &quot;www\.(.+)&quot;
Header -tag &quot;type&quot; -re -icase &quot;^Content-Type: *(.*)&quot;
Path -tag &quot;dir&quot; &quot;^/static(/.*)?&quot;
    </pre> </dd> 
 
<dd><b>$1</b> or <b>$1(dir)</b> refers to the subgroup of <b>Path</b>, <b>$1(1)</b> or <b>$1(type)</b> - to that of <b>Header</b>, and <b>$1(2)</b> or <b>$1(host)</b> - to that of <b>Host</b>.</dd> 
 
<dd>Curly braces may be used to avoid incorrectly parsing text fragment that follows the reference as being its part. This is useful if the reference is immediately followed by a decimal digit or opening parenthesis, as in: <b>&quot;${1}(text)&quot;</b>.</dd> 
 
<dd>To insert a literal dollar or percent sign in <i>url</i>, use <b>$$</b> or <b>$%</b>, correspondingly.</dd></dl>
<dl> 
<dt><b>Request accessor interpretation</b></dt> 
<dd>Request accessor is <b>%[</b><i>name</i><b>]</b>, where <i>name</i> denotes a part of the incoming request to access. Accessors are interpreted and replaced with the corresponding part of the request. Some accessors take an argument, which is specified after accessor name and is separated from it by one or more whitespace characters.</dd>
<dd>The following accessors are defined:</dd></dl> <dl> 
<dt><b>const </b><i>NAME</i> [<i>ENCODE</i>]</dt> 
<dd>Configuration constant <i>NAME</i> (see <b>Constant</b> in the section <b>GLOBAL DIRECTIVES</b>, above). Optional <i>ENCODE</i> defines the encoding in which to represent it. Its possible values are:</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>Don't encode it. This is the default if no <i>ENCODE</i> argument is specified.</dd> 
<dt><b>url</b></dt> 
<dd>Encode the value using percent-encoding (RFC 3986).</dd> 
<dt><b>base64</b></dt> 
<dd>Encode the value using <b>BASE64</b> encoding (RFC 3548).</dd>
</dl> <dl> 
<dt><b>url</b></dt> 
<dd>Request URL.</dd> 
<dt><b>path</b></dt> 
<dd>Request path.</dd> 
<dt><b>query</b></dt> 
<dd>Query part.</dd> 
<dt><b>param </b><i>NAME</i></dt> 
<dd>The value of the query parameter <i>NAME</i>.</dd> 
<dt><b>header </b><i>NAME</i></dt> 
<dd>The value of HTTP header <i>NAME</i>.</dd> 
<dt><b>host</b></dt> 
<dd>Hostname part of the <b>Host</b> header. If the latter does not include port number, it is equivalent to <b>%[header</b> <b>host]</b>.</dd> 
<dt><b>port</b></dt> 
<dd>If the value of the <b>Host</b> header includes port number, <b>%[port]</b> evaluates to port number with the leading colon character. Otherwise, it evaluates to empty string.</dd> 
<dt><b>remoteip</b><i> FWD</i></dt> 
<dd>Expands to the request originator IP address. If <i>FWD</i> is 0, expands to its real IP, otherwise expands to the IP determined from the <b>X-Forwarded-For</b> (or similar) header.</dd> 
<dt><b>user</b></dt> 
<dd>If the request bears the <b>Authorization: Basic</b> header, expands to the user name extracted from its value. Otherwise, its expansion is empty.</dd>
</dl> <h3>Modification directives</h3>
<p>The following directives modify the incoming request prior to passing it to the selected service. These are discussed in detail in section <b>REQUEST MODIFICATION</b>, below.</p>
<dl> 
<dt><b>DeleteHeader</b> [<i>options</i>] &quot;<i>pattern</i>&quot;</dt> 
<dd>Remove certain headers from the incoming requests. All occurrences of the matching header will be removed. <i>Options</i> define how to match <i>pattern</i>:</dd>
</dl> <dl> 
<dt><b>-beg</b></dt> 
<dd>Exact match at the beginning of header (prefix match).</dd> 
<dt><b>-case</b></dt> 
<dd>Case-sensitive comparison.</dd> 
<dt><b>-contain</b></dt> 
<dd>Match substring of the header.</dd> 
<dt><b>-end</b></dt> 
<dd>Exact match at the end of string (suffix match).</dd> 
<dt><b>-exact</b></dt> 
<dd>Exact string match.</dd> 
<dt><b>-icase</b></dt> 
<dd>Case-insensitive comparison.</dd> 
<dt><b>-pcre</b> or <b>-perl</b></dt> 
<dd>Use Perl-compatible regular expression (requires compilation-time support).</dd> 
<dt><b>-posix</b></dt> 
<dd>Use POSIX extended regular expression.</dd> 
<dt><b>-re</b></dt> 
<dd>Use regular expression matching, as set by the <b>RegexType</b> statement.</dd>
<dd>The default is <b>-re</b>, that is <i>pattern</i> is treated as a regular expression as defined by the <b>RegexType</b> statement.</dd></dl>
<dl> 
<dt><b>SetHeader</b> &quot;<i>header</i><b>: </b><i>value</i>&quot;</dt> 
<dd>Adds header to the request passed to the backend server. Argument undergoes string expansion as described above. The expanded value must be a valid header line.</dd> 
<dt><b>SetURL</b> &quot;<i>value</i>&quot;</dt> 
<dd>Sets the URL part of the request. Argument is subject to string expansion.</dd> 
<dt><b>SetPath</b> [<b>-encode</b>] &quot;<i>value</i>&quot;</dt> 
<dd>Sets the path part of the request. Argument is subject to string expansion, and, if <b>-encode</b> is given, percent-encoding.</dd> 
<dt><b>SetQuery</b> &quot;<i>value</i>&quot;</dt> 
<dd>Sets the query part of the request. Argument is subject to string expansion.</dd> 
<dt><b>SetQueryParam</b> &quot;<i>name</i>&quot; [<b>-encode</b>] &quot;<i>value</i>&quot;</dt> 
<dd>Modifies the query. Sets the query parameter <i>name</i> to <i>value</i>. The <i>value</i> argument is subject to string expansion, and, if <b>-encode</b> is given, percent-encoding.</dd> 
<dt><b>Rewrite</b> [<b>request</b>|<b>response</b>] ... [ <b>Else</b> ... ] <b>End</b></dt> 
<dd>Conditionally modify request or response depending on whether it matches certain conditions. If the argument is omitted, <b>request</b> is assumed.</dd>
<dd>Request modification is described in detail in section <b>REQUEST MODIFICATION DIRECTIVES</b>.</dd> 
 
<dd>Response modification is covered by section <b>RESPONSE MODIFICATION</b>.</dd></dl> <h3>Compatibility directives</h3>
<p>The following directives are retained for compatibility with previous versions of <b>pound</b>. They will be removed in future releases.</p>
<dl> 
<dt><b>HeaderAdd</b> &quot;<i>header</i><b>: </b><i>value</i>&quot;</dt> 
<dd>Same as <b>SetHeader</b>.</dd> 
<dt><b>AddHeader</b> &quot;<i>header</i><b>: </b><i>value</i>&quot;</dt> 
<dd>Same as <b>SetHeader</b>.</dd> 
<dt><b>HeaderRemove</b> &quot;<i>pattern</i>&quot;</dt> 
<dd>Same as <b>DeleteHeader</b>.</dd> 
<dt><b>HeadRemove</b> &quot;<i>pattern</i>&quot;</dt> 
<dd>Same as <b>DeleteHeader</b>.</dd>
</dl> <h2>HTTPS Listener</h2>
<p>HTTPS listener defines an address and port that <b>pound</b> will listen on for HTTPS requests. The listener declaration begins with the keyword <b>ListenHTTPS</b> on a separate line. The keyword may be followed by a quoted string supplying listener name. This name is a unique label that identifies the listener.</p>
<p>All configuration directives enclosed between <b>ListenHTTPS</b> and <b>End</b> are specific to a single HTTPS listener. At the very least you must specify an address, optionally a port, and a server certificate for each listener. All directives defined for HTTP listeners are applicable to HTTPS listeners as well. The following additional directives are also available:</p>
<dl> 
<dt><b>Cert</b> &quot;<i>filename</i>&quot;</dt> 
<dd>Specify the server certificate. <i>Filename</i> is either a <i>certificate file</i> name, or the name of a directory containing certificate files.</dd>
<dd><i>Certificate file</i> is a file containing the certificate, possibly a certificate chain and the signature for this server, in that order.</dd> 
 
<dd>This directive is <b>mandatory</b> for HTTPS listeners.</dd> 
 
<dd>Please note that multiple <b>Cert</b> directives are allowed if your OpenSSL version supports SNI. In such cases, the first directive is the default certificate, with additional certificates used if the client requests them.</dd> 
 
<dd>The ordering of the directives is important: the first certificate where the CN matches the client request will be used, so put your directives in the most-specific-to-least specific order (i.e. wildcard certificates <b>after</b> host-specific certificates).</dd> 
 
<dd><b>Cert</b> directives <b>must</b> precede all other SSL-specific directives.</dd></dl>
<dl> 
<dt><b>ClientCert</b> 0|1|2|3 <i>depth</i></dt> 
<dd>Ask for the client's HTTPS certificate: 0 - don't ask (default), 1 - ask, 2 - ask and fail if no certificate was presented, 3 - ask but do not verify. <i>Depth</i> is the depth of verification for a client certificate (up to 9). The default depth limit is 9, allowing for the peer certificate and additional 9 CA certificates that must be verified.</dd> 
<dt><b>Disable</b> SSLv2|SSLv3|TLSv1|TLSv1_1|TLSv1_2</dt> 
<dd>Disable the protocol <b>and all lower protocols as well</b>. This is due to a limitation in OpenSSL, which does not support disabling a single protocol. For example, <b>Disable TLSv1</b> would disable SSLv2, SSLv3 and TLSv1, thus allowing only TLSv1_1 and TLSv1_2.</dd> 
<dt><b>Ciphers</b> [<i>typeopt</i>] &quot;<i>ciphers</i>&quot; ...</dt> 
<dd>Defines the list of ciphers (for TLSv2 and below) or ciphersuites (for TLSv3) that will be accepted by the SSL connection. The <i>typeopt</i> option defines how to interpret the <i>ciphers</i> argument that follows it:</dd>
</dl> <dl> 
<dt><b>-cipherlist</b></dt> 
<dd>Sets the list of ciphers that affects only TLSv2 and prior protocols. This is the default.</dd> 
<dt><b>-ciphersuites</b></dt> 
<dd>Sets the list of TLSv3 ciphersuites. It will be combined with any TLSv1.2 and below cipher lists that may have been configured.</dd>
<dd>Refer to <b>ciphers</b>(1), for a discussion of the <i>ciphers</i> argument.</dd></dl>
<dl> 
<dt><b>SSLHonorCipherOrder</b> <i>bool</i></dt> 
<dd>If set to <i>true</i>, the server will broadcast a preference to use ciphers in the order supplied in the <b>Ciphers</b> directive. If the value is <i>false</i>, the server will accept any cipher from the <b>Ciphers</b> list. Default value is <i>false</i>.</dd> 
<dt><b>SSLAllowClientRenegotiation</b> 0|1|2</dt> 
<dd>If this value is 0, client initiated renegotiation will be disabled. This will mitigate DoS exploits based on client renegotiation, regardless of the patch status of clients and servers related to &quot;Secure renegotiation&quot;. If the value is 1, secure renegotiation is supported. If the value is 2, insecure renegotiation is supported, with unpatched clients. <b>This can lead to a DoS and a Man in the</b> <b>Middle attack!</b> The default value is 0.</dd> 
<dt><b>CAlist</b> &quot;<i>filename</i>&quot;</dt> 
<dd>Set the list of &quot;trusted&quot; CA's for this server. The <i>filename</i> is the name of a file containing a sequence of CA certificates (PEM format). The names of the defined CA certificates will be sent to the client on connection.</dd> 
<dt><b>VerifyList</b> &quot;<i>filename</i>&quot;</dt> 
<dd>Set the CA (Certificate Authority). The <i>filename</i> is a file that contains the CA root certificates (in PEM format).</dd>
<dd><i>Please note</i>: there is an important difference between the CAlist and the VerifyList. The CAlist tells the client (browser) which client certificates it should send. The VerifyList defines which CAs are actually used for the verification of the returned certificate.</dd></dl>
<dl> 
<dt><b>CRLlist</b> &quot;<i>filename</i>&quot;</dt> 
<dd>Set the CRL (Certificate Revocation List) file. The <i>filename</i> is a file that contains the CRLs (in PEM format).</dd> 
<dt><b>NoHTTPS11</b> 0|1|2</dt> 
<dd>Behave like an HTTP/1.0 server for HTTPS clients. If this value is 0, disable the check. If the value is 1, do not allow multiple requests on SSL connections. If the value is 2 (default), disable multiple requests on SSL connections only for clients whose <b>User-Agent</b> header contains substring <b>MSIE</b>. This may be required as a work-around for a bug in certain versions of IE.</dd>
</dl> <h2>Tunnel</h2>
<p>Tunnel is a special listener that defines a transparent, protocol-agnostic communication channel between two sockets. Anything sent to one end of the tunnel appears at its other end and vice-versa.</p>
<p>Tunnels can be thought of as a software equivalent of port forwarding.</p>
<p>Syntactically a tunnel is declared using the following construct:</p>

<pre><b>Tunnel</b> [ &quot;<i>ID</i>&quot; ]
    <b>Address </b><i>IPADDR</i>
    <b>Port </b><i>PORT</i>
    <b>Backend</b>
        <b>Address </b><i>IPADDR</i>
        <b>Port </b><i>PORT</i>
    <b>End</b>
<b>End</b>
</pre> <h2>Service</h2>
<p>A service is a definition of which backend servers <b>pound</b> will use to reply to incoming requests. A service may be defined as part of a listener (in which case it will be used only by that listener), or globally (which makes it available to all listeners). <b>Pound</b> selects a listener based on user-supplied conditions that analyze the incoming request URL and/or headers. It will always scan listener-specific services first. If none matches, it will try the global ones. Services are tried in the same order as they are defined in configuration.</p>
<p>All configuration directives enclosed between <b>Service</b> and <b>End</b> are specific to a single service. They can be subdivided into two categories: <i>service matching directives</i> and <i>backend</i> <i>definitions</i>.</p> <h3>Service Matching Directives</h3>
<p>These directives determine whether a particular request should be handled by this service. When a request arrives, each service is considered in turn (first services defined within the listener that received the request, then the ones defined in global scope). The first service that matches the request will be used. If no service matches, a 503 &quot;Service unavailable&quot; error is returned.</p>
<p>Unless explicitly stated in the configuration file, all matching directives are joined by a boolean <b>AND</b>.</p>
<p>A service with no matching directives always matches.</p>
<dl> 
<dt><b>ACL</b> [<b>-forwarded</b>] &quot;<i>name</i>&quot;</dt> 
<dd>Match the source IP address against the named ACL. The ACL must have been defined earlier (see the <b>ACL</b> statement in <b>GLOBAL DIRECTIVES</b> section above). If the originating IP doesn't match any CIDR from the list, then this service will be skipped and next one tried.</dd>
<dd>The <b>-forwarded</b> keyword, if present, instructs the program to deduce originator IP from the <b>X-Forwarded-For</b> header, instead of using the actual source IP address. See the description of <b>%a</b> specifier in <b>REQUEST LOGGING</b>, for a detailed discussion of how the IP is determined.</dd></dl>
<dl> 
<dt><b>ACL</b> [<b>-forwarded</b>]</dt> 
<dd>This statement defines an unnamed ACL to match the source IP against. See above for the meaning of the optional argument. This line must be followed by one or more lines defining CIDRs, as described in the <b>GLOBAL DIRECTIVES</b> section above. The ACL definition is finished with a <b>End</b> keyword on a line by itself.</dd>
<dd>Semantically it is equivalent to the named ACL reference described above.</dd></dl>
<dl> 
<dt><b>ACL</b> [<b>-forwarded</b>] <b>-file</b> &quot;<i>filename</i>&quot;</dt> 
<dd>Same as above, but reads ACL definition from file <i>filename</i>. The name is taken relative to the <b>IncludeDir</b> directory, unless it starts with a slash.</dd>
<dd>The ACL file should contain one CIDR per line. CIDRs need not be quoted. Empty lines and comments are allowed.</dd> 
 
<dd>The <b>-forwarded</b> optional keyword has the same meaning as described above.</dd></dl>
<dl> 
<dt><b>ACL</b> [<b>-forwarded</b>] <b>-filewatch</b> &quot;<i>filename</i>&quot;</dt> 
<dd>Same as above, but <i>filename</i> will be watched for changes during the runtime. Once a change is detected, the file will be reloaded and the ACL updated.</dd>
<dd>If possible, this uses OS-specific filesystem monitoring API (<b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7), on GNU/Linux and <b>kqueue</b>(7) on *BSD systems). On systems that don't provide such API, the file will be checked for changes periodically, in intervals defined by the <b>WatcherTTL</b> setting.</dd></dl>
<dl> 
<dt><b>BasicAuth</b> [<i>option</i>] &quot;<i>filename</i>&quot;</dt> 
<dd>Evaluates to true if the incoming request passes basic authorization as described in RFC 7617. <i>filename</i> is the name of a plain text file containing usernames and passwords, created with <b><a href="/docs/linux/man/1-htpasswd/">htpasswd</a></b>(1) or similar utility. Unless it starts with a slash, it is taken relative to the <b>IncludeDir</b> directory. The file is read at startup and cached in memory, so that authorizations normally don't result in disk operations. <b>Pound</b> will monitor the file using the same mechanism as for <b>ACL -filewatch</b> (see above), and reload it when it changes.</dd>
<dd>See the section entitled <b>BASIC AUTHENTICATION</b>, for a detailed discussion.</dd> 
 
<dd>For consistency with other conditions, <b>BasicAuth</b> accepts an option: <b>-file</b> or <b>-filewatch</b>. The latter is the default and normally need not be specified explicitly. The former can be used to disable file change monitoring.</dd></dl>
<dl> 
<dt><b>ClientCert </b>&quot;<i>filename</i>&quot;</dt> 
<dd>Evaluates to <i>true</i> if the client presented the certificate matching that from the file <i>filename</i> (PEM format).</dd>
<dd>This conditional cannot be used in standalone services (i.e. services that are defined in global scope), or if the <b>ListenHTTPS</b> section that hosts the service has the <b>ClientCert</b> statement on its own.</dd></dl>
<dl> 
<dt><b>ContentCapture</b> <i>SIZE</i></dt> 
<dd>Enables capturing of the incoming request content. If the content length is less than or equal to <i>SIZE</i>, the content is captured and stored away while sending it over to the backend. The saved value is made available to Lua procedures (invoked by <b>LuaMatch</b>, <b>LuaModify</b>, and <b>LuaBackend)</b> via the variable <b>http.req.body</b>.</dd> 
<dt><b>Eval</b> &quot;<i>NAME</i>&quot;</dt> 
<dd>Evaluate detached condition <i>NAME</i>. The condition should be defined using a <b>Condition</b> statement preceding this one (see above, section <b>GLOBAL DIRECTIVES</b>). If multiple <b>Eval</b> statements refer to the same <i>NAME</i>, the condition is evaluated once, and the result is reused by subsequent statements.</dd> 
<dt><b>Header</b> [<i>options</i>] &quot;<i>pattern</i>&quot;</dt> 
<dd>The request must contain at least one header matching the given <i>pattern</i>. By default, <i>pattern</i> is treated as a case-insensitive extended regular expression. This can be changed by <i>options</i>, described below.</dd> 
<dt><b>Header</b> &quot;<i>Name</i>&quot; [<i>options</i>] &quot;<i>pattern</i>&quot;</dt> 
<dd>Alternative form of the <b>Header</b> statement. In this form, <i>pattern</i> is matched against the value of each header having the supplied <i>Name</i>. For example:</dd>
</dl> <pre>Header &quot;Content-Type&quot; -beg &quot;text/&quot;
</pre> <dl> 
<dt><b>Host</b> [<i>options</i>] &quot;<i>hostname</i>&quot;</dt> 
<dd>The request must contain a <b>Host</b> header whose value matches <i>hostname</i>. In the absence of <i>options</i>, case-insensitive exact match is assumed, i.e. this construct is equivalent to</dd>
<dd><b>Header &quot;Host&quot; -exact &quot;</b><i>hostname</i><b>&quot;</b></dd> 
 
<dd>See below for the discussion of <i>options</i> and their effect on matching.</dd> 
 
<dd>This statement is provided to facilitate handling of <i>virtual</i> <i>hosts</i>. See the <b>EXAMPLES</b> section.</dd></dl>
<dl> 
<dt><b>Method</b> [<i>options</i>] &quot;<i>pattern</i>&quot;</dt> 
<dd>Match the request method.</dd> 
<dt><b>Path</b> [<i>options</i>] &quot;<i>pattern</i>&quot;</dt> 
<dd>Match the path part of the incoming request.</dd> 
<dt><b>Query</b> [<i>options</i>] &quot;<i>pattern</i>&quot;</dt> 
<dd>Match the query part of the incoming request. The argument must be properly percent-encoded, if it contains whitespace or other non-printable characters.</dd> 
<dt><b>QueryParam</b> &quot;<i>name</i>&quot; [<i>options</i>] &quot;<i>pattern</i>&quot;</dt> 
<dd>Match the value of the query parameter <i>name</i>.</dd> 
<dt><b>StringMatch</b> &quot;<i>string</i>&quot; [<i>options</i>] &quot;<i>pattern</i>&quot;</dt> 
<dd>Expand <i>string</i> as described in <b>String expansion</b> (see below) and match the resulting value against <i>pattern</i>.</dd> 
<dt><b>TBF</b> &quot;<i>key</i>&quot; <i>rate</i> <i>burst</i></dt> 
<dd>Defines a <i>token bucket filter</i> for that service. See below, the section entitled <b>REQUEST RATE</b>, for a discussion. Arguments are:</dd>
</dl> <dl> 
<dt><i>key</i></dt> 
<dd>A string identifying the bucket to use. It is subject to string expansion (see the subsection <b>String expansion</b>, above).</dd> 
<dt><i>rate</i></dt> 
<dd>Allowed request rate, requests per second. Fractional rates are allowed as well: <b>1/2</b> (one request each two seconds)<b>,</b> <b>3/500ms</b> (three requests each 500 milliseconds)<b>,</b> etc.</dd> 
<dt><i>burst</i></dt> 
<dd>Burst size, i.e. maximum number of tokens the bucket can contain.</dd>
<dd>The <b>TBF</b> conditional evaluates to <i>true</i> if the request conforms to the defined rate policy, and <i>false</i> otherwise.</dd></dl>
<dl> 
<dt><b>URL</b> [<i>options</i>] &quot;<i>pattern</i>&quot;</dt> 
<dd>Match the URL of the incoming request. By default, <i>pattern</i> is treated as case-sensitive extended regular expression. This can be changed by <i>options</i>, described below.</dd>
</dl>
<p>The <i>options</i> argument in the above directives can be used to select the comparison method. It consists of zero or more option flags from the following list:</p>
<dl> 
<dt><b>-beg</b></dt> 
<dd>Exact match at the beginning of string (prefix match).</dd> 
<dt><b>-case</b></dt> 
<dd>Case-sensitive comparison.</dd> 
<dt><b>-contain</b></dt> 
<dd>Match substring.</dd> 
<dt><b>-end</b></dt> 
<dd>Exact match at the end of string (suffix match).</dd> 
<dt><b>-exact</b></dt> 
<dd>Exact string match.</dd> 
<dt><b>-file</b></dt> 
<dd>Treat <i>pattern</i> as the name of a file to read patterns from. If the name is relative, it will be looked up in the <i>include</i> <i>directory</i> (see the discussion of the <b>IncludeDir</b> directory above). Patterns are read from the file line by line. Leading and trailing whitespace is removed. Empty lines and comments (lines starting with <b>#</b>) are ignored.</dd> 
<dt><b>-filewatch</b></dt> 
<dd>Same as <b>-file</b>, except that the file will be monitored for changes and reloaded as soon as these occur.</dd>
<dd>If possible, this uses OS-specific API (<b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7), on GNU/Linux and <b>kqueue</b>(7) on *BSD systems). On systems that don't provide such an API the file will be checked for changes periodically. The interval between two successive checks is defined by the <b>WatcherTTL</b> setting.</dd></dl>
<dl> 
<dt><b>-icase</b></dt> 
<dd>Case-insensitive comparison.</dd> 
<dt><b>-pcre</b> or <b>-perl</b></dt> 
<dd>Use Perl-compatible regular expression (requires compile-time support). This overrides global <b>RegexType</b> settings.</dd> 
<dt><b>-posix</b></dt> 
<dd>Use POSIX extended regular expression. This overrides global <b>RegexType</b> settings.</dd> 
<dt><b>-re</b></dt> 
<dd>Use regular expression matching, as set by the <b>RegexType</b> statement.</dd> 
<dt><b>-tag &quot;</b><i>T</i><b>&quot;</b></dt> 
<dd>Tag the statement with string <i>T</i>. This string can be used in subsequent modification statements to refer to a subexpression of this statement's pattern, using the following syntax: <b>$</b><i>I</i><b>(</b><i>T</i><b>),</b> where <i>I</i> is the ordinal number of the subexpression.</dd>
<dd>For example, the following will match any request whose <b>Host</b> header begins with &quot;www.&quot; (case-insensitive):</dd></dl> <pre>Host -icase -beg &quot;www.&quot;
</pre> <p>Additionally, <b>Path</b> and <b>QueryParam</b> directives accept the option <b>-decode</b>, which causes the obtained value to undergo percent-decoding prior to comparison.</p> <h3>Compatibility directives</h3>
<p>The following directives are provided for backward compatibility with older versions of <b>pound</b>. They will be removed in future versions.</p>
<dl> 
<dt><b>HeadRequire</b> &quot;<i>pattern</i>&quot;</dt> 
<dd>Same as <b>Header</b>.</dd> 
<dt><b>HeadDeny</b> &quot;<i>pattern</i>&quot;</dt> 
<dd>A shortcut for</dd>
<dd><b>Not header</b> &quot;<i>pattern</i>&quot;</dd> 
 
<dd>In other words: the request may <b>not</b> contain any header matching the given pattern. See the <b>Negation</b> section, below.</dd></dl> <h3>Negation</h3>
<p>Prefixing any of the directives discussed above with <b>not</b> will revert the sense of comparison. For example,</p>

<pre>Not url &quot;^/static/&quot;
</pre>
<p>will match any request, whose URL <i>does not</i> begin with &quot;/static/&quot;.</p>
<p>Negating compound statements is allowed as well, e.g.:</p>

<pre>Not ACL
   &quot;192.0.2.0/26&quot;
   &quot;203.0.113.0/24&quot;
End
</pre> <h3>Match statement</h3>
<p>A <b>Match</b> statement allows you to group matching directives using arbitrary boolean operations. The syntax is:</p>

<pre>Match <i>OP</i>
  <i>directives</i>...
End
</pre>
<p>where <i>OP</i> is <b>AND</b> or <b>OR</b> (case-insensitive), and <i>directives</i> stand for any number of matching directives discussed above (including the <b>Match</b> directive itself).</p>
<p>Prefixing <b>Match</b> directive with a word <b>not</b> reverts its result.</p>
<p><b>Match</b> directives can be nested to any depth.</p>
<p>Technically, an implicit <b>Match AND</b> block is created around unenclosed matching directives on the top level of a <b>Service</b> block.</p> <h3>Modification directives</h3>
<p>The following directives modify the incoming request prior to passing it to the selected backend. These are discussed in detail in the section <b>REQUEST MODIFICATION</b>, below.</p>
<dl> 
<dt><b>DeleteHeader</b> [<i>options</i>] &quot;<i>pattern</i>&quot;</dt> 
<dd>Remove matching headers from the incoming requests. For the list of available <i>options</i> and their effect on matching, see the description of <b>DeleteHeader</b> statement in section <b>HTTP Listener</b>, subsection <b>Modification directives</b>, above.</dd> 
<dt><b>SetHeader</b> &quot;<i>header</i><b>: </b><i>value</i>&quot;</dt> 
<dd>Add the defined header to the request passed to the backend server.</dd> 
<dt><b>SetURL</b> &quot;<i>value</i>&quot;</dt> 
<dd>Sets the URL part of the request.</dd> 
<dt><b>SetPath</b> [<b>-encode</b>] &quot;<i>value</i>&quot;</dt> 
<dd>Sets the path part. If given the <b>-encode</b> option, after usual expansions, <i>value</i> will be percent-encoded.</dd> 
<dt><b>SetQuery</b> &quot;<i>value</i>&quot;</dt> 
<dd>Sets the query part.</dd> 
<dt><b>SetQueryParam</b> &quot;<i>name</i>&quot; [<b>-encode</b>] &quot;<i>value</i>&quot;</dt> 
<dd>Modifies the query. Sets the query parameter <i>name</i> to <i>value</i>. If given the <b>-encode</b> option, after usual expansions, <i>value</i> will be percent-encoded.</dd> 
<dt><b>Rewrite</b> [<b>request</b>|<b>response</b>] ... [ <b>Else</b> ... ] <b>End</b></dt> 
<dd>Conditionally modify request or response depending on whether it matches certain conditions. If the argument is omitted, <b>request</b> is assumed.</dd>
<dd>Request modification is described in detail in section <b>REQUEST MODIFICATION DIRECTIVES .</b></dd> 
 
<dd>Response modification is covered by section <b>RESPONSE MODIFICATION</b>.</dd></dl>
<dl> 
<dt><b>RewriteErrors</b> <i>bool</i></dt> 
<dd>If <i>bool</i> is <b>true</b>, this enables backend error response rewriting for this service, i.e. replacing the content of error responses returned by a regular backend with a custom error text defined by the <b>ErrorFile</b> statement in the listener. See <b>ERROR RESPONSE REWRITING</b>, for a detailed discussion of this feature.</dd>
<dd>This statement overrides settings of the enclosing listener, so that</dd></dl>
 <pre>RewriteErrors off
</pre> <dl> 
 
<dd>appearing in a <b>Service</b> will disable that feature for that particular service.</dd>
</dl> <h3>Backend definitions</h3>
<dl> 
<dt><b>Balancer</b> <b>random</b> | <b>iwrr</b></dt> 
<dd>Defines the load-balancing strategy to use. Possible arguments are: <b>random</b>, to use weighted random balancing algorithm. an <b>iwrr</b>, meaning interleaved weighted round robin balancing. See <b>REQUEST BALANCING</b>, above, for a detailed discussion of these balancing strategies.</dd>
<dd>This directive overrides the <b>Balancer</b> directive in global scope.</dd></dl>
<dl> 
<dt><b>Backend</b></dt> 
<dd>Directives enclosed between <b>Backend</b> and the following <b>End</b> directives define a single backend server (see below for details). You may define multiple backends per service, in which case <b>pound</b> will distribute the load between them, according to the selected balancer strategy.</dd> 
<dt><b>Control</b></dt> 
<dd>Enables a special <b>control backend</b> -- a management interface that returns information about the running <b>pound</b> server, makes it possible to change state of configured listeners, services and backends, and provides other management facilities. The management interface is discussed in detail in section <b>Control socket</b>, above. The <b>Control</b> backend provides remote access to this interface. Be careful to properly protect the control interface by use of HTTPS, ACLs and/or basic authorization, e.g.:</dd>
</dl> <pre>ListenHTTPS
    Address 192.0.2.1
    Port 443
    Cert &quot;/etc/ssl/priv/example.pem&quot;
    Service
        Not BasicAuth &quot;pound/htpasswd&quot;
        Rewrite response
            SetHeader &quot;WWW-Authenticate: Basic realm=\&quot;Restricted access\&quot;&quot;
        End
        Error 401
    End
    Service
        ACL &quot;secure&quot;
        Control
    End
End
</pre> <dl> 
<dt><b>Emergency</b></dt> 
<dd>Directives enclosed between <b>Emergency</b> and the following <b>End</b> directives define an emergency backend server (see below for details). You may define any number of emergency servers. A backend will be selected from emergency backends if all regular backends are down.</dd> 
<dt><b>Error </b><i>STATUS</i> [<i>FILE</i>]</dt> 
<dd>Special case of backend that returns HTTP error page. The <i>STATUS</i> argument supplies HTTP status code. Optional <i>FILE</i> argument is the name of a disk file with the error page content. If supplied, the file is handled as in <b>ErrorFile</b> directive, which see. If not present, the content to return in the response is determined as usual: first the <b>ErrorFile</b><i> STATUS</i> statement for the enclosing listener is consulted. If it is not present, the default error page is used.</dd>
<dd>The <b>Error</b> directive is useful in a catch-all service, which outputs an error page if no service matching the incoming request was found. See the <b>EXAMPLES</b> section for details.</dd></dl>
<dl> 
<dt><b>Metrics</b></dt> 
<dd>Special backend type that implements Openmetrics protocol output. See the section <b>Metrics</b> below for a detailed discussion.</dd> 
<dt><b>Redirect</b> [<i>code</i>] &quot;<i>url</i>&quot;</dt> 
<dd>This is a special type of backend. Instead of sending the request to a backend <b>pound</b> replies immediately with a redirection to the given URL.</dd>
<dd>It is allowed to define multiple redirectors in a service, as well as mixing them with regular backends, but there is little if any justification for such usage, so it is deprecated.</dd> 
 
<dd>Optional <i>code</i> can be one of: <b>301</b>, <b>302</b> (the default), <b>303</b>, <b>307</b>, or <b>308</b>.</dd> 
 
<dd>The redirection destination is determined by the actual <i>url</i> you specify. It is expanded as described in <b>String expansion</b> above.</dd> 
 
<dd>For compatibility with previous <b>pound</b> versions, if no <b>$</b><i>N</i> references are found in <i>url</i>, the following logic is used: if it is a &quot;pure&quot; host (i.e. with no path) then the client will be redirected to the host you specified, with the original request path appended. If your <i>url</i> does contain a path, then the request path is ignored.</dd> 
 
<dd>Examples: the following swaps the first two path components of the original URL:</dd> 
 
<dd> <pre>Service
    Host -re &quot;(.+)&quot;
    URL &quot;^/([^/]+)/([^/]+)(/.*)?&quot;
    Redirect &quot;http://$0(1)/$2/$1$3&quot;
End
    </pre> </dd> 
 
<dd>Notice the use of <b>Host</b> to supply hostname part for the redirect.</dd> 
 
<dd>Using request accessors, the above example can be rewritten as:</dd> 
 
<dd> <pre>Service
    URL &quot;^/([^/]+)/([^/]+)(/.*)?&quot;
    Redirect &quot;http://%[header host]/$2/$1$3&quot;
End
    </pre> </dd> 
 
<dd>Compatibility syntax: if you specified</dd> 
 
<dd> <pre>Redirect &quot;http://abc.example&quot;
    </pre> </dd> 
 
<dd>and the client requested <i>http://xyz/a/b/c</i> then it will be redirected to <i>http://abc.example/a/b/c</i>, but if you specified</dd> 
 
<dd> <pre>Redirect &quot;http://abc.example/index.html&quot;
    </pre> </dd> 
 
<dd>it will be sent to <i>http://abc.example/index.html</i>.</dd></dl>
<dl> 
<dt><b>SendFile </b><i>DIR</i></dt> 
<dd>Static file backend. It responds with the content of a file from directory <i>DIR</i>. The path part of the request supplies the path to the requested file, relative to the directory <i>DIR</i>. The path may be modified, if need be, using request rewriting techniques (in particular, <b>SetPath</b>) discussed in <b>REQUEST MODIFICATION DIRECTIVES</b>. Content type of the response is assumed to be <b>text/plain</b>. This can be changed using <b>SetHeader</b> statement (see <b>RESPONSE MODIFICATION</b>).</dd> 
<dt><b>Success</b></dt> 
<dd>Special backend that responds with code 200. It can be used for debugging or for side effects, such as setting headers using the <i>SetHeader</i> statement.</dd>
</dl> <h3>Session control</h3>
<dl> 
<dt><b>Session</b></dt> 
<dd>Directives enclosed between <b>Session</b> and the following <b>End</b> directives define a session-tracking mechanism for the current service. See below for details.</dd>
</dl> <h3>Other directives</h3>
<dl> 
<dt><b>Constant</b> &quot;<i>NAME</i>&quot; [<i>OPTIONS</i>] [&quot;<i>VALUE</i>&quot;]</dt> 
<dd>Defines a <i>configuration constant</i> for use in string expansions and Lua code. See <b>Constant</b> in section <b>GLOBAL DIRECTIVES</b>, for a detailed discussion of its arguments and their meaning.</dd>
<dd>Per-service constants augment per-listener and global ones. If the name of a per-service constant coincides with the name of a per-listener or a globally defined one, the former overrides the latter for this service.</dd></dl>
<dl> 
<dt><b>IgnoreCase</b> <i>bool</i></dt> 
<dd>Override the global <b>IgnoreCase</b> setting.</dd>
<dd>This statement is deprecated and will be removed in future versions. Please, use the <b>-icase</b> option to the <b>URL</b> directive instead. See the discussion of <i>options</i> in <b>Service Matching Directives</b> section above.</dd></dl>
<dl> 
<dt><b>Disabled</b> <i>bool</i></dt> 
<dd>Start <b>pound</b> with this service disabled (<i>true</i>) or enabled (<i>false</i>). If started as disabled, the service can be later enabled with <b><a href="/docs/linux/man/8-poundctl/">poundctl</a></b>(8).</dd> 
<dt><b>ForwardedHeader</b> <i>name</i></dt> 
<dd>Defines the name of the HTTP header that carries the list of proxies the request has passed through. It is used to report the originator IP address when logging. See the description of <b>%a</b> specifier in <b>REQUEST LOGGING</b>. This statement overrides the <b>ForwardedHeader</b> directive from the listener scope.</dd>
<dd>The default is <b>X-Forwarded-For</b>.</dd></dl>
<dl> 
<dt><b>TrustedIP</b></dt> 
<dd>Defines a list of <i>trusted proxy</i> IP addresses, which is used to determine the originator IP. See the description of <b>%a</b> specifier in <b>REQUEST LOGGING</b>, for a detailed discussion.</dd>
<dd>This statement overrides the <b>TrustedIP</b> directive from the listener scope.</dd></dl>
<dl> 
<dt><b>LogSuppress</b><i> class</i></dt> 
<dd>Suppresses HTTP logging for requests that resulted in status codes from the specified <i>class</i>. Valid status classes are:</dd>
</dl> <dl> 
<dt><i>info</i> or <i>1</i></dt> 
<dd><i>1xx</i> response codes.</dd> 
<dt><i>success</i> or <i>2</i></dt> 
<dd><i>2xx</i> response codes.</dd> 
<dt><i>redirect</i> or <i>3</i></dt> 
<dd><i>3xx</i> response codes.</dd> 
<dt><i>clterr</i> or <i>4</i></dt> 
<dd><i>4xx</i> response codes.</dd> 
<dt><i>srverr</i> or <i>5</i></dt> 
<dd><i>5xx</i> response codes.</dd> 
<dt><i>all</i></dt> 
<dd>All response codes.</dd>
<dd>Multiple arguments are allowed.</dd> 
 
<dd>This statement is designed for services that receive a constant stream of similar HTTP requests from a controlled set of IP addresses, such as e.g. Openmetric services. See the <b>Metric</b> section below for an example.</dd></dl> <h2>ACME</h2>
<p>This statement creates a <i>service</i> specially crafted for answering ACME HTTP-01 challenge requests (see <b>https://letsencrypt.org/docs/challenge-types/#http-01-challenge</b>). It takes a single argument specifying a directory where ACME challenges are stored. The argument is subject to string expansion (see the subsection <b>String expansion</b>, above).</p>
<p>It is supposed that another program is started periodically, which checks for certificates approaching their expiration, issues renewal requests and stores the obtained ACME challenges in that directory.</p> <h2>Backend</h2>
<p>A backend is a definition of a single backend server <b>pound</b> will use to reply to incoming requests. Backends are defined via a <b>Backend</b> statement. There are two forms of this statement: <i>service-specific</i> and <i>global</i> (or <i>named</i>) backend. These will be discussed later in this section. All configuration directives enclosed between <b>Backend</b> and <b>End</b> are specific to a single backend.</p>
<p>The following directives are available:</p>
<dl> 
<dt><b>Address</b> <i>address</i></dt> 
<dd>The address that <b>pound</b> will connect to. This can be a numeric IP address, a symbolic host name that must be resolvable at run-time, or a full pathname of a UNIX socket. If the name cannot be resolved to a valid address, <b>pound</b> will assume that it represents the path for a Unix-domain socket. This is a <b>mandatory</b> parameter.</dd> 
<dt><b>Port</b> <i>port</i></dt> 
<dd>The port number or service name that <b>pound</b> will connect to. This is a <b>mandatory</b> parameter for non Unix-domain backends.</dd> 
<dt><b>HTTPS</b></dt> 
<dd>The backend is using HTTPS.</dd> 
<dt><b>ServerName</b> &quot;<i>name</i>&quot;</dt> 
<dd>Specify the name to use for server name identification (<b>SNI</b>). This directive also rewrites the <b>Host:</b> header for this particular backend. This means you don't have to use <b>SetHeader</b> in addition to it.</dd>
<dd>This directive may appear only after the <b>HTTPS</b> directive.</dd></dl>
<dl> 
<dt><b>Cert</b> &quot;<i>filename</i>&quot;</dt> 
<dd>Specify the certificate that <b>pound</b> will use as a client. The <i>filename</i> is the file containing the certificate, possibly a certificate chain and the signature. This directive may appear only after the <b>HTTPS</b> directive.</dd> 
<dt><b>Disable</b> SSLv2|SSLv3|TLSv1|TLSv1_1|TLSv1_2</dt> 
<dd>Disable the protocol <b>and all lower protocols as well</b>. This is due to a limitation in OpenSSL, which does not support disabling a single protocol. For example, <b>Disable TLSv1</b> would disable SSLv2, SSLv3 and TLSv1, thus allowing only TLSv1_1 and TLSv1_2. This directive may appear only after the <b>HTTPS</b> directive.</dd> 
<dt><b>Ciphers</b> [<i>typeopt</i>] &quot;<i>ciphers</i>&quot; ...</dt> 
<dd>Defines the list of ciphers (for TLSv2 and below) or ciphersuites (for TLSv3) to negotiate with the backend. The <i>typeopt</i> option defines how to interpret the <i>ciphers</i> argument that follows it:</dd>
</dl> <dl> 
<dt><b>-cipherlist</b></dt> 
<dd>Sets the list of ciphers that affects only TLSv2 and prior protocols. This is the default.</dd> 
<dt><b>-ciphersuites</b></dt> 
<dd>Sets the list of TLSv3 ciphersuites. It will be combined with any TLSv1.2 and below cipher lists that may have been configured.</dd>
<dd>Refer to <b>ciphers</b>(1), for a discussion of the <i>ciphers</i> argument.</dd> 
 
<dd>This directive may appear only after the <b>HTTPS</b> directive.</dd></dl>
<dl> 
<dt><b>Priority</b> <i>n</i></dt> 
<dd>The priority of this backend. Higher priority backends will be used more often than lower priority ones, so you should define higher priorities for more capable servers. The scheduling algorithm depends on the load balancing strategy in use (see the section <b>REQUEST BALANCING</b>, above). Allowed range for priorities is 0 to 65535, inclusive.</dd>
<dd>Default value is 5.</dd></dl>
<dl> 
<dt><b>TimeOut</b> <i>n</i></dt> 
<dd>Override the global <b>TimeOut</b> value.</dd> 
<dt><b>ConnTO</b> <i>n</i></dt> 
<dd>Override the global <b>ConnTO</b> value.</dd> 
<dt><b>WSTimeOut</b> <i>n</i></dt> 
<dd>Override the global <b>WSTimeOut</b> value.</dd> 
<dt><b>Disabled</b> <i>bool</i></dt> 
<dd>Start <b>pound</b> with this backend disabled (1) or enabled (0). If started as disabled, the backend can be later enabled with <b><a href="/docs/linux/man/8-poundctl/">poundctl</a></b>(8).</dd>
</dl> <h3>Dynamic backends</h3>
<p>Dynamic backends are created and updated on the fly based on the information from DNS. A backend is declared as dynamic by the <b>Resolve</b> statement. Its value defines what type of DNS record is used to generate dynamic backend instances:</p>
<dl> 
<dt><b>first</b></dt> 
<dd>Resolve the symbolic host name from the <b>Address</b> directive and use first IP from the DNS response as the address of the created dynamic backend. Thus, at most one dynamic backend will be produced.</dd> 
<dt><b>all</b></dt> 
<dd>Resolve the symbolic host name from the <b>Address</b> directive and create one backend for each address from the DNS response. This enables load balancing between created backends. Each backend will be assigned the same priority.</dd> 
<dt><b>srv</b></dt> 
<dd>Obtain <b>SRV</b> records for the host name and use them to generate backends. Each record produces new dynamic backend of the <b>Resolve all</b> type, which produces regular backends as described above. The weight field of the SRV record is mapped to the priority field of each generated backend. The SRV priority field identifies the balancer group where the backend will be hosted.</dd>
</dl>
<p>The following directives further configure dynamic backends:</p>
<dl> 
<dt><b>Family any </b>|<b> inet </b>|<b> inet6</b></dt> 
<dd>Selects the family of the addresses to look for:</dd>
</dl> <dl> 
<dt><b>any</b></dt> 
<dd>Use all address families available. This is the default.</dd> 
<dt><b>inet</b></dt> 
<dd>Use only IPv4 addresses (<b>A</b> DNS RRs).</dd> 
<dt><b>inet6</b></dt> 
<dd>Use only IPv6 addresses (<b>AAAA</b> DNS RRs).</dd>
</dl> <dl> 
<dt><b>IgnoreSRVWeight </b><i>bool</i></dt> 
<dd>When using <b>SRV</b> records, ignore their <i>weight</i> fields and assign priorities for the generated backends from the priority of the producing backend. <p>This directive is valid when used together with <b>Resolve srv</b>.</p> </dd> 
<dt><b>OverrideTTL</b><i> N</i></dt> 
<dd>Query DNS each <i>N</i> seconds for possible changes in configuration of the existing dynamic backends. If this statement is not used, the TTL value returned with the DNS response will be used instead.</dd> 
<dt><b>RetryInterval</b><i> N</i></dt> 
<dd>Retry failed DNS queries each <i>N</i> seconds. Default is 600.</dd>
</dl> <h3>Global and per-service backends</h3>
<p>A <b>Backend</b> definition can appear as a part of the service, i.e. in a <b>Service</b> section. or globally. In the latter case, the <b>Backend</b> keyword must be followed by a symbolic name assigned to this backend, e.g.:</p>

<pre>Backend &quot;name&quot;
  ...
End
</pre>
<p>This name must uniquely identify the backend among other globally defined backends. A global backend is attached to a service using the <b>UseBackend</b> statement. It takes the symbolic name of the backend as its argument. The statement</p>

<pre>UseBackend &quot;name&quot;
</pre>
<p>has essentially the same effect as if full backend definition appeared instead of it in this place. A substantial difference between the use of service-specific and global backends is that a single global backend can be used in multiple services. In a way, <b>UseBackend</b> statement <i>expands</i> to a backend definition within the service.</p>
<p>Furthermore, you can also adjust the <b>Priority</b> and <b>Disabled</b> parameters of the global backend definition for use in a particular service. To do so, use the following syntax:</p>

<pre>Backend &quot;name&quot;
  Priority 3
  Disabled no
End
</pre>
<p>In this form, the <b>Backend</b> statement acts as <b>UseBackend</b>. Two directives can appear within such <b>Backend</b> statement: <b>Priority</b>, and <b>Disabled</b>. They override the settings defined in the global backend &quot;<i>name</i>&quot;.</p>
<p>Notice, that in spite of their similarity, the two <i>named</i> forms of the <b>Backend</b> statement serve different purposes: when used in global scope, a named <b>Backend</b> <i>defines</i> a backend for further use in various services, and when used within a service, it <i>creates a copy</i> of the backend defined elsewhere and <i>attaches</i> it to this service.</p>
<p>The actual global definition may appear before as well as after service or services it is used in.</p> <h2>Resolver</h2>
<p>The <b>Resolver</b> section controls DNS lookups for dynamic backend generation (see above). It can contain the following directives:</p>
<dl> 
<dt><b>CNAMEChain</b><i> N</i></dt> 
<dd>Maximum allowed length of a <i>CNAME chain</i>. CNAME chains are formed by DNS CNAME records pointing to another CNAME. Although prohibited by the RFC, such usage does occur sometimes. By default, <b>pound</b> does not accept CNAME chains. If you work with nameservers that return them, set this statement to a small integer value, defining maximum number of CNAMEs in the chain that can be accepted. The value of 2 or 3 should suffice in most cases.</dd> 
<dt><b>ConfigFile</b> &quot;<i>FILE</i>&quot;</dt> 
<dd>Read the resolver configuration from <i>FILE</i>, instead of the default <b>/etc/resolv.conf</b>.</dd> 
<dt><b>ConfigText</b> ... <b>End</b></dt> 
<dd>Alternative way to supply resolver configuration. The material within this section is read verbatim and used as the content of the resolver configuration file.</dd>
<dd>If both <b>ConfigFile</b> and <b>ConfigText</b> are used, the last used statement wins.</dd></dl>
<dl> 
<dt><b>debug</b><i> bool</i></dt> 
<dd>Whether to enable DNS debugging info.</dd> 
<dt><b>RetryInterval</b><i> N</i></dt> 
<dd>Interval in seconds, after which to retry failed DNS queries or queries that returned no RRs. This value is used unless the backend defines its own retry interval value.</dd>
</dl> <h2>Emergency</h2>
<p>Emergency servers will be used once all existing backends are &quot;dead&quot;. All configuration directives enclosed between <b>Emergency</b> and <b>End</b> are specific to a single service. For the list of directives allowed for use in <b>Emergency</b> sections, refer to the description of <b>Backend</b>.</p> <h2>Session</h2>
<p>Defines how a service deals with possible HTTP sessions. All configuration directives enclosed between <b>Session</b> and <b>End</b> are specific to a single service. Once a session is identified, <b>pound</b> will attempt to send all requests within that session to the same backend server.</p>
<p>The following directives are available:</p>
<dl> 
<dt><b>Type IP</b>|<b>BASIC</b>|<b>URL</b>|<b>PARM</b>|<b>COOKIE</b>|<b>HEADER</b></dt> 
<dd>What kind of sessions are we looking for: <b>IP</b> (the client address), <b>BASIC</b> (basic authentication), <b>URL</b> (a request parameter), <b>PARM</b> (a URI parameter), <b>COOKIE</b> (a certain cookie), or <b>HEADER</b> (a certain request header). This is a <b>mandatory</b> parameter.</dd> 
<dt><b>TTL</b> <i>n</i></dt> 
<dd>How long can a session be idle (in seconds). A session that has been idle for longer than the specified number of seconds will be discarded. This is a <b>mandatory</b> parameter.</dd> 
<dt><b>ID</b> &quot;<i>name</i>&quot;</dt> 
<dd>The session identifier. This directive is permitted only for sessions of type <b>URL</b> (the name of the request parameter we need to track), <b>COOKIE</b> (the name of the cookie) and <b>HEADER</b> (the header name).</dd>
</dl>
<p>See below for some examples.</p> <h2>Metrics</h2>
<p>The following service definition enables Openmetric telemetry output on endpoint <b>/metrics:</b></p>

<pre>Service
    URL &quot;/metrics&quot;
    Metrics
End
</pre>
<p>To control access to the telemetry endpoint, use the <b>ACL</b> statement.</p>
<p>The <b>LogSuppress</b> directive can be used in openmetric services to suppress logging of served HTTP requests.</p>
<p>For example:</p>

<pre>Service
    URL &quot;/metrics&quot;
    Metrics
    ACL &quot;secure&quot;
    LogSuppress success
End
</pre>
<p>The metrics output is sufficiently self-documented by <b># HELP</b> descriptor lines.</p> <h2>HIGH-AVAILABILITY</h2>
<p><b>Pound</b> attempts to keep track of active backend servers, and will temporarily disable servers that do not respond (though not necessarily dead: an overloaded server that <b>pound</b> cannot establish a connection to will be considered dead). However, every <b>Alive</b> seconds, an attempt is made to connect to the dead servers in case they have become active again. If this attempt succeeds, connections will be initiated to them again.</p>
<p>In general it is a good idea to set this time interval as low as is consistent with your resources in order to benefit from resurrected servers at the earliest possible time. The default value of 30 seconds is probably a good choice.</p>
<p>The clients that happen to hit a dead backend server will just receive a <i>503 Service Unavailable</i> message.</p> <h2>REQUEST MODIFICATION DIRECTIVES</h2>
<p>Several statements are provided to modify incoming requests prior to passing them to the backend. These statements can be present both in <b>ListenHTTP</b> (<b>ListenHTTPS</b>) and in <b>Service</b> sections.</p>
<p>Basic request modification directives are:</p>
<dl> 
<dt><b>SetURL</b> &quot;<i>value</i>&quot;</dt> 
<dd>Set the URL of the incoming request to <i>value</i>.</dd> 
<dt><b>SetPath</b> [<b>-encode</b>] &quot;<i>value</i>&quot;</dt> 
<dd>Set the path part of the URL to the given string. The <b>-encode</b> option enables percent-encoding of <i>value</i>.</dd> 
<dt><b>SetQuery</b> &quot;<i>value</i>&quot;</dt> 
<dd>Set the query part of the URL to the given string. <i>value</i> must be a valid query with the special characters properly encoded using percent encoding.</dd> 
<dt><b>SetQueryParam</b> &quot;<i>name</i>&quot; [<b>-encode</b>] &quot;<i>value</i>&quot;</dt> 
<dd>Set the query parameter <i>name</i> to the <i>value</i>. If <b>-encode</b> is given, after usual expansions <i>value</i> will undergo percent-encoding.</dd> 
<dt><b>SetHeader</b> &quot;<i>name</i><b>: </b><i>value</i>&quot;</dt> 
<dd>Sets the HTTP header. If the header <i>name</i> already exists, it will be overwritten. Otherwise, new header will be added to the end of the header list.</dd> 
<dt><b>DeleteHeader</b> [<i>options</i>] &quot;<i>pattern</i>&quot;</dt> 
<dd>Remove from the request all headers matching <i>pattern</i>. By default, <i>pattern</i> is treated as extended POSIX regular expression. The <i>options</i> argument can be used to change this behavior. It consists of zero or more option flags from the following list:</dd>
</dl> <dl> 
<dt><b>-beg</b></dt> 
<dd>Exact match at the beginning of string (prefix match).</dd> 
<dt><b>-case</b></dt> 
<dd>Case-sensitive comparison.</dd> 
<dt><b>-contain</b></dt> 
<dd>Match substring.</dd> 
<dt><b>-end</b></dt> 
<dd>Exact match at the end of string (suffix match).</dd> 
<dt><b>-exact</b></dt> 
<dd>Use exact string matching.</dd> 
<dt><b>-icase</b></dt> 
<dd>Case-insensitive comparison.</dd> 
<dt><b>-pcre</b> or <b>-perl</b></dt> 
<dd>Use Perl-compatible regular expression (requires compilation-time support). This overrides global <b>RegexType</b> settings.</dd> 
<dt><b>-posix</b></dt> 
<dd>Use POSIX extended regular expression. This overrides global <b>RegexType</b> settings.</dd> 
<dt><b>-re</b></dt> 
<dd>Use regular expression matching, as set by the <b>RegexType</b> statement.</dd>
</dl> <p>The <i>value</i> argument in the above directives is subject to string expansion. Refer to subsection <b>String expansions</b>, for details.</p>
<p>The <b>Rewrite</b> block statement is used to associate one or more of the above directives with request matching directives (discussed in the subsection <b>Service Matching Directives</b> above), so that request modification takes place only when the request matches certain conditions.</p>
<p>Syntactically, a <b>Rewrite</b> block is:</p>

<pre><b>Rewrite</b> [<b>request</b>]
.
.
.
<b>Else</b>
.
.
.
<b>End</b>
</pre>
<p>where dots stand for any number of request matching and request modification statements. The <b>Else</b> part is optional; any number of <b>Else</b> blocks can be supplied, thus providing for conditional branching. The following concocted example illustrates it:</p>

<pre>Rewrite
   Path &quot;\.(jpg|gif)$&quot;
   SetPath &quot;/images%[path]&quot;
Else
   Match AND
     Host &quot;example.org&quot;
     Path &quot;\.[^.]+$&quot;
   End
   SetPath &quot;/static%[path]&quot;
Else
   Path &quot;\.[^.]+$&quot;
   SetPath &quot;/assets%[path]&quot;
End
</pre>
<p>Here, if a path ends with a filename with suffix &quot;.jpg&quot; or &quot;.gif&quot;, &quot;/images&quot; is prepended to it (notice that path always starts with a slash, hence it should not be used explicitly). If the path ends with any other extension, the action depends on the host being addressed. The path is prefixed with &quot;/static&quot; if the host is &quot;example.org&quot;, and with &quot;/assets&quot; otherwise.</p>
<p>To illustrate the effects of string expansion, here's the the above example rewritten using backreference expansion instead of request accessors:</p>

<pre>Rewrite
   Path &quot;.*\.(jpg|gif)$&quot;
   SetPath &quot;/images$0&quot;
Else
   Match AND
     Host &quot;example.org&quot;
     Path &quot;.*\.[^.]+$&quot;
   End
   SetPath &quot;/static$0&quot;
Else
   Path &quot;.*\.[^.]+$&quot;
   SetPath &quot;/assets$0&quot;
End
</pre>
<p>Request modification directives from <b>ListenHTTP</b> (or <b>ListenHTTPS</b>) section are applied first, followed by directives from the <b>Service</b> section. Directives appearing within a single section are applied in the same order as they appear in the configuration file.</p> <h2>BUILT-IN HEADERS</h2>
<p>In addition to the <b>SetHeader</b> and <b>DeleteHeader</b> directives discussed above, the <b>HeaderOption</b> directive controls insertion of the built-in headers:</p>
<dl> 
<dt><b>HeaderOption</b> <i>opt</i>...</dt> 

</dl>
<p>There are two kinds of such headers: <i>forwarded</i> headers that convey information about original destination of the request, and <i>ssl</i> headers (for <b>HTTPS</b> connections), that hold information about server and client SSL certificates. These are discussed in detail below.</p>
<p>By default, both kinds of built-in additional headers are enabled. This default can be changed by using the <b>HeaderOption</b> directive. Placed in global scope, this directive sets global options. Used within a <b>ListenHTTP</b> or <b>ListenHTTPS</b> block, it affects only settings for that listener.</p>
<p>The <i>opt</i> values passed to the directive are:</p>
<dl> 
<dt><b>all</b></dt> 
<dd>Enable both kinds of additional headers.</dd> 
<dt><b>none</b></dt> 
<dd>Disable both kinds of additional headers.</dd> 
<dt><b>forwarded</b></dt> 
<dd>Enable forwarded headers.</dd> 
<dt><b>no-forwarded</b></dt> 
<dd>Disable forwarded headers.</dd> 
<dt><b>ssl</b></dt> 
<dd>Enable ssl headers.</dd> 
<dt><b>no-ssl</b></dt> 
<dd>Disable ssl headers.</dd>
</dl>
<p>The built-in headers are added before request modification directives are applied. Thus, you can use <b>DeleteHeader</b> and <b>SetHeader</b> to trim down headers added by <b>HeaderOptions</b>.</p> <h3>Forwarded Headers</h3>
<p>The headers in the <i>forwarded</i> header group are:</p>
<dl> 
<dt><b>X-Forwarded-For</b></dt> 
<dd>IP address of the HTTP client that sent the request,</dd> 
<dt><b>X-Forwarded-Proto</b></dt> 
<dd>Protocol (<b>http</b> or <b>https</b>) that the client used to connect to <b>pound</b>.</dd> 
<dt><b>X-Forwarded-Port</b></dt> 
<dd>Destination port that the client used to connect to <b>pound</b>.</dd>
</dl> <h3>HTTPS Headers</h3>
<p>If a client browser connects to <b>pound</b> via HTTPS and the <i>ssl</i> header group is enabled, then the following header is added:</p>
<dl> 
<dt><b>X-SSL-Cipher</b></dt> 
<dd>Contains SSL version followed by a slash and active cipher algorithm.</dd>
</dl>
<p>Additionally, if the client presented its certificate, the following headers are added that describe the client certificate:</p>
<dl> 
<dt><b>X-SSL-Subject</b></dt> 
<dd>Details about the certificate owner.</dd> 
<dt><b>X-SSL-Issuer</b></dt> 
<dd>Details about the certificate issuer (Certificate Authority).</dd> 
<dt><b>X-SSL-NotBefore</b></dt> 
<dd>Starting date of certificate validity.</dd> 
<dt><b>X-SSL-NotAfter</b></dt> 
<dd>Ending date of certificate validity.</dd> 
<dt><b>X-SSL-Serial</b></dt> 
<dd>Certificate serial number (decimal).</dd> 
<dt><b>X-SSL-Certificate</b></dt> 
<dd>The full client certificate (PEM-format multi-line)</dd>
</dl> <h2>RESPONSE MODIFICATION</h2>
<p>Headers in the response obtained from a regular backend or generated with a <b>Error</b> backend can be modified before sending them back to the requesting server. A special form of the <b>Rewrite</b> directive is provided for this purpose:</p>

<pre><b>Rewrite response</b>
.
.
.
<b>Else</b>
.
.
.
<b>End</b>
</pre>
<p>where dots stand for any number of response matching and modification statements. The <b>Else</b> part is optional; any number of <b>Else</b> blocks can be supplied, thus providing for conditional branching.</p>
<p>This directive can be used in <b>ListenHTTP</b>, <b>ListenHTTPS</b>, and <b>Service</b> definitions.</p>
<p>Response modification directives from the <b>Service</b> section are applied first, followed by directives from the <b>ListenHTTP</b> (or <b>ListenHTTPS</b>) section. Directives appearing within a single section are applied in the same order as they appear in the configuration file.</p>
<p>Response matching statements are:</p>
<dl> 
<dt><b>Header</b> [<i>options</i>] &quot;<i>pattern</i>&quot;</dt> 
<dd>Matches if the response contains at least one header matching the given <i>pattern</i>.</dd> 
<dt><b>Header</b> &quot;<i>name</i>&quot; [<i>options</i>] &quot;<i>pattern</i>&quot;</dt> 
<dd>Alternative form of the <b>Header</b> statement, that matches <i>pattern</i> against value part of each header <i>name</i>.</dd> 
<dt><b>StringMatch</b> &quot;<i>string</i>&quot; [<i>options</i>] &quot;<i>pattern</i>&quot;</dt> 
<dd>Expand <i>string</i> as described in <b>String expansion</b> (see below) and match the resulting value against <i>pattern</i>.</dd>
<dd>By default, <i>pattern</i> is treated as case-insensitive extended regular expression. This can be changed by <i>options</i>, as described in section <b>Service Matching Directives</b>, above.</dd></dl>
<dl> 
<dt><b>Match</b></dt> 
<dd>The <b>Match</b> statement is as described in section <b>Match statement</b>, except that only directives described above are allowed within it.</dd> 
<dt><b>Not</b></dt> 
<dd>Placed before any of the above directives, reverts its result.</dd>
</dl>
<p>Following <i>response modification</i> statements are defined:</p>
<dl> 
<dt><b>DeleteHeader</b> &quot;<i>pattern</i>&quot;</dt> 
<dd>Remove matching headers from the response.</dd> 
<dt><b>SetHeader</b> &quot;<i>header</i><b>: </b><i>value</i>&quot;</dt> 
<dd>Add header to the response. Argument undergoes string expansion as described above. The expanded value must be a valid header line.</dd>
</dl> <h2>ERROR RESPONSE REWRITING</h2>
<p>When a regular backend responds with an error, the content of that response can be replaced with an arbitrary custom page, if its status code is one of the http status codes supported by <b>pound</b>, i.e. one of <b>400</b>, <b>401</b>, <b>404</b>, <b>405</b>, <b>413</b>, <b>414</b>, <b>500</b>, <b>501</b>, <b>503</b>, and a custom error page for that status is provided using the <b>ErrorFile</b> directive (or one of the legacy <b>ErrNNN</b> directives).</p>
<p>To enable such error response rewriting use the following statement:</p>

<pre>RewriteErrors on
</pre>
<p>in the <b>Service</b> block, where the responding backend is defined, or in the enclosing <b>ListenHTTP</b> (<b>ListenHTTPS</b>) block.</p> <h2>MULTI-VALUE HEADERS</h2>
<p>HTTP protocol allows for certain headers to appear in the message multiple times. Namely, multiple headers with the same header name are permitted if that header field is defined as a comma-separated list. The standard specifies that such fields can be combined in a single <i>header: value</i> pair, by appending each subsequent field value to the previous one, each separated by a comma.</p>
<p><b>Pound</b> is able to perform such combining both on incoming requests and on responses. To enable this feature, declare names of headers that can be combined using the <b>CombineHeaders</b> section statement. This statement must be followed by header names, each on a separate line, and terminated with an <b>End</b> statement. E.g.:</p>

<pre>CombineHeaders
    &quot;Accept&quot;
    &quot;Allow&quot;
    &quot;Forwarded&quot;
End
</pre>
<p>You can also store header names in a file, and include that file after <b>CombineHeaders</b>, e.g.:</p>

<pre>CombineHeaders
    Include &quot;multivalue.txt&quot;
End
</pre> <h2>BASIC AUTHENTICATION</h2>
<p>To limit access to a service or services to certain authenticated users, use a combination of <b>BasicAuth</b> matching and response modification.</p>
<p>The <b>BasicAuth</b> matching directive evaluates to true, if the incoming request contains Authorization header with scheme &quot;Basic&quot;, such that user name and password obtained from it match a line in the given disk file. The file must be a plain-text file created with <b><a href="/docs/linux/man/1-htpasswd/">htpasswd</a></b>(1) or similar utility, i.e. each non-empty line of it must contain username and password hash separated by a colon. Password hash can be one of:</p>
<dl> 
<dt>1.</dt> 
<dd>Password in plain text.</dd> 
<dt>2.</dt> 
<dd>Hash created by the system <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3) function.</dd> 
<dt>3.</dt> 
<dd>Password hashed using SHA1 algorithm and encoded in base64. This hash must be prefixed by <b>{SHA}</b>.</dd> 
<dt>4.</dt> 
<dd>Apache-style <i>apr1</i> hash.</dd>
</dl>
<p>Combined with the response rewriting described above, this can be used to implement basic HTTP authentication in <b>Pound</b> as shown in the following example:</p>

<pre>  Service &quot;auth&quot;
      Not BasicAuth &quot;/etc/pound/htpass&quot;
      Rewrite response
          SetHeader &quot;WWW-Authenticate: Basic realm=\&quot;Restricted access\&quot;&quot;
      End
      Error 401
  End
</pre>
<p>Placing this service definition before others ensures that services defined below it will be tried only if the incoming request passes basic authentication.</p> <h2>REQUEST RATE</h2>
<p>Request rate can be controlled using the <b>TBF</b> service selection statement. The statement implements a <i>token bucket filter</i>, and takes three arguments: a string identifying the bucket, request flow rate in requests per second, and token burst size, i.e. maximum number of requests per bucket. The first argument is expanded as discussed in <b>String expansion</b>. The statement evaluates to <i>true</i>, if the request conforms to the rate policy, and to <i>false</i> otherwise. It is customary to use its negation together with the <b>Error</b> special backend in order to control request flow, e.g.:</p>

<pre>Service &quot;rate-limit&quot;
  Path -re &quot;^/([^/]+).*&quot;
  Not TBF &quot;$1&quot; 3 10
  Error 429
End
</pre> <h2>REQUEST LOGGING</h2>
<p>Logging of HTTP requests and responses is controlled by <b>LogLevel</b> directive. This directive can appear either in global scope, in which case it affects all listeners defined below it, or in listener scope, in which case it affects only this listener, overriding the global setting.</p>
<p>Argument to the <b>LogLevel</b> directive can be either an integer number in range 0 through 5 (inclusive), or a quoted string. Numeric value identifies one of the <i>built-in</i> log formats, described later in this section. String value refers either to a built-in format name, or to a user-defined format name. In the latter case, the named format must be defined earlier using the <b>LogFormat</b> statement.</p> <h3>Format specification</h3>
<p>The syntax of the <b>LogFormat</b> statement is:</p>

<pre>LogFormat &quot;<i>name</i>&quot; &quot;<i>format_string</i>&quot;
</pre>
<p>First argument, <i>name</i>, is a unique identifier for this format, which will be used later to refer to it. <i>Format_string</i> is a character string composed of ordinary characters (not <b>%</b>), which are copied unchanged to the resulting log message, and conversion specifications, each of which are replaced by a corresponding piece of information about the request or reply.</p>
<p>Conversion specifications are single characters prefixed with a percent sign. Depending on the specification, an optional <i>conversion argument</i> in curly brackets may appear between <b>%</b> and the conversion character.</p>
<p>The following conversion characters are defined:</p>
<dl> 
<dt><b>%%</b></dt> 
<dd>Replaced with the percent sign.</dd> 
<dt><b>%a</b></dt> 
<dd>Originator IP address of the request. If the request contains the <b>X-Forwarded-For</b> header and <b>TrustedIP</b> ACL is defined, the value of the header is consulted to obtain the IP address. The value must be a comma-delimited list of intermediate user agent IP addresses. To determine the actual user agent IP, the list is traversed from right to left, until an IP is found that is not listed in <b>TrustedIP</b> ACL.</dd>
<dd>If <b>X-Forwarded-For</b> header is not present, or <b>TrustedIP</b> is not defined, or the above algorithm does not return an IP address, <b>%a</b> expands to the actual remote IP address the request came from (same as <b>%h</b>).</dd> 
 
<dd>The <b>TrustedIP</b> ACL can be defined in global scope, or in <b>ListenHTTP</b> (<b>ListenHTTPS</b>) section, or in <b>Service</b> section. Most-specific ACL overrides least-specific ones, that is <b>TrustedIP</b> defined in <b>Service</b> will be used, if it is defined. If not, the one defined in listener will be used, etc. The syntax of the <b>TrustedIP</b> statement is the same as that of <b>ACL</b>, i.e.</dd></dl> <pre>TrustedIP &quot;<i>name</i>&quot;
</pre> <dl> 
 
<dd>refers to the named ACL <i>name</i> (which must be defined earlier),</dd>
</dl> <pre>TrustedIP -file &quot;<i>name</i>&quot;
</pre><p>or</p><pre>TrustedIP -filewatch &quot;<i>name</i>&quot;
</pre> <dl> 
 
<dd>read the list of IPs (or CIDRs) from the file <i>name</i>, and</dd>
</dl> <pre>TrustedIP
  &quot;<i>CIDR0</i>&quot;
  &quot;<i>CIDR1</i>&quot;
  ...
End
</pre> <dl> 
 
<dd>defines the list of trusted IPs in place.</dd> 
 
<dd><b>ForwardedHeader</b> statement defines the name of the header to use instead of <b>X-Forwarded-For</b>. As <b>TrustedIP</b>, this statement can appear in global, listener, or in service scope.</dd>
</dl>
<dl> 
<dt><b>%A</b></dt> 
<dd>Local IP address of the listener.</dd> 
<dt><b>%B</b></dt> 
<dd>Size of response in bytes, excluding headers.</dd> 
<dt><b>%b</b></dt> 
<dd>Same as <b>%B</b>, but in <i>CLF</i> format, i.e. a dash is used when response size is zero.</dd> 
<dt><b>%D</b></dt> 
<dd>The time taken to serve the request, in microseconds.</dd> 
<dt><b>%h</b></dt> 
<dd>Client IP address of the request.</dd> 
<dt><b>%H</b></dt> 
<dd>The request protocol.</dd> 
<dt><b>%{</b><i>VARNAME</i><b>}i</b></dt> 
<dd>The contents of <i>VARNAME:</i> header line in the request. Changes made by header modification directives affect this.</dd> 
<dt><b>%{</b><i>VARNAME</i><b>}I</b></dt> 
<dd>Same as <b>%i</b>, except that if no such header is present in the request, a dash is substituted.</dd> 
<dt><b>%l</b></dt> 
<dd>Single dash. This specifier is reserved for future use.</dd> 
<dt><b>%{</b><i>OBJNAME</i><b>}L</b></dt> 
<dd>Location of the <b>Pound</b> object that is involved in handling the request. Valid values for <i>OBJNAME</i> are: <b>listener</b>, <b>service</b>, and <b>backend</b>. The location gives position in the configuration file where the object was defined, and is formatted as</dd>
<dd> <pre><i>NAME</i>:<i>LN1</i>.<i>COL1</i>-<i>LN2</i>.<i>COL2</i>
    </pre> </dd> 
 
<dd>where <i>NAME</i> is the configuration file name, <i>LN1</i> and <i>COL1</i> are number of line and column where the object definition begins, and <i>LN2</i> and <i>COL2</i> are number of line and column where it ends. Line and column numbers start with 1.</dd></dl>
<dl> 
<dt><b>%m</b></dt> 
<dd>The request method.</dd> 
<dt><b>%{</b><i>OBJNAME</i><b>}N</b></dt> 
<dd>Name of the <b>Pound</b> object that is involved in handling the request. Valid values for <i>OBJNAME</i> are: <b>listener</b>, <b>service</b>, and <b>backend</b>.</dd> 
<dt><b>%p</b></dt> 
<dd>Port number of the listener serving the request.</dd> 
<dt><b>%P</b></dt> 
<dd>Thread ID of the serving thread.</dd> 
<dt><b>%q</b></dt> 
<dd>The query string prepended with a <b>?</b> if it exists, otherwise an empty string.</dd> 
<dt><b>%r</b></dt> 
<dd>First line of request.</dd> 
<dt><b>%s</b></dt> 
<dd>Response status code.</dd> 
<dt><b>%&gt;s</b></dt> 
<dd>First line of the response.</dd> 
<dt><b>%t</b></dt> 
<dd>Time the request was received, in the format <b>[18/Sep/2011:19:18:28 -0400]</b>. The last number indicates the timezone offset from UTC.</dd> 
<dt><b>%{format}t</b></dt> 
<dd>Time the request was received, in the format specified by the argument (<b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3)). If the format starts with <b>begin:</b> (default) the time is taken at the beginning of the request processing. If it starts with end: it is the time after the response from the backend has been sent back to the requester. In addition to <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) formats, the following specifications are recognized:</dd>
</dl> <dl> 
<dt><b>sec</b></dt> 
<dd>Number of seconds since the Epoch.</dd> 
<dt><b>msec</b></dt> 
<dd>Number of milliseconds since the Epoch.</dd> 
<dt><b>usec</b></dt> 
<dd>Number of microseconds since the Epoch.</dd> 
<dt><b>msec_frac</b></dt> 
<dd>Millisecond fraction of the time.</dd> 
<dt><b>usec_frac</b></dt> 
<dd>Microsecond fraction of the time.</dd>
</dl> <dl> 
<dt><b>%T</b></dt> 
<dd>The time taken to process the request, in seconds.</dd> 
<dt><b>%{</b><i>UNIT</i><b>}T</b></dt> 
<dd>The time taken to process the request, in a time unit given by <i>UNIT</i>. Valid units are <b>ms</b> for milliseconds, <b>us</b> for microseconds, <b>s</b> for seconds, and <b>f</b> for seconds with fractional part. Using <b>s</b> gives the same result as <b>%T</b> without any format; using <b>us</b> gives the same result as <b>%D</b>.</dd> 
<dt><b>%u</b></dt> 
<dd>Remote user if the request was authenticated.</dd> 
<dt><b>%U</b></dt> 
<dd>The URL path requested. This is affected by request modification directives.</dd> 
<dt><b>%v</b></dt> 
<dd>Hostname used in the request (from the <b>Host</b><i> header, without</i> <i>port number).</i></dd>
</dl> <h3>Built-in formats</h3>
<p>There are five built-in formats. These can be identified either by their numeric index in the format table, or by symbolic name. The table below describes each built-in format using the format specification string:</p>
<dl> 
<dt><b>0</b>, <b>null</b></dt> 
<dd>No request logging at all.</dd> 
<dt><b>1</b>, <b>regular</b></dt> 
<dd> <pre>&quot;%a %r - %&gt;s&quot;
    </pre> </dd> 
<dt><b>2</b>, <b>extended</b></dt> 
<dd> <pre>&quot;%a %r - %&gt;s (%{Host}i/%{service}N -&gt; %{backend}N) %{f}T sec&quot;
    </pre> </dd> 
<dt><b>3</b>, <b>vhost_combined</b></dt> 
<dd>(Split in two lines for readability) <pre>&quot;%v:%p %a %l %u %t \&quot;%r\&quot; %s %b \&quot;%{Referer}i\&quot; \
\&quot;%{User-Agent}i\&quot;&quot;
    </pre> </dd> 
<dt><b>4</b>, <b>combined</b></dt> 
<dd> <pre>&quot;%a %l %u %t \&quot;%r\&quot; %s %b \&quot;%{Referer}i\&quot; \&quot;%{User-Agent}i\&quot;&quot;
    </pre> </dd> 
<dt><b>5</b>, <b>detailed</b></dt> 
<dd>(Split in two lines for readability) <pre>&quot;%v:%p %a %l %u %t \&quot;%r\&quot; %s %b \&quot;%{Referer}i\&quot; \
\&quot;%{User-Agent}\&quot; (%{service}N -&gt; %{backend}N) %{f}T sec&quot;
    </pre> </dd>
</dl> <h2>SECURITY</h2>
<p><b>Pound</b> makes very limited use of the hard disk. The configuration file, server certificate files and error messages (<b>ErrorFile</b>) are opened read-only on startup, read, and closed immediately afterwards. Read access during runtime is required only for certain special features, such as <b>BasicAuth</b>, <b>SendFile</b>, and request matching directives with the <b>-filewatch</b> option. The only disk write <b>pound</b> ever does, is saving its PID in the pid file at startup.</p>
<p>Giving such limited I/O, using a <b>RootJail</b> directive can provide only limited security bonus.</p>
<p><b>Pound</b> tries to sanitize all HTTP/HTTPS requests: the request itself, the headers and the contents are checked for conformance to the RFCs and only valid requests are passed to the backend servers. This is not absolutely fool-proof - as the recent Apache problem with chunked transfers demonstrated. However, given the current standards, this is the best that can be done - HTTP is an inherently weak protocol.</p> <h2>DEPRECATED FEATURES</h2> <h3>Configuration statements</h3>
<p>The following configuration statements are retained for backward compatibility with earlier <b>pound</b> versions. They will disappear from future releases:</p>
<dl> 
<dt><b>HeadRequire</b></dt> 
<dd>Use <b>Header</b> instead. See <b>Service Matching Directives</b>, for details.</dd> 
<dt><b>HeadDeny</b></dt> 
<dd>Use <b>Not Header</b>. For details, see the <b>Negation</b> subsection in <b>Service Matching Directives</b>.</dd> 
<dt><b>AddHeader</b> and <b>HeaderAdd</b></dt> 
<dd>Use <b>SetHeader</b> instead. See the section <b>REQUEST MODIFICATION DIRECTIVES</b>, for details.</dd> 
<dt><b>HeaderRemove</b> and <b>HeadRemove</b></dt> 
<dd>Use <b>DeleteHeader</b> instead. See the section <b>REQUEST MODIFICATION DIRECTIVES</b>, for details.</dd> 
<dt><b>IgnoreCase</b></dt> 
<dd>Use the <b>-icase</b> option to the <b>URL</b> directive instead. See the discussion of <i>options</i> in the <b>Service Matching Directives</b> section.</dd> 
<dt><b>Err</b><i>NNN</i></dt> 
<dd>(where <i>NNN</i> is one of: <b>400</b>, <b>401</b>, <b>403</b>, <b>404</b>, <b>413</b>, <b>414</b>, <b>500</b>, <b>501</b>, <b>503</b>)</dd>
<dd>Use the <b>ErrorFile</b> directive, described in the section <b>HTTP Listener</b>, above.</dd></dl> <h3>Redirect request hack</h3>
<p>The use of the <i>redirect request</i> hack in the <b>Redirect</b> statement is deprecated as well. Instead of relying on the trailing slash to append the original URL to the redirect location, use URL backreferences. For example, instead of</p>

<pre>  Redirect &quot;http://example.org/&quot;
</pre>
<p>use:</p>

<pre>  URL &quot;.*&quot;
  Redirect &quot;http://example.org$0&quot;
</pre> <h3>Multiple redirect backends</h3>
<p>Use of multiple <b>Redirect</b> backends in a single service is deprecated, as well as using <b>Redirect</b> backends together with regular ones. If you know of any valid usage for such configuration, please drop a note to the authors (see <b>REPORTING BUGS</b>, below).</p> <h2>ADDITIONAL NOTES</h2>
<p><b>Pound</b> uses the system log for messages (default facility <b>LOG_DAEMON</b>). If using <b>rsyslog</b>, you can use the following configuration fragment to redirect <b>pound</b> messages to a separate file:</p>

<pre>:programname, startswith, &quot;pound&quot; {
  /var/log/pound.log
  stop
}
</pre>
<p>The format requested by <b>LogLevel 3</b> is understood by most log analyzers.</p>
<p>Translating HTTPS to HTTP is an iffy proposition: no client information is passed to the server itself (certificates, etc) and the backend server may be misled if it uses absolute URLs. <b>Pound</b> tries to handle this by adding various <b>X-Forwarded-*</b> and <b>X-SSL-*</b> headers. See <b>HEADER MODIFICATION</b> above, for a detailed discussion.</p>
<p><b>Pound</b> deals with (and sanitizes) HTTP/1.1 requests. Thus even if you have an HTTP/1.0 server, a single connection to an HTTP/1.1 client is kept, while the connection to the backend server is re-opened as necessary.</p>
<p><b>Pound</b> attempts to resolve the names of the hosts that appear in various requests and/or responses. That means it needs a functioning resolver of some kind (be it <b>/etc/hosts</b>, DNS or something else). However, the use of DNS can be disabled using the <b>-W no-dns</b> command line option.</p> <h2>EXAMPLES</h2>
<p>To translate HTTPS requests to a local HTTP server (assuming your network address is 192.0.2.1):</p>

<pre>ListenHTTPS
    Address 192.0.2.1
    Port    443
    Cert    &quot;/etc/pound/server.pem&quot;
    Service
        Backend
            Address 127.0.0.1
            Port    80
        End
    End
End
</pre>
<p>To distribute the HTTP/HTTPS requests to three Web servers, where the third one is a newer and faster machine:</p>

<pre>ListenHTTP
    Address 192.0.2.1
    Port    80
End
ListenHTTPS
    Address 192.0.2.1
    Port    443
    Cert    &quot;/etc/pound/server.pem&quot;
End
Service
    Backend
        Address 192.168.0.10
        Port    80
    End
    Backend
        Address 192.168.0.11
        Port    80
    End
    Backend
        Address 192.168.0.12
        Port    80
        Priority 3
    End
End
</pre>
<p>To separate between image requests and other Web content and send all requests for a specific URL to a secure server:</p>

<pre>ListenHTTP
    Address 192.0.2.1
    Port    80
End
# Images server(s)
Service
    URL &quot;.*.(jpg|gif)&quot;
    Backend
        Address 192.168.0.12
        Port    80
    End
End
# redirect all requests for /forbidden
Service
    Url         -beg &quot;/forbidden&quot;
    Redirect    &quot;https://xyzzy.com&quot;
End
# Catch-all server(s)
Service
    Backend
        Address 192.168.0.10
        Port    80
    End
    Backend
        Address 192.168.0.11
        Port    80
    End
    Session
        Type    BASIC
        TTL     300
    End
End
</pre>
<p>Here is a more complex example: assume your static images (GIF/JPEG) are to be served from a single backend 192.168.0.10. In addition, 192.168.0.11 is to do the hosting for <i>www.myserver.com</i> with URL-based sessions. Two backends, 192.168.0.20 and 192.168.0.21, will handle the rest of requests (cookie-based sessions). Among these, the latter (192.168.0.21) is less powerful than the former, so care should be taken that it gets less requests. The logging will be done by backend servers. All plain HTTP requests are to be redirected to HTTPS and all requests directed to <i>myserver.com</i> - to <i>www.myserver.com</i>. The configuration file may look like this:</p>

<pre>User        &quot;nobody&quot;
Group       &quot;nogroup&quot;
RootJail    &quot;/var/pound/jail&quot;
Alive       60
LogLevel    0
# HTTP: redirect all requests to the corresponding HTTPS server.
ListenHTTP
    Address 192.0.2.1
    Port    80
    Client  10
    Service
        Host -re &quot;.+&quot;
        URL &quot;.*&quot;
        Redirect 301 &quot;https://$0(1)$0&quot;
    End
End
ListenHTTPS
    Address 192.0.2.1
    Port    443
    Cert    &quot;/etc/pound/pound.pem&quot;
    Client  20
End
# Image server
Service
    URL &quot;.*.(jpg|gif)&quot;
    Backend
        Address 192.168.0.10
        Port    80
    End
End
# Virtual host www.myserver.com
Service
    URL         &quot;.*sessid=.*&quot;
    Host        &quot;www.myserver.com&quot;
    Backend
        Address 192.168.0.11
        Port    80
    End
    Session
        Type    URL
        ID      &quot;sessid&quot;
        TTL     120
    End
End
# Virtual host myserver.com - redirects to www.
Service
    Host        &quot;myserver.com&quot;
    URL         &quot;.*&quot;
    Redirect 301 &quot;https://www.myserver.com$0&quot;
End
# Virtual host server1.com and www.server1.com
Service
    Host        -re &quot;^(www.)?server1.com$&quot;
    Backend
        Address 192.168.0.20
        Port    80
        Priority 5
    End
    Backend
        Address 192.168.0.21
        Port    80
        Priority 4
    End
    Session
        Type    COOKIE
        ID      &quot;userid&quot;
        TTL     180
    End
End
# Return custom error page if no matching service was found.
Service
    Error 404 &quot;/var/lib/pound/notfound.html&quot;
End
</pre> <h2>FILES</h2>
<dl> 
<dt><b>/var/run/pound.pid</b></dt> 
<dd>This is where <b>pound</b> will attempt to record its process id. The exact location is determined at compile time by the value of the <b>--localstatedir</b> configuration switch. It can be changed at runtime using the <b>-p</b> command line option. Use <b>pound -V</b> to inspect the actual default.</dd> 
<dt><b>/etc/pound.cfg</b></dt> 
<dd>Default configuration file. The exact location is determined at compile time by the value of the <b>--sysconfdir</b> configuration switch. It can be changed at runtime using the <b>-f</b> command line option. Use <b>pound -V</b> to inspect the actual default.</dd> 
<dt><b>/usr/local/etc/pound/cert.pem</b></dt> 
<dd>Certificate file(s) for HTTPS. The location must be defined in the configuration file - this is only a suggestion. The file must contain a PEM-encoded certificate, optionally a certificate chain from a known Certificate Authority to your server certificate and a PEM-encoded private key (not password protected). See <b>openssl</b>(1) for details. This file should be well protected, lest someone gets your server private key.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Robert Segall (Apsis GmbH), and Sergey Poznyakoff.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gray@gnu.org&gt;. You may also use github issue tracker at https://github.com/graygnuorg/pound/issues.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2010 Apsis GmbH. <br/> Copyright © 2018–2026 Sergey Poznyakoff</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt;</p>
<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
