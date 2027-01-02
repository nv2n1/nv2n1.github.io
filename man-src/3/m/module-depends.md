---
title: "Module::Depends(3)"
name: "module-depends"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-depends/"
description: "Module::Depends – identify the dependencies of a distribution"
---

<p>Module::Depends – identify the dependencies of a distribution</p> <h2>SYNOPSIS</h2>
<pre><code> use Module::Depends;
 my $deps = Module::Depends-&gt;new-&gt;dist_dir( '.' )-&gt;find_modules;
 print "Our dependencies:\n", Dump $deps-&gt;requires;</code></pre><h2>DESCRIPTION</h2>
<p>Module::Depends extracts module dependencies from an unpacked distribution tree.</p>
<p>Module::Depends only evaluates the META.yml shipped with a distribution. This won't be effective until all distributions ship META.yml files, so we suggest you take your life in your hands and look at Module::Depends::Intrusive.</p> <h2>METHODS</h2> <h3>new</h3>
<p>simple constructor</p> <h3>dist_dir</h3>
<p>Path where the distribution has been extracted to.</p> <h3>find_modules</h3>
<p>scan the &quot;dist_dir&quot; to populate &quot;libs&quot;, &quot;requires&quot;, &quot;configure_requires&quot;, &quot;test_requires&quot;, and &quot;build_requires&quot;</p> <h3>libs</h3>
<p>an array reference of lib lines</p> <h3>requires</h3>
<p>A reference to a hash enumerating the prerequisite modules for this distribution.</p> <h3>configure_requires</h3>
<p>A reference to a hash enumerating the prerequisite modules to configure this distribution.</p> <h3>build_requires</h3>
<p>A reference to a hash enumerating the modules needed to build the distribution.</p> <h3>error</h3>
<p>A reason, if any, for failing to get dependencies.</p> <h2>AUTHOR</h2>
<p>Richard Clamp, based on code extracted from the Fotango build system originally by James Duncan and Arthur Bergman.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010, Richard Clamp. Copyright 2004-2008, Fotango.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Module::Depends::Intrusive</p>
