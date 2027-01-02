---
title: "shindont(1)"
name: "shindont"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shindont/"
description: "shindont – simple depth first ruby testing"
---

<p>shindont – simple depth first ruby testing</p> <h2>SYNOPSIS</h2>
<p>shindont [&lt;something_tests.rb&gt;]</p><p>shindont [&lt;some_test_directory&gt;]</p><p>shindont [&lt;some_test_directory&gt;] [+&lt;tag&gt;] [-&lt;tag&gt;]</p><h2>DESCRIPTION</h2>
<p><b>shindont</b> runs tests non interactively. You can use it where speed matters (i.e. continuous integration). shindo with (n)o (t)race and much quieter output.</p>
<p>See /usr/share/doc/ruby-shindo/ for more details.</p> <h2>OPTIONS</h2>
<p>+&lt;tag&gt;	run just tests with the given tag -&lt;tag&gt;	run just tests without the given tag</p> <h2>EXAMPLE</h2>
<p>$ shindont &lt;some_test_directory&gt; +&lt;foo&gt;</p>
<p>$ shindont &lt;some_test_directory&gt; -&lt;bar&gt;</p>
<p>$ shindont &lt;some_test_directory&gt; +&lt;foo&gt; -&lt;bar&gt;</p> <h2>AUTHOR</h2>
<p>Copyright 2009 geemus (Wesley Beary) - http://github.com/geemus</p>
<p>This manual page is written by Praveen Arimbrathodiyl &lt;praveen@debian.org&gt; for Debian GNU System (GNU/Linux, GNU/kFreeBSD, GNU/Hurd).</p>
