---
title: "stdexperimentalpackaged_taskget_memory_resource(3)"
name: "stdexperimentalpackaged_taskget_memory_resource"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdexperimentalpackaged_taskget_memory_resource/"
description: "std::experimental::packaged_task<R(Args...)>::get_memory_resource - std::experimental::packaged_task<R(Args...)>::get_memory_resource"
---

std::experimental::packaged_task&lt;R(Args...)&gt;::get_memory_resource - std::experimental::packaged_task&lt;R(Args...)&gt;::get_memory_resource

<h2>Synopsis</h2>

std::experimental::pmr::memory_resource* get_memory_resource() const noexcept; (library fundamentals TS) 
Returns a pointer to the memory resource used by this object to allocate memory. 

<h2>Parameters</h2>

<i>(none)</i>

<h2>Return value</h2>

A pointer to the memory resource used by this object to allocate memory. 

<h2>See also</h2>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;constructs the task object 
constructor <i>(public member function)</i> 
