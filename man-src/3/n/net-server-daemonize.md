---
title: "Net::Server::Daemonize(3)"
name: "net-server-daemonize"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-daemonize/"
description: "Net::Server::Daemonize – Safe fork and daemonization utilities"
---

<p>Net::Server::Daemonize – Safe fork and daemonization utilities</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Server::Daemonize qw(daemonize);
    daemonize(
      'nobody',                 # User
      'nobody',                 # Group
      '/var/state/mydaemon.pid' # Path to PID file - optional
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module is intended to let you simply and safely daemonize your server on systems supporting the POSIX module. This means that your Perl script runs in the background, and it's process ID is stored in a file so you can easily stop it later.</p> <h2>EXPORTED FUNCTIONS</h2>
<dl> 
<dt>daemonize</dt> 
<dd>Main routine. Arguments are user (or userid), group (or group id or space delimited list of groups), and pid_file (path to file). This routine will check on the pid file, safely fork, create the pid file (storing the pid in the file), become another user and group, close STDIN, STDOUT and STDERR, separate from the process group (become session leader), and install $SIG{INT} to remove the pid file. In otherwords - daemonize. All errors result in a die. As of version 0.89 the pid_file is optional.</dd> 
<dt>safe_fork</dt> 
<dd>Block SIGINT during fork. No arguments. Returns pid of forked child. All errors result in a die.</dd> 
<dt>set_user</dt> 
<dd>Become another user and group. Arguments are user (or userid) and group (or group id or space delimited list of groups).</dd> 
<dt>set_uid</dt> 
<dd>Become another user. Argument is user (or userid). All errors die.</dd> 
<dt>set_gid</dt> 
<dd>Become another group. Arguments are groups (or group ids or space delimited list of groups or group ids). All errors die.</dd> 
<dt>get_uid</dt> 
<dd>Find the uid. Argument is user (userid returns userid). Returns userid. All errors die.</dd> 
<dt>get_gid</dt> 
<dd>Find the gids. Arguments are groups or space delimited list of groups. All errors die.</dd> 
<dt>is_root_user</dt> 
<dd>Determine if the process is running as root. Returns 1 or undef.</dd> 
<dt>check_pid_file</dt> 
<dd>Arguments are pid_file (full path to pid_file). Checks for existence of pid_file. If file exists, open it and determine if the process that created it is still running. This is done first by checking for a /proc file system and second using a &quot;ps&quot; command (BSD syntax). (If neither of these options exist it assumed that the process has ended) If the process is still running, it aborts. Otherwise, returns true. All errors die.</dd> 
<dt>create_pid_file.</dt> 
<dd>Arguments are pid_file (full path to pid_file). Calls check_pid_file. If it is successful (no pid_file exists), creates a pid file and stores $$ in the file.</dd> 
<dt>unlink_pid_file</dt> 
<dd>Does just that.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::Server. Net::Daemon, The Perl Cookbook Recipe 17.15.</p> <h2>AUTHORS</h2>
<p>Jeremy Howard &lt;j+daemonize@howard.fm&gt;</p>
<p>Program flow, concepts and initial work.</p>
<p>Paul Seamons &lt;paul@seamons.com&gt;</p>
<p>Code rework and componentization. Ongoing maintainer.</p> <h2>LICENSE</h2>
<pre>  This package may be distributed under the terms of either the
  GNU General Public License
    or the
  Perl Artistic License
  All rights reserved.
</pre>
