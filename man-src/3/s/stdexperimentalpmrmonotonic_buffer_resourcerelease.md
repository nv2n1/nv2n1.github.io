---
title: "stdexperimentalpmrmonotonic_buffer_resourcerelease(3)"
name: "stdexperimentalpmrmonotonic_buffer_resourcerelease"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdexperimentalpmrmonotonic_buffer_resourcerelease/"
description: "std::experimental::pmr::monotonic_buffer_resource::release - std::experimental::pmr::monotonic_buffer_resource::release"
---

std::experimental::pmr::monotonic_buffer_resource::release - std::experimental::pmr::monotonic_buffer_resource::release

<h2>Synopsis</h2>

<pre><code>void release();
(library fundamentals TS)</code></pre> 
Releases all allocated memory by calling the deallocate function on the upstream memory resource as necessary. 
Memory is released back to the upstream resource even if deallocate has not been called for some of the allocated blocks. 

<h2>See also</h2>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;deallocates memory 
deallocate <i>(public member function of std::experimental::pmr::memory_resource)</i> 
