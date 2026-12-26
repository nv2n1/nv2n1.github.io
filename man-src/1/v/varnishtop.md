---

title: "varnishtop(1)"
name: "varnishtop"
section: "1"
letter: "v"
url: "/docs/linux/man/1-varnishtop/"
description: "varnishtop – Varnish log entry ranking"
---

<p>varnishtop - Varnish log entry ranking</p> <h2>SYNOPSIS</h2>
<pre><code>varnishtop [-1] [-b] [-c] [-C] [-d] [-E] [-f] [-g
    &lt;session|request|vxid|raw&gt;] [-h] [-i &lt;taglist&gt;] [-I
    &lt;[taglist:]regex&gt;] [-L &lt;limit&gt;] [-n &lt;workdir&gt;] [-p
    &lt;period&gt;] [-Q &lt;file&gt;] [-q &lt;query&gt;] [-r &lt;filename&gt;]
    [-t &lt;seconds|off&gt;] [-T &lt;seconds&gt;] [-x &lt;taglist&gt;] [-X
    &lt;[taglist:]regex&gt;] [-V]</code></pre><h2>DESCRIPTION</h2>
<p>The varnishtop utility reads <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i> shared memory logs and presents a continuously updated list of the most commonly occurring log entries. With suitable filtering using the <b>-I</b>, <b>-i</b>, <b>-X</b> and <b>-x</b> options, it can be used to display a ranking of requested documents, clients, user agents, or any other information which is recorded in the log.</p>
<p>The following options are available:</p> <dl> 
<dt><b>-1</b></dt> 
<dd>Instead of a continuously updated display, print the statistics once and exit. Implies <b>-d</b>.</dd> 
<dt><b>-b</b></dt> 
<dd>Only display transactions and log records coming from backend communication.</dd> 
<dt><b>-c</b></dt> 
<dd>Only display transactions and log records coming from client communication.</dd> 
<dt><b>-C</b></dt> 
<dd>Do all regular expression and string matching caseless.</dd> 
<dt><b>-d</b></dt> 
<dd>Process log records at the head of the log.</dd> 
<dt><b>-E</b></dt> 
<dd>Display ESI transactions and other types of sub-requests. This implies the -c option and includes other client transactions.</dd> 
<dt><b>-f</b></dt> 
<dd>Sort and group only on the first field of each log entry. For log entries in the form <b>prefix: value</b> it is the prefix without the colon that is sorted and grouped. This is useful when displaying e.g. ReqStart entries, where the first field is the client IP address.</dd> 
<dt><b>-g</b><i> &lt;session|request|vxid|raw&gt;</i></dt> 
<dd>The grouping of the log records. The default is to group by vxid.</dd> 
<dt><b>-h</b></dt> 
<dd>Print program usage and exit</dd> 
<dt><b>-i</b><i> &lt;taglist&gt;</i></dt> 
<dd>Include log records of these tags in output. Taglist is a comma-separated list of tag globs. Multiple -i options may be given. <p>If a tag include option is the first of any tag selection options, all tags are first marked excluded.</p> </dd> 
<dt><b>-I</b><i> &lt;[taglist:]regex&gt;</i></dt> 
<dd>Include by regex matching. Output only records matching taglist and regular expression. Applies to any tag if taglist is absent. Multiple -I options may be given. <p>If a tag include option is the first of any tag selection options, all tags are first marked excluded.</p> </dd> 
<dt><b>-L</b><i> &lt;limit&gt;</i></dt> 
<dd>Sets the upper limit of incomplete transactions kept before the oldest transaction is force completed. A warning record is synthesized when this happens. This setting keeps an upper bound on the memory usage of running queries. Defaults to 1000 transactions.</dd> 
<dt><b>-n</b><i> &lt;workdir&gt;</i></dt> 
<dd>Specify the varnish working directory of the instance to attach to. See <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i> <b>-n</b> option documentation for additional information and defaults.</dd> 
<dt><b>-p</b><i> &lt;period&gt;</i></dt> 
<dd>Specified the number of seconds to measure over, the default is 60 seconds. The first number in the list is the average number of requests seen over this time period. This option has no effect if -1 option is also used.</dd> 
<dt><b>-Q</b><i> &lt;file&gt;</i></dt> 
<dd>Specifies the file containing the VSL query to use. When multiple -Q or -q options are specified, all queries are considered as if the 'or' operator was used to combine them.</dd> 
<dt><b>-q</b><i> &lt;query&gt;</i></dt> 
<dd>Specifies the VSL query to use. When multiple -q or -Q options are specified, all queries are considered as if the 'or' operator was used to combine them.</dd> 
<dt><b>-r</b><i> &lt;filename&gt;</i></dt> 
<dd>Read log in binary file format from this file. The file can be created with <b>varnishlog -w filename</b>. If the filename is -, logs are read from the standard input. and cannot work as a daemon.</dd> 
<dt><b>-t</b><i> &lt;seconds|off&gt;</i></dt> 
<dd>Timeout before returning error on initial VSM connection. If set the VSM connection is retried every 0.5 seconds for this many seconds. If zero the connection is attempted only once and will fail immediately if unsuccessful. If set to &quot;off&quot;, the connection will not fail, allowing the utility to start and wait indefinitely for the Varnish instance to appear. Defaults to 5 seconds.</dd> 
<dt><b>-T</b><i> &lt;seconds&gt;</i></dt> 
<dd>Sets the transaction timeout in seconds. This defines the maximum number of seconds elapsed between a Begin tag and the End tag. If the timeout expires, a warning record is synthesized and the transaction is force completed. Defaults to 120 seconds.</dd> 
<dt><b>-x</b><i> &lt;taglist&gt;</i></dt> 
<dd>Exclude log records of these tags in output. Taglist is a comma-separated list of tag globs. Multiple -x options may be given.</dd> 
<dt><b>-X</b><i> &lt;[taglist:]regex&gt;</i></dt> 
<dd>Exclude by regex matching. Do not output records matching taglist and regular expression. Applies to any tag if taglist is absent. Multiple -X options may be given.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b>--optstring</b></dt> 
<dd>Print the optstring parameter to <b><a href="/docs/linux/man/3-getopt/">getopt</a>(3)</b> to help writing wrapper scripts.</dd>
</dl><h2>EXAMPLES</h2>
<p>The following example displays a continuously updated list of the most frequently requested URLs:</p> 
<pre>varnishtop -i ReqURL
</pre>
<p>The following example displays a continuously updated list of the most commonly used user agents:</p> 
<pre>varnishtop -C -I ReqHeader:User-Agent
</pre>
<h2>SEE ALSO</h2> <ul> <li><i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishhist/">varnishhist</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishlog/">varnishlog</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishncsa/">varnishncsa</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishstat/">varnishstat</a>(1)</i></li>
</ul><h2>HISTORY</h2>
<p>The varnishtop utility was originally developed by Poul-Henning Kamp in cooperation with Verdens Gang AS and Varnish Software AS, and later substantially rewritten by Dag-Erling Smørgrav. This manual page was written by Dag-Erling Smørgrav, and later updated by Martin Blix Grydeland.</p> <h2>COPYRIGHT</h2>
<p>This document is licensed under the same licence as Varnish itself. See LICENCE for details.</p> <ul> <li>Copyright (c) 2006 Verdens Gang AS</li> <li>Copyright (c) 2006-2015 Varnish Software AS</li>
</ul>
