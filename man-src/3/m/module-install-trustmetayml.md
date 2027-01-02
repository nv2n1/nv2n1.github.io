---
title: "Module::Install::TrustMetaYml(3)"
name: "module-install-trustmetayml"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-trustmetayml/"
description: "Module::Install::TrustMetaYml – trusts META.yml list of dependencies"
---

<p>Module::Install::TrustMetaYml – trusts META.yml list of dependencies</p> <h2>SYNOPSIS</h2>
<p>In Makefile.PL:</p><pre><code>        trust_meta_yml;</code></pre><h2>DESCRIPTION</h2>
<p>CPAN doesn't trust &quot;META.yml&quot;'s list of dependencies for a module. Instead it expects &quot;Makefile.PL&quot; run on the computer the package is being installed upon to generate its own list of dependencies (called &quot;MYMETA.yml&quot; or &quot;MYMETA.json&quot;).</p>
<p>This module is a Module::Install plugin that generates &quot;MYMETA.yml&quot; by simply passing through the dependencies from &quot;META.yml&quot;.</p>
<p>It does nothing when run from the module author's development copy.</p>
<p>The module defines two functions which are aliases for each other:</p>
<dl> 
<dt>&quot;trust_meta_yml&quot;</dt> 
 
<dt>&quot;trust_meta_yaml&quot;</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Module-Install-TrustMetaYml&gt;.</p> <h2>SEE ALSO</h2>
<p>Module::Install, Module::Package::RDF.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>CREDITS</h2>
<p>Thanks to Chris Williams (BINGOS), Ingy döt Net (INGY) and Florian Ragwitz (FLORA) for explaining the role of &quot;MYMETA.json&quot;, and helping me figure out why mine weren't working.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2011-2012 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
