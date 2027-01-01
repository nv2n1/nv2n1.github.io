---

title: "texmacs(1)"
name: "texmacs"
section: "1"
letter: "t"
url: "/docs/linux/man/1-texmacs/"
description: "texmacs – GNU project TeXmacs WYSIWYG scientific text editor"
---

<p>texmacs – GNU project TeXmacs WYSIWYG scientific text editor</p> <h2>SYNOPSIS</h2>
<pre><code>texmacs [OPTION]... [SOURCE]...</code></pre><h2>INTRODUCTION</h2>
<p>GNU TeXmacs is a free scientific text editor, which was both inspired by TeX and GNU Emacs. The editor allows you to write structured documents via a WYSIWYG (what-you-see-is-what-you-get) and user friendly interface. New styles may be created by the user. The program implements high-quality typesetting algorithms and TeX fonts, which help you to produce professionally looking documents.</p>
<p>The high typesetting quality still goes through for automatically generated formulas, which makes TeXmacs suitable as an interface for computer algebra systems. TeXmacs also supports the Guile/Scheme extension language, so that you may customize the interface and write your own extensions to the editor.</p>
<p>TeXmacs currently runs on PC's and PPC's under Gnu/linux (a &gt;200MHz processor and &gt;32Mb of memory are recommended) and on sun computers. Converters exist for TeX/LaTeX and they are under development for Html/Mathml/Xml. In the future, TeXmacs is planned to evoluate towards a complete scientific office suite, with spreadsheet capacities, a technical drawing editor and a presentation mode.</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><b>-b [file]</b>, <b>--initialize-buffer [file]</b></dt> 
<dd>Uses [file] as a guile/scheme initialization file for TeXmacs buffers.</dd> 
<dt><b>-c [in] [out]</b>, <b>--convert [in] [out]</b></dt> 
<dd>Convert input file [in] into output file [out]. The file formats are determined automatically from the suffixes and as a function of the contents of [in]. The argument list may contain several conversion instructions and you will usually want to use this option in combination with --quit.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Display most important debugging information.</dd> 
<dt><b>--debug-events</b></dt> 
<dd>Display all widget events.</dd> 
<dt><b>--debug-io</b></dt> 
<dd>Display all communicated data between TeXmacs and extern systems.</dd> 
<dt><b>--debug-all</b></dt> 
<dd>Turn all debugging flags on.</dd> 
<dt><b>--delete-cache</b></dt> 
<dd>This option deletes all files in the TeXmacs cache. TeXmacs uses several caches for speeding up font, file, directory and style file loading. However, these optimizations may be incorrect when the user manually changes files in the TeXmacs distribution or when new fonts are added. This is rarely the case for normal users, but sometimes necessary for TeXmacs developers.</dd> 
<dt><b>--delete-doc-cache</b></dt> 
<dd>This option is similar to --delete-cache, but only deletes the cache for accelerated help file loading.</dd> 
<dt><b>--delete-file-cache</b></dt> 
<dd>This option is similar to --delete-cache, but only deletes the cache for accelerated file loading.</dd> 
<dt><b>--delete-font-cache</b></dt> 
<dd>This option is similar to --delete-cache, but only deletes the cache for accelerated font loading.</dd> 
<dt><b>--delete-style-cache</b></dt> 
<dd>This option is similar to --delete-cache, but only deletes the cache for accelerated style file loading.</dd> 
<dt><b>-fn [font]</b>, <b>--font [font]</b></dt> 
<dd>Sets the default TeX fonts for menus and so to [font]. The [font] is of the form [name], [name][size] or [name][size]@[dpi]. For instance, ecss11@400 would give a sans serif font at 400 dpi. By default, the [size] is 11 and the [dpi] 300.</dd> 
<dt><b>-g [geom]</b>, <b>--geometry [geom]</b></dt> 
<dd>Suggested geometry for TeXmacs windows. Here [geom] may be a size [width x height] in pixels, like in `texmacs -g 600x480'. It may also take the form [width x height [+|-] xoff [+|-] yoff], like in `texmacs -g 800x600-100+100'.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message, which lists the command line options of TeXmacs.</dd> 
<dt><b>-i [file]</b>, <b>--initialize [file]</b></dt> 
<dd>Uses [file] as a guile/scheme initialization file for TeXmacs.</dd> 
<dt><b>-Oc</b>, <b>--no-char-clipping</b></dt> 
<dd>Faster but less perfect displaying of anti-aliased fonts.</dd> 
<dt><b>+Oc</b>, <b>--char-clipping</b></dt> 
<dd>High quality displaying of anti-aliased fonts (default).</dd> 
<dt><b>-p</b>, <b>--path</b></dt> 
<dd>Echo the TeXmacs path.</dd> 
<dt><b>-q</b>, <b>--quit</b></dt> 
<dd>Shortcut for the option -x &quot;(quit-TeXmacs)&quot;.</dd> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>Reverse video mode. This mode inverts and weakens the intensity of all colors. This option is only available as a global start-up option. You cannot change it while running TeXmacs.</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>Silent execution: less messages to standard output.</dd> 
<dt><b>-S</b>, <b>--setup</b></dt> 
<dd>Rerun the setup program before starting TeXmacs. The setup program analyzes your TeX/LaTeX distribution and the plugins which are installed on your system.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display the current TeXmacs version.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Display some informative messages.</dd> 
<dt><b>-x</b>, <b>--execute [cmd]</b></dt> 
<dd>Execute the scheme command [cmd] just after startup. If you specify several -x options, then the corresponding scheme commands are executed in the same order.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Joris van der Hoeven</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@texmacs.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1999-2005 Joris van der Hoeven <br/> This is free software; see the source for copying conditions. GNU TeXmacs comes with NO WARRANTY WHATSOEVER; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>The full documentation for GNU TeXmacs can be accessed through the help menu when starting up the editor. You may also access the online documentation from inside the editor. The TeXmacs website at &lt;https://www.texmacs.org&gt; can be consulted for additional information. The TeXmacs web pages are also available at &lt;http://www.gnu.org/software/texmacs&gt;.</p>
