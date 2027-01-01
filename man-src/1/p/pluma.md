---

title: "pluma(1)"
name: "pluma"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pluma/"
description: "Pluma – The MATE Text Editor"
---

<p>Pluma – The MATE Text Editor</p> <h2>SYNOPSIS</h2>
<pre><code>pluma [OPTIONS...] [FILES...]</code></pre><h2>DESCRIPTION</h2>
<p>Pluma is the official text editor of the MATE desktop environment. While aiming at simplicity and ease of use, Pluma is a powerful general purpose text editor. It can be used to create and edit all sorts of text files.</p>
<p>Pluma features a flexible plugin system which can be used to dynamically add new advanced features to Pluma itself.</p>
<p>This manual page briefly documents the <b>pluma</b> command.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>filename(s)...</b></dt> 
<dd>Specifies the file to open when <b>pluma</b> starts. If this is not specified, <b>pluma</b> will start a new, blank file with an &quot;Unsaved Document&quot; label. Multiple files can be loaded if they are separated by spaces. <b>pluma</b> also supports handling of remote files.</dd> 
<dt><b>--display=DISPLAY</b></dt> 
<dd>X display to use.</dd> 
<dt><b>--encoding</b></dt> 
<dd>Set the character encoding to be used for opening the files listed on the command line.</dd> 
<dt><b>--new-window</b></dt> 
<dd>Create a new toplevel window in an existing instance of <b>pluma</b>.</dd> 
<dt><b>--new-document</b></dt> 
<dd>Create a new document in an existing instance of <b>pluma</b>, on the last Pluma window that had focus.</dd> 
<dt><b>+[num]</b></dt> 
<dd>For the first file, go to the line specified by &quot;num&quot; (do not insert a space between the &quot;+&quot; sign and the number). If &quot;num&quot; is missing, go to the last line.</dd> 
<dt><b>--list-encodings</b></dt> 
<dd>Display list of possible values for the encoding option and exit</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit</dd> 
<dt><b>-?, -h, --help</b></dt> 
<dd>Print standard command line options.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Print all command line options.</dd>
</dl>
<p>This program also accepts the standard GTK options.</p>
 <h2>EXAMPLES</h2>
<p><b>pluma --encoding WINDOWS-1252 ftp://ftp.kernel.org/pub/linux/kernel/README</b></p>
<p>Open the Linux Kernel README file from kernel.org's FTP server using Windows-1252 character encoding.</p>
<p><b>pluma +156 http://mate-desktop.org/</b></p>
<p>Open the main web page of mate-desktop.org and jump to line 156.</p>
<p><b>pluma --new-window ~/.bashrc ~/.bash_history</b></p>
<p>Open the current users .bashrc and .bash_history files in a new Pluma window.</p> <h2>BUGS</h2> <h3>Should you encounter any bugs, they may be reported at:</h3>
<p>http://github.com/mate-desktop/pluma/issues</p> <h2>NOTES</h2>
<p>This version of the Pluma Manual Page was written with Pluma. =)</p> <h2>AUTHORS</h2> <h3>This Man Page has been updated/re-written for the MATE Desktop Environment by:</h3>
<p>Adam Erdman &lt;hekel@archlinux.info&gt; (2014)</p> <h2>HISTORY</h2> <h3>Some portions of this manual were originally written by Gedit's previous developers, to accompany it in the GNOME Desktop Environment by:</h3>
<pre>Paolo Maggi &lt;paolo@gnome.org&gt;
Paolo Borelli &lt;pborelli@katamail.com&gt;
James Willcox &lt;jwillcox@gnome.org&gt;
Federico Mena Quintero &lt;federico@novell.com&gt;
Chema Celorio
(2000-2010)</pre> <h2>SEE ALSO</h2> <h3>Pluma documentation can be found from the &quot;Help&quot; menu, or by pressing the F1 key.</h3>
<p>Further information may also be available at: http://wiki.mate-desktop.org/docs</p>
