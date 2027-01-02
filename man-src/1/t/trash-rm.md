---
title: "trash-rm(1)"
name: "trash-rm"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trash-rm/"
description: "trash-rm – Removes files matching a pattern from the trash can"
---

<p>trash-rm – Removes files matching a pattern from the trash can</p>
 <h2>SYNOPSIS</h2>
<pre><code>trash-rm [PATTERN]</code></pre><h2>DESCRIPTION</h2>
<p>Remove from the trash can all the files matching the PATTERN.</p>
 <h2>EXAMPLE</h2>
<pre>$ trash-rm foo          # Removes all files with name 'foo' in trash can
$ trash-rm '*.o'        # Removes all files ending with '.o' in trash can
$ trash-rm /full/path   # Removes all files with exactly '/full/path' as original location</pre>
 <h2>BUGS</h2>
<p>Please, report bugs to https://github.com/andreafrancia/trash-cli/issues</p>
 <h2>IF YOU WANT SAY THANKS</h2>
<p>Tweet (to @andreafrancia or #trash-cli) or donate 1, 2 or 5 euros using paypal: https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&amp;hosted_button_id=93L6PYT4WBN5A</p>
 <h2>CREDITS</h2>
<p>Trash was written by Andrea Francia &lt;andrea@andreafrancia.it&gt;. The original version of trash-empty was contributed by Einar Orn Olason &lt;eoo@hi.is&gt;. The first version of manual pages was written by Steve Stalcup &lt;vorian@ubuntu.com&gt; and was modified by Massimo Cavalleri &lt;submax@tiscalinet.it&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Both are released under the GNU General Public License, version 2.</p>
 <h2>SEE ALSO</h2>
<p>trash-put(1), trash-list(1), trash-empty(1), trash-restore(1), and the FreeDesktop.org Trash Specification at https://specifications.freedesktop.org/trash-spec/trashspec-1.0.html.</p>
