---
title: "pmlogger_janitor(1)"
name: "pmlogger_janitor"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmlogger_janitor/"
description: "pmlogger_janitor – management helper for Performance Co-Pilot archive files"
---

<p><b>pmlogger_janitor</b> - management helper for Performance Co-Pilot archive files</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/pmlogger_janitor [-NV?] [-c control] [-l logfile] [-X program] [-Y regex]</code></pre><h2>DESCRIPTION</h2>
<p>Typically <b>pmlogger_janitor</b> is not used directly, rather it is called from <b><a href="/docs/linux/man/1-pmlogger_check/">pmlogger_check</a></b>(1) to clean up any residual processes and state files associated with moribund instances of <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1).</p>
<p>If <b>pmlogger_janitor</b> is run directly, it needs to be run as the user <b>$PCP_USER</b>; the only exception is when the <b>-N</b> option is used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>control</i>, <b>--control</b>=<i>control</i></dt> 
<dd>Like <b>pmlogger_check (1)</b> and <b>pmlogger_daily</b>(1), <b>pmlogger_janitor</b> is controlled by PCP logger control file(s) that specify the <b>pmlogger</b> instances to be managed. The default <i>control</i> file is <b>$PCP_PMLOGGERCONTROL_PATH</b> but an alternate may be specified using the <b>-c</b> option. If the directory <b>$PCP_PMLOGGERCONTROL_PATH.d</b> (or <i>control</i><b>.d</b> from the <b>-c</b> option) exists, then the contents of any additional <i>control</i> files therein will be appended to the main control file (which must exist).</dd> 
<dt><b>-l</b> <i>file</i>, <b>--logfile</b>=<i>file</i></dt> 
<dd>In order to ensure that mail is not unintentionally sent when this script is run from <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8) or <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) diagnostics are always sent to log files. By default, this file is <b>$PCP_LOG_DIR/pmlogger/pmlogger_janitor.log</b> but this can be changed using the <b>-l</b> option. If this log <i>file</i> already exists when the script starts, it will be renamed with a <b>.prev</b> suffix (overwriting any log file saved earlier) before diagnostics are generated to the log file.</dd> 
<dt><b>-N</b>, <b>--showme</b></dt> 
<dd>This option enables a ``show me'' mode, where the actions are echoed, but not executed, in the style of ``make -n''. Using <b>-N</b> in conjunction with <b>-V</b> maximizes the diagnostic capabilities for debugging.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>The <b>-V</b> option enables verbose tracing. By default <b>pmlogger_janitor</b> generates no output unless some error or warning condition is encountered. A second <b>-V</b> increases the verbosity. Using <b>-N</b> in conjunction with <b>-V</b> maximizes the diagnostic capabilities for debugging.</dd> 
<dt><b>-X</b> <i>program</i>, <b>--compressor</b>=<i>program</i></dt> 
<dd>This option specifies the program to use for compression. Refer to <b>pmlogger_daily</b>(1) for details.</dd> 
<dt><b>-Y</b> <i>regex</i>, <b>--regex</b>=<i>regex</i></dt> 
<dd>This option allows a regular expression to be specified causing files in the set of files matched for compression to be omitted. Refer to <b>pmlogger_daily</b>(1) for details.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>OPERATION</h2>
<p><b>pmlogger_janitor</b> operates in a number of passes looking for things to cleanup.</p>
<dl> 
<dt><i>Pass 1</i></dt> 
<dd>Scan the <b>pmlogger</b> port map files in the <b>$PCP_TMP_DIR/pmlogger</b> directory. Use the process id (PID) from the name of the port map file and <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) to check and if the process exists and it ``looks like'' an active <b>pmlogger</b>; if so append the PID and the directory where the archive is being written (extracted from the port map file) to a list of interest, otherwise the port map file is assumed to be associated with a <b>pmlogger</b> that has exited and the port map file is removed.</dd> 
<dt><i>Pass 2</i></dt> 
<dd>Use <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) to scan all processes and identify any <b>pmlogger</b> instances that were started by <b>pmlogger_check</b>(3) or <b>pmlogger_daily</b>(3), these will have a signature <b>-m</b> option in their arguments. Append the PIDs and directories where the archive is being written (extracted from the command line arguments) to the list of interest.</dd> 
<dt><i>Pass 3</i></dt> 
<dd>Parse all of the <b>pmlogger.control</b>(5) files from either the standard places, or <i>control</i> if the <b>-c</b> option is used. For each <b>pmlogger</b> instance, it should be in the list of interest, and if so remove it from that list.</dd>
</dl> <p>If the list of interest is empty at the end of this Pass, we're done.</p> <dl> 
<dt><i>Pass 4</i></dt> 
<dd>Each process remaining in the list of interest is a <b>pmlogger</b> that is running, but should not be; probably as a result of a change to the <b>pmlogger.control</b>(5) files. Send each process a SIGTERM.</dd> 
<dt><i>Pass 5</i></dt> 
<dd>For each process remaining in the list of interest after <i>Pass 3</i> compress any archives in the directory <b>pmlogger</b> was writing into. This is the only step where the <b>-X</b> and <b>-Y</b> options might be used.</dd> 
<dt><i>Pass 6</i></dt> 
<dd>For each <b>pmlogger</b> sent a SIGTERM in <i>Pass 4</i> check that it has exited and if not send it a SIGKILL.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_LOG_DIR/pmlogger/pmlogger_janitor.log</b></dt> 
<dd>if the previous execution of <b>pmlogger_janitor</b> produced any output it is saved here. The normal case is no output in which case the file does not exist.</dd> 
<dt><b>$PCP_ARCHIVE_DIR/SaveLogs</b></dt> 
<dd>if this directory exists, then the log file from the <b>-l</b> argument for <b>pmlogger_janitor</b> will be saved in this directory with the name of the format &lt;date&gt;-<b>pmlogger_janitor</b>.<b>log</b>.&lt;pid&gt; This allows the log file to be inspected at a later time, even if several <b>pmlogger_janitor</b> executions have been launched in the interim. <b>$PCP_ARCHIVE_DIR/SaveLogs</b> needs to be owned by the user <b>$PCP_USER</b>.</dd> 
<dt><b>$PCP_TMP_DIR/pmlogger</b></dt> 
<dd><b>pmlogger</b> maintains the files in this directory as the port map between the PID of the <b>pmlogger</b> instance, the IPC port that may be used to control each <b>pmlogger</b> instance (as used by <b><a href="/docs/linux/man/1-pmlc/">pmlc</a></b>(1)), the name of the host where <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) is providing the metrics for <b>pmlogger</b>, the remote connection string for the remote HTTP server that is receiving the logged data or the full path to the archive base name for a local logger and any annotation from the <b>-m</b> or <b>-x</b> options; all of this information is also available via the pmcd.pmlogger.* metrics, e.g. $ pminfo -f pmcd.pmlogger</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmlc/">pmlc</a></b>(1), <b>pmlogctl</b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger_check/">pmlogger_check</a></b>(1), <b>pmlogger_daily</b>(1), <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>pmlogger.control</b>(5) and <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8).</p>
