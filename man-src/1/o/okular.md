---

title: "okular(1)"
name: "okular"
section: "1"
letter: "o"
url: "/docs/linux/man/1-okular/"
description: "okular – a universal document viewer"
---

<p>okular – a universal document viewer</p> <h2>SYNOPSIS</h2>
<pre><code>okular [Okular options] [URL]</code></pre><h2>DESCRIPTION</h2>
<p><b>okular</b> is aimed to show documents in different formats.</p> <h2>OKULAR OPTIONS</h2>
<p><b>-p, --page </b><b></b><i>number</i></p>
<p>Open a page with a given number in the document.</p>
<p><b>--presentation</b></p>
<p>Start the document in presentation mode.</p>
<p><b>--print</b></p>
<p>Start with print dialog.</p>
<p><b>--print-and-exit</b></p>
<p>Start with print dialog and exit after printing.</p>
<p><b>--unique</b></p>
<p>Unique instance control.</p>
<p><b>--noraise</b></p>
<p>Allows to prevent Okular window raising after the start.</p>
<p><b>--find </b><b></b><i>string</i></p>
<p>Tries to find and highlight a given string in the document. Only works if just one document is given as an argument of the okular command.</p>
<p><b>--editor-cmd </b><b></b><i>string</i></p>
<p>Sets the external editor command. You cannot set the editor command in an already running Okular instance. Please note that <b>--unique</b> is not supported when setting the editor command at the commandline.</p> <h2>ARGUMENTS</h2>
<p><b>URL</b></p>
<p>An address of the document to be opened. For PDF, can be given as <i>document_name</i>#<i>named_destination</i> where <i>named_destination</i> is a particular named destination embedded in the document.</p> <h2>FEEDBACK</h2>
<p>On IRC, irc.libera.chat #okular or via email, okular-devel@kde.org or on the web, &lt;<b>https://okular.kde.org/</b>&gt;.</p> <h2>SEE ALSO</h2>
<p>More detailed user documentation is available from <b>help:/okular</b> (either enter this URL into Konqueror, or run <b></b><b>khelpcenter</b><b></b> <b></b><b></b><i>help:/okular</i>).</p>
<p>kf6options(7)</p>
<p>qt6options(7)</p>
<p>There is also further information available at <b>https://okular.kde.org/</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002 Wilco Greven, Christophe Devriese</p>
<p>Copyright (c) 2004-2005 Enrico Ros</p>
<p>Copyright (c) 2005 Piotr Szymanski</p>
<p>Copyright (c) 2004-2012 Albert Astals Cid</p>
<p>Copyright (c) 2006-2009 Pino Toscano</p>
<p>License: GNU General Public Version 2 &lt;<b>https://www.gnu.org/licenses/gpl-2.0.html</b>&gt;</p> <h2>AUTHOR</h2>
<p><b>Yuri Chornoivan</b> &lt;yurchor@ukr.net&gt;</p>
<p>Okular man page.</p>
