---
title: "libzt(3)"
name: "libzt"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libzt/"
description: "libzt – Library for unit testing C"
---

<p><code>libzt</code> – Library for unit testing C</p> <h2>LIBRARY</h2>
<p>Library for unit testing C (-lzt)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zt.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>libzt</code> library offers routines for writing C unit tests. It is focusing on simplicity, robustness and correctness, offering facilities for:</p>
<ul> <li>Defining test suites and test cases.</li> <li>Asserting relations between booleans, integers, strings and characters. Asserting properties of booleans and pointers.</li> <li>Creating command line interface that allows enumerating and invoking tests. The output of test programs integrates well with <i>make</i>.</li>
</ul>
<p>The library code is portable between a wide range of C compilers and operating systems. All library code is covered by a self-test test suite. The library never allocates memory or uses the file system which makes it suitable for working on embedded targets.</p> <h2>EXAMPLES</h2>
<p>The following fragment demonstrates a simple test program, comprised of a single test suite with a single test case checking the relations between two integers.</p> <pre>#include &lt;zt.h&gt;

static void test_math(zt_t t)
{
    zt_check(t, ZT_CMP_INT(2 + 2, ==, 4));
}

static void test_suite(zt_visitor v)
{
    ZT_VISIT_TEST_CASE(v, test_math);
}

int main(int argc, char** argv, char** envp)
{
    return zt_main(argc, argv, envp, test_suite);
}</pre> <h2>SEE ALSO</h2>
<p>zt_main(3), ZT_VISIT_TEST_CASE(3), ZT_VISIT_TEST_SUITE(3), zt_check(3), ZT_CMP_INT(3)</p> <h2>HISTORY</h2>
<p><code>libzt</code> version 0.1 was first released in 2020</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
