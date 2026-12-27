---
title: "Test::Tester::Capture(3)"
name: "test-tester-capture"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-tester-capture/"
description: "Test::Tester::Capture – Help testing test modules built with Test::Builder"
---

<p>Test::Tester::Capture – Help testing test modules built with Test::Builder</p> <h2>DESCRIPTION</h2>
<p>This is a subclass of Test::Builder that overrides many of the methods so that they don't output anything. It also keeps track of its own set of test results so that you can use Test::Builder based modules to perform tests on other Test::Builder based modules.</p> <h2>AUTHOR</h2>
<p>Most of the code here was lifted straight from Test::Builder and then had chunks removed by Fergal Daly &lt;fergal@esatclear.ie&gt;.</p> <h2>LICENSE</h2>
<p>Under the same license as Perl itself</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
