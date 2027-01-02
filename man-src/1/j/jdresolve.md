---
title: "jdresolve(1)"
name: "jdresolve"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jdresolve/"
description: "jdresolve – resolves IP addresses into hostnames"
---

<p>jdresolve – resolves IP addresses into hostnames</p> <h2>SYNOPSIS</h2>
<p>jdresolve [-h] [-v] [-n] [-r] [-a] [-d &lt;level&gt;] [-m &lt;mask&gt;] [-l &lt;line cache&gt;] [-t &lt;timeout&gt;] [-p] [-s &lt;number of sockets&gt;] [--database=&lt;db path&gt;] &lt;LOG FILE&gt;</p><p>jdresolve [--help] [--version] [--nostats] [--recursive] [--anywhere] [--debug=&lt;level&gt;] [--mask=&lt;mask&gt;] [--linecache=&lt;line cache&gt;] [--timeout=&lt;timeout&gt;] [--sockets=&lt;number of sockets&gt;] [--database=&lt;db path&gt;] [--dbfirst] [--dbonly] [--dumpdb] [--mergedb] [--expiredb=&lt;hours&gt;] [--unresolved] [--progress] &lt;LOG FILE&gt;</p><h2>DESCRIPTION</h2>
<p><b>jdresolve</b> resolves IP addresses to hostnames. Any file format is supported, including those where the line does not begin with the IP address. One of the strongest features of the program is the support for recursion, which can drastically reduce the number of unresolved hosts by faking a hostname based on the network that the IP belongs to. DNS queries are sent in parallel, which means that you can decrease run time by increasing the number of simultaneous sockets used (given a fast enough machine and available bandwidth ). By using the database support, performance can be increased even further, by using cached data from previous runs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>produces a short help message</dd> 
<dt><b>-v, --version</b></dt> 
<dd>display version information</dd> 
<dt><b>-n, --nostats</b></dt> 
<dd>don't display stats after processing</dd> 
<dt><b>-r, --recursive</b></dt> 
<dd>recurse into C, B and A classes when there is no PTR (default is no recursion)</dd> 
<dt><b>-d, --debug=&lt;debug-level</b>&gt;</dt> 
<dd>debug mode - no file output, just statistics during run (verbosity level range: 1-3)</dd> 
<dt><b>-t, --timeout=&lt;seconds</b>&gt;</dt> 
<dd>timeout in seconds for each host resolution (default is 30 seconds)</dd> 
<dt><b>-l, --linecache=&lt;lines</b>&gt;</dt> 
<dd>numbers of lines to cache in memory (default is 10000</dd> 
<dt><b>-s, --sockets=&lt;sockets</b>&gt;</dt> 
<dd>maximum number of concurrent sockets (use ulimit -a to check the max allowed for your operating system - defaults to 64)</dd> 
<dt><b>-m, --mask=&lt;mask</b>&gt;</dt> 
<dd>&lt;mask&gt; accepts %i for IP and %c for class owner, e.g. &quot;somewhere.in.%c&quot; or &quot;%i.in.%c&quot; (default is &quot;%i.%c&quot;)</dd> 
<dt><b>-a, --anywhere</b></dt> 
<dd>resolves IPs found anywhere on a line (will resolve all IPs if there is more than one)</dd> 
<dt><b>-p, --progress</b></dt> 
<dd>prints a nice progress bar indicating the status of the resolve operations</dd> 
<dt><b>--database=&lt;db path</b>&gt;</dt> 
<dd>path to database that holds resolved hosts/classes</dd> 
<dt><b>--dbfirst</b></dt> 
<dd>check if we have resolved entries in the database before sending out DNS queries</dd> 
<dt><b>--dbonly</b></dt> 
<dd>don't send DNS queries, use only resolved data in the database</dd> 
<dt><b>--dumpdb</b></dt> 
<dd>dumps a database to STDOUT</dd> 
<dt><b>--mergedb</b></dt> 
<dd>merges resolved IP/classes from a file (or STDIN) with a database</dd> 
<dt><b>--expiredb=&lt;hours</b>&gt;</dt> 
<dd>expires entries in the database that are older than &lt;hours&gt; hours</dd> 
<dt><b>--unresolved</b></dt> 
<dd>won't attempt to resolve IPs, only lists those that were not resolved</dd> 
<dt><b>&lt;LOG FILE</b>&gt;</dt> 
<dd>the log filename or '-' for STDIN</dd>
</dl> <h2>EXAMPLES</h2>
<pre>    jdresolve access_log &gt; resolved_log 
    jdresolve -r -s 128 access_log &gt; resolved_log
    jdresolve -r --database hosts.db access_log &gt; res_log
</pre> <h2>SEE ALSO</h2>
<p><i>rhost</i>(1)</p> <h2>AUTHOR</h2>
<p><b>jdresolve</b> was written by John D. Rowell &lt;me@jdrowell.com&gt;, and is licensed under the terms of the GNU General Public License.</p>
<p>The original version of this man page was written by Craig Sanders &lt;cas@taz.net.au&gt;, for the Debian GNU/Linux package of jdresolve, and is also licensed under the terms of the GNU GPL.</p>
