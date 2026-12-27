---
title: "ExtUtils::testlib(3)"
name: "extutils-testlib"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-testlib/"
description: "ExtUtils::testlib – add blib/* directories to @INC"
---

<p>ExtUtils::testlib – add blib/* directories to @INC</p> <h2>SYNOPSIS</h2>
<pre><code>  use ExtUtils::testlib;</code></pre><h2>DESCRIPTION</h2>
<p>After an extension has been built and before it is installed it may be desirable to test it bypassing &quot;make test&quot;. By adding</p>

<pre>    use ExtUtils::testlib;
</pre>
<p>to a test program the intermediate directories used by &quot;make&quot; are added to @INC.</p>
