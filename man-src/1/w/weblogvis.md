---
title: "weblogvis(1)"
name: "weblogvis"
section: "1"
letter: "w"
url: "/docs/linux/man/1-weblogvis/"
description: "weblogvis – visualize activity and performance from Web server logs"
---

<p><b>weblogvis</b> - visualize activity and performance from Web server logs</p> <h2>SYNOPSIS</h2>
<pre><code>weblogvis [-bCfiVz] [-A align] [-a archive] [-h host] [-I time] [-m max] [-n pmnsfile] [-O time] [-p port] [-S time] [-t interval] [-T time] [-x version] [-Z timezone] [server ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>weblogvis</b> displays Web server activity as extracted from the Web server access logs by the Performance Co-Pilot (PCP) agent <b><a href="/docs/linux/man/1-pmdaweblog/">pmdaweblog</a></b>(1). The display is modulated by the values of the performance metrics retrieved from the target <i>host</i> which is running <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and the <b><a href="/docs/linux/man/1-pmdaweblog/">pmdaweblog</a></b>(1) Performance Metrics Domain Agent (<b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3)), or from the PCP archive log identified by <i>archive</i>. The display is updated every <i>interval</i> seconds (default 2 seconds).</p>
<p>The default display mode shows the request rate classified by request response size, for all Web server logs being monitored by <b><a href="/docs/linux/man/1-pmdaweblog/">pmdaweblog</a></b>(1). The top of the display includes the idle time and the total request rate of each Web server. The list of servers can be restricted by specifying <i>server</i> names. The possible <i>servers</i> are listed in the <b><a href="/docs/linux/man/1-pmdaweblog/">pmdaweblog</a></b>(1) configuration file.</p>
<p><b>weblogvis</b> uses <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1), and so the user interface follows that described for <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1), which in turn displays the scene within an Inventor examiner viewer.</p>
<p><b>weblogvis</b> passes most command line options to <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1). Therefore, the command line options <b>-A</b>, <b>-a</b>, <b>-C</b>, <b>-h</b>, <b>-n</b>, <b>-O</b>, <b>-p</b>, <b>-S</b>, <b>-t</b>, <b>-T</b>, <b>-x</b>, <b>-Z</b> and <b>-z</b>, and the user interface are described in the <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1) man page.</p> <h2>COMMAND LINE OPTIONS</h2>
<p>The <b>weblogvis</b> specific options are:</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Change the display mode to report bytes per second, rather than requests per second.</dd> 
<dt><b>-f</b></dt> 
<dd>Change the classification of activity to use HTTP functions (Get, Post, Head and Other), rather than the default classification by request result size. With this classification, the error rates from the logs for each Web server are also displayed.</dd> 
<dt><b>-i</b></dt> 
<dd>Label each column with the name of the Web server.</dd>
</dl>
<dl> 
<dt><b>-I</b><i> time</i></dt> 
<dd>Change the dafult expected idle time for the Web servers from 3600 seconds (1 hour) to <i>time</i>.</dd> 
<dt><b>-m</b><i> max</i></dt> 
<dd>Change the default normalization maximum to <i>max</i> bytes/second or requests/second, depending on the display mode. The defaults are 500000 bytes per second or 100 requests per second.</dd>
</dl>
<dl> 
<dt><b>-V</b></dt> 
<dd>Verbose mode - output the generated <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1) configuration file.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_VAR_DIR/config/pmlogger/config.web</i></dt> 
<dd><b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) configuration file that can be used to create a PCP archive suitable for display with <b>weblogvis</b></dd> 
<dt><i>$PCP_VAR_DIR/config/pmchart/Web.Alarms</i></dt> 
<dd><b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1) configuration file for monitoring Web server alarm conditions</dd> 
<dt><i>$PCP_VAR_DIR/config/pmchart/Web.Requests</i></dt> 
<dd><b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1) configuration file for monitoring Web server requests</dd> 
<dt><i>$PCP_VAR_DIR/config/pmchart/Web.Volume</i></dt> 
<dd><b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1) configuration file for monitoring the volume of Web server transactions</dd> 
<dt><i>$PCP_PMDAS_DIR/weblog</i></dt> 
<dd>installation directory of <b><a href="/docs/linux/man/1-pmdaweblog/">pmdaweblog</a></b>(1)</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b>pcp.conf</b>(4).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), <b><a href="/docs/linux/man/1-pmdaweblog/">pmdaweblog</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1), <b>webpingvis</b>(1), <b>webvis</b>(1), <b>pcp.conf</b>(4) and <b>pcp.env</b>(4).</p>
