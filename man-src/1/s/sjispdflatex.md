---

title: "sjispdflatex(1)"
name: "sjispdflatex"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sjispdflatex/"
description: "bg5latex – Use LaTeX directly on a Big5 encoded .tex file bg5pdflatex – Use pdfLaTeX directly on a Big5 encoded .tex file bg5+latex - Use LaTeX directly on a Big5+ encoded .tex file bg5+pdflatex - Use pdfLaTeX..."
---

<p>bg5latex – Use LaTeX directly on a Big5 encoded .tex file <br/> bg5pdflatex - Use pdfLaTeX directly on a Big5 encoded .tex file <br/> bg5+latex - Use LaTeX directly on a Big5+ encoded .tex file <br/> bg5+pdflatex - Use pdfLaTeX directly on a Big5+ encoded .tex file <br/> cef5latex - Use LaTeX directly on a Big5 encoded .tex file <br/> containing CEF macros <br/> cef5pdflatex - Use pdfLaTeX directly on a Big5 encoded .tex file <br/> containing CEF macros <br/> ceflatex - Use LaTeX directly on a .tex file containing CEF <br/> macros <br/> cefpdflatex - Use pdfLaTeX directly on a .tex file containing CEF <br/> macros <br/> cefslatex - Use LaTeX directly on an SJIS encoded .tex file <br/> containing CEF macros <br/> cefspdflatex - Use pdfLaTeX directly on an SJIS encoded .tex file <br/> containing CEF macros <br/> gbklatex - Use LaTeX directly on a GBK encoded .tex file <br/> gbkpdflatex - Use pdfLaTeX directly on a GBK encoded .tex file <br/> sjislatex - Use LaTeX directly on an SJIS encoded .tex file <br/> sjispdflatex - Use pdfLaTeX directly on an SJIS encoded .tex file</p> <h2>SYNOPSIS</h2>
<pre><code>bg5latex file.tex
bg5pdflatex file.tex
etc.</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly documents the different <b>*latex</b> batch files that come with the CJK LaTeX macro.</p>
<p>The <b>*latex</b> commands are shell scripts that will convert a (Big5(+), GBK or SJIS encoded) .tex file in a .cjk file using the respective <b>*conv</b> command resulting in a .cjk file, and will then run (<b>pdf</b>)<b>latex</b> on the .cjk file.</p>
<p>If you use Big5+ encoding, then use <b>bg5+latex</b> or <b>bg5+pdflatex</b>.</p>
<p>If you use CEF macro's in your Big5 or SJIS encoded file, use <b>cef5latex</b> or <b>cefslatex</b> resp. instead. If it's in plain ASCII, use <b>ceflatex</b>.</p>
<p>If you use GNU/Emacs (&gt;=20), you don't have to use any of these commands: just put the Lisp file &quot;cjk-enc.el&quot; in Emacs' load-path, load the library &quot;cjk-enc&quot; and run &quot;M-x cjk-write-file&quot; to create a .cjk file. Then process the .cjk file with <b>latex</b> or <b>pdflatex</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bg5conv/">bg5conv</a></b>(1), <b>bg5+conv</b>(1), <b><a href="/docs/linux/man/1-cef5conv/">cef5conv</a></b>(1), <b><a href="/docs/linux/man/1-cefconv/">cefconv</a></b>(1), <b><a href="/docs/linux/man/1-cefsconv/">cefsconv</a></b>(1), <b><a href="/docs/linux/man/1-extconv/">extconv</a></b>(1), <b><a href="/docs/linux/man/1-sjisconv/">sjisconv</a></b>(1), the <b>CJK</b> documentation files in /usr/share/doc/latex-cjk-common/.</p> <h2>AVAILABILITY</h2>
<p>The <b>*latex</b> scripts are part of the CJK macro package for LaTeX 2e available at the CTAN hosts and its mirrors, and available for Debian under latex-cjk-chinese and latex-cjk-japanese.</p> <h2>AUTHOR</h2>
<p>The programs mentioned under <b>NAME</b> were written by Werner Lemberg &lt;wl@gnu.org&gt;.</p>
<p>This manual page was written by Danai SAE-HAN &lt;danai.sae-han@edpnet.be&gt; for the Debian project. It is licensed under the GNU General Public License version 2 or higher, of which you can find a copy online at http://www.gnu.org/licenses/gpl.txt or on Debian systems under /usr/share/common-licenses/GPL-2 (part of the &quot;base-files&quot; package).</p>
