---
title: "Git::Raw::Reference(3)"
name: "git-raw-reference"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-reference/"
description: "Git::Raw::Reference – Git reference class"
---

<p>Git::Raw::Reference – Git reference class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Reference represents a Git reference.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>annotated_commit( )</h3>
<p>Create a Git::Raw::AnnotatedCommit from the reference.</p> <h3>lookup( $name, $repo )</h3>
<p>Retrieve the reference with name $name in $repo.</p> <h3>create( $name, $repo, $object [, $force, $symbolic] )</h3>
<p>Creates and returns a new reference named $name in $repo pointing to $object. $object can be a Git::Raw::Blob, Git::Raw::Commit, or a Git::Raw::Tree object. If $force is a truthy value, any existing reference is overwritten. If $force is falsy (the default) and a reference named $name already exists, an error is thrown. If $symbolic is a truthy value, then a symbolic reference is created. If $symbolic is falsy (the default), then a direct reference is created. If $symbolic is a truthy value, then $object can be a Git::Raw::Reference or a string.</p> <h3>delete( )</h3>
<p>Delete the reference. The Git::Raw::Reference object must not be accessed afterwards.</p> <h3>name( )</h3>
<p>Retrieve the name of the reference.</p> <h3>shorthand( )</h3>
<p>Get the reference's short name. This will transform the reference name into a &quot;human-readable&quot; version. If no shortname is appropriate, it will return the full name.</p> <h3>type( )</h3>
<p>Retrieve the type of the reference. Can be either &quot;direct&quot; or &quot;symbolic&quot;.</p> <h3>target( [$new_target] )</h3>
<p>Retrieve the target of the reference. If the $new_target parameter of type Git::Raw::Reference is passed, the reference will be changed to point to it.</p>
<p>Note that updating the target will invalidate all existing handles to the reference.</p>
<p>This function returns either an object (Git::Raw::Blob, Git::Raw::Commit, Git::Raw::Tag or Git::Raw::Tree) for direct references, or another reference for symbolic references.</p> <h3>peel( $type )</h3>
<p>Recursively peel the reference until an object of the specified $type is found. Valid values for $type include: &quot;commit&quot;, &quot;tree&quot; or &quot;tag&quot;.</p> <h3>reflog( )</h3>
<p>Retrieve the Git::Raw::Reflog of the reference. Shortcut for &quot;Git::Raw::Reflog-&gt;open()&quot;.</p> <h3>owner( )</h3>
<p>Retrieve the Git::Raw::Repository owning the reference.</p> <h3>is_branch( )</h3>
<p>Check if the reference is a branch.</p> <h3>is_remote( )</h3>
<p>Check if the reference is remote.</p> <h3>is_tag( )</h3>
<p>Check if the reference lives in the &quot;refs/tags&quot; namespace.</p> <h3>is_note( )</h3>
<p>Check if the reference lives in the &quot;refs/notes&quot; namespace.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
