---
title: "stdallocatoraddress(3)"
name: "stdallocatoraddress"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdallocatoraddress/"
description: "std::allocator<T>::address - std::allocator<T>::address"
---

std::allocator&lt;T&gt;::address - std::allocator&lt;T&gt;::address

<h2>Synopsis</h2>

pointer address( reference x ) const; (deprecated in C++17) 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(removed in C++20) 
const_pointer address( const_reference x ) const; (deprecated in C++17) 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(removed in C++20) 
Returns the actual address of x even in presence of overloaded operator&amp;. 

<h2>Parameters</h2>

x - the object to acquire address of

<h2>Return value</h2>

The actual address of x. 

<h2>Exceptions</h2>

<i>(none)</i> <i>(until C++11)</i> 
noexcept specification: <i>(since C++11)</i> 
noexcept
