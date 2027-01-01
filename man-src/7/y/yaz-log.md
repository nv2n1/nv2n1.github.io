---
title: "yaz-log(7)"
name: "yaz-log"
section: "7"
letter: "y"
url: "/docs/linux/man/7-yaz-log/"
description: "yaz-log – Log handling in all yaz-based programs"
---

<p>yaz-log – Log handling in all yaz-based programs</p> <h2>SYNOPSIS</h2>
<pre><code>yaz-XXXX [-v loglevel,...] [-l logfile]</code></pre><h2>DESCRIPTION</h2>
<p>All YAZ-based programs use a common log subsystem, and should support common command line options for controlling it. This man page documents those.</p> <h2>OPTIONS</h2>
<p>-l<i> logfile</i></p>
<p>Specify the file where the log is to be written. If none is specified, stderr is used. The log is appended to this file. If the file grows overly large, it is silently rotated: It is renamed to <i>logfile</i>.1, <i>logfile</i>.2, .., 9 (old such file is deleted), and a new file is opened. The limit defaults to 1GB, but can be set by the program. The rotating limit can be specified with option -r for the YAZ frontend server (yaz-ztest).</p><p>Rotation can also be implicitly enabled by using a filename which gets changed for a given date, due to substitutions as given by the <a href="/docs/linux/man/3-strftime/">strftime</a>(3) function.</p> <p>-v<i> loglevel</i></p>
<p>Specify the logging level. The argument is a set of log level names, separated by commas (no whitespace!), optionally preceded by a '-' to negate that level. Most programs have their own default, often containing fatal,warn,log, and some application-specific values. The default list can be cleared with the word none, or individual bits can be removed by prefixing them with a dash '-'.</p> <h2>LOG LEVELS TO CONTROL LOGGING</h2>
<p>Some of the log levels control the way the log is written.</p>
<p>flush causes the log to be flushed after every write. This can have serious implications to performance, and should not be used in production. On the other hand, when debugging a program crash, this can be extremely useful. The option debug implies flush as well.</p>
<p>notime prevents the writing of time stamps. This is intended for automatic test scripts, which should produce predictable log files that are easy to compare.</p> <h2>GENERAL LOG LEVELS IN YAZ ITSELF</h2>
<p>YAZ itself uses the following log levels:</p>
<p>fatal for fatal errors, that prevent further execution of the program.</p>
<p>warn for warnings about things that should be corrected.</p>
<p>debug for debugging. This flag may be used temporarily when developing or debugging yaz, or a program that uses yaz. It is practically deprecated, you should be defining and using your own log levels (see below).</p>
<p>all turns on almost all hard-coded log levels.</p>
<p>loglevel logs information about the log levels used by the program. Every time the log level is changed, lists all bits that are on. Every time a module asks for its log bits, this is logged. This can be used for getting an idea of what log levels are available in any program that uses yaz-log. Start the program with -v none,loglevel, and do some common operations with it. Another way is to grep for <b>yaz_log_module_level</b> in the source code, as in</p>
 <pre>      find . -name '*.[ch]' -print |
         xargs grep yaz_log_module_level |
         grep '&quot;' |
         cut -d'&quot;' -f2 |
         sort -u
   </pre> <p>eventl, malloc, nmem, odr are used internally for debugging yaz.</p> <h2>LOG LEVELS FOR CLIENTS</h2>
