---
title: "stdexperimentalpmrmemory_resource(3)"
name: "stdexperimentalpmrmemory_resource"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdexperimentalpmrmemory_resource/"
description: "std::experimental::pmr::memory_resource – std::experimental::pmr::memory_resource"
---

<p>std::experimental::pmr::memory_resource &#8211; std::experimental::pmr::memory_resource</p>
<h2>Synopsis</h2>
<p>Defined in header &lt;experimental/memory_resource&gt;<br/>
class memory_resource; (library fundamentals TS)<br/>
The class std::experimental::pmr::memory_resource is an abstract interface to an unbounded set of classes encapsulating memory resources. </p>
<h2>Member functions</h2>
<p>constructor constructs a new memory_resource<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(public member function)</i><br/>
(implicitly declared) </p>
<p>destructor destructs an memory_resource<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(virtual public member function)</i><br/>
<code>[virtual]</code> </p>
<p>operator= Implicitly declared copy assignment operator<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(public member function)</i><br/>
(implicitly declared)</p>
<h2>Public member functions</h2>
<p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;allocates memory<br/>
allocate <i>(public member function)</i><br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;deallocates memory<br/>
deallocate <i>(public member function)</i><br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;compare for equality with another memory_resource<br/>
is_equal <i>(public member function)</i></p>
<h2>Protected member functions</h2>
<p>do_allocate allocates memory<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(virtual protected member function)</i><br/>
<code>[virtual]</code> </p>
<p>do_deallocate deallocates memory<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(virtual protected member function)</i><br/>
<code>[virtual]</code> </p>
<p>do_is_equal compare for equality with another memory_resource<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(virtual protected member function)</i><br/>
<code>[virtual]</code> </p>
<p>Non-member-functions </p>
<p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;compare two memory_resources<br/>
operator== <i>(function)</i><br/>
operator!=</p>
