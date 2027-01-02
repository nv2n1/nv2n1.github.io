---
title: "glab-repo-archive(1)"
name: "glab-repo-archive"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-repo-archive/"
description: "glab-repo-archive – Get an archive of the repository."
---

<p>glab-repo-archive – Get an archive of the repository.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab repo archive [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Clone supports these shorthand references:</p>
<ul> <li>repo</li> <li>namespace/repo</li> <li>namespace/group/repo   </li>
</ul> <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--format</b>=&quot;zip&quot; 	Optional. Specify format if you want a downloaded archive: tar.gz, tar.bz2, tbz, tbz2, tb2, bz2, tar, zip.</p>

<p><b>-s</b>, <b>--sha</b>=&quot;&quot; 	The commit SHA to download. A tag, branch reference, or SHA can be used. Defaults to the tip of the default branch if not specified.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>$ glab repo archive profclems/glab
# Downloads zip file of current repository
$ glab repo archive
# Downloads repo zip file into mydirectory
$ glab repo archive profclems/glab mydirectory
# Finds repo for current user and download in ZIP format
$ glab repo archive profclems/glab --format=zip
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-repo(1)</b></p>
