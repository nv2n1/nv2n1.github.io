---
title: "Test::Builder::Tester::Color(3)"
name: "test-builder-tester-color"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-builder-tester-color/"
description: "Test::Builder::Tester::Color – turn on colour in Test::Builder::Tester"
---

<p>Test::Builder::Tester::Color – turn on colour in Test::Builder::Tester</p> <h2>SYNOPSIS</h2>
<pre><code>   When running a test script
     perl -MTest::Builder::Tester::Color test.t</code></pre><h2>DESCRIPTION</h2>
<p>Importing this module causes the subroutine color in Test::Builder::Tester to be called with a true value causing colour highlighting to be turned on in debug output.</p>
<p>The sole purpose of this module is to enable colour highlighting from the command line.</p> <h2>AUTHOR</h2>
<p>Copyright Mark Fowler &lt;mark@twoshortplanks.com&gt; 2002.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>BUGS</h2>
<p>This module will have no effect unless Term::ANSIColor is installed.</p> <h2>SEE ALSO</h2>
<p>Test::Builder::Tester, Term::ANSIColor</p>
