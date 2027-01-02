---
title: "shindo(1)"
name: "shindo"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shindo/"
description: "shindo – simple depth first ruby testing"
---

<p>shindo – simple depth first ruby testing</p> <h2>SYNOPSIS</h2>
<p>shindo [&lt;something_tests.rb&gt;]</p><p>shindo [&lt;some_test_directory&gt;]</p><p>shindo [&lt;some_test_directory&gt;] [+&lt;tag&gt;] [-&lt;tag&gt;]</p><h2>DESCRIPTION</h2>
<p><b>shindo</b> runs tests, optionally with tags support. When tests fail you'll get lots of options to help you debug the problem, just enter '?' at the prompt to see your options.</p>
<p>See /usr/share/doc/ruby-shindo/ for more details.</p> <h2>OPTIONS</h2>
<p>+&lt;tag&gt;	run just tests with the given tag -&lt;tag&gt;	run just tests without the given tag</p> <h2>EXAMPLE</h2>
<p>$ shindo &lt;some_test_directory&gt; +&lt;foo&gt;</p>
<p>$ shindo &lt;some_test_directory&gt; -&lt;bar&gt;</p>
<p>$ shindo &lt;some_test_directory&gt; +&lt;foo&gt; -&lt;bar&gt;</p> <h2>AUTHOR</h2>
<p>Copyright 2009 geemus (Wesley Beary) - http://github.com/geemus</p>
<p>This manual page is written by Praveen Arimbrathodiyl &lt;praveen@debian.org&gt; for Debian GNU System (GNU/Linux, GNU/kFreeBSD, GNU/Hurd).</p>