<p>zoom logs the calls to the zoom API, which may be useful in debugging client applications.</p> <h2>LOG LEVELS FOR SERVERS</h2>
<p>server logs the server functions on a high level, starting up, listening on a port, etc.</p>
<p>session logs individual sessions (connections).</p>
<p>request logs a one-liner for each request (init, search, etc.).</p>
<p>requestdetail logs the details of every request, before it is passed to the back-end, and the results received from it.</p>
<p>Each server program (zebra, etc.) is supposed to define its own log levels in addition to these. As they depend on the server in question, they can not be described here. See above how to find out about them.</p> <h2>LOGGING EXAMPLES</h2>
<p>See what log levels yaz-ztest is using:</p>
 <pre>    yaz-ztest -1 -v none,loglevel
    14:43:29-23/11 [loglevel] Setting log level to 4096 = 0x00001000
    14:43:29-23/11 [loglevel] Static  log bit 00000001 'fatal' is off
    14:43:29-23/11 [loglevel] Static  log bit 00000002 'debug' is off
    14:43:29-23/11 [loglevel] Static  log bit 00000004 'warn' is off
    14:43:29-23/11 [loglevel] Static  log bit 00000008 'log' is off
    14:43:29-23/11 [loglevel] Static  log bit 00000080 'malloc' is off
    14:43:29-23/11 [loglevel] Static  log bit 00000800 'flush' is off
    14:43:29-23/11 [loglevel] Static  log bit 00001000 'loglevel' is ON
    14:43:29-23/11 [loglevel] Static  log bit 00002000 'server' is off
    14:43:29-23/11 [loglevel] Dynamic log bit 00004000 'session' is off
    14:43:29-23/11 [loglevel] Dynamic log bit 00008000 'request' is off
    14:44:13-23/11 yaz-ztest [loglevel] returning log bit 0x4000 for 'session'
    14:44:13-23/11 yaz-ztest [loglevel] returning log bit 0x2000 for 'server'
    14:44:13-23/11 yaz-ztest [loglevel] returning NO log bit for 'eventl'
    14:44:20-23/11 yaz-ztest [loglevel] returning log bit 0x4000 for 'session'
    14:44:20-23/11 yaz-ztest [loglevel] returning log bit 0x8000 for 'request'
    14:44:20-23/11 yaz-ztest [loglevel] returning NO log bit for 'requestdetail'
    14:44:20-23/11 yaz-ztest [loglevel] returning NO log bit for 'odr'
    14:44:20-23/11 yaz-ztest [loglevel] returning NO log bit for 'ztest'
   </pre> <p>See the details of the requests for yaz-ztest</p>
 <pre>   ./yaz-ztest -1 -v requestdetail
   14:45:35-23/11 yaz-ztest [server] Adding static Z3950 listener on tcp:@:9999
   14:45:35-23/11 yaz-ztest [server] Starting server ./yaz-ztest pid=32200
   14:45:38-23/11 yaz-ztest [session] Starting session from tcp:127.0.0.1 (pid=32200)
   14:45:38-23/11 yaz-ztest [requestdetail] Got initRequest
   14:45:38-23/11 yaz-ztest [requestdetail] Id:        81
   14:45:38-23/11 yaz-ztest [requestdetail] Name:      YAZ
   14:45:38-23/11 yaz-ztest [requestdetail] Version:   2.0.28
   14:45:38-23/11 yaz-ztest [requestdetail] Negotiated to v3: srch prst del extendedServices namedresults scan sort
   14:45:38-23/11 yaz-ztest [request] Init from 'YAZ' (81) (ver 2.0.28) OK
   14:45:39-23/11 yaz-ztest [requestdetail] Got SearchRequest.
   14:45:39-23/11 yaz-ztest [requestdetail] ResultSet '1'
   14:45:39-23/11 yaz-ztest [requestdetail] Database 'Default'
   14:45:39-23/11 yaz-ztest [requestdetail] RPN query. Type: Bib-1
   14:45:39-23/11 yaz-ztest [requestdetail]  term 'foo' (general)
   14:45:39-23/11 yaz-ztest [requestdetail] resultCount: 7
   14:45:39-23/11 yaz-ztest [request] Search Z: @attrset Bib-1 foo  OK:7 hits
   14:45:41-23/11 yaz-ztest [requestdetail] Got PresentRequest.
   14:45:41-23/11 yaz-ztest [requestdetail] Request to pack 1+1 1
   14:45:41-23/11 yaz-ztest [requestdetail] pms=1048576, mrs=1048576
   14:45:41-23/11 yaz-ztest [request] Present: [1] 1+1  OK 1 records returned
   </pre>  <h2>LOG FILENAME EXAMPLES</h2>
<p>A file with format my_YYYYMMDD.log (where Y, M, D is year, month, and day digits) is given as follows: -l my_%Y%m%d.log . And since the filename is depending on day, rotation will occur on midnight.</p>
<p>A weekly log could be specified as -l my_%Y%U.log.</p> <h2>FILES</h2>
<p><i>prefix</i>/include/yaz/log.h <i>prefix</i>/src/log.c</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-yaz/">yaz</a></b>(7) <b>yaz-ztest</b>(8) <b><a href="/docs/linux/man/1-yaz-client/">yaz-client</a></b>(1) <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3)</p> <h2>AUTHORS</h2>
<p><b>Index Data</b></p>
