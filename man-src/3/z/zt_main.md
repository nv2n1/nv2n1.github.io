---
title: "zt_main(3)"
name: "zt_main"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zt_main/"
description: "zt_main – command line interface for running tests"
---

<p><code>zt_main</code> – command line interface for running tests</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zt.h&gt;
int
zt_main(int argc, char **argv, char **envp, zt_test_suite_func tsuite);</code></pre><h2>DESCRIPTION</h2>
<p><code>zt_main</code> takes familiar arguments as well as a single test suite function. Depending on command line arguments some or all tests are enumerated and printed or executed.</p> <h2>RETURN VALUES</h2>
<p>When tests are executed the return value is <code>EXIT_SUCCESS</code> or <code>EXIT_FAILURE</code>. If tests are only listed the return value is always <code>EXIT_SUCCESS</code>.</p> <h2>SEE ALSO</h2>
<p>ZT_VISIT_TEST_CASE(3), ZT_VISIT_TEST_SUITE(3)</p> <h2>HISTORY</h2>
<p><code>zt_main</code> first appeared in libzt 0.1</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
