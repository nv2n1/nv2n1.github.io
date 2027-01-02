---
title: "Munin::Node::OS(3)"
name: "munin-node-os"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-node-os/"
description: "Munin::Node::OS – OS related utility methods for the Munin node."
---

<p>Munin::Node::OS – OS related utility methods for the Munin node.</p> <h2>SYNOPSIS</h2>
<pre><code> use Munin::Node::OS;
 my $uid  = Munin::Node::OS-&gt;get_uid('foo');
 my $host = Munin::Node::OS-&gt;get_fq_hostname();</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>get_uid</b></dt> 
<dd> <pre> $uid = $class-&gt;get_uid($user)
    </pre> <p>Returns the user ID. $user might either be a user name or a user ID. Returns undef if the user doesn't exist.</p> </dd> 
<dt><b>get_gid</b></dt> 
<dd> <pre> $gid = $class-&gt;get_gid($group)
    </pre> <p>Returns the group ID. $group might either be a group name or a group ID. Returns undef if the group doesn't exist.</p> </dd> 
<dt><b>get_fq_hostname</b></dt> 
<dd> <pre> $host = $class-&gt;get_fq_hostname()
    </pre> <p>Returns the fully qualified host name of the machine.</p> </dd> 
<dt><b>check_perms_if_paranoid</b></dt> 
<dd> <pre> $bool = $class-&gt;check_perms_if_paranoid($target);
    </pre> <p>If paranoia is enabled, returns false unless $target is owned by root, and has safe permissions. If $target is a file, also checks the directory it inhabits.</p> </dd> 
<dt><b>run_as_child</b></dt> 
<dd> <pre>  $result = run_as_child($timeout, $coderef, @arguments);
    </pre> <p>Creates a child process to run $code and waits for up to $timeout seconds for it to complete. Returns a hashref containing the following keys:</p> </dd>
</dl> <dl> 
<dt>&quot;stdout&quot;, &quot;stderr&quot;</dt> 
<dd>Array references containing the output of these filehandles;</dd> 
<dt>&quot;retval&quot;</dt> 
<dd>The result of <b>wait()</b>;</dd> 
<dt>&quot;timed_out&quot;</dt> 
<dd>True if the child had to be interrupted.</dd>
</dl> <p>System errors will cause it to carp.</p> <dl> 
<dt><b>reap_child_group</b></dt> 
<dd> <pre> $class-&gt;reap_child_group($pid);
    </pre> <p>Sends SIGHUP and SIGKILL to the process group identified by $pid.</p> <p>Sleeps for 2 seconds between SIGHUP and SIGKILL.</p> </dd> 
<dt><b>possible_to_signal_process</b></dt> 
<dd> <pre> my $bool = $class-&gt;possible_to_signal_process($pid)
    </pre> <p>Check whether it's possible to send a signal to $pid (that means, to be brief, that the process is owned by the same user, or we are the super-user). This is a useful way to check that a child process is alive (even if only as a zombie) and hasn't changed its UID.</p> </dd> 
<dt><b>set_effective_user_id</b></dt> 
<dd> <pre> eval {
     $class-&gt;set_effective_user_id($uid);
 };
 if ($@) {
     # Failed to set EUID
 }
    </pre> <p>The name says it all ...</p> </dd> 
<dt><b>set_effective_group_id</b></dt> 
<dd>See documentation for <b>set_effective_user_id()</b></dd> 
<dt><b>set_real_user_id</b></dt> 
<dd>See documentation for <b>set_effective_user_id()</b></dd> 
<dt><b>set_real_group_id</b></dt> 
<dd>See documentation for <b>set_effective_user_id()</b></dd> 
<dt><b>set_umask</b></dt> 
<dd>Set umask so that files created by plugins are group writable Only call right before exec-ing a plugin.</dd>
</dl>
