---
title: "selinux_file_context_cmp(3)"
name: "selinux_file_context_cmp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selinux_file_context_cmp/"
description: "selinux_file_context_cmp – Compare two SELinux security contexts excluding the 'user' component"
---

<p>selinux_file_context_cmp – Compare two SELinux security contexts excluding the 'user' component</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;</code></pre><p>int selinux_file_context_cmp(const char *a,</p><pre><code>const char *b);</code></pre><h2>DESCRIPTION</h2>
<p><b>selinux_file_context_cmp</b>() compares two context strings excluding the user component with <b><a href="/docs/linux/man/3-strcmp/">strcmp</a></b>(3) as shown in the <b>EXAMPLE</b> section.</p>
<p>This is useful as for most object contexts, the user component is not relevant.</p> <h2>RETURN VALUE</h2>
<p>The return values follow the <b><a href="/docs/linux/man/3-strcmp/">strcmp</a></b>(3) function, where:</p>
<p>0 if they are equal.</p>
<p>1 if <i>a</i> is greater than <i>b</i></p>
<p>-1 if <i>a</i> is less than <i>b</i></p> <h2>ERRORS</h2>
<p>None.</p> <h2>NOTES</h2>
<p>The contexts being compared do not specifically need to be file contexts.</p> <h2>EXAMPLE</h2>
<p>If context <i>a</i> is:</p>
<p>user_u:user_r:user_t:s0</p>
<p>and context <i>b</i> is:</p>
<p>root:user_r:user_t:s0</p>
<p>then the actual strings compared are:</p>
<p>:user_r:user_t:s0 and :user_r:user_t:s0</p>
<p>Therefore they will match and <b>selinux_file_context_cmp</b>() will return zero.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
