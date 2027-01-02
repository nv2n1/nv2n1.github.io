---
title: "Git::Raw::PathSpec(3)"
name: "git-raw-pathspec"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-pathspec/"
description: "Git::Raw::PathSpec – Git pathspec class"
---

<p>Git::Raw::PathSpec – Git pathspec class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::PathSpec represents a Git pathspec.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>new( @paths )</h3>
<p>Compile a new pathspec. @match is the list of paths to match.</p> <h3>match( $object [, \%options] )</h3>
<p>Math the pathspec against $object. $object could be a Git::Raw::Repository (matches against the working directory), Git::Raw::Index (matches against the index), Git::Raw::Tree (matches against the tree) or a Git::Raw::Diff (matches against the diff). Returns a Git::Raw::PathSpec::MatchList object. Valid fields for %options are:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;flags&quot; <p>Flags for the matches. Valid values include:</p> </dd>
</dl> <ul> <li>&quot;ignore_case&quot; <p>Forces match to ignore case, otherwise the match will use native case sensitivity of the platform's filesystem.</p> </li> <li>&quot;use_case&quot; <p>Forces case sensitive match, otherwise the match will use native case sensitivity of the platform's filesystem.</p> </li> <li>&quot;no_glob&quot; <p>Disables glob patterns and just uses simple string comparison for matching.</p> </li> <li>&quot;no_match_error&quot; <p>&quot;math&quot; should return an error code if no matches were found.</p> </li> <li>&quot;find_failures&quot; <p>Record patterns that did not match.</p> </li> <li>&quot;failures_only&quot; <p>Only determine if there were patterns that did not match.</p> </li>
</ul>  <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
