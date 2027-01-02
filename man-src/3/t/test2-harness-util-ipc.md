---
title: "Test2::Harness::Util::IPC(3)"
name: "test2-harness-util-ipc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-util-ipc/"
description: "Test2::Harness::Util::IPC – Utilities for IPC management."
---

<p>Test2::Harness::Util::IPC – Utilities for IPC management.</p> <h2>DESCRIPTION</h2>
<p>This package provides low-level IPC tools for Test2::Harness.</p> <h2>EXPORTS</h2>
<p>All exports are optional and must be specified at import time.</p>
<dl> 
<dt>$bool = <b>USE_P_GROUPS()</b></dt> 
<dd>This is a shortcut for:  <pre>    use Config qw/%Config/;
    $Config{'d_setpgrp'};
    </pre> </dd> 
<dt>swap_io($from, $to)</dt> 
 
<dt>swap_io($from, $to, \&amp;die)</dt> 
<dd>This will close and re-open the file handle designated by $from so that it redirects to the handle specified in $to. It preserves the file descriptor in the process, and throws an exception if it fails to do so.  <pre>    swap_io(\*STDOUT, $fh);
    # STDOUT now points to wherever $fh did, but maintains the file descriptor number '2'.
    </pre> <p>As long as the file descriptor is greater than 0 it will open for writing. If the descriptor is 0 it will open for reading, allowing for a swap of &quot;STDIN&quot; as well.</p> <p>Extra effort is made to insure errors go to the real &quot;STDERR&quot;, specially when trying to swap out &quot;STDERR&quot;. If you have trouble with this, or do not trust it, you can provide a custom coderef as a third argument, this coderef will be used instead of die() to throw exceptions.</p> <p>Note that the custom die logic when you do not provide your own bypasses the exception catching mechanism and will exit your program. If this is not desirable then you should provide a custom die subref.</p> </dd> 
<dt>$pid = run_cmd(command =&gt; [...], %params)</dt> 
<dd>This function will run the specified command and return a pid to you. When possible this will be done via fork() and exec(). When that is not possible it uses the &quot;system(1, ...)&quot; trick to spawn a new process. Some parameters do not work in the second case, and are silently ignored. <p>Parameters:</p> </dd>
</dl> <dl> 
<dt>command =&gt; [$command, sub { ... }, @args]</dt> 
 
<dt>command =&gt; sub { return ($command, @args) }</dt> 
<dd>This parameter is required. This should either be an arrayref of arguments for exec(), or a coderef that returns a list of arguments for exec(). On systems without fork/exec the arguments will be passed to &quot;system(1, $command, @args)&quot; instead. <p>If the command arrayref has a coderef in it, the coderef will be run and its return value(s) will be inserted in its place. This replacement happens post-chroot</p> </dd> 
<dt>run_in_parent =&gt; [sub { ... }, sub { ... }]</dt> 
<dd>An arrayref of callbacks to be run in the parent process immedietly after the child process is started.</dd> 
<dt>run_in_child =&gt; [sub { ... }, sub { ... }]</dt> 
<dd>An arrayref of callbacks to be run in the child process immedietly after fork. This parameter is silently ignored on systems without fork/exec.</dd> 
<dt>env =&gt; { ENVVAR =&gt; $VAL, ... }</dt> 
<dd>A hashref of custom environment variables to set in the child process. In the fork/exec model this is done post-fork, in the spawn model this is done via local prior to the spawn.</dd> 
<dt>no_set_pgrp =&gt; $bool,</dt> 
<dd>Normall &quot;setpgrp(0,0)&quot; is called on systems where it is supported. You can use this parameter to override the normal behavior. <b>setpgrp()</b> is not called in the spawn model, so this parameter is silently ignored there.</dd> 
<dt>chdir =&gt; 'path/to/dir'</dt> 
 
<dt>ch_dir =&gt; 'path/to/dir'</dt> 
<dd><b>chdir()</b> to the specified directory for the new process. In the fork/exec model this is done post-fork in the child. In the spawn model this is done before the spawn, then a second <b>chdir()</b> puts the parent process back to its original dir after the spawn.</dd> 
<dt>stdout =&gt; $handle</dt> 
 
<dt>stderr =&gt; $handle</dt> 
 
<dt>stdin =&gt; $handle</dt> 
<dd>Thise can be used to provide custom STDERR, STDOUT, and STDIN. In the fork/exec model these are swapped into place post-fork in the child. In the spawn model the swap occurs pre-spawn, then the old handles are swapped back post-spawn.</dd>
</dl>  <h2>SOURCE</h2>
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
