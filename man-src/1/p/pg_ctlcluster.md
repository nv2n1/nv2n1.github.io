---
title: "pg_ctlcluster(1)"
name: "pg_ctlcluster"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_ctlcluster/"
description: "pg_ctlcluster – start/stop/restart/reload a PostgreSQL cluster"
---

<p>pg_ctlcluster – start/stop/restart/reload a PostgreSQL cluster</p> <h2>SYNOPSIS</h2>
<p>pg_ctlcluster [options] cluster-version cluster-name action [-- pg_ctl options]</p><p>where action = start|stop|restart|reload|status|promote|logrotate</p><h2>DESCRIPTION</h2>
<p>This program controls the <b>postgres</b> server for a particular cluster. It essentially wraps the <b><a href="/docs/linux/man/1-pg_ctl/">pg_ctl</a></b>(1) command. It determines the cluster version and data path and calls the right version of <b>pg_ctl</b> with appropriate configuration parameters and paths.</p>
<p>You have to start this program as the user who owns the database cluster or as root.</p>
<p>To ease integration with <b>systemd</b> operation, the alternative syntax &quot;<b>pg_ctlcluster</b> <i>version</i><b>-</b><i>cluster</i> <i>action</i>&quot; is also supported, as well as putting the action first (matching the ordering used by <b>systemctl</b>).</p> <h2>ACTIONS</h2>
<dl> 
<dt><b>start</b></dt> 
<dd>A log file for this specific cluster is created if it does not exist yet (by default, /var/log/postgresql/postgresql-<i>cluster-version</i>-<i>cluster-name</i>.log), and a PostgreSQL server process (<b><a href="/docs/linux/man/1-postgres/">postgres</a></b>(1)) is started on it. Exits with 0 on success, with 2 if the server is already running, and with 1 on other failure conditions.</dd> 
<dt><b>stop</b></dt> 
<dd>Stops the <b><a href="/docs/linux/man/1-postgres/">postgres</a></b>(1) server of the given cluster. By default, &quot;fast&quot; shutdown mode is used.</dd> 
<dt><b>restart</b></dt> 
<dd>Stops the server if it is running and starts it (again).</dd> 
<dt><b>reload</b></dt> 
<dd>Causes the configuration files to be re-read without a full shutdown of the server.</dd> 
<dt><b>status</b></dt> 
<dd>Checks whether a server is running. If it is, the PID and the command line options that were used to invoke it are displayed.</dd> 
<dt><b>promote</b></dt> 
<dd>Commands a running standby server to exit recovery and begin read-write operations.</dd> 
<dt><b>logrotate</b></dt> 
<dd>Requests that the server of a given cluster rotates the log file.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>|<b>--force</b></dt> 
<dd>For <b>stop</b> and <b>restart</b>, the &quot;fast&quot; mode is used which rolls back all active transactions, disconnects clients immediately and thus shuts down cleanly. If that does not work, shutdown is attempted again in &quot;immediate&quot; mode, which can leave the cluster in an inconsistent state and thus will lead to a recovery run at the next start. If this still does not help, the <b>postgres</b> process is killed. Exits with 0 on success, with 2 if the server is not running, and with 1 on other failure conditions. This mode should only be used when the machine is about to be shut down.</dd> 
<dt><b>-m</b>|<b>--mode</b> [<b>smart</b>|<b>fast</b>|<b>immediate</b>]</dt> 
<dd>Shutdown mode to use for <b>stop</b> and <b>restart</b> actions, default is <b>fast</b>. See <b><a href="/docs/linux/man/1-pg_ctl/">pg_ctl</a></b>(1) for documentation.</dd> 
<dt><b>--foreground</b></dt> 
<dd>Start <b>postgres</b> in foreground, without daemonizing via <b>pg_ctl</b>.</dd> 
<dt><b>--stdlog</b></dt> 
<dd>When <b>--foreground</b> is in use, redirect stderr to the standard logfile in /var/log/postgresql/. (Default when not run in foreground.)</dd> 
<dt><b>--skip-systemctl-redirect</b></dt> 
<dd>When running as root, <b>pg_ctlcluster</b> redirects actions to <b>systemctl</b> so running clusters are properly supervised by <b>systemd</b>. This option skips the redirect; it is used in the <b>postgresql@.service</b> unit file. The redirect is also skipped if additional <b>postgres</b> or <b>pg_ctl</b> options are provided.</dd> 
<dt><b>--bindir</b> <i>directory</i></dt> 
<dd>Path to <b>pg_ctl</b>. (Default is /usr/lib/postgresql/<i>version</i>/bin.)</dd> 
<dt><b>-o</b>|<b>--options</b> <i>option</i></dt> 
<dd>Pass given <i>option</i> as command line option to the postgres process. It is possible to specify <b>-o</b> multiple times. See <b><a href="/docs/linux/man/1-postgres/">postgres</a></b>(1) for a description of valid options.</dd> 
<dt><i>pg_ctl options</i></dt> 
<dd>Pass given <i>pg_ctl options</i> as command line options to <b>pg_ctl</b>. See <b><a href="/docs/linux/man/1-pg_ctl/">pg_ctl</a></b>(1) for a description of valid options.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/postgresql/<i>cluster-version</i>/<i>cluster-name</i>/pg_ctl.conf</dt> 
<dd>This configuration file contains cluster specific options to be passed to <b><a href="/docs/linux/man/1-pg_ctl/">pg_ctl</a></b>(1).</dd> 
<dt>/etc/postgresql/<i>cluster-version</i>/<i>cluster-name</i>/start.conf</dt> 
<dd>This configuration file controls the start/stop behavior of the cluster. See section &quot;STARTUP CONTROL&quot; in <b>pg_createcluster</b>(8) for details.</dd>
</dl> <h2>BUGS</h2>
<p>Changing the port number on startup using <b>-o -p</b> will not work as it breaks the checks for running clusters.</p> <h2>SEE ALSO</h2>
<p><b>pg_createcluster</b>(8), <b><a href="/docs/linux/man/1-pg_ctl/">pg_ctl</a></b>(1), <b><a href="/docs/linux/man/1-pg_wrapper/">pg_wrapper</a></b>(1), <b>pg_lsclusters</b>(1), <b><a href="/docs/linux/man/1-postgres/">postgres</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Martin Pitt &lt;mpitt@debian.org&gt;</p>
