---
title: "pmlogpaste(1)"
name: "pmlogpaste"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmlogpaste/"
description: "pmlogpaste – paste text into a metric in a PCP archive"
---

<p><b>pmlogpaste</b> - paste text into a metric in a PCP archive</p> <h2>SYNOPSIS</h2>
<pre><code>pmlogpaste [-?] [-f file] [-h hostname] [-l label] [-m metric] [-o outfile] [-t timezone]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmlogpaste</b> takes input text from a file or the command line, and writes it as a metric value in a new PCP archive. This metric value is timestamped with the current time, and is stored as a string type metric.</p>
<p>The main purpose of this tool is to take captured output and preserve this in a PCP archive. This allows, for example, the output of a benchmark run to be stored along with performance metrics captured during that run, in a single archive. Archives can be merged using the <b><a href="/docs/linux/man/1-pmlogextract/">pmlogextract</a></b>(1) utility.</p>
<p><b>pmlogpaste</b> uses the <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3) library interfaces internally, which support the creation of archives from external sources of performance data.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-f</b> <i>file</i>, <b>--file</b>=<i>file</i></dt> 
<dd>File with input text to be archived, or ``-'' for standard input.</dd> 
<dt><b>-h</b> <i>hostname</i>, <b>--hostname</b>=<i>hostname</i></dt> 
<dd>Source host name for the archive. The default value is the local host name, or ``localhost'' if that cannot be obtained.</dd> 
<dt><b>-l</b> <i>label</i>, <b>--label</b>=<i>label</i></dt> 
<dd>Add context labels to the generated archive. This option can be presented multiple times to produce multiple labels in the archive. The <i>label</i> should be in the form <i>name:value</i>.</dd> 
<dt><b>-m</b> <i>metric</i>, <b>--metric</b>=<i>metric</i></dt> 
<dd>Metric name for the archive. The default metric name is <i>paste.value</i>.</dd> 
<dt><b>-o</b> <i>outfile</i>, <b>--outfile</b>=<i>outfile</i></dt> 
<dd>Archive output file. The default archive name is <i>paste</i>.</dd> 
<dt><b>-t</b> <i>timezone</i>, <b>--timezone</b>=<i>timezone</i></dt> 
<dd>Source timezone for the archive archive. The default value is the local timezone.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmlogextract/">pmlogextract</a></b>(1) and <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3).</p>
