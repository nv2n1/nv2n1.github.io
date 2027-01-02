---
title: "zt_test_case_func(3)"
name: "zt_test_case_func"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zt_test_case_func/"
description: "zt_test_case_func – type of pointer to a test case function"
---

<p><code>zt_test_case_func</code> – type of pointer to a test case function</p> <h2>SYNOPSIS</h2>
<pre><code>typedef void
(*zt_test_case_func)(zt_t);</code></pre><h2>DESCRIPTION</h2>
<p><code>zt_test_case_func</code> is a pointer to a function implementing a single test case.</p> <h2>IMPLEMENTATION NOTES</h2>
<p>The <code>zt_test</code> pointer (aka <code>zt_t</code>) argument is meant to be passed to <code>zt_check</code>() and <code>zt_assert</code>() to alter the outcome of the test.</p> <h2>SEE ALSO</h2>
<p>zt_test(3), zt_visit_test_case(3), zt_visit_test_suite(3)</p> <h2>HISTORY</h2>
<p><code>zt_test_case_func</code> first appeared in libzt 0.1</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
