---
title: "pmlogsize(1)"
name: "pmlogsize"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmlogsize/"
description: "pmlogsize – report sizes for parts of PCP archive(s)"
---

<p><b>pmlogsize</b> - report sizes for parts of PCP archive(s)</p> <h2>SYNOPSIS</h2>
<pre><code>pmlogsize [-drv?] [-D debug] [-x threshold] archive [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmlogsize</b> prints information about the size of the index, metadata and data sections of a Performance Co-Pilot (PCP) archive. The output is intended to guide improvements in archive encoding format for PCP developers and to help trim <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) configuration files to remove metrics that are bloating the PCP archives with low-value data in production environments.</p>
<p>The <i>archive</i> arguments can be any mixture of the names of the physical files of a PCP archive or the basename that is common to all the component physical files in a single archive. In the latter case <i>archive</i> is replaced by a list of all of the matching component file names.</p>
<p>Note the semantics is a little different to other PCP tools in that <b>foo.meta</b> means <b>just</b> the file <b>foo.meta</b>, not <b>foo.index</b>, <b>foo.meta</b>, <b>foo.0</b>, etc.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-d</b>, <b>--detail</b></dt> 
<dd>Enable detailed reporting. This means space per instance domain in a metadata file and space per metric (for values) in a data file.</dd> 
<dt><b>-r</b>, <b>--replication</b></dt> 
<dd>Display additional information about possible replicated values in the data file and replicated instances in the metadata file. This option implies <b>-d</b>.</dd> 
<dt><b>-x</b> <i>threshold</i>, <b>--threshold</b>=<i>threshold</i></dt> 
<dd>With <b>-d</b> (or <b>-r</b>), cut off the report after at least <i>threshold</i> percent of the associated space (metric values or instance domains) has been reported. The default behaviour is equivalent to <i>threshold</i> being set to <b>100</b>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable verbose mode. This option can be provided more than once for additional verbosity.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmlogcheck/">pmlogcheck</a></b>(1), <b>pmlogdump</b>(1) and <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1).</p>
