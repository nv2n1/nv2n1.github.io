---
title: "trash-list(1)"
name: "trash-list"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trash-list/"
description: "trash-list – List trashed files."
---

<p>trash-list – List trashed files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>trash-list [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>List all the contents of the trashcan.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Show help message and exit.  </dd> 
<dt>--trash-dir=TRASHDIR</dt> 
<dd>Use TRASHDIR as trash folder. Can be used multiple times  </dd> 
<dt>--version</dt> 
<dd>Show program's version number and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>List all trashed files or grep output:</p>
<pre>$ trash-list
2008-06-23 21:57:26 /home/andrea/src/bluetrash/pippo
2008-06-23 21:50:41 /home/andrea/foobar
2008-06-23 21:50:49 /home/andrea/foobar
2008-06-23 21:53:13 /media/disk/adsfljasldj
$ trash-list | grep foo
2008-06-23 21:50:41 /home/andrea/foobar
2008-06-23 21:50:49 /home/andrea/foobar</pre>
 <h2>BUGS</h2>
<p>Please, report bugs to https://github.com/andreafrancia/trash-cli/issues</p>
 <h2>IF YOU WANT SAY THANKS</h2>
<p>Tweet (to @andreafrancia or #trash-cli) or donate 1, 2 or 5 euros using paypal: https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&amp;hosted_button_id=93L6PYT4WBN5A</p>
 <h2>CREDITS</h2>
<p>Trash was written by Andrea Francia &lt;andrea@andreafrancia.it&gt;. The original version of trash-empty was contributed by Einar Orn Olason &lt;eoo@hi.is&gt;. The first version of manual pages was written by Steve Stalcup &lt;vorian@ubuntu.com&gt; and was modified by Massimo Cavalleri &lt;submax@tiscalinet.it&gt;.</p>
 <h2>SEE ALSO</h2>
<p>trash-put(1), trash-restore(1), trash-empty(1), trash-rm(1), and the FreeDesktop.org Trash Specification at https://specifications.freedesktop.org/trash-spec/trashspec-1.0.html.</p>
<p>Both are released under the GNU General Public License, version 2 or later.</p>
