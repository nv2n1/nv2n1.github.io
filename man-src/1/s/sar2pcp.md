---

title: "sar2pcp(1)"
name: "sar2pcp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sar2pcp/"
description: "sar2pcp – import sar data and create a PCP archive"
---

<p><b>sar2pcp</b> - import sar data and create a PCP archive</p> <h2>SYNOPSIS</h2>
<pre><code>sar2pcp infile outfile</code></pre><h2>DESCRIPTION</h2>
<p><b>sar2pcp</b> is intended to read a binary System Activity Reporting (sar) data file as created by <b>sadc</b>(1) (<i>infile</i>) and translate this into a Performance Co-Pilot (PCP) archive with the basename <i>outfile</i>.</p>
<p>However, if <i>infile</i> has the suffix ``.xml'', then it will be considered already in XML format and <b>sar2pcp</b> will operate directly on it.</p>
<p>The resultant PCP achive may be used with all the PCP client tools to graph subsets of the data using <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), perform data reduction and reporting, filter with the PCP inference engine <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1), etc.</p>
<p>A series of physical files will be created with the prefix <i>outfile</i>. These are <i>outfile</i><b>.0</b> (the performance data), <i>outfile</i><b>.meta</b> (the metadata that describes the performance data) and <i>outfile</i><b>.index</b> (a temporal index to improve efficiency of replay operations for the archive). If any of these files exists already, then <b>sar2pcp</b> will <b>not</b> overwrite them and will exit with an error message of the form</p>
<p>_&amp;__pmLogNewFile: ``blah.0'' already exists, not over-written</p>
<p><b>sar2pcp</b> is a Perl script that uses the PCP::LogImport Perl wrapper around the PCP <i>libpcp_import</i> library, and as such could be used as an example to develop new tools to import other types of performance data and create PCP archives. A Python wrapper module is also available.</p> <h2>NOTES</h2>
<p>As of <b>sysstat</b> version 12.0.5, <b>sadc</b>(1) has added functionality to directly write PCP archive files. To produce archive files from sar run:</p>

<pre>$ sadf -l -O pcparchive=ARCHIVE_NAME sar.dat -- -A</pre>
 <h2>CAVEATS</h2>
<p>When not using the XML input option, <b>sar2pcp</b> requires <i>infile</i> to have been created by a version of <b>sadc</b>(1) from <b>http://sebastien.godard.pagesperso-orange.fr/</b> which includes the <b><a href="/docs/linux/man/1-sadf/">sadf</a></b>(1) utility to translate <i>infile</i> into an XML stream (any since version 6); <b>sar2pcp</b> will automatically run <b><a href="/docs/linux/man/1-sadf/">sadf</a></b>(1) and translate the resultant XML into a PCP archive.</p>
<p>When using binary <b>sadc</b> files it is important to ensure the installed <b>sadf</b> is compatible with the version of <b>sadc</b> that originally generated the binary files. Simply assuming a newer installed version will work is unfortunately far too optimistic, and nor should one assume that binary data from different platforms (e.g. different endianness) will work - these issues are due to limitations in <b>sadc</b> and <b>sadf</b>, and not in <b>sar2pcp</b> itself.</p>
<p>Fortunately, the <b>sadf</b> message indicating that an incompatibility has been detected is consistent across versions, and is always prefixed</p>
<p>Invalid system activity file</p>
<p>Using an XML <i>infile</i> has the advantage that the installed version of <b>sadf</b> is completely bypassed. <b>sar2pcp</b> undertakes to transform any valid XML produced by any of the different variations of <b>sadf</b> into a valid PCP archive. Any version of PCP will be able to interpret the archive files produced by any version of <b>sar2pcp</b>, and you are also free to move the binary PCP archive between different platforms, different hardware, even different operating systems - it Just Works (TM).</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1), <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmlogextract/">pmlogextract</a></b>(1), <b><a href="/docs/linux/man/1-pmlogsummary/">pmlogsummary</a></b>(1), <b>sadc</b>(1), <b><a href="/docs/linux/man/1-sadf/">sadf</a></b>(1), <b><a href="/docs/linux/man/1-sar/">sar</a></b>(1), <b>Date::Parse</b>(3pm), <b>Date::Format</b>(3pm), <b>PCP::LogImport</b>(3pm), <b>XML::TokeParser</b>(3pm) and <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3).</p>
