---
title: "pmlogger_daily_report(1)"
name: "pmlogger_daily_report"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmlogger_daily_report/"
description: "pmlogger_daily_report – write Performance Co-Pilot daily summary reports"
---

<p><b>pmlogger_daily_report</b> - write Performance Co-Pilot daily summary reports</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/pmlogger_daily_report [-ApV?] [-a archivefile] [-f outputfile] [-h hostname] [-l logfile] [-o directory] [-t interval]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmlogger_daily_report</b> writes daily performance summary reports, much like those produced by <b>sadc</b>(1) and the <b><a href="/docs/linux/man/8-sa2/">sa2</a></b>(8) utility.</p>
<p>All of the command line arguments are optional and intended to be self explanatory.</p>
<p>By default, the reports are not generated, but if the <i>pcp-zeroconf</i> package has been installed (there will be files in <b>$PCP_VAR_DIR/config/pmlogconf/zeroconf</b>) then the necessary metrics will have been included in the default <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) configuration file and the reports will be generated.</p>
<p>The reports are generated (by default) soon after midnight, once <b>pmlogger_daily</b>(1) has completed the merging of any partial archives to generate one archive for yesterday's activity.</p>
<p>Each performance summary report is named <b>sar</b><i>XX</i> (where <i>XX</i> is yesterdays day-of-the-month). The <i>outputfile</i> may be changed with the <b>-f</b> option. The report will be written to the <i>$PCP_LOG_DIR/sa</i> directory by default, but this may be changed with the <b>-o</b> option to a different <i>directory</i>.</p>
<p>Note that there are sufficiently flexible command line options for <b>pmlogger_daily_report</b> to be used to read any <i>archivefile</i> and write the report to any output directory.</p>
<p>If the <b>-a</b> option is not given, the default input <i>archivefile</i> is <i>$PCP_ARCHIVE_DIR/HOSTNAME/YYYYMMDD</i>, where <i>HOSTNAME</i> defaults to the local hostname (unless changed with the <b>-h</b> option) and <i>YYYYMMDD</i> is the base name of yesterdays merged archive, as produced by <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) and <b>pmlogger_daily</b>(1). If <i>archivefile</i> is a directory, then <b>pmlogger_daily_report</b> will use all PCP archives found in that directory to write the report (this is known as multi-archive mode, and may be considerably slower than specifying a single archive as the input).</p>
<p>The reports themselves are created by the <b><a href="/docs/linux/man/1-pmrep/">pmrep</a></b>(1) utility using its default configuration file, see <b><a href="/docs/linux/man/5-pmrep-conf/">pmrep.conf</a></b>(5). The <b><a href="/docs/linux/man/1-pmrep/">pmrep</a></b>(1) configuration entries used to write the reports is currently hardwired into the <b>pmlogger_daily_report</b> script.</p>
<p>Finally, the input archives must contain sufficient metrics as needed by <b><a href="/docs/linux/man/1-pmrep/">pmrep</a></b>(1) to write the report. On platforms that support it, the <i>pcp-zeroconf</i> package configures PCP logging as required for this - hence <b>pmlogger_daily_report</b> should be used with the <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) configuration that is set up by <b>pcp-zeroconf</b>. As the name suggests, <b>pcp-zeroconf</b> requires no additional configuration after installation in order to capture the required archives needed by <b>pmlogger_daily_report</b>.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-a</b> <i>archive</i></dt> 
<dd>Specifies an alternate input <i>archive</i> file basename or directory path.</dd> 
<dt><b>-A</b></dt> 
<dd>Use the start and end times of input archive for the report, as opposed to the default behaviour of 24 hours from midnight yesterday.</dd> 
<dt><b>-f</b> <i>filename</i></dt> 
<dd>Specifies an alternate output <i>filename</i>. <b>-h</b> <i>hostname</i> Specifies an alternate <i>hostname</i> to use within the default input archive file path.</dd> 
<dt><b>-l</b> <i>file</i>, <b>--logfile</b>=<i>file</i></dt> 
<dd>In order to ensure that mail is not unintentionally sent when this script is run from <b>pmlogger_daily</b>(1) diagnostics are always sent to a log <i>file</i>. By default, this file is <i>$PCP_LOG_DIR/pmlogger/pmlogger_daily_report.log</i> but this can be changed using the <b>-l</b> option. If this log file already exists when the script starts, it will be renamed with a <i>.prev</i> suffix (overwriting any log file saved earlier) before diagnostics are generated to the log file.</dd> 
<dt><b>-p</b></dt> 
<dd>If this option is specified then the status of the daily processing is polled and if the report has not been done in the last 24 hours then it is done now. With this option, <b>pmlogger_daily_report</b> simply exits if the previous day's processing has already been done.</dd>
</dl> <p>This option is no longer required as the polling of <b>pmlogger_daily</b>(1) will ensure the report will be generated, however the option is retained for backwards compatibility.</p> <dl> 
<dt><b>-t</b> <i>interval</i></dt> 
<dd>Specifies the sampling <i>interval</i> used when generating the report, in the format described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1). The default is every 10 minutes.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>The output from the execution of the script may be extended using this option which enables verbose tracing of activity. By default the script generates no log output unless some error or warning condition is encountered.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b>pmlogger_daily</b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmrep/">pmrep</a></b>(1), <b>sadc</b>(1) and <b><a href="/docs/linux/man/8-sa2/">sa2</a></b>(8).</p>
