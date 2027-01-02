---
title: "Module::Install::Contributors(3)"
name: "module-install-contributors"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-contributors/"
description: "Module::Install::Contributors – add an \"x_contributors\" section to your META.yml"
---

<p>Module::Install::Contributors – add an &quot;x_contributors&quot; section to your META.yml</p> <h2>SYNOPSIS</h2>
<p>In your Makefile.PL:</p><pre><code> contributors "Alan Smithee", "Nicolas Bourbaki &lt;nic@math.example.fr&gt;";
 contributors "Spartacus &lt;spartacus@example.it&gt;";</code></pre><h2>DESCRIPTION</h2>
<p>This is a plugin for Module::Install. It adds a &quot;x_contributors&quot; section to your META.yml file. This is an array of strings, which should normally be in &quot;Name &lt;email&gt;&quot; format.</p>
<p>It provides one function to Module::Install-based Makefile.PLs:</p>
<dl> 
<dt>contributors(@names)</dt> 

</dl>
<p>Repeated calls are cumulative. The example in the SYNOPSIS has three contributors, not just Spartacus.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Module-Install-Contributors&gt;.</p> <h2>SEE ALSO</h2>
<p>Pod::Weaver::Section::Contributors, Dist::Zilla::Plugin::ContributorsFromGit.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
