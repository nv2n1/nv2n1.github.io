---

title: "varnishlog(1)"
name: "varnishlog"
section: "1"
letter: "v"
url: "/docs/linux/man/1-varnishlog/"
description: "varnishlog – Display Varnish logs"
---

<p>varnishlog - Display Varnish logs</p> <h2>SYNOPSIS</h2>
<pre><code>varnishlog [-a] [-A] [-b] [-c] [-C] [-d] [-D] [-E] [-g
    &lt;session|request|vxid|raw&gt;] [-h] [-i &lt;taglist&gt;] [-I
    &lt;[taglist:]regex&gt;] [-k &lt;num&gt;] [-L &lt;limit&gt;] [-n
    &lt;workdir&gt;] [-P &lt;file&gt;] [-Q &lt;file&gt;] [-q &lt;query&gt;] [-r
    &lt;filename&gt;] [-R &lt;limit[/duration]&gt;] [-t &lt;seconds|off&gt;] [-T
    &lt;seconds&gt;] [-u] [-v] [-V] [-w &lt;filename&gt;] [-x &lt;taglist&gt;]
    [-X &lt;[taglist:]regex&gt;]</code></pre><h2>OPTIONS</h2>
<p>The following options are available:</p> <dl> 
<dt><b>-a</b></dt> 
<dd>When writing output to a file with the -w option, append to it rather than overwrite it. This option has no effect without the -w option.</dd> 
<dt><b>-A</b></dt> 
<dd>When writing output to a file with the -w option, output data in ascii format. This option has no effect without the -w option.</dd> 
<dt><b>-b</b></dt> 
<dd>Only display transactions and log records coming from backend communication.</dd> 
<dt><b>-c</b></dt> 
<dd>Only display transactions and log records coming from client communication.</dd> 
<dt><b>-C</b></dt> 
<dd>Do all regular expression and string matching caseless.</dd> 
<dt><b>-d</b></dt> 
<dd>Process log records at the head of the log and exit.</dd> 
<dt><b>-D</b></dt> 
<dd>Daemonize.</dd> 
<dt><b>-E</b></dt> 
<dd>Display ESI transactions and other types of sub-requests. This implies the -c option and includes other client transactions.</dd> 
<dt><b>-g</b><i> &lt;session|request|vxid|raw&gt;</i></dt> 
<dd>The grouping of the log records. The default is to group by vxid.</dd> 
<dt><b>-h</b></dt> 
<dd>Print program usage and exit</dd> 
<dt><b>-i</b><i> &lt;taglist&gt;</i></dt> 
<dd>Include log records of these tags in output. Taglist is a comma-separated list of tag globs. Multiple -i options may be given. <p>If a tag include option is the first of any tag selection options, all tags are first marked excluded.</p> </dd> 
<dt><b>-I</b><i> &lt;[taglist:]regex&gt;</i></dt> 
<dd>Include by regex matching. Output only records matching taglist and regular expression. Applies to any tag if taglist is absent. Multiple -I options may be given. <p>If a tag include option is the first of any tag selection options, all tags are first marked excluded.</p> </dd> 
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
<dt><b>-T</b><i> &lt;seconds&gt;</i></dt> 
<dd>Sets the transaction timeout in seconds. This defines the maximum number of seconds elapsed between a Begin tag and the End tag. If the timeout expires, a warning record is synthesized and the transaction is force completed. Defaults to 120 seconds.</dd> 
<dt><b>-u</b></dt> 
<dd>When writing output to a file with the -w option, output data is not buffered. This option has no effect without the -w option.</dd> 
<dt><b>-v</b></dt> 
<dd>Use verbose output on record set printing, giving the VXID on every log line. Without this option, the VXID will only be given on the header of that transaction.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b>-w</b><i> &lt;filename&gt;</i></dt> 
<dd>Redirect output to file. The file will be overwritten unless the -a option was specified. If the application receives a SIGHUP in daemon mode the file will be reopened allowing the old one to be rotated away. The file can then be read by varnishlog and other tools with the -r option, unless the -A option was specified. This option is required when running in daemon mode. If the filename is -, varnishlog writes to the standard output and cannot work as a daemon.</dd> 
<dt><b>-x</b><i> &lt;taglist&gt;</i></dt> 
<dd>Exclude log records of these tags in output. Taglist is a comma-separated list of tag globs. Multiple -x options may be given.</dd> 
<dt><b>-X</b><i> &lt;[taglist:]regex&gt;</i></dt> 
<dd>Exclude by regex matching. Do not output records matching taglist and regular expression. Applies to any tag if taglist is absent. Multiple -X options may be given.</dd> 
<dt><b>--optstring</b></dt> 
<dd>Print the optstring parameter to <b><a href="/docs/linux/man/3-getopt/">getopt</a>(3)</b> to help writing wrapper scripts.</dd>
</dl><h2>SIGNALS</h2> <ul> <li>SIGHUP <p>Rotate the log file (see -w option) in daemon mode, abort the loop and die gracefully when running in the foreground.</p> </li> <li>SIGUSR1 <p>Flush any outstanding transactions</p> </li>
</ul><h2>SEE ALSO</h2> <ul> <li><i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishhist/">varnishhist</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishncsa/">varnishncsa</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishstat/">varnishstat</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishtop/">varnishtop</a>(1)</i></li> <li><i><a href="/docs/linux/man/7-vsl/">vsl</a>(7)</i></li> <li><i><a href="/docs/linux/man/7-vsl-query/">vsl-query</a>(7)</i></li>
</ul><h2>HISTORY</h2>
<p>The varnishlog utility was developed by Poul-Henning Kamp &lt;&lt;phk@phk.freebsd.dk&gt;&gt; in cooperation with Verdens Gang AS and Varnish Software AS. This manual page was initially written by Dag-Erling Smørgrav, and later updated by Per Buer and Martin Blix Grydeland.</p> <h2>COPYRIGHT</h2>
<p>This document is licensed under the same licence as Varnish itself. See LICENCE for details.</p> <ul> <li>Copyright (c) 2006 Verdens Gang AS</li> <li>Copyright (c) 2006-2015 Varnish Software AS</li>
</ul>
