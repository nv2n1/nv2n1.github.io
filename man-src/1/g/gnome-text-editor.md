---

title: "gnome-text-editor(1)"
name: "gnome-text-editor"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnome-text-editor/"
description: "gedit – text editor for the GNOME Desktop"
---

<p> <code>gedit</code> &#8211; text editor for the GNOME Desktop</p>
<h2>SYNOPSIS</h2>
<p> <code>gedit</code> [<i>OPTION</i>&#8230;] [<i>FILE</i>&#8230;] [+<i>LINE</i>[:<i>COLUMN</i>]]<br/>
 <code>gedit</code> [<i>OPTION</i>&#8230;] &#8211; </p>
<h2>DESCRIPTION</h2>
<p> <code>gedit</code> is the official text editor of the GNOME desktop environment. </p>
<p> While aiming at simplicity and ease of use, <code>gedit</code> is a powerful general purpose text editor. It can be used to create and edit all kinds of text files. </p>
<p> <code>gedit</code> features a flexible plugin system which can be used to dynamically add new advanced features to <code>gedit</code> itself. </p>
<h2>OPTIONS</h2>
<p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</p>
<dl>
<dt><code>--encoding</code></dt>
<dd> Set the character encoding to be used for opening the files listed on the command line.</dd>
<dt><code>--list-encodings</code></dt>
<dd> Display list of possible values for the encoding option and exit.</dd>
<dt><code>--new-window</code></dt>
<dd> Create a new toplevel window in an existing instance of <code>gedit.</code></dd>
<dt><code>--new-document</code></dt>
<dd> Create a new document in an existing instance of <code>gedit.</code></dd>
<dt><code>-s, --standalone</code></dt>
<dd> Run <code>gedit</code> in standalone mode.</dd>
<dt><code>-w, --wait</code></dt>
<dd> Open files and block the <code>gedit</code> process.</dd>
<dt><code>--help</code></dt>
<dd> Prints the command line options.</dd>
<dt><code>--version</code></dt>
<dd> Output version information and exit.</dd>
<dt><code>FILE</code></dt>
<dd> Specifies the file to open when <code>gedit</code> starts. If this is not specified, <code>gedit</code> will load a blank file with an &quot;Unsaved Document&quot; label. Multiple files can be loaded if they are separated by spaces. <code>gedit</code> also supports handling of remote files. For example, you can pass the location of a webpage to <code>gedit</code> , like &quot;<a rel="nofollow" href="http://www.gnome.org">http://www.gnome.org</a>&quot;, or load a file from a FTP server, like &quot;<a href="ftp://ftp.gnome.org/robots.txt">ftp://ftp.gnome.org/robots.txt</a>&quot;.</dd>
<dt><code>--</code></dt>
<dd> <code>gedit will read from stdin</code></dd>
<dt><code>+LINE</code></dt>
<dd> For all the files specified on command line, go to the line specified by LINE (do not insert a space between the &quot;+&quot; sign and the number). If LINE is missing, go to the last line.</dd>
<dt><code>COLUMN</code></dt>
<dd> For all the files specified on command line, go to the column specified by COLUMN. If COLUMN is missing, go to the first column. </dd>
</dl>
<h2>BUGS</h2>
<p> If you find a bug, please report it at the GNOME bug tracker. See <a rel="nofollow" href="https://wiki.gnome.org/Apps/Gedit/ReportingBugs.">https://wiki.gnome.org/Apps/Gedit/ReportingBugs.</a></p>
<h2>AUTHORS</h2>
<p> Paolo Maggi (paolo [at] gnome.org)</p>
<dl>
<dt>Paolo Borelli (pborelli [at] gnome.org)</dt>
<dt>Steve Frécinaux (code [at] istique.net)</dt>
<dt>Jesse van den Kieboom (jessevdk [at] gnome.org)</dt>
<dt>Ignacio Casal Quinteiro &lt;icq [at] gnome.org&gt;</dt>
<dt>James Willcox (jwillcox [at] gnome.org)</dt>
<dt>Federico Mena Quintero (federico [at] novell.com)</dt>
<dt>Chema Celorio</dt>
</dl>
