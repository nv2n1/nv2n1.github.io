---
title: "zt_test_suite_func(3)"
name: "zt_test_suite_func"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zt_test_suite_func/"
description: "zt_test_suite_func – type of pointer to a test suite function"
---

<p><code>zt_test_suite_func</code> – type of pointer to a test suite function</p> <h2>SYNOPSIS</h2>
<pre><code>typedef void
(*zt_test_suite_func)(zt_visitor);</code></pre><h2>DESCRIPTION</h2>
<p><code>zt_test_suite_func</code> is a pointer to a function implementing a test suite, which groups any number of test cases and other test suites.</p>
<p>A single test suite, passed as an argument to <code>zt_main</code>(), is used to enumerate and discover all the tests in a given test program.</p> <h2>IMPLEMENTATION NOTES</h2>
<p>The <code>zt_visitor</code> argument is used to implement the test case and test suite enumeration system.</p> <h2>SEE ALSO</h2>
<p>zt_main(3), zt_visitor(3)</p> <h2>HISTORY</h2>
<p><code>zt_test_suite_func</code> first appeared in libzt 0.1</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
