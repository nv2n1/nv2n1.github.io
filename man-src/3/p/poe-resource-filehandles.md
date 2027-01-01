---
title: "POE::Resource::FileHandles(3)"
name: "poe-resource-filehandles"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-resource-filehandles/"
description: "POE::Resource::FileHandles – internal filehandle manager for POE::Kernel"
---

<p>POE::Resource::FileHandles – internal filehandle manager for POE::Kernel</p> <h2>SYNOPSIS</h2>
<pre><code>There is no public API.</code></pre><h2>DESCRIPTION</h2>
<p>POE::Resource::FileHandles is a mix-in class for POE::Kernel. It provides the low-level features to manage filehandles. It is used internally by POE::Kernel, so it has no public interface.</p> <h2>SEE ALSO</h2>
<p>See &quot;I/O Watchers (Selects)&quot; in POE::Kernel for the public file watcher API.</p>
<p>See &quot;Resources&quot; in POE::Kernel for public information about POE resources.</p>
<p>See POE::Resource for general discussion about resources and the classes that manage them.</p> <h2>BUGS</h2>
<p>POE watches I/O based on filehandles rather than file descriptors, which means there can be clashes between its API and an underlying descriptor-based event loop. This is usually not a problem, but it may require a work-around in certain edge cases.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>Please see POE for more information about authors and contributors.</p>
