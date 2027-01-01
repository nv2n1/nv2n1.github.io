---

title: "mrtg2pcp(1)"
name: "mrtg2pcp"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrtg2pcp/"
description: "mrtg2pcp – import MRTG data and create a PCP archive"
---

<p><b>mrtg2pcp</b> - import MRTG data and create a PCP archive</p> <h2>SYNOPSIS</h2>
<pre><code>mrtg2pcp hostname devname timezone infile outfile</code></pre><h2>DESCRIPTION</h2>
<p><b>mrtg2pcp</b> is intended to read an MRTG log file as created by <b><a href="/docs/linux/man/1-mrtg/">mrtg</a></b>(1) and translate this into a Performance Co-Pilot (PCP) archive with the basename <i>outfile</i>. The <i>hostname</i>, <i>devname</i>, and <i>timezone</i> arguments specify information about the system for which the statistics were gathered.</p>
<p>The resultant PCP archive may be used with all PCP client tools to graph subsets of the data using <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), perform data reduction and reporting, filter with the PCP inference engine <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1), etc.</p>
<p>A series of physical files will be created with the prefix <i>outfile</i>. These are <i>outfile</i><b>.0</b> (the performance data), <i>outfile</i><b>.meta</b> (the metadata that describes the performance data) and <i>outfile</i><b>.index</b> (a temporal index to improve efficiency of replay operations for the archive). If any of these files exists already, then <b>mrtg2pcp</b> will <b>not</b> overwrite them and will exit with an error message of the form</p>
<p>__pmLogNewFile: ``blah.0'' already exists, not over-written</p>
<p><b>mrtg2pcp</b> is a Perl script that uses the PCP::LogImport Perl wrapper around the PCP <i>libpcp_import</i> library, and as such could be used as an example to develop new tools to import other types of performance data and create PCP archives.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mrtg/">mrtg</a></b>(1), <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3) and <b>PCP::LogImport</b>(3).</p>
