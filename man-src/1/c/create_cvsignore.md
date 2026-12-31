---

title: "create_cvsignore(1)"
name: "create_cvsignore"
section: "1"
letter: "c"
url: "/docs/linux/man/1-create_cvsignore/"
description: "create_cvsignore – Create preliminary .cvsignore in the current directory"
---

<p>create_cvsignore – Create preliminary .cvsignore in the current directory</p> <h2>SYNOPSIS</h2>
<pre><code>createcvsignore</code></pre><h2>DESCRIPTION</h2>
<p><b>create_cvsignore</b> is used to create a preliminary .cvsignore in the current directory. It does this based on certain contents it finds in Makefile.am</p>
<p>No lines will be removed from any existing .cvsignore. If there is not already a .cvsignore file, it will be added to the cvs repository.</p>
<p>Note that you must have a Makefile.am in the current directory for this tool to work.</p>
<p>This utility is part of the KDE Software Development Kit.</p> <h2>AUTHOR</h2>
<p><b>Ben Burton</b> &lt;bab@debian.org&gt;</p>
<p>Author.</p>
