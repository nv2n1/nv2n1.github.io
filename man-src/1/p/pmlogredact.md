---
title: "pmlogredact(1)"
name: "pmlogredact"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmlogredact/"
description: "pmlogredact – remove sensitive information from PCP archives"
---

<p><b>pmlogredact</b> - remove sensitive information from PCP archives</p> <h2>SYNOPSIS</h2>
<pre><code>pmlogredact [-vx?] [-D debug] [-c config] inarch [outarch]</code></pre><h2>DESCRIPTION</h2>
<p>Performance Co-Pilot (PCP) archives may contain a wealth of information collected from across all components of a system.</p>
<p>Some of this information may be deemed sensitive outside the context of the original collection for analysis of system performance. Examples of sensitive information might include user names, paths to user home directories (that may imply user names), hostnames, IP addresses, MAC addresses, command line arguments, process environment variables, etc.</p>
<p><b>pmlogredact</b> may be used to remove sensitive information before archives are shipped to another organization, or stored in another geography, or to meet regulatory or privacy compliance. The output archive <i>outarch</i> is the redacted version of the input archive <i>inarch</i>.</p>
<p><b>pmlogredact</b> is a thin wrapper around <b><a href="/docs/linux/man/1-pmlogrewrite/">pmlogrewrite</a></b>(1), and so the configuration files for <b>pmlogredact</b> follow the same syntax as the configuration files for <b><a href="/docs/linux/man/1-pmlogrewrite/">pmlogrewrite</a></b>(1).</p>
<p>There are a default set of redaction rules in the <i>$PCP_VAR_DIR/config/pmlogredact/*</i> files. These rules remove some metrics, rewrite the instance domains of some metrics and rewrite the values of some metrics. The <b>-x</b> (or <b>--exclude-std</b>) option may be used to <b>not</b> use the default set of rules.</p>
<p>Additional (or alternative) configuration files may be specified with one or more <b>-c</b> (or <b>--config</b>) options, where each <i>config</i> is either a file or a directory (implying all the files within that directory).</p>
<p>The <b>-v</b> (or <b>--verbose</b>) option adds verbosity (and is passed directly to <b><a href="/docs/linux/man/1-pmlogrewrite/">pmlogrewrite</a></b>(1)).</p>
<p>The <b>-?</b> (or <b>--help)</b> option displays a usage message and exits.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_VAR_DIR/config/pmlogredact/*</i></dt> 
<dd>default redaction rules</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmlogrewrite/">pmlogrewrite</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
