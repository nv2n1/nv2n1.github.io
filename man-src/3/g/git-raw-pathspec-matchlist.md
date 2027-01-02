---
title: "Git::Raw::PathSpec::MatchList(3)"
name: "git-raw-pathspec-matchlist"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-pathspec-matchlist/"
description: "Git::Raw::PathSpec::MatchList – Git pathspec matchlist class"
---

<p>Git::Raw::PathSpec::MatchList – Git pathspec matchlist class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::PathSpec::MatchList represents a Git pathspec list of matches.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>count( )</h3>
<p>Retrieve the number of successful match entries.</p> <h3>entries( )</h3>
<p>Retrieve the successful match entries. Returns a list of strings.</p> <h3>failed_count( )</h3>
<p>Retrieve the number of failed entries.</p> <h3>failed_entries( )</h3>
<p>Retrieve the failed entries. Returns a list of strings.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
