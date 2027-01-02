---
title: "gri(1)"
name: "gri"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gri/"
description: "gri – scientific graphics language"
---

<p>gri – scientific graphics language</p> <h2>SYNOPSIS</h2>
<pre><code>gri [ OPTIONS ] [ CommandFile [ optional_arguments ]]</code></pre><h2>DESCRIPTION</h2>
<p>Gri is a programming language for scientific graphics. It can make x-y graphs, contour-graphs, and image graphs. In addition, Gri has a full suite of low-level graphical elements and sufficient programming capabilities (loops, subroutines, etc) to permit complex customization.</p>
<p>Gri is not point-click. In some ways it is analogous to TeX. Extensive power rewards tolerance of a modest learning curve.</p>
 <h2>OPTIONS</h2>
<p>If a command file (CommandFile) is named, commands are read from that file; otherwise they are read from the keyboard. If a command file is named, then a file in which to store the PostScript output may also be named; otherwise it is stored in a file named by substituting the .ps extension instead of .gri in CommandFile. If no command file is named, the output is named gri-00.ps (or gri-01.ps if gri-00.ps exists, etc).</p>
<p>There are 3 special forms that do no graphing:</p>
<p>`gri <b>-creator</b> postscript_file'</p>
<dl> 
 
<dd>Extracts the Gri commands that created the Gri PostScript file.</dd>
</dl>
<p>`gri <b>-help</b>' or `gri <b>-h</b>'</p>
<dl> 
 
<dd>Prints this help message.</dd>
</dl>
<p>`gri <b>-version</b>' or `gri <b>-v</b>'</p>
<dl> 
 
<dd>Prints the version number of Gri.</dd>
</dl>
<p>In normal usage, where drawing is expected, Gri takes these options:</p>
<p><b>-batch</b> or <b>-b</b></p>
<dl> 
 
<dd>Stops printing of prompts and hints.</dd>
</dl>
<p><b>-chatty[N]</b> or <b>-c[N]</b></p>
<dl> 
 
<dd>Let gri print info messages</dd>
</dl>
<p><b>-debug</b> or <b>-d</b></p>
<dl> 
 
<dd>Turns debugging on (sets variable ..debug.. to value 1).</dd>
</dl>
<p><b>-warn_offpage</b></p>
<dl> 
 
<dd>Warn if any item is drawn far off a 8.5x11 inch page. (This is the default.)</dd>
</dl>
<p><b>-nowarn_offpage</b></p>
<dl> 
 
<dd>Don't warn if any item is drawn far off a 8.5x11 inch page</dd>
</dl>
<p><b>-directory</b> pathname</p>
<dl> 
 
<dd>Specifies the directory where Gri looks for startup files; otherwise it looks in /opt/gri/lib or at whatever directory is defined in configure shellscript, at compile time.</dd>
</dl>
<p><b>-directory_default</b></p>
<dl> 
 
<dd>Reports directory where gri.cmd should be found, if not supplied by <b>-directory</b>.</dd>
</dl>
<p><b>-no_bounding_box</b></p>
<dl> 
 
<dd>Make bounding-box be full page.</dd>
</dl>
<p><b>-no_expecting</b></p>
<dl> 
 
<dd>Prevent warning message if `expecting version .n.' command is missing.</dd>
</dl>
<p><b>-no_startup_message</b></p>
<dl> 
 
<dd>Stops printing of startup message.</dd>
</dl>
<p><b>-publication</b> or <b>-p</b></p>
<dl> 
 
<dd>Sets the builtin variable ..publication.. to 1; normally it is 0. One might use if statements (`if !..publication..' ...) on drafts.</dd>
</dl>
<p><b>-superuser</b> or <b>-s</b></p>
<dl> 
 
