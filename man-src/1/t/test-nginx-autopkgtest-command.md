---
title: "test-nginx-autopkgtest-command(1)"
name: "test-nginx-autopkgtest-command"
section: "1"
letter: "t"
url: "/docs/linux/man/1-test-nginx-autopkgtest-command/"
description: "test-nginx-autopkgtest-command – run Test::Nginx tests under autopkgtest"
---

<p>test-nginx-autopkgtest-command – run Test::Nginx tests under autopkgtest</p>
 <h2>SYNOPSIS</h2>
<pre><code>test-nginx-autopkgtest-command [prove-arguments...]</code></pre><h2>DESCRIPTION</h2>
<p><b>test-nginx-autopkgtest-command</b> configures Test::Nginx to use the system nginx installation and runs the package's tests.</p>
<p>If command-line arguments are given, they are passed to <b><a href="/docs/linux/man/1-prove/">prove</a></b>(1).</p>
<p>If <i>debian/tests/test-nginx-prepare</i> exists and is executable, it is run before the test suite.</p>
<p>When invoked without arguments, the command runs all <i>.t</i> files below <i>t/</i>, except those listed in <i>debian/tests/test-nginx-failures</i>.</p>
<p>Tests listed in <i>debian/tests/test-nginx-failures</i> are then run separately and are expected to fail.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-prove/">prove</a></b>(1), <b><a href="/docs/linux/man/8-nginx/">nginx</a></b>(8)</p>
