---

title: "pmlogger_check(1)"
name: "pmlogger_check"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmlogger_check/"
description: "pmlogger_check – administration of Performance Co-Pilot archive files"
---

<p><b>pmlogger_check</b> - administration of Performance Co-Pilot archive files</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/pmlogger_check [-CNnPpqsTV?] [-c control] [-l logfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmlogger_check</b> and the related <b>pmlogger_daily</b>(1) tools along with associated control files (see <b>pmlogger.control</b>(5)) may be used to create a customized regime of administration and management for historical archives of performance data within the Performance Co-Pilot (see <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1)) infrastructure.</p>
<p><b>pmlogger_check</b> may be run at any time of the day and is intended to check that a desired set of <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) processes are running. If not, it (re-)starts any missing logger processes. By default, <b>pmlogger_check</b> also calls <b>pmlogger_daily</b>(1) with a <b>-K</b> option to execute any required archive compression tasks.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b></dt> 
<dd>This option causes <b>pmlogger_check</b> to query the system service runlevel information for <b>pmlogger</b>, and use that to determine whether to start processes or not.</dd> 
<dt><b>-c</b> <i>control</i>, <b>--control</b>=<i>control</i></dt> 
<dd>Both <b>pmlogger_check</b> and <b>pmlogger_daily</b>(1) are controlled by PCP logger control file(s) that specifies the <b>pmlogger</b> instances to be managed. The default <i>control</i> file is <i>$PCP_PMLOGGERCONTROL_PATH</i> but an alternate may be specified using the <b>-c</b> option. If the directory <i>$PCP_PMLOGGERCONTROL_PATH</i>.d (or <i>control</i>.d from the <b>-c</b> option) exists, then the contents of any additional <i>control</i> files therein will be appended to the main control file (which must exist).</dd> 
<dt><b>-l</b> <i>file</i>, <b>--logfile</b>=<i>file</i></dt> 
<dd>In order to ensure that mail is not unintentionally sent when these scripts are run from <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8) or <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) diagnostics are always sent to log files. By default, this file is <i>$PCP_LOG_DIR/pmlogger/pmlogger_check.log</i> but this can be changed using the <b>-l</b> option. If this log <i>file</i> already exists when the script starts, it will be renamed with a <i>.prev</i> suffix (overwriting any log file saved earlier) before diagnostics are generated to the log file. The <b>-l</b> and <b>-t</b> options cannot be used together.</dd> 
<dt><b>-N</b>, <b>--showme</b></dt> 
<dd>This option enables a ``show me'' mode, where the actions are echoed, but not executed, in the style of ``make -n''. Using <b>-N</b> in conjunction with <b>-V</b> maximizes the diagnostic capabilities for debugging.</dd> 
<dt><b>-n</b>, <b>--noerror</b></dt> 
<dd>Force the exit status to be 0 other than for catastrophic errors. Useful when called from a <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) service or timer unit so that the associated unit is not marked as failed in a way that would prevent subsequent execution from <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1).</dd> 
<dt><b>-P</b>, <b>--only-primary</b></dt> 
<dd>If this option is specified for <b>pmlogger_check</b> then only the primary logger entry in the control files will be processed. This is the logical opposite of the <b>-p</b> option described above and is intended for use by RC scripts that start only the primary logger, such as the <b>pmlogger.service</b> unit. The <b>-p</b> and <b>-P</b> options are mutually exclusive.</dd> 
<dt><b>-p</b>, <b>--skip-primary</b></dt> 
<dd>If this option is specified for <b>pmlogger_check</b> then any line from the control files for the <i>primary</i> <b>pmlogger</b> will be ignored. This option is intended for environments where some system daemon, like <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), is responsible for controlling (starting, stopping, restarting, etc.) the <i>primary</i> <b>pmlogger</b>.</dd> 
<dt><b>-q</b>, <b>--quick</b></dt> 
<dd>If this option is specified for <b>pmlogger_check</b> then the script will ``quickstart'' avoiding any optional processing like calling <b>pmlogger_daily</b>(1) to perform archive compression tasks.</dd> 
<dt><b>-s</b>, <b>--stop</b></dt> 
<dd>Use of this option provides the reverse <b>pmlogger_check</b> functionality, allowing the set of <b>pmlogger</b> processes to be cleanly shutdown.</dd> 
<dt><b>-T</b>, <b>--terse</b></dt> 
<dd>This option to <b>pmlogger_check</b> produces less verbose output than the default. This is most suitable for a <b>pmlogger</b> ``farm'' where many instances of <b>pmlogger</b> are expected to be running.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>The <b>-V</b> option enables verbose tracing. By default <b>pmlogger_check</b> generates no output unless some error or warning condition is encountered. A second <b>-V</b> increases the verbosity. Using <b>-N</b> in conjunction with <b>-V</b> maximizes the diagnostic capabilities for debugging.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Refer to <b>pmlogger.control</b>(5) for a description of the control file(s) that are used to control which <b>pmlogger</b> instances and which archives are managed by <b>pmlogger_check</b> and <b>pmlogger_daily</b>(1).</p>
<p>The <b>pmlogctl</b>(1) utility may invoke <b>pmlogger_check</b> using the <b><a href="/docs/linux/man/1-sudo/">sudo</a></b>(1) command to run it under the $PCP_USER ``pcp'' account. If <b>sudo</b> is configured with the non-default <i>requiretty</i> option (see below), <b>pmlogger_check</b> may fail to run due to not having a tty configured. This issue can be resolved by adding a second line (expand $PCP_BINADM_DIR according to your platform) to the <i>/etc/sudoers</i> configuration file as follows:</p>

