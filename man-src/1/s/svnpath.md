---
title: "svnpath(1)"
name: "svnpath"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svnpath/"
description: "svnpath – output svn url with support for tags and branches"
---

<p>svnpath – output svn url with support for tags and branches</p> <h2>SYNOPSIS</h2>
<p>svnpath</p><p>svnpath tags</p><p>svnpath branches</p><p>svnpath trunk</p><h2>DESCRIPTION</h2>
<p><b>svnpath</b> is intended to be run in a Subversion working copy.</p>
<p>In its simplest usage, <b>svnpath</b> with no parameters outputs the svn url for the repository associated with the working copy.</p>
<p>If a parameter is given, <b>svnpath</b> attempts to instead output the url that would be used for the tags, branches, or trunk. This will only work if it's run in the top-level directory that is subject to tagging or branching.</p>
<p>For example, if you want to tag what's checked into Subversion as version 1.0, you could use a command like this:</p>

<pre>  svn cp $(svnpath) $(svnpath tags)/1.0
</pre>
<p>That's much easier than using svn info to look up the repository url and manually modifying it to derive the url to use for the tag, and typing in something like this:</p>

<pre>  svn cp svn+ssh://my.server.example/svn/project/trunk svn+ssh://my.server.example/svn/project/tags/1.0
</pre>
<p>svnpath uses a simple heuristic to convert between the trunk, tags, and branches paths. It replaces the first occurrence of <b>trunk</b>, <b>tags</b>, or <b>branches</b> with the name of what you're looking for. This will work ok for most typical Subversion repository layouts.</p>
<p>If you have an atypical layout and it does not work, you can add a <i>~/.svnpath</i> file. This file is perl code, which can modify the path in $url. For example, the author uses this file:</p>

<pre> #!/usr/bin/perl
 # svnpath personal override file
 # For d-i I sometimes work from a full d-i tree branch. Remove that from
 # the path to get regular tags or branches directories.
 $url=~s!d-i/(rc|beta)[0-9]+/!!;
 $url=~s!d-i/sarge/!!;
 1
</pre> <h2>LICENSE</h2>
<p>GPL version 2 or later</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joey@kitenet.net&gt;</p>
