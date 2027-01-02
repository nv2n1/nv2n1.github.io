---
title: "zt_test(3)"
name: "zt_test"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zt_test/"
description: "zt_test, zt_t – private representation of test state"
---

<p><code>zt_test</code>, <code>zt_t</code> – private representation of test state</p> <h2>SYNOPSIS</h2>
<pre><code>struct zt_test
typedef struct zt_test *zt_t</code></pre><h2>DESCRIPTION</h2>
<p><code>zt_test</code> is an opaque type that holds test state during execution. The test type is passed as an argument to each test function. It is further passed to both <code>zt_check</code>() and <code>zt_assert</code>() functions, to alter test state.</p>
<p><code>zt_t</code> is is a typedef that cuts the test case boilerplate size.</p>
<p>Internally <code>zt_test</code> stores the outcome of the test as well as data required for non-local exit, necessary when <code>zt_assert</code>() fails.</p> <h2>HISTORY</h2>
<p><code>zt_test</code> first appeared in libzt 0.1, <code>zt_t</code> first appeared in libzt 0.2.</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