<dd>Used only by Gri programmers (who can check the value with the C function `superuser()'.) An optional value can be supplied without spaces (e.g. `-s2') to set the debugging level. Flags are listed below; add flags to get several actions at once</dd> 
 
<dd>1: print cmdline before/after substituting synonyms <p>2: print cmdline before/after substituting rpn expressions</p> <p>4: print new commands being defined</p> <p>8: print system commands and `open &quot;... | &quot;' commands before</p> </dd> 
 
<dd>they are passed to the system</dd> 
 
<dd>128: for author's use only <p>256: for author's use only</p> </dd> 
 
<dd>Note that all flags are equal to 2 raised to an integer power. Since the flag values are detected by a bitwise OR, you can combine flags by adding; thus specifying a flag of 5 yields flags 1 and 4 together; specifying 15 yields flags 1, 2, 4 and 8.</dd>
</dl>
<p><b>-trace</b> or <b>-t</b></p>
<dl> 
 
<dd>Makes Gri print out command lines as they are executed.</dd>
</dl>
<p><b>-true</b> or <b>-y</b></p>
<dl> 
 
<dd>Makes Gri think the answer to all `query's is RETURN.</dd>
</dl> <h2>SEE ALSO</h2>
<p>For more information, please consult online <i>info</i> and <i>html</i> manuals.</p>
<p>The <i>info</i> manual included in the main <b>gri</b> Debian package is normally accessed by typing</p>
<p><b>info gri</b></p>
<p>(or from within Emacs' own info).</p>
<p>There are also <i>reference cards</i> in postscript format. See <b>/usr/share/doc/gri/*refcard.ps</b></p>
<p>The Debian package <b>gri-html-doc</b> provides the <i>html</i> manual, which when installed is then located at</p>
<dl> 
 
<dd><b>/usr/share/doc/gri/html/index.html</b></dd>
</dl>
<p>or, if you have a web server installed, at</p>
<dl> 
 
<dd><b>http://localhost/doc/gri/html/index.html</b></dd>
</dl>
<p>The HTML manual is accessible via <i>dwww</i> and <i>dhelp</i> Debian help interfaces. The <i>html</i> FAQ is located at</p>
<dl> 
 
<dd><b>/usr/share/doc/gri/html/FAQ.html</b></dd>
</dl>
<p>The <b>gri-html-doc</b> package also includes <i>examples</i> in <b>/usr/share/doc/gri/examples/</b> which are described in the manual, and are included as a quick start primer.</p>
<p>The <b>gri-pdf-doc</b> package is a <i>PDF</i> version of the manual suitable for printing.</p>
 <h2>GRI_MERGE AND GRI_UNPAGE COMMANDS</h2>
<p>Two Perl scripts are provided with Gri to manipulate the PostScript output.</p>
<p><i>gri_merge</i> is used to merge multiple Gri output files into a single PostScript file. See <b>gri_merge -h</b> and its man page for usage information.</p>
<p><i>gri_unpage</i> is used is split a multi-page Gri output file (in which the <b>new page</b> command was used) into separate PostScript files, one for each page.</p>
<p>See their respective man pages.</p>
 <h2>EMACS SUPPORT</h2>
<p>An <i>emacs</i> mode is provided with Gri. It is documented in the gri Info or HTML manual.</p>
<p>The mode is installed automatically in Debian by the elisp file:</p>
<p><b>/etc/emacs/site-start.d/50gri-el.el</b></p>
<p>The emacs mode itself is <i>gri-mode.el</i> and is installed on Debian as <b>/usr/share/emacs/site-lisp/gri-mode.el</b></p>
<p>Byte-compiled versions of this file are produced for every flavour of Emacs that is installed, and are located in places like <b>/usr/share/emacs/23.1/site-lisp/gri-el/gri-mode.elc</b></p>
 <h2>SEE ALSO</h2>
<p><b>gri_merge(1), gri_unpage(1)</b></p>
 <h2>AUTHOR</h2>
<p>Gri (c) 1991-2010 Dan Kelley &lt;Dan.Kelley@Dal.CA&gt;</p>
<p>This manual page by Peter S Galbraith &lt;psg@debian.org&gt;.</p>
