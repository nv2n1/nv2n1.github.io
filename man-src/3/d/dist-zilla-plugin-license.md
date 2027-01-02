---
title: "Dist::Zilla::Plugin::License(3)"
name: "dist-zilla-plugin-license"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-license/"
description: "Dist::Zilla::Plugin::License – output a LICENSE file"
---

<p>Dist::Zilla::Plugin::License – output a LICENSE file</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This plugin adds a <i>LICENSE</i> file containing the full text of the distribution's license, as produced by the &quot;fulltext&quot; method of the dist's Software::License object.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>filename</h3>
<p>This attribute can be used to specify a name other than <i>LICENSE</i> to be used.</p> <h2>SEE ALSO</h2>
<ul> <li>the &quot;license&quot; attribute of the Dist::Zilla object to select the license to use.</li> <li>Dist::Zilla roles: FileGatherer.</li> <li>Other modules: Software::License, Software::License::Artistic_2_0.</li>
</ul> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
