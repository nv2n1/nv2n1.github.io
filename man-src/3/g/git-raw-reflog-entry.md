---
title: "Git::Raw::Reflog::Entry(3)"
name: "git-raw-reflog-entry"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-reflog-entry/"
description: "Git::Raw::Reflog::Entry – Git reflog entry class"
---

<p>Git::Raw::Reflog::Entry – Git reflog entry class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Reflog::Entry represents an entry in a Git reflog.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>new_id( )</h3>
<p>Retrieve the new id for the entry.</p> <h3>old_id( )</h3>
<p>Retrieve the old id for the entry.</p> <h3>committer( )</h3>
<p>The committer of the entry, a Git::Raw::Signature object.</p> <h3>message( )</h3>
<p>The message for the entry.</p> <h2>AUTHOR</h2>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2014 Jacques Germishuys.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
