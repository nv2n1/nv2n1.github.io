---

title: "kig(1)"
name: "kig"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kig/"
description: "kig – An interactive geometry program by KDE"
---

<p>kig – An interactive geometry program by KDE</p> <h2>SYNOPSIS</h2>
<pre><code>kig [-c, --convert-to-native [-o, --outfile filename]] [options]</code></pre><h2>DESCRIPTION</h2>
<p>Kig is an application for interactive geometry. It is intended to serve two purposes:</p>

<p>•To allow students to interactively explore mathematical figures and concepts using the computer;</p>

<p>•To serve as a WYSIWYG tool for drawing mathematical figures and including them in other documents.</p>
<p>With this program you can do geometry on a computer just like you would on a blackboard in a classroom. However the program allows you to move and change parts of a geometrical drawing so that you can see how other parts change as a result.</p>
<p>Kig supports loci and user-defined macros. It also imports and exports both to and from foreign file formats including Cabri, Dr. Geo, KGeo, KSeg and XFig.</p>
<p>This application is part of the official KDE edutainment module.</p> <h2>OPTIONS</h2>
<p><b>-c, --convert-to-native</b></p>
<p>Do not show a GUI. Instead convert the specified file to native Kig format. The native Kig file will be written to standard output unless <b>--outfile</b> is passed.</p>
<p><b>-o, --outfile </b><b></b><i>filename</i></p>
<p>Used with <b>--convert-to-native</b> to specify where to save the newly created Kig file. Not specifying this option, or providing a filename of - will output the file to standard output.</p> <h2>SEE ALSO</h2>
<p>More detailed user documentation is available from <b>help:/kig</b> (either enter this URL into Konqueror, or run <b></b><b>khelpcenter</b><b> </b><b></b><i>help:/kig</i>).</p>
<p>There is also further information available at the <b>KDE Education website</b>[1].</p> <h2>AUTHORS</h2>
<p>Kig was written by Dominique Devriese &lt;devriese@kde.org&gt;, Maurizio Paolini &lt;paolini@dmf.bs.unicatt.it&gt;, Franco Pasquarelli &lt;pasqui@dmf.bs.unicatt.it&gt;, Pino Toscano &lt;toscano.pino@tiscali.it&gt;, David E. Narvaez &lt;david.narvaez@computer.org&gt;, and others.</p>
<p>This man page based on the one prepared for Debian® by Ben Burton &lt;bab@debian.org&gt;.</p> <h2>AUTHOR</h2>
<p><b>Ben Burton</b> &lt;bab@debian.org&gt;</p>
<p>Author.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>KDE Education website</dd>
</dl>
<p>https://edu.kde.org/kig/</p>
