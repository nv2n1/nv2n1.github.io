---
title: "stdnew_handler(3)"
name: "stdnew_handler"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdnew_handler/"
description: "std::new_handler - std::new_handler"
---

std::new_handler - std::new_handler

<h2>Synopsis</h2>

<pre><code>Defined in header&lt;new&gt;
    typedef void (*new_handler)();</code></pre> 
std::new_handler is the function pointer type (pointer to function that takes no arguments and returns void), which is used by the functions std::set_new_handler and std::get_new_handler 

<h2>See also</h2>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;allocation functions 
operator_new <i>(function)</i> 
operator_new[] 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;registers a new handler 
set_new_handler <i>(function)</i> 
get_new_handler obtains the current new handler 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function)</i> 
<i>(C++11)</i> 
