---

title: "git-gui(1)"
name: "git-gui"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-gui/"
description: "git-gui – A portable graphical interface to Git"
---

<p>git-gui – A portable graphical interface to Git</p> <h2>SYNOPSIS</h2>
<pre><code>git gui [&lt;command&gt;] [&lt;arguments&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>A Tcl/Tk based graphical user interface to Git. <i>git gui</i> focuses on allowing users to make changes to their repository by making new commits, amending existing ones, creating branches, performing local merges, and fetching/pushing to remote repositories.</p>
<p>Unlike <i>gitk</i>, <i>git gui</i> focuses on commit generation and single file annotation and does not show project history. It does however supply menu actions to start a <i>gitk</i> session from within <i>git gui</i>.</p>
<p><i>git gui</i> is known to work on all popular UNIX systems, Mac OS X, and Windows (under both Cygwin and MSYS). To the extent possible OS specific user interface guidelines are followed, making <i>git gui</i> a fairly native interface for users.</p> <h2>COMMANDS</h2>
<p>blame</p>
<p>Start a blame viewer on the specified file on the given version (or working directory if not specified).</p>
<p>browser</p>
<p>Start a tree browser showing all files in the specified commit. Files selected through the browser are opened in the blame viewer.</p>
<p>citool</p>
<p>Start <i>git gui</i> and arrange to make exactly one commit before exiting and returning to the shell. The interface is limited to only commit actions, slightly reducing the application’s startup time and simplifying the menubar.</p>
<p>version</p>
<p>Display the currently running version of <i>git gui</i>.</p> <h2>EXAMPLES</h2>
<p><b>git</b> <b>gui</b> <b>blame</b> <b>Makefile</b></p>
<p>Show the contents of the file <i>Makefile</i> in the current working directory, and provide annotations for both the original author of each line, and who moved the line to its current location. The uncommitted file is annotated, and uncommitted changes (if any) are explicitly attributed to <i>Not Yet Committed</i>.</p>
<p><b>git</b> <b>gui</b> <b>blame</b> <b>v0.99.8</b> <b>Makefile</b></p>
<p>Show the contents of <i>Makefile</i> in revision <i>v0.99.8</i> and provide annotations for each line. Unlike the above example the file is read from the object database and not the working directory.</p>
<p><b>git</b> <b>gui</b> <b>blame</b> <b>--line=100</b> <b>Makefile</b></p>
<p>Loads annotations as described above and automatically scrolls the view to center on line <i>100</i>.</p>
<p><b>git</b> <b>gui</b> <b>citool</b></p>
<p>Make one commit and return to the shell when it is complete. This command returns a non-zero exit code if the window was closed in any way other than by making a commit.</p>
<p><b>git</b> <b>gui</b> <b>citool</b> <b>--amend</b></p>
<p>Automatically enter the <i>Amend Last Commit</i> mode of the interface.</p>
<p><b>git</b> <b>gui</b> <b>citool</b> <b>--nocommit</b></p>
<p>Behave as normal citool, but instead of making a commit simply terminate with a zero exit code. It still checks that the index does not contain any unmerged entries, so you can use it as a GUI version of <b><a href="/docs/linux/man/1-git-mergetool/">git-mergetool</a></b>(1)</p>
<p><b>git</b> <b>citool</b></p>
<p>Same as <b>git</b> <b>gui</b> <b>citool</b> (above).</p>
<p><b>git</b> <b>gui</b> <b>browser</b> <b>maint</b></p>
<p>Show a browser for the tree of the <i>maint</i> branch. Files selected in the browser can be viewed with the internal blame viewer.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gitk/">gitk</a></b>(1)</p>
<p>The Git repository browser. Shows branches, commit history and file differences. gitk is the utility started by <i>git gui</i>'s Repository Visualize actions.</p> <h2>OTHER</h2>
<p><i>git gui</i> is actually maintained as an independent project, but stable versions are distributed as part of the Git suite for the convenience of end users.</p>
<p>The official repository of the <i>git gui</i> project can be found at:</p>
 <pre>https://github.com/j6t/git-gui</pre> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
