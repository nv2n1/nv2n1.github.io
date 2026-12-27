---
title: "Test2::Util(3)"
name: "test2-util"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-util/"
description: "Test2::Util – Tools used by Test2 and friends."
---

<p>Test2::Util – Tools used by Test2 and friends.</p> <h2>DESCRIPTION</h2>
<p>Collection of tools used by Test2 and friends.</p> <h2>EXPORTS</h2>
<p>All exports are optional. You must specify subs to import.</p>
<dl> 
<dt>($success, $error) = try { ... }</dt> 
<dd>Eval the codeblock, return success or failure, and the error message. This code protects $@ and $!, they will be restored by the end of the run. This code also temporarily blocks $SIG{DIE} handlers.</dd> 
<dt>protect { ... }</dt> 
<dd>Similar to try, except that it does not catch exceptions. The idea here is to protect $@ and $! from changes. $@ and $! will be restored to whatever they were before the run so long as it is successful. If the run fails $! will still be restored, but $@ will contain the exception being thrown.</dd> 
<dt>CAN_FORK</dt> 
<dd>True if this system is capable of true or pseudo-fork.</dd> 
<dt>CAN_REALLY_FORK</dt> 
<dd>True if the system can really fork. This will be false for systems where fork is emulated.</dd> 
<dt>CAN_THREAD</dt> 
<dd>True if this system is capable of using threads.</dd> 
<dt>USE_THREADS</dt> 
<dd>Returns true if threads are enabled, false if they are not.</dd> 
<dt>get_tid</dt> 
<dd>This will return the id of the current thread when threads are enabled, otherwise it returns 0.</dd> 
<dt>my $file = pkg_to_file($package)</dt> 
<dd>Convert a package name to a filename.</dd> 
<dt>$string = <b>ipc_separator()</b></dt> 
<dd>Get the IPC separator. Currently this is always the string '~'.</dd> 
<dt>$string = <b>gen_uid()</b></dt> 
<dd>Generate a unique id (NOT A UUID). This will typically be the process id, the thread id, the time, and an incrementing integer all joined with the ipc_separator(). <p>These ID's are unique enough for most purposes. For identical ids to be generated you must have 2 processes with the same PID generate IDs at the same time with the same current state of the incrementing integer. This is a perfectly reasonable thing to expect to happen across multiple machines, but is quite unlikely to happen on one machine.</p> <p>This can fail to be unique if a process generates an id, calls exec, and does it again after the exec and it all happens in less than a second. It can also happen if the systems process id's cycle in less than a second allowing 2 different programs that use this generator to run with the same PID in less than a second. Both these cases are sufficiently unlikely. If you need universally unique ids, or ids that are unique in these conditions, look at Data::UUID.</p> </dd> 
<dt>($ok, $err) = do_rename($old_name, $new_name)</dt> 
<dd>Rename a file, this wraps rename() in a way that makes it more reliable cross-platform when trying to rename files you recently altered.</dd> 
<dt>($ok, $err) = do_unlink($filename)</dt> 
<dd>Unlink a file, this wraps unlink() in a way that makes it more reliable cross-platform when trying to unlink files you recently altered.</dd>
</dl> <h2>NOTES &amp;&amp; CAVEATS</h2>
<dl> 
<dt>5.10.0</dt> 
<dd>Perl 5.10.0 has a bug when compiled with newer gcc versions. This bug causes a segfault whenever a new thread is launched. Test2 will attempt to detect this, and note that the system is not capable of forking when it is detected.</dd> 
<dt>Devel::Cover</dt> 
<dd>Devel::Cover does not support threads. CAN_THREAD will return false if Devel::Cover is loaded before the check is first run.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 
 
<dt>Kent Fredric &lt;kentnl@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
