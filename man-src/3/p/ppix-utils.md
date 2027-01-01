---
title: "PPIx::Utils(3)"
name: "ppix-utils"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-utils/"
description: "PPIx::Utils – Utility functions for PPI"
---

<p>PPIx::Utils – Utility functions for PPI</p> <h2>SYNOPSIS</h2>
<pre><code>    use PPIx::Utils qw(:classification :language :traversal);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;PPIx::Utils&quot; is a collection of utility functions for working with PPI documents. The functions are organized into submodules, and may be imported from the appropriate submodule or via this module.</p>
<p>These functions were originally from Perl::Critic::Utils and related modules, and have been split off to this distribution for use outside of Perl::Critic.</p> <h2>MODULES</h2>
<p>The import tag &quot;:all&quot; will import the functions from all modules listed below.</p> <h3>PPIx::Utils::Classification</h3>
<p>Functions related to classification of PPI elements. All functions from this module can be imported with the import tag &quot;:classification&quot;.</p> <h3>PPIx::Utils::Language</h3>
<p>Functions related to the Perl language. All functions from this module can be imported with the import tag &quot;:language&quot;.</p> <h3>PPIx::Utils::Traversal</h3>
<p>Functions related to traversal of PPI documents. All functions from this module can be imported with the import tag &quot;:traversal&quot;.</p> <h2>BUGS</h2>
<p>Report any issues on the public bugtracker.</p> <h2>AUTHOR</h2>
<p>Dan Book &lt;dbook@cpan.org&gt;</p>
<p>Code originally from Perl::Critic::Utils by Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;, Perl::Critic::Utils::PPI + Perl::Critic::Utils::Perl + PPIx::Utilities::Node by Elliot Shank &lt;perl@galumph.com&gt;, and PPIx::Utilities::Statement by Thomas R. Wyant, III &lt;wyant@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2005-2011 Imaginative Software Systems, 2007-2011 Elliot Shank, 2009-2010 Thomas R. Wyant, III, 2017 Dan Book.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>SEE ALSO</h2>
<p>PPI, Perl::Critic::Utils, PPIx::Utilities</p>
