---
title: "trash-empty(1)"
name: "trash-empty"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trash-empty/"
description: "trash-empty – Empty for Command line trash utility."
---

<p>trash-empty – Empty for Command line trash utility.</p>
 <h2>SYNOPSIS</h2>
<pre><code>trash-empty [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>Permanently remove any trashed file and trashed directory. This command is a part of the trash-cli package that provides a command line interface trashcan utility compliant with the FreeDesktop.org Trash Specification. It remembers the name, original path, deletion date, and permissions of each trashed file.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt>To remove all trashed files, use 'trash-empty' without arguments.</dt> 
 
<dt>To remove files that have been in the trash for more than a given number of</dt> 
<dd>days, use 'trash-empty x', 'x' representing the number of days.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre>$ date
Tue Feb 19 20:26:52 CET 2008
$ trash-list
2008-02-19 20:11:34 /home/einar/today
2008-02-18 20:11:34 /home/einar/yesterday
2008-02-10 20:11:34 /home/einar/last_week
$ trash-empty 7
$ trash-list
2008-02-19 20:11:34 /home/einar/today
2008-02-18 20:11:34 /home/einar/yesterday
$ trash-empty 1
$ trash-list
2008-02-19 20:11:34 /home/einar/today
$ trash-empty 
$ trash-list
&lt;none&gt;</pre>
 <h2>BUGS</h2>
<p>Please, report bugs to https://github.com/andreafrancia/trash-cli/issues</p>
 <h2>IF YOU WANT SAY THANKS</h2>
<p>Tweet (to @andreafrancia or #trash-cli) or donate 1, 2 or 5 euros using paypal: https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&amp;hosted_button_id=93L6PYT4WBN5A</p>
 <h2>CREDITS</h2>
<p>Trash was written by Andrea Francia &lt;andrea@andreafrancia.it&gt;. The original version of trash-empty was contributed by Einar Orn Olason &lt;eoo@hi.is&gt;. The first version of manual pages was written by Steve Stalcup &lt;vorian@ubuntu.com&gt; and was modified by Massimo Cavalleri &lt;submax@tiscalinet.it&gt;.</p>
 <h2>SEE ALSO</h2>
<p>trash-put(1), trash-list(1), trash-restore(1), trash-rm(1), and the FreeDesktop.org Trash Specification at https://specifications.freedesktop.org/trash-spec/trashspec-1.0.html.</p>
<p>Both are released under the GNU General Public License, version 2 or later.</p>
