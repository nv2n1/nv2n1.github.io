---
title: "pmjson(1)"
name: "pmjson"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmjson/"
description: "pmjson – Performance Co-Pilot JSON dumping utility"
---

<p><b>pmjson</b> - Performance Co-Pilot JSON dumping utility</p> <h2>SYNOPSIS</h2>
<pre><code>pmjson [-mnpqyV?] [-D debug] [-i infile] [-o outfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmjson</b> is used to manipulate JSON (JavaScript Object Notation) formatted text used in the Performance Co-Pilot (PCP toolkit). It can produce minimal and human readable output formats when it is supplied with valid JSON input.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-i</b> <i>infile</i>, <b>--in</b>=<i>infile</i></dt> 
<dd>JSON formatted input <i>infile</i> - path to a file from which input should be read. If this option is omitted, then <b>pmjson</b> will read from the standard input stream.</dd> 
<dt><b>-m</b>, <b>--minimal</b></dt> 
<dd>Produce JSON output with all superfluous whitespace removed from the resulting JSON string.</dd> 
<dt><b>-o</b> <i>outfile</i>, <b>--out</b>=<i>outfile</i></dt> 
<dd>Formatted output is written to the named <i>outfile</i>. If this option is omitted, then <b>pmjson</b> will write to the standard output stream.</dd> 
<dt><b>-n</b>, <b>--not-pretty</b></dt> 
<dd>Produce JSON output in raw, monochromatic format (default if output is being sent to a file).</dd> 
<dt><b>-p</b>, <b>--pretty</b></dt> 
<dd>Produce JSON output in a human-friendly format (default if output is on a terminal).</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Verify the input as valid JSON only, no output is produced.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-y</b>, <b>--yaml</b></dt> 
<dd>Produce YAML-like output, a human-readable format with less syntactic sugar than JSON.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
