---
title: "Git::Raw::Diff::Delta(3)"
name: "git-raw-diff-delta"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-diff-delta/"
description: "Git::Raw::Diff::Delta – Git diff delta class"
---

<p>Git::Raw::Diff::Delta – Git diff delta class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Diff::Delta represents a delta in the diff between two entities.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>status( )</h3>
<p>Retrieve the status of the delta. Returns one of the following:</p>
<ul> <li>&quot;unmodified&quot; <p>No changes.</p> </li> <li>&quot;added&quot; <p>The entry does not exist in the old version.</p> </li> <li>&quot;deleted&quot; <p>The entry does not exist in the new version.</p> </li> <li>&quot;modified&quot; <p>The entry content changed between the old and new versions.</p> </li> <li>&quot;renamed&quot; <p>The entry was renamed between the old and new versions.</p> </li> <li>&quot;copied&quot; <p>The entry was copied from another old entry.</p> </li> <li>&quot;ignored&quot; <p>The entry is an ignored item in the working directory.</p> </li> <li>&quot;untracked&quot; <p>The entry is an untracked item in the working directory.</p> </li> <li>&quot;type_change&quot; <p>The type of the entry changed between the old and new versions.</p> </li> <li>&quot;unreadable&quot; <p>The entry is unreadable.</p> </li> <li>&quot;conflicted&quot; <p>The entry represents a conflict.</p> </li>
</ul> <h3>flags( )</h3>
<p>Retrieve the flags associated with the delta. Returns an array reference with zero or more of the following:</p>
<ul> <li>&quot;binary&quot; <p>Files treated as binary data.</p> </li> <li>&quot;valid_id&quot; <p>&quot;id&quot; value is known correct.</p> </li>
</ul> <h3>similarity( )</h3>
<p>Retrieve the similarity score between 0 and 100 between &quot;old_file&quot; and &quot;new_file&quot;.</p> <h3>file_count( )</h3>
<p>Retrieve the number of files in the delta.</p> <h3>old_file( )</h3>
<p>The &quot;old_file&quot; represents the &quot;from&quot; side of the diff. Returns a Git::Raw::Diff::File object.</p> <h3>new_file( )</h3>
<p>The &quot;new_file&quot; represents to &quot;to&quot; side of the diff. Returns a Git::Raw::Diff::File object.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2014 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
