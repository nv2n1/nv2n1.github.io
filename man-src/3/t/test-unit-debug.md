---
title: "Test::Unit::Debug(3)"
name: "test-unit-debug"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-unit-debug/"
description: "Test::Unit::Debug – framework debugging control"
---

<p>Test::Unit::Debug – framework debugging control</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyRunner;
    use Test::Unit::Debug qw(debug_to_file debug_pkg);
    debug_to_file('foo.log');
    debug_pkg('Test::Unit::TestCase');</code></pre><h2>ROUTINES</h2> <h3>debug_to_file($file)</h3>
<p>Switch debugging to $file.</p> <h3><b>debug_to_stderr()</b></h3>
<p>Switch debugging to STDERR (this is the default).</p> <h3>debug_pkg($pkg)</h3>
<p>Enable debugging in package $pkg.</p> <h3>debug_pkgs(@pkgs)</h3>
<p>Enable debugging in the packages @pkgs.</p> <h3>debug_pkg($pkg)</h3>
<p>Enable debugging in package $pkg.</p> <h3>debug_pkgs(@pkgs)</h3>
<p>Disable debugging in the packages @pkgs.</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2000-2002, 2005 the PerlUnit Development Team (see Test::Unit or the <i>AUTHORS</i> file included in this distribution).</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Test::Unit</p>
