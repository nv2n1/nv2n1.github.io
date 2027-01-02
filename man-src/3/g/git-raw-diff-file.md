---
title: "Git::Raw::Diff::File(3)"
name: "git-raw-diff-file"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-diff-file/"
description: "Git::Raw::Diff::File – Git diff file class"
---

<p>Git::Raw::Diff::File – Git diff file class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Diff::File represents one side of a diff delta.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>id( )</h3>
<p>Retrieve the id of the diff file as a string.</p> <h3>path( )</h3>
<p>Retrieve the path of the diff file.</p> <h3>size( )</h3>
<p>Retrieve the size of the diff file.</p> <h3>flags( )</h3>
<p>Retrieve the flags associated with the delta. Returns an array reference with zero or more of the following:</p>
<ul> <li>&quot;binary&quot; <p>Files treated as binary data.</p> </li> <li>&quot;valid_id&quot; <p>&quot;id&quot; value is known correct.</p> </li>
</ul> <h3>mode( )</h3>
<p>Retrieve the diff file mode. Returns one of the following:</p>
<ul> <li>&quot;unreadable&quot;</li> <li>&quot;tree&quot;</li> <li>&quot;blob&quot;</li> <li>&quot;blob_executable&quot;</li> <li>&quot;link&quot;</li> <li>&quot;commit&quot;</li>
</ul> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2014 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
