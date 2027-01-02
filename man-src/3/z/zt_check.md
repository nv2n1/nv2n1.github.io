---
title: "zt_check(3)"
name: "zt_check"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zt_check/"
description: "zt_check, zt_assert – verify a test claim"
---

<p><code>zt_check</code>, <code>zt_assert</code> – verify a test claim</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zt.h&gt;
void
zt_check(zt_t t, zt_claim claim);
void
zt_assert(zt_t t, zt_claim claim);</code></pre><h2>DESCRIPTION</h2>
<p>Both <code>zt_check</code>() and <code>zt_assert</code>() verify a claim, encompassing a function with arguments, and is meant to be used inside test functions.</p>
<p>The first argument is a pointer to opaque type encapsulating test outcome. The second argument is usually constructed with a helper macro, such as <code>ZT_CMP_TRUE</code>() or <code>ZT_CMP_FALSE</code>().</p>
<p>If the claim holds then happens and execution continues normally. If the claim does not hold then the test is marked as failed and a diagnostic message is printed to <i>stderr</i>.</p>
<p>The only difference between <code>zt_check</code>() and <code>zt_assert</code>() is that the former allows the test to continue executing while the latter performs a non-local exit from the test function. Note that only the currently executing test function is affected. Other tests cases and test suites will still execute normally.</p>
<p><code>zt_check</code>() should be used when it is safe to execute remainder of the test even if the claim is not true. This approach allows each failure to be accompanied by as much diagnostic output as possible, without causing the test program to crash.</p>
<p><code>zt_assert</code>() should be used when it is not safe or meaningless to execute remainder of the test on failure.</p> <h2>IMPLEMENTATION NOTES</h2>
<p>Non-local exit from <code>zt_assert</code>() is implemented using <code>siglongjump</code>(). One should not depend on neither C++ destructors nor the GCC cleanup function extension for correct resource management.</p> <h2>RETURN VALUES</h2>
<p>Neither function return anything. Failures are remembered inside the opaque <code>zt_test</code> structure passed by pointer (aka <code>zt_t</code>) as the first argument.</p> <h2>EXAMPLES</h2>
<p>A minimal test program that looks up the UNIX user <i>root</i> and measures several properties of the returned record.</p> <pre>#include &lt;sys/types.h&gt;
#include &lt;pwd.h&gt;

#include &lt;zt.h&gt;

static void test_root_user(zt_t t) {
    struct passwd *p = getpwnam(&quot;root&quot;);
    zt_assert(t, ZT_NOT_NULL(p));
    zt_check(t, ZT_CMP_CSTR(p-&gt;pw_name, ==, &quot;root&quot;));
    zt_check(t, ZT_CMP_INT(p-&gt;pw_uid, ==, 0));
    zt_check(t, ZT_CMP_INT(p-&gt;pw_gid, ==, 0));
}

static void test_suite(zt_visitor v) {
    ZT_VISIT_TEST_CASE(v, test_root_user);
}

int main(int argc, char** argv, char** envp) {
    return zt_main(argc, argv, envp, test_suite);
}</pre> <h2>SEE ALSO</h2>
<p>ZT_CMP_BOOL(3), ZT_CMP_CSTR(3), ZT_CMP_INT(3), ZT_CMP_PTR(3), ZT_CMP_UINT(3), ZT_FALSE(3), ZT_NOT_NULL(3), ZT_NULL(3), ZT_TRUE(3)</p> <h2>HISTORY</h2>
<p>The <code>zt_check</code>() and the <code>zt_assert</code>() functions first appeared in libzt 0.1</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
