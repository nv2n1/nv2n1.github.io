---
title: "Git::Raw::Blame::Hunk(3)"
name: "git-raw-blame-hunk"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-blame-hunk/"
description: "Git::Raw::Blame::Hunk – Git blame hunk class"
---

<p>Git::Raw::Blame::Hunk – Git blame hunk class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Blame::Hunk represents a hunk in the blame information of a file.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>lines_in_hunk( )</h3>
<p>Retrieve the number of lines in the hunk.</p> <h3>final_commit_id( )</h3>
<p>Retrieve the id of the commit where this line was last changed as a string.</p> <h3>final_start_line_number( )</h3>
<p>Retrieve the 1-based line number where this hunk begins in the final version of the file.</p> <h3>orig_commit_id( )</h3>
<p>Retrieve the id of the commit where this hunk was found. This will usually be the same as &quot;final_commit_id&quot;.</p> <h3>orig_start_line_number( )</h3>
<p>Retrieve the 1-based line number where this hunk begins in the file named by &quot;orig_path&quot; in the commit specified by &quot;orig_commit_id&quot;.</p> <h3>orig_path( )</h3>
<p>Retrieve the path to the file where this hunk originated.</p> <h3>boundary( )</h3>
<p>If the hunk has been tracked to a boundary commit.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2014 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
