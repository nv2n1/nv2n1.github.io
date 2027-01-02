---
title: "Git::Raw::Diff(3)"
name: "git-raw-diff"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-diff/"
description: "Git::Raw::Diff – Git diff class"
---

<p>Git::Raw::Diff – Git diff class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Diff represents the diff between two entities.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>new( $buffer )</h3>
<p>Create a diff from the content of a git patch.</p> <h3>patchid( )</h3>
<p>Calculate the patch id.</p> <h3>merge( $from )</h3>
<p>Merge the given diff with the Git::Raw::Diff $from.</p> <h3>buffer( $format )</h3>
<p>Get the content of a diff as text. See &quot;Git::Raw::Diff-&gt;print()&quot; for valid $format values.</p> <h3>delta_count( )</h3>
<p>Query how many diff records there are in the diff.</p> <h3>deltas( [$index] )</h3>
<p>Returns a list of Git::Raw::Diff::Delta objects. If $index is specified only the delta at the specified index will be returned.</p> <h3>find_similar( [\%options] )</h3>
<p>Transform the diff marking file renames, copies, etc. Valid fields for the %options hash include:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;flags&quot; <p>Flags for finding similar files. Valid values include:</p> </dd>
</dl> <ul> <li>&quot;renames&quot; <p>Look for renames.</p> </li> <li>&quot;renames_from_rewrites&quot; <p>Consider old side of modifies files for renames.</p> </li> <li>&quot;copies&quot; <p>Look for copies.</p> </li> <li>&quot;copies_from_unmodified&quot; <p>Consider unmodified files as copy sources.</p> </li> <li>&quot;rewrites&quot; <p>Mark significant rewrites for split.</p> </li> <li>&quot;break_rewrites&quot; <p>Actually split large rewrites into delete/add pairs.</p> </li> <li>&quot;untracked&quot; <p>Find renames/copies for untracked items in the working directory.</p> </li> <li>&quot;all&quot; <p>Turn on all finding features.</p> </li> <li>&quot;ignore_leading_whitespace&quot; <p>Measure similarity ignoring leading whitespace (default).</p> </li> <li>&quot;ignore_whitespace&quot; <p>Measure similarity ignoring all whitespace.</p> </li> <li>&quot;dont_ignore_whitespace&quot; <p>Measure similarity including all data.</p> </li> <li>&quot;exact_match_only&quot; <p>Measure similarity only by comparing SHAs (fast and cheap).</p> </li> <li>&quot;break_rewrites_for_renames_only&quot; <p>Do not break rewrites unless they contribute to a rename.</p> </li> <li>&quot;remove_unmodified&quot; <p>Remove any unmodified deltas after &quot;find_similar&quot; is done.</p> </li>
</ul> 
<ul> <li>&quot;rename_threshold&quot; <p>Similarity to consider a file renamed (default 50).</p> </li> <li>&quot;rename_from_rewrite_threshold&quot; <p>Similarity of modified to be eligible rename source (default 50).</p> </li> <li>&quot;copy_threshold&quot; <p>Similarity to consider a file a copy (default 50).</p> </li> <li>&quot;break_rewrite_threshold&quot; <p>Similarity to split modify into delete/add pair (default 60).</p> </li> <li>&quot;rename_limit&quot; <p>Maximum similarity sources to examine for a file (default 200).</p> </li>
</ul> <h3>patches( )</h3>
<p>Return a list of Git::Raw::Patch objects for the diff.</p> <h3>print( $format, $callback )</h3>
<p>Generate text output from the diff object. The $callback will be called for each line of the diff with two arguments: the first one represents the type of the patch line (&quot;ctx&quot; for context lines, &quot;add&quot; for additions, &quot;del&quot; for deletions, &quot;file&quot; for file headers, &quot;hunk&quot; for hunk headers, &quot;bin&quot; for binary data or &quot;noeol&quot; if both files have no LF at end) and the second argument contains the content of the patch line.</p>
<p>The $format can be one of the following:</p>
<ul> <li>&quot;patch&quot; <p>Full git diff.</p> </li> <li>&quot;patch_header&quot; <p>Only the file headers of the diff.</p> </li> <li>&quot;raw&quot; <p>Like &quot;git diff --raw&quot;.</p> </li> <li>&quot;name_only&quot; <p>Like &quot;git diff --name-only&quot;.</p> </li> <li>&quot;name_status&quot; <p>Like &quot;git diff --name-status&quot;.</p> </li>
</ul> <h3>stats( )</h3>
<p>Accumlated diff statistics for all patches in the diff. Returns a Git::Raw::Diff::Stats object.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
