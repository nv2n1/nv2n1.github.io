---

title: "spamc(1)"
name: "spamc"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spamc/"
description: "spamc – client for spamd"
---

<p>spamc – client for spamd</p> <h2>SYNOPSIS</h2>
<dl> 
<dt>spamc [options] &lt; message</dt> 

</dl><h2>DESCRIPTION</h2>
<p>Spamc is the client half of the spamc/spamd pair. It should be used in place of &quot;spamassassin&quot; in scripts to process mail. It will read the mail from STDIN, and spool it to its connection to spamd, then read the result back and print it to STDOUT. Spamc has extremely low overhead in loading, so it should be much faster to load than the whole spamassassin program.</p>
<p>See the <i>README</i> file in the <i>spamd</i> directory of the SpamAssassin distribution for more details.</p> <h2>OPTIONS</h2>
<p>All options detailed below can be passed as command line arguments, or be contained in a configuration file, as described in the <b>CONFIGURATION FILE</b> section below.</p>
<p>Note that the long options, a la &quot;--long-options&quot;, are new as of SpamAssassin 3.2.0, and were not available in earlier versions.</p>
<dl> 
<dt><b>-B</b>, <b>--bsmtp</b></dt> 
<dd>Assume input is a single BSMTP-formatted message. In other words, spamc will pull out everything between the DATA line and the lone-dot line to feed to spamd, and will place the spamd output back in the same envelope (thus, any SIZE extension in your BSMTP file will cause many problems).</dd> 
<dt><b>-c</b>, <b>--check</b></dt> 
<dd>Just check if the message is spam or not. Set process exitcode to 1 if message is spam, 0 if not spam or processing failure occurs. Will print score/threshold to stdout (as ints) or 0/0 if there was an error. Combining <b>-c</b> and <b>-E</b> is a no-op, since <b>-c</b> implies the behaviour of <b>-E</b>.</dd> 
<dt><b>-d</b> <i>host[,host2]</i>, <b>--dest</b>=<i>host[,host2]</i></dt> 
<dd>In TCP/IP mode, connect to spamd server on given host (default: localhost). Several hosts can be specified if separated by commas. <p>If <i>host</i> resolves to multiple addresses, then spamc will fail-over to the other addresses, if the first one cannot be connected to. It will first try all addresses of one host before it tries the next one in the list. Note that this fail-over behaviour is incompatible with <b>-x</b>; if that switch is used, fail-over will not occur.</p> </dd> 
<dt><b>-4</b></dt> 
<dd>Use IPv4 only for connecting to server. Restricts domain name resolution of spamd server host(s) to address family AF_INET through the &quot;hints.ai_family&quot; flag in the call to <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3).</dd> 
<dt><b>-6</b></dt> 
<dd>Use IPv6 only for connecting to server. Restricts domain name resolution of spamd server host(s) to address family AF_INET6 through the &quot;hints.ai_family&quot; flag in the call to <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3).</dd> 
<dt><b>-e</b> <i>command</i> <i>[args]</i>, <b>--pipe-to</b> <i>command</i> <i>[args]</i></dt> 
<dd>Instead of writing to stdout, pipe the output to <i>command</i>'s standard input. Note that there is a very slight chance mail will be lost here, because if the fork-and-exec fails there's no place to put the mail message. <p>Note that this must be the LAST command line option, as everything after the <b>-e</b> is taken as arguments to the command (it's like <i>rxvt</i> or <i>xterm</i>).</p> <p>This option is not supported on Win32 platforms.</p> </dd> 
<dt><b>-E</b>, <b>--exitcode</b></dt> 
<dd>Filter according to the other options, but set the process exitcode to 1 if message is spam, 0 if not spam or processing failure occurs.</dd> 
<dt><b>-F</b> <i>/path/to/file</i>, <b>--config</b>=<i>path</i></dt> 
<dd>Specify a configuration file to read additional command-line flags from. See <b>CONFIGURATION FILE</b> below.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print this help message and terminate without action.</dd> 
<dt><b>-H</b>, <b>--randomize</b></dt> 
<dd>For TCP/IP sockets, randomize the IP addresses returned for the hosts given by the <b>-d</b> switch. This provides for a simple kind of load balancing. It will try only three times though.</dd> 
<dt><b>-l</b>, <b>--log-to-stderr</b></dt> 
<dd>Send log messages to stderr, instead of to the syslog.</dd> 
<dt><b>-L</b> <i>learn type</i>, <b>--learntype</b>=<i>type</i></dt> 
<dd>Send message to spamd for learning. The &quot;learn type&quot; can be either spam, ham or forget. The exitcode for spamc will be set to 0 if the message was learned or if it had already been learned. Non-zero exitcodes indicate an actual failure of some sort. <p>Note that the &quot;spamd&quot; must run with the &quot;--allow-tell&quot; option for this to work.</p> </dd> 
<dt><b>-C</b> <i>report type</i>, <b>--reporttype</b>=<i>type</i></dt> 
<dd>Report or revoke a message to one of the configured collaborative filtering databases. The &quot;report type&quot; can be either report or revoke. <p>Note that the &quot;spamd&quot; must run with the &quot;--allow-tell&quot; option for this to work.</p> </dd> 
<dt><b>-p</b> <i>port</i>, <b>--port</b>=<i>port</i></dt> 
<dd>In TCP/IP mode, connect to spamd server listening on given port (default: 783).</dd> 
<dt><b>-r</b>, <b>--full-spam</b></dt> 
<dd>Just output the SpamAssassin report text to stdout, if the message is spam. If the message is ham (non-spam), nothing will be printed. The first line of the output is the message score and the threshold, in this format:  <pre>        score/threshold
    </pre> </dd> 
<dt><b>-R</b>, <b>--full</b></dt> 
<dd>Just output the SpamAssassin report text to stdout, for all messages. See <b>-r</b> for details of the output format used.</dd> 
<dt><b>-s</b> <i>max_size</i>, <b>--max-size</b>=<i>max_size</i></dt> 
<dd>Set the maximum message size which will be sent to spamd -- any bigger than this threshold and the message will be returned unprocessed (default: 500 KB). If spamc gets handed a message bigger than this, it won't be passed to spamd. The maximum message size is 256 MB. <p>The size is specified in bytes, as a positive integer greater than 0. For example, <b>-s 500000</b>.</p> </dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>Produce debugging output, if spamc was built with SSL support, log SSL state information to stderr at each stage of the connection. Requires <b>-l</b> to direct log output to stderr.</dd> 
<dt><b>--connect-retries</b>=<i>retries</i></dt> 
<dd>Retry connecting to spamd <i>retries</i> times. The default is 3 times.</dd> 
<dt><b>--retry-sleep</b>=<i>sleep</i></dt> 
<dd>Sleep for <i>sleep</i> seconds between attempts to connect to spamd. The default is 1 second.</dd> 
<dt><b>--filter-retries</b>=<i>retries</i></dt> 
<dd>Retry filtering <i>retries</i> times if the spamd process fails (usually times out). This differs from <b>--connect-retries</b> in that it times out the transaction after the TCP connection has been established successfully. The default is 1 time (ie. one attempt and no retries).</dd> 
<dt><b>--filter-retry-sleep</b>=<i>sleep</i></dt> 
<dd>Sleep for <i>sleep</i> seconds between failed spamd filtering attempts. The default is 1 second.</dd> 
<dt><b>-S</b>, <b>--ssl</b></dt> 
<dd>If spamc was built with support for SSL, encrypt data to and from the spamd process with SSL; spamd must support SSL as well.</dd> 
<dt><b>--ssl-cert</b>=<i>certfile</i></dt> 
<dd>Authenticate to spamd server with a SSL client certificate. Specify the certificate file to use.</dd> 
<dt><b>--ssl-key</b>=<i>keyfile</i></dt> 
<dd>Authenticate to spamd server with a SSL client certificate. Specify the certificate key file to use.</dd> 
<dt><b>--ssl-ca-file</b>=<i>cafile</i></dt> 
<dd>Use the specified Certificate Authority certificate to verify the server certificate. The server certificate must be signed by this certificate.</dd> 
<dt><b>--ssl-ca-path</b>=<i>capath</i></dt> 
<dd>Use the Certificate Authority certificate files in the specified set of directories to verify the server certificate. The server certificate must be signed by one of these Certificate Authorities. See the man page for <b>IO::Socket::SSL</b> for additional details.</dd> 
<dt><b>-t</b> <i>timeout</i>, <b>--timeout</b>=<i>timeout</i></dt> 
<dd>Set the timeout for spamc-to-spamd communications (default: 600, 0 disables). If spamd takes longer than this many seconds to reply to a message, spamc will abort the connection and treat this as a failure to connect; in other words the message will be returned unprocessed.</dd> 
<dt><b>-n</b> <i>timeout</i>, <b>--connect-timeout</b>=<i>timeout</i></dt> 
<dd>Set the timeout for spamc-to-spamd connection establishment (default: 600, 0 disables). If spamc takes longer than this many seconds to establish a connection to spamd, spamc will abort the connection and treat this as a failure to connect; in other words the message will be returned unprocessed.</dd> 
<dt><b>-u</b> <i>username</i>, <b>--username</b>=<i>username</i></dt> 
<dd>To have spamd use per-user-config files, run spamc as the user whose config files spamd should load; by default the effective user-ID is sent to spamd. If you're running spamc as some other user, though, (eg. root, mail, nobody, cyrus, etc.) then you may use this flag to override the default.</dd> 
<dt><b>-U</b> <i>socketpath</i>, <b>--socket</b>=<i>path</i></dt> 
<dd>Connect to &quot;spamd&quot; via UNIX domain socket <i>socketpath</i> instead of a TCP/IP connection. <p>This option is not supported on Win32 platforms.</p> </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Report the version of this &quot;spamc&quot; client. If built with SSL support, an additional line will be included noting this, like so:  <pre>  SpamAssassin Client version 3.0.0-rc4
    compiled with SSL support (OpenSSL 0.9.7d 17 Mar 2004)
    </pre> </dd> 
<dt><b>-x</b>, <b>--no-safe-fallback</b></dt> 
<dd>Disables the 'safe fallback' error-recovery method, which passes through the unaltered message if an error occurs. Instead, exit with an error code, and let the MTA queue up the mails for a retry later. See also &quot;EXIT CODES&quot;. <p>This also disables the TCP fail-over behaviour from <b>-d</b>.</p> </dd> 
<dt><b>-X</b>, <b>--unavailable-tempfail</b></dt> 
<dd>When disabling 'safe fallback' with <b>-x</b>, this option will turn EX_UNAVAILABLE errors into EX_TEMPFAIL. This may allow your MTA to defer mails with a temporary SMTP error instead of bouncing them with a permanent SMTP error. See also &quot;EXIT CODES&quot;.</dd> 
<dt><b>-y</b>, <b>--tests</b></dt> 
<dd>Just output the names of the tests hit to stdout, on one line, separated by commas.</dd> 
<dt><b>-K</b></dt> 
<dd>Perform a keep-alive check of spamd, instead of a full message check.</dd> 
<dt><b>-z</b></dt> 
<dd>Use gzip compression to compress the mail message sent to &quot;spamd&quot;. This is useful for long-distance use of spamc over the internet. Note that this relies on &quot;zlib&quot; being installed on the &quot;spamc&quot; client side, and the &quot;Compress::Zlib&quot; perl module on the server side; an error will be returned otherwise.</dd> 
<dt><b>--headers</b></dt> 
<dd>Perform a scan, but instead of allowing any part of the message (header and body) to be rewritten, limit rewriting to only the message headers. This is much more efficient in bandwidth usage, since the response message transmitted back from the spamd server will not include the body. <p>Note that this only makes sense if you are using &quot;report_safe 0&quot; in the scanning configuration on the remote end; with &quot;report_safe 1&quot;, it is likely to result in corrupt messages.</p> </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The above command-line switches can also be loaded from a configuration file.</p>
<p>The format of the file is similar to the SpamAssassin rules files; blank lines and lines beginning with &quot;#&quot; are ignored. Any space-separated words are considered additions to the command line, and are prepended. Newlines are treated as equivalent to spaces. Existing command line switches will override any settings in the configuration file.</p>
<p>If the <b>-F</b> switch is specified, that file will be used. Otherwise, &quot;spamc&quot; will attempt to load spamc.conf in &quot;SYSCONFDIR&quot; (default: /etc/spamassassin). If that file doesn't exist, and the <b>-F</b> switch is not specified, no configuration file will be read.</p>
<p>Example:</p>

<pre>    # spamc global configuration file 
    
    # connect to &quot;server.example.com&quot;, port 783
    -d server.example.com
    -p 783
    # max message size for scanning = 350k
    -s 350000
</pre> <h2>EXIT CODES</h2>
<p>By default, spamc will use the 'safe fallback' error recovery method. That means, it will always exit with an exit code of 0, even if an error was encountered. If any error occurs, it will simply pass through the unaltered message.</p>
<p>The <b>-c</b> and <b>-E</b> options modify this; instead, spamc will use an exit code of 1 if the message is determined to be spam.</p>
<p>If one of the &quot;-x&quot;, &quot;-L&quot; or &quot;-C&quot; options are specified, 'safe fallback' will be disabled, and certain error conditions related to communication between spamc and spamd will result in an error code.</p>
<p>The exit codes used are as follows:</p>

<pre>    EX_USAGE        64  command line usage error
    EX_DATAERR      65  data format error       
    EX_NOINPUT      66  cannot open input
    EX_NOUSER       67  addressee unknown
    EX_NOHOST       68  host name unknown
    EX_UNAVAILABLE  69  service unavailable
    EX_SOFTWARE     70  internal software error
    EX_OSERR        71  system error (e.g., can't fork)
    EX_OSFILE       72  critical OS file missing
    EX_CANTCREAT    73  can't create (user) output file
    EX_IOERR        74  input/output error
    EX_TEMPFAIL     75  temp failure; user is invited to retry
    EX_PROTOCOL     76  remote error in protocol
    EX_NOPERM       77  permission denied
    EX_CONFIG       78  configuration error
    * The EX_TOOBIG error level is never used.  If spamc receives a message 
      that is too big, the exit code will be 0.
    EX_TOOBIG       98  message was too big to process (see --max-size)
</pre> <h2>SEE ALSO</h2>
<p><b>spamd</b>(8) <b><a href="/docs/linux/man/1-spamassassin/">spamassassin</a></b>(1) <b>Mail::SpamAssassin</b>(3)</p> <h2>PREREQUISITES</h2>
<p>&quot;Mail::SpamAssassin&quot;</p> <h2>AUTHORS</h2>
<p>The SpamAssassin(tm) Project &lt;https://spamassassin.apache.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>SpamAssassin is distributed under the Apache License, Version 2.0, as described in the file &quot;LICENSE&quot; included with the distribution.</p>
