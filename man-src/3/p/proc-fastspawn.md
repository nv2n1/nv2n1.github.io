---
title: "Proc::FastSpawn(3)"
name: "proc-fastspawn"
section: "3"
letter: "p"
url: "/docs/linux/man/3-proc-fastspawn/"
description: "Proc::FastSpawn – fork+exec, or spawn, a subprocess as quickly as possible"
---

<p>Proc::FastSpawn – fork+exec, or spawn, a subprocess as quickly as possible</p> <h2>SYNOPSIS</h2>
<pre><code>   use Proc::FastSpawn;
   # simple use
   my $pid = spawn "/bin/echo", ["echo", "hello, world"];
   ...
   waitpid $pid, 0;
   # with environment
   my $pid = spawn "/bin/echo", ["echo", "hello, world"], ["PATH=/bin", "HOME=/tmp"];
   # inheriting file descriptors
   pipe R, W or die;
   fd_inherit fileno W;
   my $pid = spawn "/bin/sh", ["sh", "-c", "echo a pipe &gt;&amp;" . fileno W];
   close W;
   print &lt;R&gt;;</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of this small (in scope and footprint) module is simple: spawn a subprocess asynchronously as efficiently and/or fast as possible. Basically the same as calling fork+exec (on POSIX), but hopefully faster than those two syscalls.</p>
<p>Apart from fork overhead, this module also allows you to fork+exec programs when otherwise you couldn't - for example, when you use POSIX threads in your perl process then it generally isn't safe to call fork from perl, but it is safe to use this module to execute external processes.</p>
<p>If neither of these are problems for you, you can safely ignore this module.</p>
<p>So when is fork+exec not fast enough, how can you do it faster, and why would it matter?</p>
<p>Forking a process requires making a complete copy of a process. Even thought almost every implementation only copies page tables and not the memory itself, this is still not free. For example, on my 3.6GHz amd64 box, I can fork a 5GB process only twenty times a second. For a real-time process that must meet stricter deadlines, this is too slow. For a busy and big web server, starting CGI scripts might mean unacceptable overhead.</p>
<p>A workaround is to use &quot;vfork&quot; - this function isn't very portable, but it avoids the memory copy that &quot;fork&quot; has to do. Some systems have an optimised implementation of &quot;spawn&quot;, and some systems have nothing.</p>
<p>This module tries to abstract these differences away.</p>
<p>As for what improvements to expect - on the 3.6GHz amd64 box that this module was originally developed on, a 3MB perl process (basically just perl + Proc::FastSpawn) takes 3.6s to run /bin/true 10000 times using fork+exec, and only 2.6s when using vfork+exec. In a 22MB process, the difference is already 5.0s vs 2.6s, and so on.</p> <h2>FUNCTIONS</h2>
<p>All the following functions are currently exported by default.</p>
<dl> 
<dt>$pid = spawn $path, \@argv[, \@envp]</dt> 
<dd>Creates a new process and tries to make it execute $path, with the given arguments and optionally the given environment variables, similar to calling fork + execv, or execve. <p>Returns the PID of the new process if successful. On any error, &quot;undef&quot; is currently returned. Failure to execution might or might not be reported as &quot;undef&quot;, or via a subprocess exit status of 127.</p> </dd> 
<dt>$pid = spawnp $file, \@argv[, \@envp]</dt> 
<dd>Like &quot;spawn&quot;, but searches $file in $ENV{PATH} like the shell would do.</dd> 
<dt>fd_inherit $fileno[, $on]</dt> 
<dd>File descriptors can be inherited by the spawned processes or not. This is decided on a per file descriptor basis. This module does nothing to any preexisting handles, but with this call, you can change the state of a single file descriptor to either be inherited ($on is true or missing) or not $on is false). <p>Free portability pro-tip: it seems native win32 perls ignore $^F and set all file handles to be inherited by default - but this function can switch it off.</p> </dd>
</dl> <h2>PORTABILITY NOTES</h2>
<p>On POSIX systems, this module currently calls vfork+exec, spawn, or fork+exec, depending on the platform. If your platform has a good vfork or spawn but is misdetected and falls back to slow fork+exec, drop me a note.</p>
<p>On win32, the &quot;_spawn&quot; family of functions is used, and the module tries hard to patch the new process into perl's internal pid table, so the pid returned should work with other Perl functions such as waitpid. Also, win32 doesn't have a meaningful way to quote arguments containing &quot;special&quot; characters, so this module tries it's best to quote those strings itself. Other typical platform limitations (such as being able to only have 64 or so subprocesses) are not worked around.</p> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://home.schmorp.de/
</pre>
