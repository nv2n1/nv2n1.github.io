---
title: "stdbasic_ostringstreamoperator(3)"
name: "stdbasic_ostringstreamoperator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdbasic_ostringstreamoperator/"
description: "std::basic_ostringstream::operator= - std::basic_ostringstream::operator="
---

std::basic_ostringstream::operator= - std::basic_ostringstream::operator=

<h2>Synopsis</h2>

<pre><code>basic_ostringstream&amp; operator=( basic_ostringstream&amp;&amp; other );  (since C++11)</code></pre> 
Move assigns the string stream other to *this, effectively move-assigning both the std::basic_ostream base class and the associated std::basic_stringbuf. 
Note that the base class move assignment swaps all stream state variables (except for rdbuf) between *this and other. 

<h2>Parameters</h2>

other - string stream to move from

<h2>Return value</h2>

*this 

<h2>Example</h2>

&nbsp;This section is incomplete 
&nbsp;Reason: no example 

<h2>See also</h2>

swap swaps two string streams 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(public member function)</i> 
<i>(C++11)</i> <pre><code>operator= assigns a basic_stringbuf object
(public member function of std::basic_stringbuf&lt;CharT,Traits,Allocator&gt;)
(C++11)
operator= move-assigns from another basic_ostream
(protected member function)
(C++11)
</code></pre>
