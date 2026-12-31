---

title: "lspst(1)"
name: "lspst"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lspst/"
description: "lspst – list PST (MS Outlook Personal Folders) file data"
---

<p>lspst – list PST (MS Outlook Personal Folders) file data</p> <h2>SYNOPSIS</h2>
<pre><code>lspst [-V] [-d debug-file] [-f date-format] [-l] [-h] pstfile</code></pre><h2>OPTIONS</h2>
<p>-V</p>
<p>Show program version and exit.</p>
<p>-d <i>debug-file</i></p>
<p>Specify name of debug log file. The log file is now an ascii file, instead of the binary file used in previous versions.</p>
<p>-f <i>date-format</i></p>
<p>Select the date format for long format listing. Defaults to &quot;%F %T&quot;.</p>
<p>-l</p>
<p>Use long format listing to show the Date, CC and BCC headers.</p>
<p>-h</p>
<p>Show summary of options and exit.</p> <h2>DESCRIPTION</h2>
<p><b>lspst</b> is a program that can read an Outlook PST (Personal Folders) file and produce a simple listing of the data (contacts, email subjects, etc).</p> <h2>AUTHOR</h2>
<p>lspst was written by Joe Nahmias &lt;joe@nahmias.net&gt; based on readpst. This man page was written by 510 Software Group &lt;carl@five-ten-sg.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004 by Joe Nahmias &lt;joe@nahmias.net&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>You should have received a copy of the GNU General Public License along with this program; see the file COPYING. If not, please write to the Free Software Foundation, 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>VERSION</h2>
<p>0.6.76</p>
