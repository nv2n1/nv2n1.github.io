---

title: "group_member(3)"
name: "group_member"
section: "3"
letter: "g"
url: "/docs/linux/man/3-group_member/"
description: "group_member – test whether a process is in a group"
---

<p>group_member – test whether a process is in a group</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int group_member(gid_t gid);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>group_member():</p><pre><code>    _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>group_member</b>() function tests whether any of the caller's supplementary group IDs (as returned by <b><a href="/docs/linux/man/2-getgroups/">getgroups</a></b>(2)) matches <i>gid</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>group_member</b>() function returns nonzero if any of the caller's supplementary group IDs matches <i>gid</i>, and zero otherwise.</p> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getgid/">getgid</a></b>(2), <b><a href="/docs/linux/man/2-getgroups/">getgroups</a></b>(2), <b><a href="/docs/linux/man/3-getgrouplist/">getgrouplist</a></b>(3), <b><a href="/docs/linux/man/5-group/">group</a></b>(5)</p>
