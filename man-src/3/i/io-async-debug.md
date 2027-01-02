---
title: "IO::Async::Debug(3)"
name: "io-async-debug"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-debug/"
description: "\"IO::Async::Debug\" – debugging control and support for IO::Async"
---

<p>&quot;IO::Async::Debug&quot; – debugging control and support for IO::Async</p> <h2>DESCRIPTION</h2>
<p>The following methods and behaviours are still experimental and may change or even be removed in future.</p>
<p>Debugging support is enabled by an environment variable called &quot;IO_ASYNC_DEBUG&quot; having a true value.</p>
<p>When debugging is enabled, the &quot;make_event_cb&quot; and &quot;invoke_event&quot; methods on IO::Async::Notifier (and their &quot;maybe_&quot; variants) are altered such that when the event is fired, a debugging line is printed, using the &quot;debug_printf&quot; method. This identifes the name of the event.</p>
<p>By default, the line is only printed if the caller of one of these methods is the same package as the object is blessed into, allowing it to print the events of the most-derived class, without the extra verbosity of the lower-level events of its parent class used to create it. All calls regardless of caller can be printed by setting a number greater than 1 as the value of &quot;IO_ASYNC_DEBUG&quot;.</p>
<p>By default the debugging log goes to &quot;STDERR&quot;, but two other environment variables can redirect it. If &quot;IO_ASYNC_DEBUG_FILE&quot; is set, it names a file which will be opened for writing, and logging written into it. Otherwise, if &quot;IO_ASYNC_DEBUG_FD&quot; is set, it gives a file descriptor number that logging should be written to. If opening the named file or file descriptor fails then the log will be written to &quot;STDERR&quot; as normal.</p>
<p>Extra debugging flags can be set in a comma-separated list in an environment variable called &quot;IO_ASYNC_DEBUG_FLAGS&quot;. The presence of these flags can cause extra information to be written to the log. Full details on these flags will be documented by the implementing classes. Typically these flags take the form of one or more capital letters indicating the class, followed by one or more lowercase letters enabling some particular feature within that class.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
