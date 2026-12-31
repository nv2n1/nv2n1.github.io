---

title: "calibre(1)"
name: "calibre"
section: "1"
letter: "c"
url: "/docs/linux/man/1-calibre/"
description: "calibre – calibre"
---

<p>calibre – calibre</p> 
<pre>calibre [options] [path_to_ebook or calibre url ...]
</pre>
<p>Launch the main <b>calibre</b> Graphical User Interface and optionally add the e-book at path_to_ebook to the database. You can also specify <b>calibre</b> URLs to perform various different actions, than just adding books. For example:</p>
<p><b>calibre</b>://view-book/test_library/1842/epub</p>
<p>Will open the book with id 1842 in the EPUB format from the library &quot;test_library&quot; in the <b>calibre</b> E-book viewer. Library names are the folder names of the libraries with spaces replaced by underscores. A full description of the various URL based actions is in the User Manual.</p>
<p>Whenever you pass arguments to <b>calibre</b> that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <h2>[OPTIONS]</h2> <dl> 
<dt><b>--detach</b></dt> 
<dd>Detach from the controlling terminal, if any (Linux only)</dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>show this help message and exit</dd>
</dl><dl> 
<dt><b>--ignore-plugins</b></dt> 
<dd>Ignore custom plugins, useful if you installed a plugin that is preventing calibre from starting</dd>
</dl><dl> 
<dt><b>--no-update-check</b></dt> 
<dd>Do not check for updates</dd>
</dl><dl> 
<dt><b>--shutdown-running-calibre, -s</b></dt> 
<dd>Cause a running calibre instance, if any, to be shutdown. Note that if there are running jobs, they will be silently aborted, so use with care.</dd>
</dl><dl> 
<dt><b>--start-in-tray</b></dt> 
<dd>Start minimized to system tray.</dd>
</dl><dl> 
<dt><b>--verbose, -v</b></dt> 
<dd>Ignored, do not use. Present only for legacy reasons</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>show program<b>'</b>s version number and exit</dd>
</dl><dl> 
<dt><b>--with-library</b></dt> 
<dd>Use the library located at the specified path.</dd>
</dl><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>Kovid Goyal</p>
