---

title: "gedit(1)"
name: "gedit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gedit/"
description: "gedit – a general-purpose text editor"
---

<p><b>gedit</b> - a general-purpose text editor</p>
 <h2>SYNOPSIS</h2>
<pre><code>gedit [OPTION...] [FILE...] [+LINE[:COLUMN]]
gedit [OPTION...] -</code></pre><h2>DESCRIPTION</h2>
<p><b>gedit</b> is an easy-to-use and general-purpose text editor. Its development started in 1998, at the beginnings of the GNOME project, with a good integration with that desktop environment.</p>
<p>You can use it to write simple notes and documents, or you can enable more advanced features that are useful for software development.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--encoding</b></dt> 
<dd>Set the character encoding to be used for opening the files listed on the command line.</dd> 
<dt><b>--list-encodings</b></dt> 
<dd>Display list of possible values for the encoding option and exit.</dd> 
<dt><b>--new-window</b></dt> 
<dd>Create a new toplevel window in an existing instance of <b>gedit.</b></dd> 
<dt><b>--new-document</b></dt> 
<dd>Create a new document in an existing instance of <b>gedit.</b></dd> 
<dt><b>-s, --standalone</b></dt> 
<dd>Run <b>gedit</b> in standalone mode.</dd> 
<dt><b>-w, --wait</b></dt> 
<dd>Open files and block the <b>gedit</b> process.</dd> 
<dt><b>--help</b></dt> 
<dd>Prints the command line options.</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit.</dd> 
<dt><b>FILE</b></dt> 
<dd>Specifies the file to open when <b>gedit</b> starts. If this is not specified, <b>gedit</b> will load a blank file with an &quot;Unsaved Document&quot; label. Multiple files can be loaded if they are separated by spaces. <b>gedit</b> also supports handling of remote files. For example, you can pass the location of a webpage to <b>gedit</b> , like &quot;http://www.gnome.org&quot;, or load a file from a FTP server, like &quot;ftp://ftp.gnome.org/robots.txt&quot;.</dd> 
<dt><b>-</b></dt> 
<dd><b>gedit will read from stdin</b></dd> 
<dt><b>+LINE</b></dt> 
<dd>For the first file, go to the line specified by LINE (do not insert a space between the &quot;+&quot; sign and the number). If LINE is missing, go to the last line.</dd> 
<dt><b>COLUMN</b></dt> 
<dd>For the first file, go to the column specified by COLUMN. If COLUMN is missing, go to the first column.  </dd>
</dl> <h2>BUGS</h2>
<p>If you find a bug, please report it at the GNOME bug tracker. See: https://gedit-technology.github.io/apps/gedit/reporting-bugs.html</p> <h2>AUTHORS</h2>
<p>Paolo Borelli <br/> Sébastien Wilmet <br/> Ignacio Casal Quinteiro <br/> Jesse van den Kieboom <br/> Paolo Maggi <br/> and many others.</p>
