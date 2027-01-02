---
title: "Test::Prereq::Build(3)"
name: "test-prereq-build"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-prereq-build/"
description: "Test::Prereq::Build – test prerequisites in Module::Build scripts"
---

<p>Test::Prereq::Build – test prerequisites in Module::Build scripts</p> <h2>SYNOPSIS</h2>
<pre><code>   use Test::Prereq::Build;
   prereq_ok();</code></pre><h2>METHODS</h2>
<p>If you have problems, send me your <i>Build.PL</i>.</p>
<p>This module overrides methods in &quot;Test::Prereq&quot; to make it work with &quot;Module::Build&quot;.</p>
<p>This module does not have any public methods. See Test::Prereq.</p>
<p>To make everything work out with &quot;Module::Build&quot;, this module overrides some methods to do nothing.</p>
<dl> 
<dt>create_build_script</dt> 
 
<dt>add_build_element</dt> 
 
<dt>args</dt> 
 
<dt>notes</dt> 

</dl> <h2>AUTHOR</h2>
<p>brian d foy, &quot;&lt;briandfoy@pobox.com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2002-2025, brian d foy &lt;briandfoy@pobox.com&gt;. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
