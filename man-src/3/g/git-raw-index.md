---
title: "Git::Raw::Index(3)"
name: "git-raw-index"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-index/"
description: "Git::Raw::Index – Git index class"
---

<p>Git::Raw::Index – Git index class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Index represents an index in a Git repository.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>new( )</h3>
<p>Create a new in-memory index. This is currently of little use.</p> <h3>owner( )</h3>
<p>Retrieve the Git::Raw::Repository owning the index.</p> <h3>add( $entry )</h3>
<p>Add $entry to the index. $entry should either be the path of a file or alternatively a Git::Raw::Index::Entry.</p> <h3>add_frombuffer( $path, $buffer, [$mode] )</h3>
<p>Add or update an entry from an in-memory file. The entry will be placed at $path with the contents of $buffer. $buffer may either be string or a reference to a string. $mode is the file mode; it defaults to 0100644. Returns a Git::Raw::Index::Entry object.</p> <h3>add_all( \%opts )</h3>
<p>Add or update all index entries to match the working directory. Valid fields for the %opts hash are:</p>
<ul> <li>&quot;paths&quot; <p>List of path patterns to add.</p> </li> <li>&quot;flags&quot; <p>Valid fields for the %flags member:</p> </li>
</ul> <ul> <li>&quot;force&quot; <p>Forced addition of files (even if they are ignored).</p> </li> <li>&quot;disable_pathspec_match&quot; <p>Disable pathspec pattern matching against entries in $paths.</p> </li> <li>&quot;check_pathspec&quot; <p>Enable pathspec pattern matching against entries in $paths (default).</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;notification&quot; <p>The callback to be called for each added or updated item. Receives the $path and matching $pathspec. This callback should return 0 if the file should be added to the index, &quot;&gt;0&quot; if it should be skipped or &quot;&lt;0&quot; to abort.</p> </dd>
</dl> <h3>find( $path )</h3>
<p>Find the first Git::Raw::Index::Entry which points to a given $path. If an entry cannot be found, this function will return &quot;undef&quot;.</p> <h3>remove( $path )</h3>
<p>Remove $path from the index.</p> <h3>remove_all( \%opts )</h3>
<p>Remove all matching index entries. See &quot;Git::Raw::Index-&gt;update_all()&quot; for valid %opts values.</p> <h3>path( )</h3>
<p>Retrieve the full path to the index file on disk.</p> <h3>checksum( )</h3>
<p>Retrieve the SHA-1 checksum over the index file, except for the last 20 bytes which is the checksum content itself. If the index does not exist on-disk an empty OID will be returned.</p> <h3>clear( )</h3>
<p>Clear the index.</p> <h3>read( [$force] )</h3>
<p>Update the index, reading it from disk.</p> <h3>write( )</h3>
<p>Write the index to disk.</p> <h3>read_tree( $tree )</h3>
<p>Replace the index content with $tree.</p> <h3>write_tree( [$repo] )</h3>
<p>Create a new tree from the index and write it to disk. $repo optionally indicates which Git::Raw::Repository the tree should be written to. Returns a Git::Raw::Tree object.</p> <h3>checkout( [\%checkout_opts] )</h3>
<p>Update files in the working tree to match the contents of the index. See &quot;Git::Raw::Repository-&gt;checkout()&quot; for valid %checkout_opts values.</p> <h3>entry_count( )</h3>
<p>Retrieve the number of entries in the index.</p> <h3>entries( )</h3>
<p>Retrieve index entries. Returns a list of Git::Raw::Index::Entry objects.</p> <h3>add_conflict( $ancestor, $theirs, $ours)</h3>
<p>Add a new conflict entry. $ancestor, $theirs and $ours should be Git::Raw::Index::Entry objects.</p> <h3>get_conflict( $path )</h3>
<p>Get the conflict entry for $path. If $path has no conflict entry, this function will return &quot;undef&quot;.</p> <h3>remove_conflict( $path )</h3>
<p>Remove $path from the index.</p> <h3>has_conflicts( )</h3>
<p>Determine if the index contains entries representing file conflicts.</p> <h3>conflict_cleanup( )</h3>
<p>Remove all conflicts in the index (entries with a stage greater than 0).</p> <h3>conflicts( )</h3>
<p>Retrieve index entries that represent a conflict. Returns a list of Git::Raw::Index::Conflict objects.</p> <h3>merge( $ancestor, $theirs, $ours, [\%merge_opts] )</h3>
<p>Merge two files as they exist in the index. $ancestor, $theirs and $ours should be Git::Raw::Index::Entry objects. Returns a Git::Raw::Merge::File::Result object. Valid fields for the %merge_opts hash are:</p>
<ul> <li>&quot;our_label&quot; <p>The name of the &quot;our&quot; side of conflicts.</p> </li> <li>&quot;their_label&quot; <p>The name of the &quot;their&quot; side of conflicts.</p> </li> <li>&quot;ancestor_label&quot; <p>The name of the common ancestor side of conflicts.</p> </li> <li>&quot;favor&quot; <p>Specify content automerging behaviour. Valid values are &quot;ours&quot;, &quot;theirs&quot;, and &quot;union&quot;.</p> </li> <li>&quot;marker_size&quot; <p>The size of conflict markers.</p> </li> <li>&quot;flags&quot; <p>Merge file flags. Valid values include:</p> </li>
</ul> <ul> <li>&quot;merge&quot; <p>Create standard conflicted merge file.</p> </li> <li>&quot;diff3&quot; <p>Create diff3-style files.</p> </li> <li>&quot;simplify_alnum&quot; <p>Condense non-alphanumeric regions for simplified diff file.</p> </li> <li>&quot;ignore_whitespace&quot; <p>Ignore all whitespace.</p> </li> <li>&quot;ignore_whitespace_change&quot; <p>Ignore changes in amount of whitespace.</p> </li> <li>&quot;ignore_whitespace_eol&quot; <p>Ignore whitespace at end of line.</p> </li> <li>&quot;patience&quot; <p>Use the &quot;patience diff&quot; algorithm.</p> </li> <li>&quot;minimal&quot; <p>Take extra time to find minimal diff.</p> </li>
</ul>  <h3>update_all( \%opts )</h3>
<p>Update all index entries to match the working directory. Valid fields for the %opts hash are:</p>
<ul> <li>&quot;paths&quot; <p>List of path patterns to add.</p> </li> <li>&quot;notification&quot; <p>The callback to be called for each updated item. Receives the $path and matching $pathspec. This callback should return 0 if the file should be added to the index, &quot;&gt;0&quot; if it should be skipped, or &quot;&lt;0&quot; to abort.</p> </li>
</ul> <h3>capabilities( )</h3>
<p>Retrieve the index's capabilities. Returns a hash with members &quot;ignore_case&quot;, &quot;no_filemode&quot; and &quot;no_symlinks&quot;, each indicating if the Git::Raw::Index supports the capability.</p> <h3>version( [$version] )</h3>
<p>Retrieve or set the index version.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
