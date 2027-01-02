---
title: "Git::Raw(3)"
name: "git-raw"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw/"
description: "Git::Raw – Perl bindings to the Git linkable library (libgit2)"
---

<p>Git::Raw – Perl bindings to the Git linkable library (libgit2)</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>libgit2 &lt;http://libgit2.github.com&gt; is a pure C implementation of the Git core methods provided as a re-entrant linkable library designed to be fast and portable with a solid API. This module provides Perl bindings to the libgit2 API.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>features( )</h3>
<p>List of (optional) compiled in features. Git::Raw may be built with support for threads, HTTPS and SSH.</p> <h3>message_prettify( $msg, [$strip_comments, $comment_char] )</h3>
<p>Clean up $msg from excess whitespace and ensure that the last line ends with a newline. The default is to strip all comments, starting with a &quot;#&quot;, unless otherwise specified.</p> <h2>DOCUMENTATION</h2> <h3>Git::Raw::AnnotatedCommit</h3> <h3>Git::Raw::Blame</h3> <h3>Git::Raw::Blame::Hunk</h3> <h3>Git::Raw::Blob</h3> <h3>Git::Raw::Branch</h3> <h3>Git::Raw::Cert</h3> <h3>Git::Raw::Cert::HostKey</h3> <h3>Git::Raw::Cert::X509</h3> <h3>Git::Raw::Commit</h3> <h3>Git::Raw::Config</h3> <h3>Git::Raw::Cred</h3> <h3>Git::Raw::Diff</h3> <h3>Git::Raw::Diff::Delta</h3> <h3>Git::Raw::Diff::File</h3> <h3>Git::Raw::Diff::Hunk</h3> <h3>Git::Raw::Diff::Stats</h3> <h3>Git::Raw::Error</h3> <h3>Git::Raw::Error::Category</h3> <h3>Git::Raw::Filter</h3> <h3>Git::Raw::Filter::List</h3> <h3>Git::Raw::Filter::Source</h3> <h3>Git::Raw::Graph</h3> <h3>Git::Raw::Index</h3> <h3>Git::Raw::Index::Conflict</h3> <h3>Git::Raw::Index::Entry</h3> <h3>Git::Raw::Indexer</h3> <h3>Git::Raw::Mempack</h3> <h3>Git::Raw::Merge::File::Result</h3> <h3>Git::Raw::Note</h3> <h3>Git::Raw::Object</h3> <h3>Git::Raw::Odb</h3> <h3>Git::Raw::Odb::Backend</h3> <h3>Git::Raw::Odb::Backend::Loose</h3> <h3>Git::Raw::Odb::Backend::OnePack</h3> <h3>Git::Raw::Odb::Backend::Pack</h3> <h3>Git::Raw::Odb::Object</h3> <h3>Git::Raw::Packbuilder</h3> <h3>Git::Raw::Patch</h3> <h3>Git::Raw::PathSpec</h3> <h3>Git::Raw::PathSpec::MatchList</h3> <h3>Git::Raw::Rebase</h3> <h3>Git::Raw::Rebase::Operation</h3> <h3>Git::Raw::RefSpec</h3> <h3>Git::Raw::Reference</h3> <h3>Git::Raw::Reflog</h3> <h3>Git::Raw::Reflog::Entry</h3> <h3>Git::Raw::Remote</h3> <h3>Git::Raw::Repository</h3> <h3>Git::Raw::Signature</h3> <h3>Git::Raw::Submodule</h3> <h3>Git::Raw::Stash</h3> <h3>Git::Raw::Stash::Progress</h3> <h3>Git::Raw::Tag</h3> <h3>Git::Raw::TransferProgress</h3> <h3>Git::Raw::Tree</h3> <h3>Git::Raw::Tree::Builder</h3> <h3>Git::Raw::Tree::Entry</h3> <h3>Git::Raw::Walker</h3> <h3>Git::Raw::Worktree</h3> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
