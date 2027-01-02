---
title: "Git::Raw::Filter::List(3)"
name: "git-raw-filter-list"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-filter-list/"
description: "Git::Raw::Filter::List – Git filter list class"
---

<p>Git::Raw::Filter::List – Git filter list class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A &quot;Git::Raw::Filter::List&quot; represents a Git filter list.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>load( $repo, $path, $mode )</h3>
<p>Load the filter list for a given $path. See &quot;Git::Raw::Filter::Source-&gt;mode()&quot; for possible value of $mode.</p> <h3>apply_to_blob( $blob )</h3>
<p>Apply the filter list to $blob. Returns a string containing the filtered content.</p> <h3>apply_to_data( $data )</h3>
<p>Apply the filter list to $data. Returns a string containing the filtered content.</p> <h3>apply_to_file( $path )</h3>
<p>Apply the filter list to the file specified by $path. Returns a string containing the filtered content.</p> <h2>AUTHOR</h2>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2014 Jacques Germishuys.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
