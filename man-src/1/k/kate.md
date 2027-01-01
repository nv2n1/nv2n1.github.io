---

title: "kate(1)"
name: "kate"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kate/"
description: "kate – Advanced text editor by KDE"
---

<p>kate – Advanced text editor by KDE</p> <h2>SYNOPSIS</h2>
<pre><code>kate [-s, --start name] [--startanon] [-n, --new] [-b, --block] [-p, --pid pid] [-e, --encoding name] [-l, --line line] [-c, --column column] [-i, --stdin] [--tempfile] [file]</code></pre><h2>DESCRIPTION</h2>
<p>Kate is the KDE Advanced Text Editor.</p>
<p>Kate also provides the editor part for various applications, under the name KWrite.</p>
<p>Some of Kate's many features include configurable syntax highlighting for languages ranging from C and C++ to HTML to bash scripts, the ability to create and maintain projects, a multiple document interface (MDI), and a self-contained terminal emulator.</p>
<p>But Kate is more than a programmer's editor. Its ability to open several files at once makes it ideal for editing UNIX®'s many configuration files. This document was written in Kate.</p> <h2>OPTIONS</h2>
<p><b>-s</b>, <b>--start</b> <i>name</i></p>
<p>Start Kate with a given session.</p>
<p><b>--startanon</b></p>
<p>Start Kate with a new anonymous session, implies <b>-n</b>.</p>
<p><b>-n</b>, <b>--new</b></p>
<p>Force start of a new Kate instance (is ignored if <b>start</b> is used and another Kate instance already has the given session opened), forced if no parameters and no URLs are given at all.</p>
<p><b>-b</b>, <b>--block</b></p>
<p>If using an already running Kate instance, block until it exits, if URLs given to open.</p>
<p><b>-p, --pid</b> <i> pid</i></p>
<p>Only try to reuse kate instance with this <i>pid</i> (is ignored if <b>start</b> is used and another Kate instance already has the given session opened).</p>
<p><b>-e, --encoding</b> <i> name</i></p>
<p>Set encoding for the file to open.</p><p>You can use this to force a file opened in utf-8 format, for instance. (The command <b>iconv -l</b> provides a list of encodings, which may be helpful to you.)</p> <p><b>-l, --line</b> <i> line</i></p>
<p>Navigate to this line.</p>
<p><b>-c, --column</b> <i> column</i></p>
<p>Navigate to this column.</p>
<p><b>-i, --stdin</b></p>
<p>Read the contents of stdin.</p>
<p><b>--tempfile</b></p>
<p>The files/URLs opened by the application will be deleted after use.</p>
<p><b></b><i>file</i></p>
<p>File to open.</p> <h2>SEE ALSO</h2>
<p>More detailed user documentation is available from <b>help:/kate</b> (either enter this URL into Konqueror, or run <b></b><b>khelpcenter</b><b></b> <b></b><b></b><i>help:/kate</i>).</p>
<p>kf6options(7)</p>
<p>qt6options(7)</p>
<p>There is also further information available at the <b>Kate website</b>[1].</p> <h2>EXAMPLES</h2>
<p>To open a file named source.cpp at column 15, line 25, in an existing Kate window, you could use:</p>
 <pre><b></b><b>kate</b><b> </b><b></b><b>-c 15</b><b> </b><b></b><b>-l 25</b><b> </b><b>source.cpp</b></pre> <p>If you have an active internet connection, you can take advantage of KDE's network transparency to open a file from an FTP site. If you do not have write permission on the remote server, the file will be opened read only and you will be prompted for a local filename to save to if you make changes. If you do have write permission, changes will be saved transparently over the network.</p>
 <pre><b></b><b>kate</b><b> </b><b></b><b></b><i></i><b>ftp://ftp.kde.org/pub/kde/</b><i>README</i></pre> <h2>AUTHORS</h2>
<p>The maintainer of Kate is Christoph Cullmann &lt;cullmann@kde.org&gt;. A comprehensive list of authors and contributors is available in the complete user manual mentioned above.</p> <h2>AUTHOR</h2>
<p><b>Lauri Watts</b> &lt;lauri@kde.org&gt;</p>
<p>Author.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Kate website</dd>
</dl>
<p>https://kate-editor.org/</p>
