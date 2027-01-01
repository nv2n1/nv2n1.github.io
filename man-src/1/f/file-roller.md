---

title: "file-roller(1)"
name: "file-roller"
section: "1"
letter: "f"
url: "/docs/linux/man/1-file-roller/"
description: "file-roller – archive manager for GNOME"
---

<p>file-roller – archive manager for GNOME</p> <h2>SYNOPSIS</h2>
<pre><code>file-roller [OPTIONS...] [FILE...]</code></pre><h2>DESCRIPTION</h2>
<p>File Roller is a graphical interface to archiving utilities such as tar and zip.</p>
<p>It supports most common operations such as creating, modifing and extracting files from an archive. You can also view the contents of an archive and open files contained in the archive.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a, --add-to=ARCHIVE</b></dt> 
<dd>Add files to the specified archive and quit the program</dd> 
<dt><b>-d, --add FILE</b></dt> 
<dd>Add files asking the name of the archive and quit the program</dd> 
<dt><b>-e, --extract-to=FOLDER</b></dt> 
<dd>Extract archives to the specified folder and quit the program</dd> 
<dt><b>-f, --extract</b></dt> 
<dd>Extract archives asking the destination folder and quit the program</dd> 
<dt><b>-h, --extract-here</b></dt> 
<dd>Extract archives using the archive name as destination folder and quit the program</dd> 
<dt><b>--default-dir=FOLDER</b></dt> 
<dd>Default folder to use for the '--add' and '--extract' commands</dd> 
<dt><b>--force</b></dt> 
<dd>Create destination folder without asking confirmation</dd>
</dl>
<p>This program also accepts the standard GNOME and GTK options.</p> <h2>AUTHORS</h2>
<p><b>file-roller</b> is written by Paolo Bacchilega &lt;paolo.bacch@tin.it&gt;.</p>
<p>This manual page was written by Sven Arvidsson &lt;sa@whiz.se&gt;, for the Debian project (but may be used by others).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-gtk-options/">gtk-options</a></b>(7), <b><a href="/docs/linux/man/7-gnome-options/">gnome-options</a></b>(7)</p>
<p>The online documentation available through the program's <i>Help</i> menu.</p>
