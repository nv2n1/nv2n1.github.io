---
title: "xindy(1)"
name: "xindy"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xindy/"
description: "xindy – create sorted and tagged index from raw index"
---

<p>xindy – create sorted and tagged index from raw index</p> <h2>SYNOPSIS</h2>
<pre><code> xindy [-V?h] [-qv] [-d magic] [-o outfile.ind] [-t log] \
       [-L lang] [-C codepage] [-M module] [-I input] \
       [--interactive] [--mem-file=xindy.mem] \
       [idx0 idx1 ...]</code></pre><h3>GNU-Style Long Options for Short Options:</h3><pre><code> -V / --version
 -? / -h / --help
 -q / --quiet
 -v / --verbose
 -d / --debug          (multiple times)
 -o / --out-file
 -t / --log-file
 -L / --language
 -C / --codepage
 -M / --module         (multiple times)
 -I / --input-markup   (supported: latex, xelatex, omega, xindy)</code></pre><h2>DESCRIPTION</h2>
<p><b>xindy</b> is the formatter-indepedent command of xindy, the flexible indexing system. It takes a raw index as input, and produces a merged, sorted and tagged index. Merging, sorting, and tagging is controlled by xindy style files.</p>
<p>Files with the raw index are passed as arguments. If no arguments are passed, the raw index will be read from standard input.</p>
<p><b>xindy</b> is completely described in its manual that you will find on its Web Site, http://www.xindy.org/. A good introductionary description appears in the indexing chapter of the LaTeX Companion (2nd ed.)</p>
<p>If you want to produce an index for LaTeX documents, the command <b>texindy</b>(1) is probably more of interest for you. It is a wrapper for <b>xindy</b> that turns on many LaTeX conventions by default.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;--version&quot; / <b>-V</b></dt> 
<dd>output version numbers of all relevant components and exit.</dd> 
<dt>&quot;--help&quot; / <b>-h</b> / <b>-?</b></dt> 
<dd>output usage message with options explanation.</dd> 
<dt>&quot;--quiet&quot; / <b>-q</b></dt> 
<dd>Don't output progress messages. Output only error messages.</dd> 
<dt>&quot;--verbose&quot; / <b>-v</b></dt> 
<dd>Output verbose progress messages.</dd> 
<dt>&quot;--debug&quot; <i>magic</i> / <b>-d</b> <i>magic</i></dt> 
<dd>Output debug messages, this option may be specified multiple times. <i>magic</i> determines what is output:  <pre> magic          remark
 ------------------------------------------------------------
 script         internal progress messages of driver scripts
 keep_tmpfiles  don't discard temporary files
 markup         output markup trace, as explained in xindy manual
 level=n        log level, n is 0 (default), 1, 2, or 3
    </pre> </dd> 
