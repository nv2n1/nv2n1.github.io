---
title: "pmlogger.control(5)"
name: "pmlogger-control"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pmlogger-control/"
description: "pmlogger.control – control files for Performance Co-Pilot archiving"
---

<p><b>pmlogger.control</b> - control files for Performance Co-Pilot archiving</p> <h2>DESCRIPTION</h2>
<p>Historical archiving of performance data for Performance Co-Pilot (see <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1)) uses <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) and one or more instances of <b>pmlogger</b> may be managed by <b><a href="/docs/linux/man/1-pmlogger_check/">pmlogger_check</a></b>(1) and <b><a href="/docs/linux/man/1-pmlogger_daily/">pmlogger_daily</a></b>(1).</p>
<p><b><a href="/docs/linux/man/1-pmlogger_check/">pmlogger_check</a></b>(1) may be run at any time of the day and is intended to check that the desired set of <b>pmlogger</b> processes are running. If not, it (re-)starts any missing logger processes. By default, <b><a href="/docs/linux/man/1-pmlogger_check/">pmlogger_check</a></b>(1) also calls <b><a href="/docs/linux/man/1-pmlogger_daily/">pmlogger_daily</a></b>(1) with a <b>-K</b> option to execute any required archive compression tasks.</p>
<p><b><a href="/docs/linux/man/1-pmlogger_daily/">pmlogger_daily</a></b>(1) is intended to be run once per day, preferably in the early morning, as soon after midnight as practicable. Its task is to aggregate, rotate and perform general housekeeping for one or more sets of PCP archives.</p>
<p>Both <b><a href="/docs/linux/man/1-pmlogger_check/">pmlogger_check</a></b>(1) and <b><a href="/docs/linux/man/1-pmlogger_daily/">pmlogger_daily</a></b>(1) operate on a family of shared control files, namely the <i>$PCP_PMLOGGERCONTROL_PATH</i> file and files within the <i>$PCP_PMLOGGERCONTROL_PATH.d</i> directory. These files must not be writable by any user other than root.</p>
<p>The control file(s) should be customized according to the following rules that define for the current version (1.1) of the control file format.</p>
<dl> 
<dt>1.</dt> 
<dd>Lines beginning with a ``#'' are comments. A special case is lines beginning ``#!#''; these are control lines for a <b>pmlogger</b> that has been stopped using <b><a href="/docs/linux/man/1-pmlogctl/">pmlogctl</a></b>(1).</dd> 
<dt>2.</dt> 
<dd>Lines beginning with a ``$'' are assumed to be assignments to environment variables in the style of <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), and all text following the ``$'' will be <b>eval</b>'ed by the script reading the control file, and the corresponding variable exported into the environment. This is particularly useful to set and export variables into the environment of the administrative scripts, e.g. <br/> <br/> <pre>$ PMCD_CONNECT_TIMEOUT=20</pre> If the value to the right of the ``='' contains any white space, then the value should be enclosed in double (&quot;) or single (') quotes.</dd>
</dl> <p>As the lines in each control file are processed in order, it is important that any environment variables should be set <b>before</b> a control line that specifies a <b>pmlogger</b> instance that might expect to use those environment variables, e.g. to control compression or culling of archives by <b><a href="/docs/linux/man/1-pmlogger_daily/">pmlogger_daily</a></b>(1).</p> <dl> 
<dt>3.</dt> 
<dd>There should be a version line in the control file of the form: <br/> <br/> <pre>$version=1.1</pre> </dd>
</dl> <p>But since the only version currently supported is 1.1, this declaration provides no additional value beyond documentation.</p> <dl> 
<dt>4.</dt> 
<dd>Fields within a line of the control file(s) are usually separated by one or more spaces or tabs (although refer to the description of the <i>directory</i> field below for some important exceptions).</dd> 
<dt>5.</dt> 
<dd>There should be one line in the control file(s) for each <b>pmlogger</b> instance with at least 4 fields of the form: <br/> <br/> <pre><i>host</i> <i>primary</i> <i>socks</i> <i>directory</i> <i>args</i> ...</pre> </dd> 
<dt>6.</dt> 
<dd>The <i>host</i> field is the name of the host that is the source of the performance metrics for this <b>pmlogger</b> instance. The reserved word <b>LOCALHOSTNAME</b> will be replaced by <b>local:</b> (so connection to <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on the local host).</dd> 
<dt>7.</dt> 
<dd>The <i>primary</i> field indicates if this is a primary <b>pmlogger</b> instance (<b>y</b>) or not (<b>n</b>). Since the primary logger must run on the local host, and there may be at most one primary logger for a particular host, this field can be <b>y</b> for at most one <b>pmlogger</b> instance, in which case the host name must be the name of the local host (or <b>LOCALHOSTNAME</b>).</dd> 
<dt>8.</dt> 
<dd>The <i>socks</i> field indicates if this <b>pmlogger</b> instance needs to be started under the control of <b><a href="/docs/linux/man/1-pmsocks/">pmsocks</a></b>(1) to connect to a <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) through a firewall (<b>y</b> or <b>n</b>).</dd> 
<dt>9.</dt> 
<dd>The <i>directory</i> field is a directory name. All archive files associated with this <b>pmlogger</b> instance will be created in this directory, and this will be the current directory for the execution of any programs required to maintain those archives. A useful convention is that primary logger archives for the local host with hostname <i>myhost</i> are maintained in the directory <i>$PCP_ARCHIVE_DIR/myhost</i> (this is where the default <b>pmlogger</b> start-up script in <i>$PCP_RC_DIR/pmlogger</i> will create the archives), while archives for the remote host <i>mumble</i> are maintained in <i>$PCP_ARCHIVE_DIR/mumble</i>.</dd> 
<dt>10.</dt> 
<dd>The <i>directory</i> field may contain embedded shell syntax that will be evaluated by <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1) to produce the real directory name to be used. The allowed constructs are:</dd>
</dl> <ul> <li>Any text (including white space) enclosed with <b>$(</b> and <b>)</b> will be interpreted as a shell command.</li> <li>Any text (including white space) enclosed with <b>`</b> and <b>`</b> (back quotes) will be interpreted as a shell command.</li> <li>Within a single line only one style of embedded shell command is allowed, so either <b>$(</b>...<b>)</b> or <b>`</b>...<b>`</b>, but not both.</li> <li>An initial double quote (&quot;) followed by arbitrary text (including white space, but excluding an embedded double quote) and a final double quote.</li> <li>An initial single quote (') followed by arbitrary text (including white space, but excluding an embedded single quote) and a final single quote.</li> <li>Any word containing a <b>$</b> (assumed to introduce an environment variable name).</li>
</ul> <dl> 
<dt>11.</dt> 
<dd>In the <i>directory</i> field, the reserved word <b>LOCALHOSTNAME</b> will be replaced by the name of the local host. Similarly the reserved words <b>PCP_ARCHIVE_DIR</b> and <b>PCP_LOG_DIR</b> appearing anywhere in the <i>directory</i> field will be replaced by the values of the corresponding environment variables.</dd> 
<dt>12.</dt> 
<dd>If the <i>directory</i> field (after any shell substitution) begins with ``+'' then this indicates that <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) will be executed with a <b>-R</b> option in <i>args</i> to ``push'' the archive to a remote <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1) server. In this case, no archive files are stored locally, but <i>directory</i> (after the leading ``+'' is stripped) is used as the directory in which the log file from the local <b>pmlogger (1)</b> will be stored and possibly the location for the <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) configuration file (see the example below).</dd> 
<dt>13.</dt> 
<dd>The optional <i>args</i> field and any remaining fields are interpreted as arguments to be passed to <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1). Most typically this would be at least the <b>-c</b> option to specify the metrics to be logged and the logging frequencies, and/or <b>-R</b> in the case of a ``push'' archive.</dd>
</dl>
<p>The following sample control lines specify a primary logger on the local host (<i>bozo</i>), non-primary loggers to collect and log performance metrics from the hosts <i>wobbly</i>, <i>boing</i> and the local host (i.e. <i>bozo</i>) and a logger pushing archives to the remote <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1) on the host <i>grunt</i>.</p>

