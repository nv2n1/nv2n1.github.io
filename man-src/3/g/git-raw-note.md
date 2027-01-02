---
title: "Git::Raw::Note(3)"
name: "git-raw-note"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-note/"
description: "Git::Raw::Note – Git note class"
---

<p>Git::Raw::Note – Git note class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Note represents a git note.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>create( $repo, $commitish, $content, [$refname, $force] )</h3>
<p>Add a note for an object. $refname is the canonical name of the note reference to use (defaults to &quot;refs/notes/commits&quot;). Returns a Git::Raw::Note object.</p> <h3>read( $repo, $commitish, [$refname] )</h3>
<p>Read the note for $commitish. Returns a Git::Raw::Note object if a note is associated with $commitish, otherwise &quot;undef&quot;.</p> <h3>remove( $repo, $commitish, [$refname] )</h3>
<p>Remove the note from $commitish.</p> <h3>id( )</h3>
<p>Retrieve the note's id as a string.</p> <h3>message( )</h3>
<p>Retrieve the note's message.</p> <h3>author( )</h3>
<p>Retrieve the Git::Raw::Signature representing the author of the note.</p> <h3>committer( )</h3>
<p>Retrieve the Git::Raw::Signature representing the committer.</p> <h3>default_ref( $repo )</h3>
<p>Get the default notes reference for the repository. Returns a Git::Raw::Reference object if the reference exists otherwise &quot;undef&quot;.</p> <h2>AUTHOR</h2>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2014 Jacques Germishuys.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
