---
title: "stdhashstdexperimentalobserver_ptr(3)"
name: "stdhashstdexperimentalobserver_ptr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdhashstdexperimentalobserver_ptr/"
description: "std::hash(std::experimental::observer_ptr) - std::hash(std::experimental::observer_ptr)"
---

std::hash(std::experimental::observer_ptr) - std::hash(std::experimental::observer_ptr)

<h2>Synopsis</h2>

Defined in header &lt;experimental/memory&gt; 
template&lt;class T&gt; struct hash&lt;std::experimental::observer_ptr&lt;T&gt;&gt;; (library fundamentals TS v2) 
The template specialization of std::hash for std::experimental::observer_ptr&lt;T&gt; allows users to obtain hashes of objects of type std::experimental::observer_ptr&lt;T&gt;. 
For a given std::experimental::observer_ptr&lt;T&gt; p, this specialization ensures that std::hash&lt;std::experimental::observer_ptr&lt;T&gt;&gt;()(p) == std::hash&lt;T*&gt;()(p.get()). 

<h2>Example</h2>

&nbsp;This section is incomplete 
&nbsp;Reason: no example 

<h2>See also</h2>

hash hash function object 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(class template)</i> 
<i>(C++11)</i> 
