---

title: "git-archive-file(1)"
name: "git-archive-file"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-archive-file/"
description: "git-archive-file – Export the current HEAD of the git repository to an archive"
---

<p><b>git-archive-file</b> - Export the current HEAD of the git repository to an archive</p> <h2>SYNOPSIS</h2>
<pre><code>git-archive-file</code></pre><h2>DESCRIPTION</h2>
<p>Export the current HEAD of the repository into an archive with an identifiable and unique name.</p> <h2>OPTIONS</h2>
<p>This command does not take any options.</p> <h2>EXAMPLES</h2>
<p>Archive naming conventions:</p>
<p>On any branch: <b>git-extras.1.7.0-110-gafefba7.branch-name.zip</b></p>
<p>On the default branch: <b>git-extras.1.7.0-110-gafefba7.zip</b></p>
<p>On a detached HEAD (e.g. a tag): <b>git-extras.1.7.0.zip</b></p>
<p>The '/' and '\' in the branch name will be converted into '-'.</p> <h2>AUTHOR</h2>
<p>Written by Philipp Klose &lt;<i>me@thehippo.de</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
