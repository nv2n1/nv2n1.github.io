---
title: "wmf(1)"
name: "wmf"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmf/"
description: "wmf – convert and index mails in html format."
---

<p>wmf – convert and index mails in html format.</p>
 <h2>SYNOPSIS</h2>
<pre><code>wmf [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>WMF (Web Mail Folder) generates html-pages from email. Source can be a file or stdin.</p>
 <h2>OPTIONS</h2>
<p>Available command line options are the following:</p>
<dl> 
<dt>-?</dt> 
<dd>Print a summary of command line options.</dd> 
<dt>-a url</dt> 
<dd>About link. If this link presents it will be placed to the index section.</dd> 
<dt>-c file</dt> 
<dd>Another configurationfile (default ~/.wmfrc)</dd> 
<dt>-d directory</dt> 
<dd>Where all the files write to (default ./)</dd> 
<dt>-e command</dt> 
<dd>Mail-command (default MAILTO:)</dd> 
<dt>-f permission</dt> 
<dd>Set file permission after creation. Numeric mode only like chown (1)</dd> 
<dt>-h</dt> 
<dd>Print a summary of command line options.</dd> 
<dt>-l days</dt> 
<dd>Daylimit, mails older then &lt;days&gt; day won't be listed in the indexes. 0 = no limit (default=0).</dd> 
<dt>-m mbox</dt> 
<dd>Name of the mailbox file, - is used for stdin.</dd> 
<dt>-n name</dt> 
<dd>Name of the mail folder.</dd> 
<dt>-p lines</dt> 
<dd>Lines / page index. 0 = only one page (default 0). Threads won't be brocken.</dd> 
<dt>-r</dt> 
<dd>Reverse sorting.</dd> 
<dt>-t level</dt> 
<dd>threading level limitation</dd> 
<dt>-v</dt> 
<dd>Print the programname and the version.</dd> 
<dt>-w mode</dt> 
<dd>Write-mode (0=indexing 1=overwrite 2=append 3=append no index). <b>Mode 0:</b> If you made changes manual or anything went wrong until indexing. <b>Mode 1:</b> If you want to start from scratch witch one big mbox file. <i>Warning: All files in the directory will be deleted !!!</i> <b>Mode 2:</b> If you want to extend an existing archive. <b>Mode 3:</b> Specialy made if you need to convert emails stored in single files. After converting all files you can call WMF again in Mode 0 for indexing.  </dd> 
<dt>-x level</dt> 
<dd>Debug level (Bit0=Functions Bit1=Information Bit2=Fileoperations)  </dd>
</dl> <h2>ENVIROMENT</h2>
<p>All switches can be defined with enviroments.</p>
<dl> 
<dt>WMF_CONFIG</dt> 
<dd>Another configurationfile (default ~/.wmfrc)</dd> 
<dt>WMF_DAYS</dt> 
<dd>Daylimit, mails older then &lt;days&gt; day won't be listed in the indexes. 0 = no limit (default=0)</dd> 
<dt>WMF_DEBUG</dt> 
<dd>Debug level (Bit0=Functions Bit1=Information Bit2=Fileoperations)</dd> 
<dt>WMF_EXTENSION</dt> 
<dd>Define the file extension (default=&quot;.html&quot;).</dd> 
<dt>WMF_DIR</dt> 
<dd>Where all the files write to (default ./)</dd> 
<dt>WMF_LINES</dt> 
<dd>Lines / page index. 0 = only one page (default 0) Threads won't be brocken.</dd> 
<dt>WMF_MBOX</dt> 
<dd>Name of the mailbox, - is used for stdin</dd> 
<dt>WMF_MCMD</dt> 
<dd>Mail-command (default MAILTO:)</dd> 
<dt>WMF_NAME</dt> 
<dd>Name of the mailinglist</dd> 
<dt>WMF_RSORT</dt> 
<dd>Reverse sorting</dd> 
<dt>WMF_WMODE</dt> 
<dd>Write-mode (0=indexing 1=append 2=overwrite)  </dd>
</dl>  <h2>AUTHOR</h2>
<pre>Norbert Kuemin &lt;norbert.kuemin@gmx.net&gt;</pre>
 <h2>FILES</h2>
<pre>~/.wmfrc</pre>
 <h2>SEE ALSO</h2>
<pre>wmfrc (1), procmail (1)</pre>
 <h2>NOTES</h2>
<pre>Thanks to all the people, who sent emails with bug-reports and suggestions.</pre>
 <h2>BUGS</h2>
<pre>There will always rest one bug (Murphys law). If you find it, so please
report it to Norbert.Kuemin@gmx.net</pre>
 <h2>COPYRIGHT</h2>
<pre>Copyright 1996, 1997 by Norbert Kuemin.
This program is free software; you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation; either version 2 of the License, or
(at your option) any later version.
This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.
You should have received a copy of the GNU General Public License
along with this program; if not, write to the Free Software
Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</pre>
