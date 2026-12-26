---

title: "git-mv(1)"
name: "git-mv"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-mv/"
description: "git-mv – Move or rename a file, a directory, or a symlink"
---

<p>git-mv – Move or rename a file, a directory, or a symlink</p> <h2>SYNOPSIS</h2>
<pre><code>git mv [-v] [-f] [-n] [-k] &lt;source&gt; &lt;destination&gt;
git mv [-v] [-f] [-n] [-k] &lt;source&gt;... &lt;destination-directory&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Move or rename a file, directory, or symlink.</p>
<p>In the first form, it renames <i>&lt;source&gt;</i>, which must exist and be either a file, symlink or directory, to <i>&lt;destination&gt;</i>. In the second form, <i>&lt;destination-directory&gt;</i> has to be an existing directory; the given sources will be moved into this directory.</p>
<p>The index is updated after successful completion, but the change must still be committed.</p> <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--force</b></p>
<p>Force renaming or moving of a file even if the &lt;destination&gt; exists.</p>
<p><b>-k</b></p>
<p>Skip move or rename actions which would lead to an error condition. An error happens when a source is neither existing nor controlled by Git, or when it would overwrite an existing file unless <b>-f</b> is given.</p>
<p><b>-n</b>, <b>--dry-run</b></p>
<p>Do nothing; only show what would happen</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Report the names of files as they are moved.</p> <h2>SUBMODULES</h2>
<p>Moving a submodule using a gitfile (which means they were cloned with a Git version 1.7.8 or newer) will update the gitfile and core.worktree setting to make the submodule work in the new location. It also will attempt to update the <b>submodule.</b><i>&lt;name&gt;</i><b>.path</b> setting in the <b><a href="/docs/linux/man/5-gitmodules/">gitmodules</a></b>(5) file and stage that file (unless <b>-n</b> is used).</p> <h2>BUGS</h2>
<p>Each time a superproject update moves a populated submodule (e.g. when switching between commits before and after the move) a stale submodule checkout will remain in the old location and an empty directory will appear in the new location. To populate the submodule again in the new location the user will have to run &quot;git submodule update&quot; afterwards. Removing the old directory is only safe when it uses a gitfile, as otherwise the history of the submodule will be deleted too. Both steps will be obsolete when recursive submodule update has been implemented.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
