---
title: "Git::Raw::Index::Conflict(3)"
name: "git-raw-index-conflict"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-index-conflict/"
description: "Git::Raw::Index::Conflict – Git index conflict class"
---

<p>Git::Raw::Index::Conflict – Git index conflict class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Index::Conflict represents a conflict in a Git repository index.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>ours( )</h3>
<p>Retrieve our side of the conflict. Returns a Git::Raw::Index::Entry object, or &quot;undef&quot; if not applicable.</p> <h3>ancestor( )</h3>
<p>Retrieve the ancestor side of the conflict. Returns a Git::Raw::Index::Entry object, or &quot;undef&quot; if not applicable.</p> <h3>theirs( )</h3>
<p>Retrieve their side of the conflict. Returns a Git::Raw::Index::Entry object, or &quot;undef&quot; if not applicable.</p> <h2>AUTHOR</h2>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2014 Jacques Germishuys.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
