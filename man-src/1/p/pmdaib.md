---

title: "pmdaib(1)"
name: "pmdaib"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdaib/"
description: "pmdaib – Infiniband performance metrics domain agent (PMDA)"
---

<p><b>pmdaib</b> - Infiniband performance metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/infiniband/pmdaib [-c configFile] [-D debug] [-d domain] [-l logfile] [-w]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdaib</b> is a Performance Metrics Domain Agent (PMDA) which exports information and performance metrics about local Infiniband HCAs and local or remote Infiniband GUIDs.</p>
<p>A brief description of the <b>pmdaib</b> command line options follows:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Location of the config file. By default, the config file is named <b>$PCP_PMDAS_DIR/infiniband/config.</b> See <b>CONFIG FILE</b> for more information.</dd> 
<dt><b>-d</b></dt> 
<dd>Specify an alternate performance metrics <i>domain</i> number. Almost never necessary.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>ib.log</i> is written to <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-w</b></dt> 
<dd>Write out the default config file to <b>$PCP_PMDAS_DIR/infiniband</b> and exit immediately. The written config file will contain the local HCA ports. It will not overwrite an existing file. This argument should only be used to create the template config file and should never appear in <i>pmcd.conf.</i> See <b>CONFIG FILE</b> for more information on the file format and on monitoring remote GUIDs.</dd>
</dl> <h2>CONFIG FILE</h2>
<p>By default, the PMDA will operate without using a config file. In this mode of operation the local HCA ports will be monitored. Note that if a new HCA is added to the machine that instance domain naming may change because it will always be based on the kernel's naming.</p>
<p>In cases where this is not acceptable, or in the case where monitoring remote Infiniband ports is required, a config file must be created. A &quot;template&quot; file can be created by running the <b>pmdaib</b> daemon with the <b>-w</b> argument. This will create a config file with the local ports and GUIDs.</p>
<p>If the config file is <i>executable</i> then it will be run and the output will be used as the config file.</p>
<p>The config file is composed of line-based records. Blank lines and everything after the <i>hash (#)</i> character are ignored. Each line has 6 fields:</p>
<p>[<b>instName</b>] [<b>portGUID</b>] [<b>portNum</b>] via [<b>localPortName</b>]:[<b>localPortNum</b>]</p>
<p>The first field is used to give a static instance name to the Infiniband port that has a specific GUID. All of the other fields must be properly specified in order to monitor a particular port.</p>
<p>For example, to monitor port 1 of the local HCA called 'mthca0' a possible config file line would be:</p>
<p>myPort1 0xdeadbeef01234567 1 via mthca0:1</p>
<p>Remote ports can be easily monitored by specifying the GUID of the HCA or switch and specifying the remote port number. The <b>localPortName</b>:<b>localPortNum</b> tuple specifies which local HCA and port to use as the &quot;first hop&quot; in contacting the remote GUID. E.g., to monitor port 13 of a remote switch which is connected to the fabric on the first port of the second HCA:</p>
<p>switch13 0xfeeffeefabcdabcd 13 via mthca1:1</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/8-ibnetdiscover/">ibnetdiscover</a></b>(8).</p>
