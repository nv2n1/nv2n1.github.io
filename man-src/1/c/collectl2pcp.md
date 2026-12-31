---

title: "collectl2pcp(1)"
name: "collectl2pcp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-collectl2pcp/"
description: "collectl2pcp – import collectl data to a PCP archive"
---

<p><b>collectl2pcp</b> - import collectl data to a PCP archive</p> <h2>SYNOPSIS</h2>
<pre><code>collectl2pcp [-fv?] [-D debug] file [file ...] archive</code></pre><h2>DESCRIPTION</h2>
<p><b>collectl2pcp</b> reads raw <b><a href="/docs/linux/man/1-collectl/">collectl</a></b>(1) data from each <i>file</i> and creates a new PCP archive with basename <i>archive</i>. Each input <i>file</i> may be gzipped (with <b>.gz</b> suffix). The PCP <i>archive</i> and at least one input <i>file</i> are required arguments.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Overwrite <i>archive</i> (and the index and meta files) if it already exists.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Report progress and errors verbosely. This also reports a count of unsupported metric data in the <b><a href="/docs/linux/man/1-collectl/">collectl</a></b>(1) input file(s), which is normally silently skipped.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd> 
<dt><i>file</i> [<i>file</i> ...]</dt> 
<dd>These are the <b><a href="/docs/linux/man/1-collectl/">collectl</a></b>(1) input files. If more than one is given, they must contain data for the same host and be given in time-stamp chronological order on the command line. Note that when <b><a href="/docs/linux/man/1-collectl/">collectl</a></b>(1) is run as a service, it normally creates files with date based names that will sort chronologically (e.g. <b>/var/log/collectl/*.gz</b> will be sorted correctly).</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-collectl/">collectl</a></b>(1), <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
