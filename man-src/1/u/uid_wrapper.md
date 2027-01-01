---

title: "uid_wrapper(1)"
name: "uid_wrapper"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uid_wrapper/"
description: "uid_wrapper – A wrapper to fake privilege separation"
---

<p>uid_wrapper – A wrapper to fake privilege separation</p> <h2>SYNOPSIS</h2>
<pre><code>LD_PRELOAD=libuid_wrapper.so UID_WRAPPER=1 UID_WRAPPER_ROOT=1 ./myapplication</code></pre><h2>DESCRIPTION</h2>
<p>•Allows uid switching as a normal user.</p>

<p>•Start any application making it believe it is running as root.</p>

<p>•Support for user/group changing in the local thread using the syscalls (like glibc).</p>

<p>•More precisely this library intercepts seteuid and related calls, and simulates them in a manner similar to the nss_wrapper and socket_wrapper libraries.</p>
<p>Some projects like a file server need privilege separation to be able to switch to the connection user and do file operations. uid_wrapper convincingly lies to the application letting it believe it is operating as root and even switching between UIDs and GIDs as needed.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>UID_WRAPPER</b></p>
<p>If you load the uid_wrapper and enable it with setting UID_WRAPPER=1 all setuid and setgid will work, even as a normal user.</p>
<p><b>UID_WRAPPER_ROOT</b></p>
<p>It is possible to start your application as fake root with setting UID_WRAPPER_ROOT=1.</p>
<p><b>UID_WRAPPER_DEBUGLEVEL</b></p>
<p>If you need to see what is going on in uid_wrapper itself or try to find a bug, you can enable logging support in uid_wrapper if you built it with debug symbols.</p>
<p>•0 = ERROR</p>

<p>•1 = WARNING</p>

<p>•2 = DEBUG</p>

<p>•3 = TRACE</p> <p><b>UID_WRAPPER_MYUID</b></p>
<p>This environment variable can be used to tell uid_wrapper to let geteuid() return the real (instead of the faked) UID of the user who started the process with uid_wrapper.</p>
 <pre>uid_t uid;
setenv(&quot;UID_WRAPPER_MYUID&quot;, &quot;1&quot;, 1);
uid = geteuid();
unsetenv(&quot;UID_WRAPPER_MYUID&quot;);</pre> <p><b>UID_WRAPPER_DISABLE_DEEPBIND</b></p>
<p>This allows you to disable deep binding in uid_wrapper. This is useful for running valgrind tools or sanitizers like (address, undefined, thread).</p> <h2>EXAMPLE</h2> <pre>$ LD_PRELOAD=libuid_wrapper.so UID_WRAPPER=1 UID_WRAPPER_ROOT=1 id
uid=0(root) gid=0(root) 0(root)</pre> <h2>WORKAROUNDS</h2>
<p>If you need to write code that behaves differently depending on whether uid_wrapper is enabled or not, for example in cases where you have to file permissions, you can predefine the uid_wrapper_enabled() function in your project as follows:</p>
 <pre>bool uid_wrapper_enabled(void)
{
    return false;
}</pre> <p>Since uid_wrapper overloads this function if enabled, you can use it in your code to detect uid_wrapper.</p>
