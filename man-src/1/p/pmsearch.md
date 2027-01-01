---
title: "pmsearch(1)"
name: "pmsearch"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmsearch/"
description: "pmsearch – help text and names search for metrics, instances and instance domains"
---

<p><b>pmsearch</b> - help text and names search for metrics, instances and instance domains</p> <h2>SYNOPSIS</h2>
<pre><code>pmsearch [-CdinqsStTV?] [-c config] [-D debug] [-h host] [-p port] [-N number] [-O offset] [query | indom]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmsearch</b> performs full text search queries to find metrics using names and help text from metrics, instance domains and instances.</p>
<p>It makes use of capabilities of the Performance Co-Pilot (PCP) <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1) service, the Valkey distributed key-value store and associated ValkeySearch module.</p>
<p>Note that in order to use these services, it is <b>mandatory</b> that <b>pmproxy</b> is communicating with a Valkey key-value server that has the <i>valkey-search.so</i> module loaded. When configured to do so, <b>pmproxy</b> will then automatically index PCP metric names, instance names, metric and instance domain help text into the ValkeySearch store, from PCP archives that it discovers locally. Refer to <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) and <b>pmlogger_daily</b>(1) for further details.</p>
<p>By default <b>pmsearch</b> communicates with a local key-value server however the <b>-h</b> and <b>-p</b> options can be used to specify an alternate Valket instance. If this instance is a node of a Valkey cluster, all other instances in the cluster will be discovered and used automatically.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>config</i>, <b>--config</b>=<i>config</i></dt> 
<dd>Specify the <i>config</i> file to use.</dd> 
<dt><b>-C</b>, <b>--no-colour</b></dt> 
<dd>No highlighting in results text.</dd> 
<dt><b>-d</b>, <b>--docid</b></dt> 
<dd>Report document ID of each search result. Documents are identified using a unique SHA-1 hash which is always displayed in a 40-hexdigit human readable form.</dd> 
<dt><b>-h</b> <i>host</i>, <b>--host</b>=<i>host</i></dt> 
<dd>Connect to the key-value server at <i>host</i>, rather than the one the localhost.</dd> 
<dt><b>-i</b>, <b>--info</b></dt> 
<dd>Report search engine internal metrics.</dd> 
<dt><b>-n</b>, <b>--indom</b></dt> 
<dd>Perform an <i>instance</i> <i>domain</i> related entities search</dd> 
<dt><b>-N</b> <i>N</i>, <b>--number</b>=<i>N</i></dt> 
<dd>Return <i>N</i>, search results at most.</dd> 
<dt><b>-O</b> <i>N</i>, <b>--offset</b>=<i>N</i></dt> 
<dd>Paginated results from given offset.</dd> 
<dt><b>-p</b> <i>port</i>, <b>--port</b>=<i>port</i></dt> 
<dd>Connect to the key-value server at <i>port</i>, rather than the default <b>6379</b>.</dd> 
<dt><b>-q</b>, <b>--query</b></dt> 
<dd>Perform a general text search (default).</dd> 
<dt><b>-s</b>, <b>--suggest</b></dt> 
<dd>Perform a name suggestion search</dd> 
<dt><b>-S</b>, <b>--score</b></dt> 
<dd>Report score (rank) of each result.</dd> 
<dt><b>-T</b>, <b>--total</b></dt> 
<dd>Report total number of of search results.</dd> 
<dt><b>-t</b>, <b>--times</b></dt> 
<dd>Report elapsed search execution time.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>EXAMPLES</h2> <pre>$ pmsearch kernel idle
Type: metric
Name: <b>kernel</b>.all.cpu.<b>idle</b>
One line: total <b>idle</b> CPU time from /proc/stat for all CPUs
Type: metric
Name: <b>kernel</b>.all.idletime
One line: time the current <b>kernel</b> has been <b>idle</b> since boot
Type: metric
Name: <b>kernel</b>.percpu.cpu.<b>idle</b>
InDom: 60.0
One line: percpu <b>idle</b> CPU time metric from /proc/stat</pre> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) and <b>pmlogger_daily</b>(1).</p>
