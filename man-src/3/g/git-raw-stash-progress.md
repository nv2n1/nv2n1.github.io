---
title: "Git::Raw::Stash::Progress(3)"
name: "git-raw-stash-progress"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-stash-progress/"
description: "Git::Raw::Stash::Progress – Git stash progress"
---

<p>Git::Raw::Stash::Progress – Git stash progress</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>Git::Raw::Stash::Progress provides a namespace for stash progress constants.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>CONSTANTS</h2> <h3>NONE</h3>
<p>None.</p> <h3>LOADING_STASH</h3>
<p>Stashed data is being loaded from the object database.</p> <h3>ANALYZE_INDEX</h3>
<p>The stored index is being analyzed.</p> <h3>ANALYZE_MODIFIED</h3>
<p>The modified files are being analyzed.</p> <h3>ANALYZE_UNTRACKED</h3>
<p>The untracked and ignored files are being analyzed.</p> <h3>CHECKOUT_UNTRACKED</h3>
<p>The untracked files are being written to disk.</p> <h3>CHECKOUT_MODIFIED</h3>
<p>The modified files are being written to disk.</p> <h3>DONE</h3>
<p>The stash was successfully applied.</p> <h2>AUTHOR</h2>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2016 Jacques Germishuys.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
