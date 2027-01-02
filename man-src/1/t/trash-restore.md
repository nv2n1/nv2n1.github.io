---
title: "trash-restore(1)"
name: "trash-restore"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trash-restore/"
description: "trash-restore – Restore for Command line trash utility."
---

<p>trash-restore – Restore for Command line trash utility.</p>
 <h2>SYNOPSIS</h2>
<pre><code>trash-restore</code></pre><h2>DESCRIPTION</h2>
<p>Use to restore a trashed file or directory to the original path. This command is a part of the trash-cli package that provides a command line interface trashcan utility compliant with the FreeDesktop.org Trash Specification. It remembers the name, original path, deletion date, and permissions of each trashed file.</p>
 <h2>EXAMPLES</h2>
<pre>$ trash-restore
0 2007-08-30 12:36:00 /home/andrea/foo
1 2007-08-30 12:39:41 /home/andrea/bar
2 2007-08-30 12:39:41 /home/andrea/bar2
3 2007-08-30 12:39:41 /home/andrea/foo2
4 2007-08-30 12:39:41 /home/andrea/foo
What file to restore [0..4]: 4
$ ls foo
foo</pre>
 <h2>BUGS</h2>
<p>Please, report bugs to https://github.com/andreafrancia/trash-cli/issues</p>
 <h2>IF YOU WANT SAY THANKS</h2>
<p>Tweet (to @andreafrancia or #trash-cli) or donate 1, 2 or 5 euros using paypal: https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&amp;hosted_button_id=93L6PYT4WBN5A</p>
 <h2>CREDITS</h2>
<p>Trash was written by Andrea Francia &lt;andrea@andreafrancia.it&gt;. The original version of trash-empty was contributed by Einar Orn Olason &lt;eoo@hi.is&gt;. The first version of manual pages was written by Steve Stalcup &lt;vorian@ubuntu.com&gt; and was modified by Massimo Cavalleri &lt;submax@tiscalinet.it&gt;.</p>
 <h2>SEE ALSO</h2>
<p>trash-put(1), trash-list(1), trash-empty(1), trash-rm(1), and the FreeDesktop.org Trash Specification at https://specifications.freedesktop.org/trash-spec/trashspec-1.0.html.</p>
<p>Both are released under the GNU General Public License, version 2 or later.</p>
