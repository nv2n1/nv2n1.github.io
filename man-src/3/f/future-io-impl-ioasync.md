---
title: "Future::IO::Impl::IOAsync(3)"
name: "future-io-impl-ioasync"
section: "3"
letter: "f"
url: "/docs/linux/man/3-future-io-impl-ioasync/"
description: "\"Future::IO::Impl::IOAsync\" – implement \"Future::IO\" using \"IO::Async\""
---

<p>&quot;Future::IO::Impl::IOAsync&quot; – implement &quot;Future::IO&quot; using &quot;IO::Async&quot;</p> <h2>DESCRIPTION</h2>
<p>This module provides an implementation for Future::IO which uses IO::Async.</p>
<p>There are no additional methods to use in this module; it simply has to be loaded, and will provide the &quot;Future::IO&quot; implementation methods.</p>

<pre>   use Future::IO;
   use Future::IO::Impl::IOAsync;
   my $f = Future::IO-&gt;sleep(5);
   ...
</pre> <h2>LIMITATIONS</h2>
<p>This module only provides a limited subset of the &quot;poll&quot; in Future::IO method API. It fully handles &quot;POLLIN&quot; and &quot;POLLOUT&quot; conditions, but is not able to report on &quot;POLLHUP&quot; and &quot;POLLERR&quot; events.</p>
<p>When a filehandle is at hangup condition it is reported as only &quot;POLLIN&quot;, and when at error condition it is reported as only &quot;POLLOUT&quot;. This <i>should</i> be sufficient for most purposes, and works fine for internally providing asynchronous reading and writing on regular filehandles, but may cause some odd behaviours if you are attempting to detect those conditions directly.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
