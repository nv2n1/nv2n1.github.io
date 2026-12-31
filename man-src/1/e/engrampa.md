---

title: "engrampa(1)"
name: "engrampa"
section: "1"
letter: "e"
url: "/docs/linux/man/1-engrampa/"
description: "Engrampa – Archive Manager for MATE"
---

<p>Engrampa – Archive Manager for MATE</p> <h2>SYNOPSIS</h2>
<pre><code>engrampa [OPTIONS...] [FILES...]</code></pre><h2>DESCRIPTION</h2>
<p>Engrampa is the official archive manager for the MATE Desktop Environment, it is a graphical front-end to archiving utilities such as tar and zip. It is a fork of File Roller.</p>
<dl> 
<dt>Engrampa supports most common operations such as creating, modifying and extracting files from an archive. You can also view the contents of an archive and open files contained within the archive.</dt> 
 
<dt>This manual page briefly documents the <b>engrampa</b> command.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>filename(s)...</b></dt> 
<dd>Specifies the archive file to open when <b>engrampa</b> starts. If this is not specified, <b>engrampa</b> will start with a blank window and you may open an archive from the menu or by using the shortcut CTRL+O.</dd> 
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
<dt><b>--display=DISPLAY</b></dt> 
<dd>X display to use.</dd> 
<dt><b>-?, --help</b></dt> 
<dd>Print standard command line options.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Print all command line options.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the application's version.</dd>
</dl>
<p>This program also accepts the standard GTK options.</p>
 <h2>EXAMPLES</h2>
<p><b>engrampa -h matelivecd.iso</b></p>
<p>Extract matelivecd.iso to ./matelivecd in the current working directory.</p>
<p><b>engrampa ./matelivecd/* -a matelivecd.tar.gz</b></p>
<p>Create a new gzip compressed tarball archive named matelivecd.tar.gz, containing all the files located in the ./matelivecd directory.</p>
<p><b>engrampa matelivecd.tar.gz</b></p>
<p>Open matelivecd.tar.gz to view and manipulate its contents.</p> <h2>BUGS</h2> <h3>Should you encounter any bugs, they may be reported at:</h3>
<p>http://github.com/mate-desktop/engrampa/issues</p> <h2>AUTHORS</h2> <h3><b>Engrampa</b> is written by Paolo Bacchilega &lt;paolo.bacch@tin.it&gt; and Perberos &lt;perberos@gmail.com&gt;.</h3> <h3>This Man Page has been updated/re-written for the MATE Desktop Environment by:</h3>
<pre>Stefano Karapetsas &lt;stefano@karapetsas.com&gt; (2014)
Adam Erdman &lt;hekel@archlinux.info&gt; (2014)</pre> <h2>HISTORY</h2>
<p>This manual page was originally written for the Debian Project by Sven Arvidsson &lt;sa@whiz.se&gt;, for File Roller. (2007)</p> <h2>SEE ALSO</h2> <h3>Engrampa documentation can be found from the &quot;Help&quot; menu, or by pressing the F1 key.</h3>
<p>Further information may also be available at: http://wiki.mate-desktop.org/docs</p>
