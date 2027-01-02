---
title: "Test::Moose::More::Utils(3)"
name: "test-moose-more-utils"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-moose-more-utils/"
description: "Test::Moose::More::Utils – Various utility functions for TMM (and maybe others!)"
---

<p>Test::Moose::More::Utils – Various utility functions for TMM (and maybe others!)</p> <h2>VERSION</h2>
<p>This document describes version 0.050 of Test::Moose::More::Utils - released September 20, 2017 as part of Test-Moose-More.</p> <h2>FUNCTIONS</h2> <h3>get_mop_metaclass_for $mop =&gt; $meta</h3>
<p>Given a MOP name (e.g. attribute), rummage through $meta (a metaclass) to reveal the MOP's metaclass.</p>
<p>e.g.</p>

<pre>    get_metaclass_for attribute =&gt; __PACKAGE__-&gt;meta;
</pre> <h3>known_sugar</h3>
<p>Returns a list of all the known standard Moose sugar (has, extends, etc).</p> <h2>SEE ALSO</h2>
<p>Please see those modules/websites for more information related to this module.</p>
<ul> <li>Test::Moose::More</li> <li> <br/> -- for much of the &quot;find the metaclass for X mop&quot; code</li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/RsrchBoy/Test-Moose-More/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Chris Weyl &lt;cweyl@alumni.drew.edu&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017, 2016, 2015, 2014, 2013, 2012 by Chris Weyl.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 101:</dt> 
<dd>Nested L&lt;&gt; are illegal. Pretending inner one is X&lt;...&gt; so can continue looking for other errors. <p>Nested L&lt;&gt; are illegal. Pretending inner one is X&lt;...&gt; so can continue looking for other errors.</p> </dd>
</dl>
