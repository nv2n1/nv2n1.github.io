---
title: "zt_visitor(3)"
name: "zt_visitor"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zt_visitor/"
description: "zt_visitor, zt_visitor_vtab – interface for discovering test suites and test cases"
---

<p><code>zt_visitor</code>, <code>zt_visitor_vtab</code> – interface for discovering test suites and test cases</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zt.h&gt;
typedef struct zt_visitor { ... } zt_visitor;</code></pre><table> <tr> <td><b>Type</b></td> <td><b>Entry</b></td> <td><b>Description</b></td> </tr> <tr> <td><var>void *</var></td> <td>id</td> <td>Object implementing the interface</td> </tr> <tr> <td><var>struct zt_visitor_vtab *</var></td> <td>vtab</td> <td>Table of interface functions</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>zt_visitor</code> is an interface for exploring test suites and test cases. The visitor type is used as an argument to all test suites. Test suites can enumerate test cases and other test suites. It is a part of the implementation and is not expected to be implemented by library users.</p>
<p><code>zt_visitor_vtab</code> is an opaque type comprised of functions that define the interface. The interface is only used internally so the implementation is private.</p> <h2>IMPLEMENTATION NOTES</h2>
<p>Interface values combine an object pointer with a function table pointer and are passed by value.</p>
<p>An interface can use the NULL pointer as an object pointer if there is no need to refer to any data specific to an instance. The function table pointer cannot be null as it defines the unique aspect of the implementation.</p> <h2>SEE ALSO</h2>
<p>zt_visit_test_case(3), zt_visit_test_suite(3)</p> <h2>HISTORY</h2>
<p><code>zt_visitor</code> first appeared in libzt 0.1</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
