---
title: "buildbot-worker(1)"
name: "buildbot-worker"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildbot-worker/"
description: "buildbot-worker – a tool for managing buildbot worker instances"
---

<p>buildbot-worker – a tool for managing buildbot worker instances</p> <h2>SYNOPSIS</h2>
<p>buildbot-worker [ global options ] command [ command options ]</p><p>buildbot-worker create-worker [ -q|--quiet ] [ -f|--force ] [ -r|--relocatable ] [ -n|--no-logrotate ] [ -k|--keepalive TIME ] [ --usepty {0|1} ] [ --umask UMASK ] [ -s|--log-size SIZE ] [ -l|--log-count COUNT ] [ --delete-leftover-dirs ] [ --verbose ] PATH MASTER USERNAME PASSWORD</p><p>buildbot-worker [ --verbose ] { start|stop|restart } [ PATH ]</p><p>buildbot-worker [ --verbose ] { --help|--version }</p><p>buildbot-worker command -h|--help</p><h2>DESCRIPTION</h2>
<p>The `buildbot-worker' command-line tool can be used to start or stop a Buildbot worker or create a new worker instance.</p> <h2>OPTIONS</h2> <h3>Commands</h3>
<dl> 
<dt><b>create-worker</b></dt> 
<dd>Create and populate a directory for a new worker</dd> 
<dt><b>start</b></dt> 
<dd>Start a worker</dd> 
<dt><b>stop</b></dt> 
<dd>Stop a worker</dd> 
<dt><b>restart</b></dt> 
<dd>Restart a worker</dd>
</dl> <h3>Global options</h3>
<dl> 
<dt><b>-h</b>|<b>--help</b></dt> 
<dd>Print the list of available commands and global options. All subsequent commands are ignored.</dd> 
<dt><b>--version</b></dt> 
<dd>Print twistd and buildbot-worker version. All subsequent commands are ignored.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose output.</dd>
</dl> <h3>create-worker command options</h3>
<dl> 
<dt><b>-f</b>|<b>--force</b></dt> 
<dd>Re-use an existing directory.</dd> 
<dt><b>-h</b>|<b>--help</b></dt> 
<dd>Show help for current command and exit. All subsequent commands are ignored.</dd> 
<dt><b>-k</b>|<b>--keepalive</b></dt> 
<dd>Send keepalive requests to buildmaster every <i>TIME</i> seconds. Default value is 600 seconds.</dd> 
<dt><b>-l</b>|<b>--log-count</b></dt> 
<dd>Limit the number of kept old twisted log files to <i>COUNT</i>. All files are kept by default.</dd> 
<dt><b>-q</b>|<b>--quiet</b></dt> 
<dd>Do not emit the commands being run.</dd> 
<dt><b>-r</b>|<b>--relocatable</b></dt> 
<dd>Create a relocatable buildbot.tac.</dd> 
<dt><b>-n</b>|<b>--no-logrotate</b></dt> 
<dd>Do not permit worker rotate logs by itself.</dd> 
<dt><b>-s</b>|<b>--log-size</b></dt> 
<dd>Set size at which twisted lof file is rotated to <i>SIZE</i> bytes. Default value is 1000000 bytes.</dd> 
<dt><b>--umask</b></dt> 
<dd>Set umask for files created by worker. Default value is 077 which means only owner can access the files. See <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2) for more details.</dd> 
<dt><b>--usepty</b></dt> 
<dd>Set whether child processes should be run in a pty (0 means do not run in a pty). Default value is 0.</dd> 
<dt><b>--delete-leftover-dirs</b></dt> 
<dd>Set to remove unexpected directories in worker base directory.</dd> 
<dt><i>PATH</i></dt> 
<dd>Path to worker base directory.</dd> 
<dt><i>MASTER</i></dt> 
<dd>Set the host and port of buildbot master to attach to in form <i>HOST:PORT</i>. This should be provided by buildmaster administrator.</dd> 
<dt><i>USERNAME</i></dt> 
<dd>Worker name to connect with. This should be provided by buildmaster administrator.</dd> 
<dt><i>PASSWORD</i></dt> 
<dd>Worker password to connect with. This should be provided by buildmaster administrator.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>buildbot</b>(1), <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2),</p>
