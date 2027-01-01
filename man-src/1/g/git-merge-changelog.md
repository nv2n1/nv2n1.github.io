---

title: "git-merge-changelog(1)"
name: "git-merge-changelog"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-merge-changelog/"
description: "git-merge-changelog – Git driver to merge GNU-style ChangeLog entries"
---

<p>git-merge-changelog – Git driver to merge GNU-style ChangeLog entries</p> <h2>SYNOPSIS</h2>
<pre><code>git-merge-changelog [OPTION] O-FILE-NAME A-FILE-NAME B-FILE-NAME</code></pre><h2>DESCRIPTION</h2>
<p>Merges independent modifications of a ChangeLog style file. O-FILE-NAME names the original file, the ancestor of the two others. A-FILE-NAME names the publicly modified file. B-FILE-NAME names the user-modified file. Writes the merged file into A-FILE-NAME.</p> <h3>Informative output:</h3>
<dl> 
<dt><b>--debug</b></dt> 
<dd>display debugging output</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>Report bugs in the bug tracker at &lt;https://savannah.gnu.org/projects/vc-changelog&gt; or by email to &lt;bug-vc-changelog@gnu.org&gt;.</p>
