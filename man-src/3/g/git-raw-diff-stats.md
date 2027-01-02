---
title: "Git::Raw::Diff::Stats(3)"
name: "git-raw-diff-stats"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-diff-stats/"
description: "Git::Raw::Diff::Stats – Git diff statistics class"
---

<p>Git::Raw::Diff::Stats – Git diff statistics class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Diff::Stats represents diff statistics.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>deletions( )</h3>
<p>Total number of deletions in the diff.</p> <h3>insertions( )</h3>
<p>Total number of insertions in the diff.</p> <h3>files_changed( )</h3>
<p>Total number of files changed in the diff.</p> <h3>buffer( [\%options] )</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;flags&quot; <p>Flags for generating the diff stats buffer. Valid values include:</p> </dd>
</dl> <ul> <li>&quot;full&quot; <p>Full statistics similar to core git's &quot;--stat&quot;.</p> </li> <li>&quot;short&quot; <p>Short statistics similar to core git's &quot;--shortstat&quot;.</p> </li> <li>&quot;number&quot; <p>Number statistics similar to core git's &quot;--numstat&quot;.</p> </li> <li>&quot;summary&quot; <p>Include extended header information such as creations, renames and mode changes.</p> </li>
</ul>  <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2014 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
