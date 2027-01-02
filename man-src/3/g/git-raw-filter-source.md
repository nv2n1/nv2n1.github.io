---
title: "Git::Raw::Filter::Source(3)"
name: "git-raw-filter-source"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-filter-source/"
description: "Git::Raw::Filter::Source – Git filter source class"
---

<p>Git::Raw::Filter::Source – Git filter source class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A &quot;Git::Raw::Filter::Source&quot; represents a Git filter source.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>id( )</h3>
<p>Retrieve the id of the filter source as a string.</p> <h3>path( )</h3>
<p>Retrieve the path that the filter source data is coming from.</p> <h3>file_mode( )</h3>
<p>Retrieve the file mode of the source file, as an integer. If the mode is unknown, this will return 0.</p> <h3>mode( )</h3>
<p>Retrieve the mode to be applied. Possible values include:</p>
<ul> <li>&quot;to_worktree&quot; <p>The file is being exported from the Git object database to the working directory.</p> </li> <li>&quot;to_odb&quot; <p>The file is being import from the working directory to the Git object database.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2014 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