<dt>&quot;--out-file&quot; <i>outfile.ind</i> / <b>-o</b> <i>outfile.ind</i></dt> 
<dd>Output index to file <i>outfile.ind</i>. If this option is not passed, the name of the output file is the base name of the first argument and the file extension <i>ind</i>. If the raw index is read from standard input, this option is mandatory.</dd> 
<dt>&quot;--log-file&quot; <i>log.ilg</i> / <b>-t</b> <i>log.ilg</i></dt> 
<dd>Output log messages to file <i>log.ilg</i>. These log messages are independent from the progress messages that you can influence with &quot;--debug&quot; or &quot;--verbose&quot;.</dd> 
<dt>&quot;--language&quot; <i>lang</i> / <b>-L</b> <i>lang</i></dt> 
<dd>The index is sorted according to the rules of language <i>lang</i>. These rules are encoded in a xindy module created by <i>make-rules</i>. <p>If no input encoding is specified via &quot;--codepage&quot; or enforced by input markup, a xindy module for that language is searched with a latin, a cp, an iso, ascii, or utf8 encoding, in that order.</p> <p>Language modules are either placed in the <i>lang</i> or in the <i>contrib/lang</i> sub-directory of the modules base directory.</p> </dd> 
<dt>&quot;--codepage&quot; <i>enc</i> / <b>-C</b> <i>enc</i></dt> 
<dd>The raw input is in input encoding <i>enc</i>. This information is used to select the correct xindy sort module and output encoding of letter group headings. <p>When &quot;xelatex&quot; or &quot;omega&quot; input markup is used, &quot;utf8&quot; is always used as codepage, then this option is ignored.</p> <p>If raw input is in LICR, <b>texindy</b>(1) should be used instead of <b>xindy</b>(1). It will activate a mapping of <i>inputenc</i> encoding for &quot;latex&quot; input markup to the chosen raw input codepage.</p> </dd> 
<dt>&quot;--module&quot; <i>module</i> / <b>-M</b> <i>module</i></dt> 
<dd>Load the xindy module <i>module.xdy</i>. This option may be specified multiple times. The modules are searched in the xindy search path that can be changed with the environment variable &quot;XINDY_SEARCHPATH&quot;.</dd> 
<dt>&quot;--input-markup&quot; <i>input</i> / <b>-I</b> <i>input</i></dt> 
<dd>Specifies the input markup of the raw index. Supported values for <i>input</i> are &quot;latex&quot;, &quot;xelatex&quot;, &quot;omega&quot;, and &quot;xindy&quot;. <p>&quot;latex&quot; and &quot;xelatex&quot; input markup is the one that is emitted by default from the LaTeX kernel, or by the &quot;index&quot; macro package of David Jones. ^^-notation of single byte characters is supported. Remapping of LICR-encoded characters is not done; use <b>texindy</b>(1) for that. Use input markup &quot;latex&quot; if you use standard LaTeX or pdfLaTeX and use input markup &quot;xelatex&quot; if you use XeLaTeX or LuaLaTeX.</p> <p>&quot;omega&quot; input markup is like &quot;latex&quot; input markup, but with Omega's ^^-notation as encoding for non-ASCII characters.</p> <p>&quot;xindy&quot; input markup is specified in the xindy manual.</p> </dd> 
<dt>&quot;--interactive&quot;</dt> 
<dd>Start xindy in interactive mode. You will be in a xindy read-eval-loop where xindy language expressions are read and evaluated interactively.</dd> 
<dt>&quot;--mem-file&quot; <i>xindy.mem</i></dt> 
<dd>This option is only usable for developers or in very rare situations. The compiled xindy kernel is stored in a so-called <i>memory file</i>, canonically named <i>xindy.mem</i>, and located in the xindy library directory. This option allows to use another xindy kernel.</dd>
</dl> <h2>SUPPORTED LANGUAGES / CODEPAGES</h2>
<p>The following languages are supported:</p> <h3>Latin scripts</h3>
<pre> albanian      gypsy             portuguese
 croatian      hausa             romanian
 czech         hungarian         russian-iso
 danish        icelandic         slovak-small
 english       italian           slovak-large
 esperanto     kurdish-bedirxan  slovenian
 estonian      kurdish-turkish   spanish-modern
 finnish       latin             spanish-traditional
 french        latvian           swedish
 general       lithuanian        turkish
 german-din    lower-sorbian     upper-sorbian
 german-duden  norwegian         vietnamese
 greek-iso     polish
</pre>
<p>German recognizes two different sorting schemes to handle umlauts: normally, &quot;ä&quot; is sorted like &quot;ae&quot;, but in phone books or dictionaries, it is sorted like &quot;a&quot;. The first scheme is known as <i>DIN order</i>, the second as <i>Duden order</i>.</p>
<p>&quot;*-iso&quot; language names assume that the raw index entries are in ISO 8859-9 encoding.</p>
<p>&quot;gypsy&quot; is a northern Russian dialect.</p> <h3>Cyrillic scripts</h3>
<pre> belarusian    mongolian         serbian
 bulgarian     russian           ukrainian
 macedonian
</pre> <h3>Other scripts</h3>
<pre> greek         klingon
</pre> <h3>Available Codepages</h3>
<p>This is not yet written. You can look them up in your xindy distribution, in the <i>modules/lang/language/</i> directory (where <i>language</i> is your language). They are named <i>variant-codepage-lang.xdy</i>, where <i>variant-</i> is most often empty (for german, it's &quot;din5007&quot; and &quot;duden&quot;; for spanish, it's &quot;modern&quot; and &quot;traditional&quot;, etc.)</p>

