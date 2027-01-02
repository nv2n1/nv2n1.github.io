---
title: "zt_visit_test_case(3)"
name: "zt_visit_test_case"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zt_visit_test_case/"
description: "zt_visit_test_case, ZT_VISIT_TEST_CASE, zt_visit_test_suite, ZT_VISIT_TEST_SUITE – discover test cases and their structure"
---

<p><code>zt_visit_test_case</code>, <code>ZT_VISIT_TEST_CASE</code>, <code>zt_visit_test_suite</code>, <code>ZT_VISIT_TEST_SUITE</code> – discover test cases and their structure</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zt.h&gt;
void
zt_visit_test_case(zt_visitor v, zt_test_case_func func, const char *name);
#define ZT_VISIT_TEST_CASE(v, tcase) zt_visit_test_case(v, tcase, #tcase)
void
zt_visit_test_case(zt_visitor v, zt_test_suite_func func, const char *name);
#define ZT_VISIT_TEST_SUITE(v, tsuite) zt_visit_test_suite(v, tsuite, #tsuite)</code></pre><h2>DESCRIPTION</h2>
<p><code>zt_visit_test_case</code>() and <code>zt_visit_test_suite</code>(), or more usually - under their macro from <code>ZT_VISIT_TEST_CASE</code>() and <code>ZT_VISIT_TEST_SUITE</code>(), are used to implement discovery for test suites and test cases. Test suites are represented as functions that visit other test suites and test cases. Test cases are represented as functions that execute actual test code.</p>
<p>The macros are provided as convenience to avoid having to invent names.</p>
<p>Typically the main test suite is passed as an argument to <code>zt_main</code>() which handles the rest of the discovery, and if necessary, execution.</p> <h2>RETURN VALUES</h2>
<p>Visit functions do not return any value.</p> <h2>EXAMPLES</h2>
<p>The following example shows how to create a test suite with two test cases. A suite can contain any number of nested suites and test cases.</p> <pre>#include &lt;zt.h&gt;

static void test_foo(zt_t t) {
    printf(&quot;foo invoked\n&quot;);
}

static void suite_inner(zt_visitor v) {
    ZT_VISIT_TEST_CASE(v, test_foo);
}

static void test_bar(zt_t t) {
    printf(&quot;bar invoked\n&quot;);
}

static void main_suite(zt_visitor v) {
    ZT_VISIT_TEST_SUITE(v, suite_inner);
    ZT_VISIT_TEST_CASE(v, test_bar);
}

int main(int argc, char** argv, char** envp) {
    return zt_main(argc, argv, envp, main_suite);
}</pre> <h2>SEE ALSO</h2>
<p>zt_main(3), zt_test_suite_func(3), zt_test_case_func(3),</p> <h2>HISTORY</h2>
<p>The <code>zt_visit_test_case</code>() and the <code>zt_visit_test_suite</code>() functions, as well as the corresponding macros, first appeared in libzt 0.1</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
