---

title: "helpztags(1)"
name: "helpztags"
section: "1"
letter: "h"
url: "/docs/linux/man/1-helpztags/"
description: "helpztags – generate the help tags file for directory"
---

<p>helpztags – generate the help tags file for directory</p> <h2>SYNOPSIS</h2>
<pre><code>helpztags DIRS...</code></pre><h2>DESCRIPTION</h2>
<p><i>helpztags</i> scans given directories for <i>*.txt</i> and <i>*.txt.gz</i> files. Each file is scanned for tags used in <i>vim</i> help files. For each directory proper <i>tags</i> file is generated.</p>
<p>There should be at least one directory given. In other case program exits with error.</p> <h2>AUTHORS</h2>
<p>Written by Jakub Turski and Artur R. Czechowski based on idea contained in vim sources for its :helptags command.</p> <h2>REPORTING BUGS</h2>
<p>Please use a Debian reportbug command or procedure described at http://bugs.debian.org/.</p> <h2>SEE ALSO</h2>
<p>Read :help helptags in <i>vim</i> for detailed information about helptags.</p>
