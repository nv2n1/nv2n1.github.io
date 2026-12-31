---

title: "pmloglabel(1)"
name: "pmloglabel"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmloglabel/"
description: "pmloglabel – check and repair a performance metrics archive label"
---

<p><b>pmloglabel</b> - check and repair a performance metrics archive label</p> <h2>SYNOPSIS</h2>
<pre><code>pmloglabel [-lLsv?] [-D debug] [-h hostname] [-p pid] [-V version] [-Z timezone] archive</code></pre><h2>DESCRIPTION</h2>
<p><b>pmloglabel</b> verifies, reports on, and can modify all details of the labels in each of the files of a Performance Co-Pilot (PCP) archive. The archive has the base name <i>archive</i> and must have been previously created using <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1).</p>
<p>Each of the files in a PCP archive (metadata, temporal index, and one or more data volumes) must contain a valid label at the start, else the PCP tools will refuse to open the archive at all.</p>
<p>Thus, the primary function of <b>pmloglabel</b> is to be able to repair any inconsistent or corrupt label fields, such that the entire archive is not lost. It will not check the remainder of the archive, but it will give you a fighting chance to recover otherwise lost data. Together, <b>pmloglabel</b> and <b>pmlogextract</b> are able to produce a valid PCP archive from many forms of corruption.</p>
<p>Note that if the temporal index is found to be corrupt, the &quot;*.index&quot; file can be safely moved aside and the archive will still be accessible, however retrievals may take longer without the index.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-h</b> <i>hostname</i>, <b>--host</b>=<i>hostname</i></dt> 
<dd>Modify the logged <i>hostname</i> in the archive label, for all files in the archive.</dd> 
<dt><b>-l</b>, <b>--label</b></dt> 
<dd>Dump out the archive label, showing the archive format version, the time and date for the start and (current) end of the archive, and the host from which the performance metrics values were collected.</dd> 
<dt><b>-L</b></dt> 
<dd>Like <b>-l</b>, just a little more verbose, showing also the timezone and creator process identifier from the archive label.</dd> 
<dt><b>-p</b> <i>pid</i>, <b>--pid</b>=<i>pid</i></dt> 
<dd>Set the process identifier stored in the archive label to <i>pid</i>, for all files in the archive.</dd> 
<dt><b>-s</b></dt> 
<dd>Rewrite the sentinel values which precede and follow the archive label, for all files in the archive.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose mode. Additional progress information is produced at each step.</dd> 
<dt><b>-V</b> <i>version</i>, <b>--version</b>=<i>version</i></dt> 
<dd>Stamp the <i>version</i> number into the magic number field at the start of the archive label, for all files in the archive.</dd> 
<dt><b>-Z</b> <i>timezone</i>, <b>--timezone</b>=<i>timezone</i></dt> 
<dd>Changes the timezone in the archive labels to <i>timezone</i> in the format of the environment variable <b>TZ</b> as described in <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following demonstrates the use of <b>pmloglabel</b> in finding and then correcting a corrupt field (PID) in the label of the temporal index of an archive named &quot;20080125&quot;.</p>

<pre>$ pmlogdump -l 20080125
pmlogdump: Cannot open archive &quot;20080125&quot;: Illegal label record at start of a PCP archive file
$ pmloglabel 20080125
Mismatched PID (5264/5011) between temporal index and data volume 0
$ pmloglabel -p 5264 20080125
$ pmlogdump -l 20080125
Log Label (Log Format Version 2)
Performance metrics from host fw1
  commencing Fri Jan 25 00:10:09.341 2008
  ending     Sat Jan 26 00:09:54.344 2008</pre> <h2>EXIT STATUS</h2>
<p><b>pmloglabel</b> exits with status 0 if the archive labels are clean. If invoked incorrectly, the exit status will be 1. If corruption is detected and still exists at the end, the exit status will be 2. If requested to write out the archive labels, and some aspect of that write out fails, then the exit status will be 3.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_LOG_DIR/pmlogger/&lt;hostname&gt;</i></dt> 
<dd>Default directory for PCP archives containing performance metric values collected from the host <i>&lt;hostname&gt;</i>.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmlogcheck/">pmlogcheck</a></b>(1), <b>pmlogdump</b>(1), <b><a href="/docs/linux/man/1-pmlogextract/">pmlogextract</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger_check/">pmlogger_check</a></b>(1), <b>pmlogger_daily</b>(1), <b><a href="/docs/linux/man/1-pmlogrewrite/">pmlogrewrite</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
