---
title: "Test2::Harness::IPC::Process(3)"
name: "test2-harness-ipc-process"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-ipc-process/"
description: "Test2::Harness::IPC::Process – Base class for processes controlled by Test2::Harness::IPC."
---

<p>Test2::Harness::IPC::Process – Base class for processes controlled by Test2::Harness::IPC.</p> <h2>DESCRIPTION</h2>
<p>All processes controlled by Test2::Harness::IPC should subclass this one.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>$int = $proc-&gt;exit</dt> 
<dd>Exit value, if set. Otherwise &quot;undef&quot;.</dd> 
<dt>$stamp = $proc-&gt;exit_time</dt> 
<dd>Timestamp of the process exit, if set, otherwise &quot;undef&quot;.</dd> 
<dt>$pid = $proc-&gt;pid</dt> 
<dd>Pid of the process, if it has been started.</dd> 
<dt>$cat = $proc-&gt;category</dt> 
<dd>Set at construction, 'default' if not provided.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$opt-&gt;set_pid($pid)</dt> 
<dd>Set the process id.</dd> 
<dt>$opt-&gt;set_exit($ipc, $exit, $time)</dt> 
<dd>Set the process as complete. $exit should be the exit value. $time should be a timestamp. $ipc is an instance of Test2::Harness::IPC.</dd> 
<dt>$hashref = $opt-&gt;<b>spawn_params()</b></dt> 
<dd>Used when spawning the process, args go to run_cmd() from Test2::Harness::Util::IPC. <p>The base class throws an exception if this method is called.</p> </dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