<pre>Defaults requiretty
Defaults!$PCP_BINADM_DIR/pmlogger_check !requiretty
</pre>
<p>Note that the unprivileged PCP account under which these commands run uses <i>/sbin/nologin</i> as the shell, so the <i>requiretty</i> option is ineffective here and safe to disable in this way.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_VAR_DIR/config/pmlogger/config.default</i></dt> 
<dd>default <b>pmlogger</b> configuration file location for the local primary logger, typically generated automatically by <b><a href="/docs/linux/man/1-pmlogconf/">pmlogconf</a></b>(1).</dd> 
<dt><i>$PCP_ARCHIVE_DIR/&lt;hostname&gt;</i></dt> 
<dd>default location for archives of performance information collected from the host <i>hostname</i></dd> 
<dt><i>$PCP_ARCHIVE_DIR/&lt;hostname&gt;/lock</i></dt> 
<dd>transient lock file to guarantee mutual exclusion during <b>pmlogger</b> administration for the host <i>hostname</i> - if present, can be safely removed if neither <b>pmlogger_daily</b>(1) nor <b>pmlogger_check</b> are running</dd> 
<dt><i>$PCP_ARCHIVE_DIR/&lt;hostname&gt;/Latest</i></dt> 
<dd>PCP archive folio created by <b><a href="/docs/linux/man/1-mkaf/">mkaf</a></b>(1) for the most recently launched archive containing performance metrics from the host <i>hostname</i></dd> 
<dt><i>$PCP_LOG_DIR/NOTICES</i></dt> 
<dd>PCP ``notices'' file used by <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) and friends</dd> 
<dt><i>$PCP_LOG_DIR/pmlogger/pmlogger_check.log</i></dt> 
<dd>if the previous execution of <b>pmlogger_check</b> produced any output it is saved here. The normal case is no output in which case the file does not exist.</dd> 
<dt><i>$PCP_ARCHIVE_DIR/SaveLogs</i></dt> 
<dd>if this directory exists, then the log file from the <b>-l</b> argument for <b>pmlogger_check</b> will be saved in this directory with the name of the format &lt;date&gt;-<b>pmlogger_check</b>.<b>log</b>.&lt;pid&gt; This allows the log file to be inspected at a later time, even if several <b>pmlogger_check</b> executions have been launched in the interim. Because the PCP archive management tools run under the $PCP_USER account ``pcp'', <i>$PCP_ARCHIVE_DIR/SaveLogs</i> typically needs to be owned by the user ``pcp''.</dd> 
<dt><i>$PCP_ARCHIVE_DIR/&lt;hostname&gt;/SaveLogs</i></dt> 
<dd>if this directory exists, then the log file from the <b>-l</b> argument of a newly launched <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) for <i>hostname</i> will be saved in this directory with the name <i>archive</i><b>.log</b> where <i>archive</i> is the basename of the associated <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) PCP archive files. This allows the log file to be inspected at a later time, even if several <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) instances for <i>hostname</i> have been launched in the interim. Because the PCP archive management tools run under the $PCP_USER account ``pcp'', <i>$PCP_ARCHIVE_DIR/&lt;hostname&gt;/SaveLogs</i> typically needs to be owned by the user ``pcp''.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>The default behaviour, when <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) configuration comes from <b><a href="/docs/linux/man/1-pmlogconf/">pmlogconf</a></b>(1), is to regenerate the configuration file and check for changes whenever <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) is started from <b>pmlogger_check</b>. If the PMDA configuration is stable, this is not necessary, and setting <b>$PMLOGGER_CHECK_SKIP_LOGCONF</b> to <b>yes</b> disables the regeneration and checking.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mkaf/">mkaf</a></b>(1), <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1), <b><a href="/docs/linux/man/1-pmlc/">pmlc</a></b>(1), <b><a href="/docs/linux/man/1-pmlogconf/">pmlogconf</a></b>(1), <b>pmlogctl</b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b>pmlogger_daily</b>(1), <b>pmlogger_daily_report</b>(1), <b>pmlogger_janitor</b>(1), <b><a href="/docs/linux/man/1-sudo/">sudo</a></b>(1), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>pmlogger.control</b>(5) and <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8).</p>
