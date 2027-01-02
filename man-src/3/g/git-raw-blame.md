---
title: "Git::Raw::Blame(3)"
name: "git-raw-blame"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-blame/"
description: "Git::Raw::Blame – Git blame class"
---

<p>Git::Raw::Blame – Git blame class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Blame represents the blame information for a file.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>hunk_count( )</h3>
<p>Retrieve the number of hunks that exist in the blame structure.</p> <h3>hunks( [$index] )</h3>
<p>Returns a list of Git::Raw::Blame::Hunk objects. If $index is specified only the hunk at the specified index will be returned.</p> <h3>buffer( $buffer )</h3>
<p>Retrieve a new Git::Raw::Blame object, created from this reference &lt;Git:Raw::Blame&gt; object and $buffer, a file that has been modified in memory.</p> <h3>line( $line_no )</h3>
<p>Retrieve the Git::Raw::Blame::Hunk that relates to the given line number in the newest commit.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2014 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
