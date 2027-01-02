---
title: "dh_raku_test(1)"
name: "dh_raku_test"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_raku_test/"
description: "dh_raku_test – automatically test perl 6 module packages"
---

<p>dh_raku_test -- automatically test perl 6 module packages</p> <h2>SYNOPSIS</h2>
<pre><code>dh_raku_test</code></pre><h2>DESCRIPTION</h2>
<p>This script calls &quot;prove --exec raku -Ilib&quot; to test a Raku module package. It only does so if three conditions are met:</p>
<ul> <li>A 't' directory exists</li> <li>The debhelper build option 'nocheck' is not set</li>
</ul> <h3>HOME directory</h3>
<p>Before launching tests, the &quot;HOME&quot; directory is set to &quot;debian/tmp/home&quot;. This directory is cleaned up after the tests are done.</p> <h3>Breaking build dependency loop</h3>
<p>This script use to call c&lt;prove6&gt; but it caused a lot of problems because of dependency loop. Now only Perl's prove is used.</p> <h2>SEE ALSO</h2>
<p>dh_raku_maintscript(1), dh_raku_depsfile(1), <a href="/docs/linux/man/7-debhelper/">debhelper</a>(7), <a href="/docs/linux/man/1-dh/">dh</a>(1), Prove</p>