<pre>$version=1.1
bozo          y  n  $PCP_ARCHIVE_DIR/bozo   -c config.default
wobbly        n  n  &quot;/store/wobbly/$(date +%Y)&quot;  -c ./wobbly.config
boing         n  n  $PCP_ARCHIVE_DIR/boing   -c ./pmlogger.config
LOCALHOSTNAME n  n  /cluster/LOCALHOSTNAME   -c ./precious.config
LOCALHOSTNAME n  n  +PCP_ARCHIVE_DIR/remote -R http://grunt:44322 \
				-c ./remote.config
</pre> <h2>SCHEDULED EXECUTION</h2>
<p>The periodic execution of <b><a href="/docs/linux/man/1-pmlogger_check/">pmlogger_check</a></b>(1) and <b><a href="/docs/linux/man/1-pmlogger_daily/">pmlogger_daily</a></b>(1) is controlled by either <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) or <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8).</p>
<p>Typical <b><a href="/docs/linux/man/5-crontab/">crontab</a></b>(5) entries are provided in <i>$PCP_SYSCONF_DIR/pmlogger/crontab</i> (unless installed by default in <i>/etc/cron.d</i> already) and shown below.</p>

<pre># daily processing of archives
14      0       *       *       *       $PCP_BINADM_DIR/pmlogger_daily
# every 30 minutes, check pmlogger instances are running
25,55   *       *       *       *       $PCP_BINADM_DIR/pmlogger_check
</pre>
<p>When using <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) on Linux, no <b>crontab</b> entries are needed as the timer mechanism provided by <b>systemd</b> is used instead to achieve the same period execution as the crontab example above.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_PMLOGGERCONTROL_PATH</i></dt> 
<dd>the PCP logger control file. For a new installation this file contains no <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) control lines (the real control files are all in the <i>$PCP_PMLOGGERCONTROL_PATH.d</i> directory), but this file is still processed to support any legacy configurations therein from earlier PCP releases. <br/> <b>Warning</b>: this file must not be writable by any user other than root.</dd> 
<dt><i>$PCP_PMLOGGERCONTROL_PATH.d</i></dt> 
<dd>optional directory containing additional PCP logger control files, with one or more per <b>pmlogger</b> specification per file. <br/> <b>Warning</b>: the files herein must not be writable by any user other than root.</dd> 
<dt><i>$PCP_SYSCONF_DIR/pmlogger/crontab</i></dt> 
<dd>sample crontab for automated script execution by $PCP_USER (or root). Exists only if the platform does not support the /etc/cron.d mechanism.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmlogctl/">pmlogctl</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger_check/">pmlogger_check</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger_daily/">pmlogger_daily</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger_daily_report/">pmlogger_daily_report</a></b>(1), <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b><a href="/docs/linux/man/1-pmsocks/">pmsocks</a></b>(1), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) and <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8).</p>
