---
title: "stdpmrunsynchronized_pool_resourcerelease(3)"
name: "stdpmrunsynchronized_pool_resourcerelease"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdpmrunsynchronized_pool_resourcerelease/"
description: "std::pmr::unsynchronized_pool_resource::release - std::pmr::unsynchronized_pool_resource::release"
---

std::pmr::unsynchronized_pool_resource::release - std::pmr::unsynchronized_pool_resource::release

<h2>Synopsis</h2>

<pre><code>void release();
(since C++ 17)</code></pre> 
Releases all memory owned by this resource by calling the deallocate function of the upstream memory resource as needed. 
Memory is released back to the upstream resource even if deallocate has not been called for some of the allocated blocks. 

<h2>See also</h2>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;deallocates memory 
deallocate <i>(public member function of std::pmr::memory_resource)</i> 
