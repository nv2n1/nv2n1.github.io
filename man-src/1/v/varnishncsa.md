---

title: "varnishncsa(1)"
name: "varnishncsa"
section: "1"
letter: "v"
url: "/docs/linux/man/1-varnishncsa/"
description: "varnishncsa – Display Varnish logs in Apache / NCSA combined log format"
---

<p>varnishncsa - Display Varnish logs in Apache / NCSA combined log format</p> <h2>SYNOPSIS</h2>
<pre><code>varnishncsa [-a] [-b] [-c] [-C] [-d] [-D] [-E] [-F &lt;format&gt;]
    [-f &lt;formatfile&gt;] [-g &lt;request|vxid&gt;] [-h] [-j] [-k &lt;num&gt;]
    [-L &lt;limit&gt;] [-n &lt;workdir&gt;] [-P &lt;file&gt;] [-Q &lt;file&gt;]
    [-q &lt;query&gt;] [-r &lt;filename&gt;] [-R &lt;limit[/duration]&gt;] [-t
    &lt;seconds|off&gt;] [-V] [-w &lt;filename&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The varnishncsa utility reads <a href="/docs/linux/man/1-varnishd/">varnishd</a>(1) shared memory logs and presents them in the Apache / NCSA &quot;combined&quot; log format.</p>
<p>Each log line produced is based on a single Request type transaction gathered from the shared memory log. The Request transaction is then scanned for the relevant parts in order to output one log line. To filter the log lines produced, use the query language to select the applicable transactions. Non-request transactions are ignored.</p>
<p>The following options are available:</p> <dl> 
<dt><b>-a</b></dt> 
<dd>When writing output to a file, append to it rather than overwrite it. This option has no effect without the -w option.</dd> 
<dt><b>-b</b></dt> 
<dd>Log backend requests. If -c is not specified, then only backend requests will trigger log lines.</dd> 
<dt><b>-c</b></dt> 
<dd>Log client requests. This is the default. If -b is specified, then -c is needed to also log client requests</dd> 
<dt><b>-C</b></dt> 
<dd>Do all regular expression and string matching caseless.</dd> 
<dt><b>-d</b></dt> 
<dd>Process log records at the head of the log and exit.</dd> 
<dt><b>-D</b></dt> 
<dd>Daemonize.</dd> 
<dt><b>-E</b></dt> 
<dd>Show ESI requests, implies client mode.</dd> 
<dt><b>-F</b><i> &lt;format&gt;</i></dt> 
<dd>Set the output log format string.</dd> 
<dt><b>-f</b><i> &lt;formatfile&gt;</i></dt> 
<dd>Read output format from a file. Will read a single line from the specified file, and use that line as the format.</dd> 
<dt><b>-g</b><i> &lt;request|vxid&gt;</i></dt> 
<dd>The grouping of the log records. The default is to group by vxid.</dd> 
<dt><b>-h</b></dt> 
<dd>Print program usage and exit</dd> 
<dt><b>-j</b></dt> 
<dd>Make format-specifier replacements JSON-compatible. When escaping characters, use JSON-style \uXXXX escape sequences instead of C-style \xXX sequences. Empty strings will be replaced with &quot;&quot; instead of &quot;-&quot;, and empty integers will be replaced with null. Use -F or -f in combination with -j to write JSON logs.</dd> 
<dt><b>-k</b><i> &lt;num&gt;</i></dt> 
<dd>Process this number of matching log transactions before exiting.</dd> 
<dt><b>-L</b><i> &lt;limit&gt;</i></dt> 
<dd>Sets the upper limit of incomplete transactions kept before the oldest transaction is force completed. A warning record is synthesized when this happens. This setting keeps an upper bound on the memory usage of running queries. Defaults to 1000 transactions.</dd> 
<dt><b>-n</b><i> &lt;workdir&gt;</i></dt> 
<dd>Specify the varnish working directory of the instance to attach to. See <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i> <b>-n</b> option documentation for additional information and defaults.</dd> 
<dt><b>-P</b><i> &lt;file&gt;</i></dt> 
<dd>Write the process' PID to the specified file.</dd> 
<dt><b>-Q</b><i> &lt;file&gt;</i></dt> 
<dd>Specifies the file containing the VSL query to use. When multiple -Q or -q options are specified, all queries are considered as if the 'or' operator was used to combine them.</dd> 
<dt><b>-q</b><i> &lt;query&gt;</i></dt> 
<dd>Specifies the VSL query to use. When multiple -q or -Q options are specified, all queries are considered as if the 'or' operator was used to combine them.</dd> 
<dt><b>-r</b><i> &lt;filename&gt;</i></dt> 
<dd>Read log in binary file format from this file. The file can be created with <b>varnishlog -w filename</b>. If the filename is -, logs are read from the standard input. and cannot work as a daemon.</dd> 
<dt><b>-R</b><i> &lt;limit[/duration]&gt;</i></dt> 
<dd>Restrict the output to the specified limit. Transactions exceeding the limit will be suppressed. The limit is specified as the maximum number of transactions (with respect to the chosen grouping method) and an optional time period. If no duration is specified, a default of <b>s</b> is used. The duration field can be formatted as in VCL (e.g. <b>-R 10/2m</b>) or as a simple time period without the prefix (e.g. <b>-R 5/m</b>). When in <b>-g raw</b> grouping mode, this setting can not be used alongside <b>-i</b>, <b>-I</b>, <b>-x</b> or <b>-X</b>, and we advise using <b>-q</b> instead.</dd> 
<dt><b>-t</b><i> &lt;seconds|off&gt;</i></dt> 
<dd>Timeout before returning error on initial VSM connection. If set the VSM connection is retried every 0.5 seconds for this many seconds. If zero the connection is attempted only once and will fail immediately if unsuccessful. If set to &quot;off&quot;, the connection will not fail, allowing the utility to start and wait indefinitely for the Varnish instance to appear. Defaults to 5 seconds.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b>-w</b><i> &lt;filename&gt;</i></dt> 
<dd>Redirect output to file. The file will be overwritten unless the -a option was specified. If the application receives a SIGHUP in daemon mode the file will be reopened allowing the old one to be rotated away. This option is required when running in daemon mode. If the filename is -, varnishncsa writes to the standard output and cannot work as a daemon.</dd> 
<dt><b>--optstring</b></dt> 
<dd>Print the optstring parameter to <b><a href="/docs/linux/man/3-getopt/">getopt</a>(3)</b> to help writing wrapper scripts.</dd>
</dl><h2>MODES</h2>
<p>The default mode of varnishncsa is &quot;client mode&quot;. In this mode, the log will be similar to what a web server would produce in the absence of varnish. Client mode can be explicitly selected by using -c.</p>
<p>If the -b switch is specified, varnishncsa will operate in &quot;backend mode&quot;. In this mode, requests generated by varnish to the backends will be logged. Unless -c is also specified, client requests received by varnish will be ignored.</p>
<p>When running varnishncsa in both backend and client mode, it is strongly advised to include the format specifier %{Varnish:side}x to distinguish between backend and client requests.</p>
<p>Client requests that results in a pipe (ie. return(pipe) in vcl), will not generate logging in backend mode. This is because varnish is not generating requests, but blindly passes on bytes in both directions. However, a varnishncsa instance running in normal mode can see this case by using the formatter %{Varnish:handling}x, which will be 'pipe'.</p>
<p>In backend mode, some of the fields in the format string get different meanings. Most notably, the byte counting formatters (%b, %I, %O) considers varnish to be the client.</p>
<p>It is possible to keep two varnishncsa instances running, one in backend mode, and one in client mode, logging to different files.</p> <h2>FORMAT</h2>
<p>Specify the log format to use. If no format is specified the default log format is used:</p> 
<pre>%h %l %u %t &quot;%r&quot; %s %b &quot;%{Referer}i&quot; &quot;%{User-agent}i&quot;
</pre>
<p>Escape sequences \n and \t are supported.</p>
<p>Supported formatters are:</p> <dl> 
<dt><b>%b</b></dt> 
<dd>In client mode, size of response in bytes, excluding HTTP headers. In backend mode, the number of bytes received from the backend, excluding HTTP headers. In CLF format, i.e. a '-' rather than a 0 when no bytes are sent.</dd> 
<dt><b>%D</b></dt> 
<dd>In client mode, time taken to serve the request, in microseconds. In backend mode, time from the request was sent to the entire body had been received. This is equivalent to %{us}T.</dd> 
<dt><b>%H</b></dt> 
<dd>The request protocol. Defaults to HTTP/1.0 if not known.</dd> 
<dt><b>%h</b></dt> 
<dd>Remote host. Defaults to '-' if not known. In backend mode this is the IP of the backend server.</dd> 
<dt><b>%I</b></dt> 
<dd>In client mode, total bytes received from client. In backend mode, total bytes sent to the backend.</dd> 
<dt><b>%{X}i</b></dt> 
<dd>The contents of request header X. If the header appears multiple times in a single transaction, the last occurrence is used in backend mode and the first one in client mode.</dd> 
<dt><b>%l</b></dt> 
<dd>Remote logname. Always '-'.</dd> 
<dt><b>%m</b></dt> 
<dd>Request method. Defaults to '-' if not known.</dd> 
<dt><b>%{X}o</b></dt> 
<dd>The contents of response header X. If the header appears multiple times in a single transaction, the last occurrence is used in client mode and the first one in backend mode.</dd> 
<dt><b>%O</b></dt> 
<dd>In client mode, total bytes sent to client. In backend mode, total bytes received from the backend.</dd> 
<dt><b>%q</b></dt> 
<dd>The query string. Defaults to an empty string if not present.</dd> 
<dt><b>%r</b></dt> 
<dd>The first line of the request. Synthesized from other fields, so it may not be the request verbatim. See the NOTES section.</dd> 
<dt><b>%s</b></dt> 
<dd>Status sent to the client. In backend mode, status received from the backend.</dd> 
<dt><b>%t</b></dt> 
<dd>In client mode, time when the request was received, in HTTP date/time format. In backend mode, time when the request was sent.</dd> 
<dt><b>%{X}t</b></dt> 
<dd>In client mode, time when the request was received, in the format specified by X. In backend mode, time when the request was sent. The time specification format is the same as for <a href="/docs/linux/man/3-strftime/">strftime</a>(3) with these extensions:</dd>
</dl> <ul> <li><b>%{sec}</b>: number of seconds since the Epoch</li> <li><b>%{msec}</b>: number of milliseconds since the Epoch</li> <li><b>%{usec}</b>: number of milliseconds since the Epoch</li> <li><b>%{msec_frac}</b>: millisecond fraction</li> <li><b>%{usec_frac}</b>: microsecond fraction</li>
</ul>
<p>The extensions cannot be combined with each other or <a href="/docs/linux/man/3-strftime/">strftime</a>(3) in the same specification. Use multiple <b>%{X}t</b> specifications instead.</p>
<dl> 
<dt><b>%T</b></dt> 
<dd>In client mode, time taken to serve the request, in seconds. In backend mode, time from the request was sent to the entire body had been received. This is equivalent to %{s}T.</dd> 
<dt><b>%{X}T</b></dt> 
<dd>In client mode, time taken to serve the request, in the format specified by X. In backend mode, time from the request was sent to the entire body had been received. The time specification format can be one of the following: s (same as %T), ms or us (same as %D).</dd> 
<dt><b>%U</b></dt> 
<dd>The request URL without the query string. Defaults to '-' if not known.</dd> 
<dt><b>%u</b></dt> 
<dd>Remote user from auth.</dd> 
<dt><b>%{X}x</b></dt> 
<dd>Extended variables. Supported variables are:</dd>
</dl> <dl> 
<dt><b>Varnish:default_format</b></dt> 
<dd>The log format used when neither -f nor -F options are specified. Useful for appending/prepending with other formatters.</dd> 
<dt><b>Varnish:time_firstbyte</b></dt> 
<dd>Time from when the request processing starts until the first byte is sent to the client, in seconds. For backend mode: Time from the request was sent to the backend to the entire header had been received.</dd> 
<dt><b>Varnish:hitmiss</b></dt> 
<dd>In client mode, one of the 'hit' or 'miss' strings, depending on whether the request was a cache hit or miss. Pipe, pass and synth are considered misses. In backend mode, this field is blank.</dd> 
<dt><b>Varnish:handling</b></dt> 
<dd>In client mode, one of the 'hit', 'hitmiss', 'hitpass', 'miss', 'pass', 'pipe' or 'synth' strings indicating how the request was handled. In backend mode, this field is blank.</dd> 
<dt><b>Varnish:side</b></dt> 
<dd>Backend or client side. One of two values, 'b' or 'c', depending on where the request was made. In pure backend or client mode, this field will be constant.</dd> 
<dt><b>Varnish:vxid</b></dt> 
<dd>The VXID of the varnish transaction.</dd> 
<dt><b>VCL_Log:key</b></dt> 
<dd>The value set by std.log(&quot;key:value&quot;) in VCL.</dd> 
<dt><b>VSL:tag:record-prefix[field]</b></dt> 
<dd>The value of the VSL entry for the given tag-record prefix-field combination. Tag is mandatory, the other components are optional. <p>The record prefix will limit the matches to those records that have this prefix as the first part of the record content followed by a colon.</p> <p>The field will, if present, treat the log record as a white space separated list of fields, and only the nth part of the record will be matched against. Fields start counting at 1 and run up to 255.</p> <p>Defaults to '-' when the tag is not seen, the record prefix does not match or the field is out of bounds. If a tag appears multiple times in a single transaction, the first occurrence is used.</p> </dd>
</dl>
<h2>SIGNALS</h2> <ul> <li>SIGHUP <p>Rotate the log file (see -w option) in daemon mode, abort the loop and die gracefully when running in the foreground.</p> </li> <li>SIGUSR1 <p>Flush any outstanding transactions.</p> </li>
</ul><h2>NOTES</h2>
<p>The <b>%r</b> formatter is equivalent to <b>%m http://%{Host}i%U%q %H</b>. This differs from the Apache HTTP Server <b>%r</b> behavior, equivalent to <b>%m %U%q</b> <b>%H</b>.</p>
<p>Note that request fields are collected on a first match basis in client mode and last match basis in backend mode. Similarly, response fields are collected on a first match basis in backend mode and last match basis in client mode.</p>
<p>In other words, request headers are logged as they were received from the client and as they were sent to the backend, while response headers are logged as they were sent to the client and as they were received from the backend.</p>
<p>Furthermore, these rules also apply to items that appear multiple times in a transaction. For example, if a header appears multiple times in a client request, the first occurrence is logged in client mode, while in backend mode the last occurrence is logged.</p> <h2>EXAMPLE</h2>
<p>Log the second field of the Begin record, corresponding to the VXID of the parent transaction:</p> 
<pre>varnishncsa -F &quot;%{VSL:Begin[2]}x&quot;
</pre>
<p>Log the entire Timestamp record associated with the processing length:</p> 
<pre>varnishncsa -F &quot;%{VSL:Timestamp:Process}x&quot;
</pre>
<p>Log in JSON, using the -j flag to ensure that the output is valid JSON for all inputs:</p> 
<pre>varnishncsa -j -F '{&quot;size&quot;: %b, &quot;time&quot;: &quot;%t&quot;, &quot;ua&quot;: &quot;%{User-Agent}i&quot;}'
</pre>
<h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i> <i><a href="/docs/linux/man/1-varnishlog/">varnishlog</a>(1)</i> <i><a href="/docs/linux/man/1-varnishstat/">varnishstat</a>(1)</i> <i><a href="/docs/linux/man/7-vsl-query/">vsl-query</a>(7)</i> <i><a href="/docs/linux/man/7-vsl/">vsl</a>(7)</i></p> <h2>HISTORY</h2>
<p>The varnishncsa utility was developed by Poul-Henning Kamp in cooperation with Verdens Gang AS and Varnish Software AS. This manual page was initially written by Dag-Erling Smørgrav &lt;&lt;des@des.no&gt;&gt;, and later updated by Martin Blix Grydeland and Pål Hermunn Johansen.</p> <h2>COPYRIGHT</h2>
<p>This document is licensed under the same licence as Varnish itself. See LICENCE for details.</p> <ul> <li>Copyright (c) 2006 Verdens Gang AS</li> <li>Copyright (c) 2006-2016 Varnish Software AS</li>
</ul>