<pre> &lt; Describe available codepages for each language &gt;
 &lt; Describe relevance of codepages (as internal representation) for
   LaTeX inputenc &gt;
</pre> <h2>ENVIRONMENT</h2>
<dl> 
<dt>&quot;XINDY_SEARCHPATH&quot;</dt> 
<dd>A list of directories where the xindy modules are searched in. No subtree searching is done (as in TDS-conformant TeX). <p>If this environment variable is not set, the default is used: &quot;.:&quot;<i>modules_dir</i>&quot;:&quot;<i>modules_dir</i>&quot;/base&quot;. <i>modules_dir</i> is determined at run time, relative to the <b>xindy</b> command location: Either it's <i>../modules</i>, that's the case for <i>opt</i>-installations. Or it's <i>../lib/xindy/modules</i>, that's the case for <i>usr</i>-installations.</p> </dd> 
<dt>&quot;XINDY_LIBDIR&quot;</dt> 
<dd>Library directory where <i>xindy.mem</i> is located. <p>The modules directory may be a subdirectory, too.</p> </dd>
</dl> <h2>COMPATIBILITY TO MAKEINDEX</h2>
<p><b>xindy</b> does not claim to be completely compatible with MakeIndex, that would prevent some of its enhancements. That said, we strive to deliver as much compatibility as possible. The most important incompatibilities are</p>
<ul> <li>For raw index entries in LaTeX syntax, &quot;\index{aaa|bbb}&quot; is interpreted differently. For MakeIndex &quot;bbb&quot; is markup that is output as a LaTeX tag for this page number. For <b>xindy</b>, this is a location attribute, an abstract identifier that will be later associated with markup that should be output for that attribute. <p>For straight-forward usage, when &quot;bbb&quot; is &quot;textbf&quot; or similar, we supply location attribute definitions that mimic MakeIndex's behaviour.</p> <p>For more complex usage, when &quot;bbb&quot; is not an identifier, no such compatibility definitions exist and may also not been created with current <b>xindy</b>. Such a situation is reported to exist for the &quot;memoir&quot; LaTeX class.</p> <p>Programmers who know Common Lisp and Lex and want to work on a remedy should please contact the author.</p> </li> <li>If you have an index rage and a location attribute, e.g., &quot;\index{key\(attr}&quot; starts the range, one needs (1) to specify that attribute in the range closing entry as well (i.e., as &quot;\index{key\)attr}&quot;) and (2) one needs to declare the index attribute in an <b>xindy</b> style file. <p>MakeIndex will output the markup &quot;\attr{page1--page2}&quot; for such a construct. This is not possible to achieve in <b>xindy</b>, output will be &quot;\attrMarkup{page1}--\attrMarkup{page2}&quot;. (This is actually considered a bug, but not a high priority one.)</p> <p>The difference between MakeIndex page number tags and <b>xindy</b> location attributes was already explained in the previous item.</p> </li> <li>The MakeIndex compatibility definitions support only the default raw index syntax and markup definition. It is not possible to configure raw index parsing or use a MakeIndex style file to describe output markup.</li>
</ul> <h2>KNOWN ISSUES</h2>
<p>Option <b>-q</b> also prevents output of error messages. Error messages should be output on stderr, progress messages on stdout.</p>
<p>There should be a way to output the final index to stdout. This would imply <b>-q</b>, of course.</p>
<p>LaTeX raw index parsing should be configurable.</p>
<p>Codepage &quot;utf8&quot; should be supported for all languages, and should be used as internal codepage for LaTeX inputenc re-encoding.</p> <h2>SEE ALSO</h2>
<p><b>texindy</b>(1), <b>tex2xindy</b>(1)</p> <h2>AUTHOR</h2>
<p>Joachim Schrod</p> <h2>LEGALESE</h2>
<p>Copyright (c) 2004-2014 by Joachim Schrod.</p>
<p><b>xindy</b> is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
