---
title: "Thread.h(3)"
name: "thread-h"
section: "3"
letter: "t"
url: "/docs/linux/man/3-thread-h/"
description: "include/Zycore/API/Thread.h"
---

<p>include/Zycore/API/Thread.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Zycore/Defines.h&gt;
#include &lt;Zycore/Status.h&gt;</code></pre><h3>Functions</h3><pre><code>ZYCORE_EXPORT ZyanStatus ZyanThreadGetCurrentThread (ZyanThread *thread)
ZYCORE_EXPORT ZyanStatus ZyanThreadGetCurrentThreadId (ZyanThreadId *thread_id)
ZYCORE_EXPORT ZyanStatus ZyanThreadTlsAlloc (ZyanThreadTlsIndex *index, ZyanThreadTlsCallback destructor)
ZYCORE_EXPORT ZyanStatus ZyanThreadTlsFree (ZyanThreadTlsIndex index)
ZYCORE_EXPORT ZyanStatus ZyanThreadTlsGetValue (ZyanThreadTlsIndex index, void **data)
ZYCORE_EXPORT ZyanStatus ZyanThreadTlsSetValue (ZyanThreadTlsIndex index, void *data)</code></pre><h2>Function Documentation</h2> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanThreadGetCurrentThread (ZyanThread * thread)</h3>
<p>Returns the handle of the current thread.</p>

<p><b>Parameters</b></p>
<p><i>thread</i> Receives the handle of the current thread.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanThreadGetCurrentThreadId (ZyanThreadId * thread_id)</h3>
<p>Returns the unique id of the current thread.</p>

<p><b>Parameters</b></p>
<p><i>thread_id</i> Receives the unique id of the current thread.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanThreadTlsAlloc (ZyanThreadTlsIndex * index, ZyanThreadTlsCallback destructor)</h3>
<p>Allocates a new Thread Local Storage (TLS) slot.</p>

<p><b>Parameters</b></p>
<p><i>index</i> Receives the TLS slot index.
<br/>
<i>destructor</i> A pointer to a destructor callback which is invoked to finalize the data in the TLS slot or ZYAN_NULL, if not needed.</p>
<p>The maximum available number of TLS slots is implementation specific and different on each platform:</p>
<dl> 
<dt>•</dt> 
<dd>Windows</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>A total amount of 128 slots per process are guaranteed</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>POSIX</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>A total amount of 128 slots per process are guaranteed</dd> 
<dt> •</dt> 
<dd>Some systems guarantee larger amounts like e.g. 1024 slots per process</dd>
</dl>
<p>Note that the invocation rules for the destructor callback are implementation specific and different on each platform:</p>
<dl> 
<dt>•</dt> 
<dd>Windows</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>The callback is invoked when a thread exits</dd> 
<dt> •</dt> 
<dd>The callback is invoked when the process exits</dd> 
<dt> •</dt> 
<dd>The callback is invoked when the TLS slot is released</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>POSIX</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>The callback is invoked when a thread exits and the stored value is not null</dd> 
<dt> •</dt> 
<dd>The callback is NOT invoked when the process exits</dd> 
<dt> •</dt> 
<dd>The callback is NOT invoked when the TLS slot is released</dd>
</dl>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanThreadTlsFree (ZyanThreadTlsIndex index)</h3>
<p>Releases a Thread Local Storage (TLS) slot.</p>

<p><b>Parameters</b></p>
<p><i>index</i> The TLS slot index.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanThreadTlsGetValue (ZyanThreadTlsIndex index, void ** data)</h3>
<p>Returns the value inside the given Thread Local Storage (TLS) slot for the calling thread.</p>

<p><b>Parameters</b></p>
<p><i>index</i> The TLS slot index.
<br/>
<i>data</i> Receives the value inside the given Thread Local Storage (TLS) slot for the calling thread.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanThreadTlsSetValue (ZyanThreadTlsIndex index, void * data)</h3>
<p>Set the value of the given Thread Local Storage (TLS) slot for the calling thread.</p>

<p><b>Parameters</b></p>
<p><i>index</i> The TLS slot index.
<br/>
<i>data</i> The value to store inside the given Thread Local Storage (TLS) slot for the calling thread</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
