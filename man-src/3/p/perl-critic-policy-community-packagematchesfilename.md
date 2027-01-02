---
title: "Perl::Critic::Policy::Community::PackageMatchesFilename(3)"
name: "perl-critic-policy-community-packagematchesfilename"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-packagematchesfilename/"
description: "Perl::Critic::Policy::Community::PackageMatchesFilename – Module files should declare a package matching the filename"
---

<p>Perl::Critic::Policy::Community::PackageMatchesFilename – Module files should declare a package matching the filename</p> <h2>DESCRIPTION</h2>
<p>Perl modules are normally loaded by &quot;require&quot; (possibly via &quot;use&quot; or &quot;no&quot;). When given a module name, &quot;require&quot; will translate this into a filename and then load whatever that file contains. The file doesn't need to actually contain a package matching the module name initially given to &quot;require&quot;, but this can be confusing if later operations (including &quot;import&quot; as called by &quot;use&quot;) expect the package to exist. Furthermore, the absence of such a package is usually an indicator of a typo in the package name.</p>

<pre>  ## in file My/Module.pm
  package My::Module;
</pre>
<p>This policy is similar to the core policy Perl::Critic::Policy::Modules::RequireFilenameMatchesPackage, but only requires that one package name within a module file matches the filename.</p> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>
