---
title: "Test::Unit::Listener(3)"
name: "test-unit-listener"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-unit-listener/"
description: "Test::Unit::Listener – unit testing framework abstract base class"
---

<p>Test::Unit::Listener – unit testing framework abstract base class</p> <h2>SYNOPSIS</h2>
<pre><code>This class is not intended to be used directly</code></pre><h2>DESCRIPTION</h2>
<p>This class is used by the framework to define the interface of a test listener. It is an abstract base class implemented by the test runners.</p>
<p>Due to the nature of the Perl OO implementation, this class is not really needed, but rather serves as documentation of the interface.</p>
<p>Each of the add_ methods gets two arguments: &quot;test&quot; and &quot;exception&quot;. The test is a Test::Unit::Test and the exception is a Test::Unit::Exception. Typically you want to display &quot;test-&gt;name()&quot; and keep the rest as details.</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2000-2002, 2005 the PerlUnit Development Team (see Test::Unit or the <i>AUTHORS</i> file included in this distribution).</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Test::Unit::Exception</li> <li>Test::Unit::TestRunner</li> <li>Test::Unit::TkTestRunner</li>
</ul>
