---
title: "dnsjit.core.thread(3)"
name: "dnsjit-core-thread"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-thread/"
description: "dnsjit.core.thread – POSIX thread with separate Lua state"
---

<p>dnsjit.core.thread – POSIX thread with separate Lua state</p> <h2>SYNOPSIS</h2>
<pre><code>local thr = require("dnsjit.core.thread").new()
thr:start(function(thr)
print("Hello from thread")
print("got:", thr:pop(), " = ", thr:pop(3))
end)
thr:push("value from main", 1, 2, 3)
thr:stop()</code></pre><h2>DESCRIPTION</h2>
<p>Start a new POSIX thread with it's own Lua state. Sharable objects can be passed to the thread by pushing and poping them of the thread stack. The Thread object and any other objects passed to the thread needs to be kept alive as long as the thread is running.</p> <h3>Functions</h3>
<dl> 
<dt><b>Thread.new</b>()</dt> 
<dd>Create a new Thread object.</dd> 
<dt><b>Thread:log</b>()</dt> 
<dd>Return the Log object to control logging of this instance or module.</dd> 
<dt><b>Thread:start</b>(func)</dt> 
<dd>Start the thread and execute the given function in a separate Lua state, first argument to the function will be the Thread object that created it. Returns 0 on success.</dd> 
<dt><b>Thread:stop</b>()</dt> 
<dd>Wait for the thread to return. Returns 0 on success.</dd> 
<dt><b>Thread:push</b>(...)</dt> 
<dd>Push string(s), number(s) or sharable object(s) onto the thread stack so they can be retrieved inside the thread using <i>pop()</i>. The sharable object(s) needs to be kept alive as long as the thread is running, strings and numbers are copied.</dd> 
<dt><b>Thread:pop</b>(num)</dt> 
<dd>Pop value(s) off the thread stack, should only be called within the thread. If <i>num</i> is not given then one value is poped. Returns nil if no values are left on the stack.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.core.channel</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
