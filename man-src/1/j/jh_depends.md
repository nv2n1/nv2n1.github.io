---
title: "jh_depends(1)"
name: "jh_depends"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jh_depends/"
description: "Javahelper – Part of the Java Helper packaging tools Refer to the tutorials in /usr/share/doc/javahelper for more detail"
---

<p>Javahelper – Part of the Java Helper packaging tools Refer to the tutorials in /usr/share/doc/javahelper for more detail</p> <h2>SYNOPSIS</h2>
<pre><code>jh_depends [options]</code></pre><h2>OPTIONS</h2>
<p><b>-h</b> <b>--help</b>: show this text</p>
<p><b>-V</b> <b>--version</b>: print the version</p>
<p><b>-p</b>&lt;package&gt; <b>--package=</b>&lt;package&gt;: package to act on (default=all)</p>
<p><b>-P</b>&lt;packagedir&gt; <b>--tmpdir=</b>&lt;package&gt;: package directory (default=$CWD/debian/package)</p>
<p><b>-v</b> <b>--verbose</b>: show more information while running</p>
<p><b>-i</b> <b>--indep</b>: work on all indep packages</p>
<p><b>-a</b> <b>--arch</b>: work on all arch-specific packages</p>
<p><b>-n</b> <b>--no-act</b>: don't actually do anything, just print the results</p>
<p><b>-j[</b>&lt;jvm&gt;] <b>--jvm[=</b>&lt;jvm&gt;]: Options are: default, headless, open, open6, open7, open8, open9, open10 or open11. May be a space-separated list</p>
<p><b>-X[</b>&lt;package&gt;] <b>--exclude[=</b>&lt;package&gt;]: Don't include this package in depends</p>
