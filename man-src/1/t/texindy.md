---
title: "texindy(1)"
name: "texindy"
section: "1"
letter: "t"
url: "/docs/linux/man/1-texindy/"
description: "texindy – create sorted and tagged index from raw LaTeX index"
---

<p>texindy – create sorted and tagged index from raw LaTeX index</p> <h2>SYNOPSIS</h2>
<pre><code> texindy [-V?h] [-qv] [-iglr] [-d magic] [-o outfile.ind] [-t log] \
         [-L lang] [-C codepage] [-M module] [idx0 idx1 ...]</code></pre><h3>GNU-Style Long Options for Short Options:</h3><pre><code> -V / --version
 -? / -h / --help
 -q / --quiet
 -v / --verbose
 -i / --stdin
 -g / --german
 -l / --letter-ordering
 -r / --no-ranges
 -d / --debug          (multiple times)
 -o / --out-file
 -t / --log-file
 -L / --language
 -C / --codepage
 -M / --module         (multiple times)
 -I / --input-markup   (supported: latex, xelatex, omega)</code></pre><h2>DESCRIPTION</h2>
<p><b>texindy</b> is the LaTeX-specific command of xindy, the flexible indexing system. It takes a raw index as input, and produces a merged, sorted and tagged index. Merging, sorting, and tagging is controlled by xindy modules, with a convenient set already preloaded.</p>
<p>Files with the raw index are passed as arguments. If no arguments are passed, the raw index will be read from standard input.</p>
<p>A good introductionary description of <b>texindy</b> appears in the indexing chapter of the LaTeX Companion (2nd ed.)</p>
<p>If you want to produce an index for LaTeX documents with special index markup, the command <b>xindy</b>(1) is probably more of interest for you.</p>
<p><b>texindy</b> is an approach to merge support for the <i>make-rules</i> framework, own xindy modules (e.g., for special LaTeX commands in the index), and a reasonable level of MakeIndex compatibility.</p> <h2>OPTIONS</h2>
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
<dd>The index is sorted according to the rules of language <i>lang</i>. These rules are encoded in a xindy module created by <i>make-rules</i>. <p>If no input encoding is specified via &quot;--codepage&quot; or enforced by input markup, a xindy module for that language is searched with a latin, a cp, an iso, ascii, or utf8 encoding, in that order.</p> </dd> 
<dt>&quot;--codepage&quot; <i>enc</i> / <b>-C</b> <i>enc</i></dt> 
<dd>There are two different situations and use cases for this option.</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Input markup is &quot;latex&quot; (the default). <p>Then <b>texindy</b>'s raw input is assumed to be encoded in LaTeX Internal Character Representation (LICR). I.e., non-ASCII characters are encoded as command sequences. This option tells xindy the encoding it shall use for letter group headings. (Additionally it specifies the encoding used internally for sorting -- but that doesn't matter for the result.)</p> <p>Only LICR encodings for Latin script alphabets are supported; more precisely characters that are in LaTeX latin1, latin2, and latin3 LICR encodings.</p> <p>Even when you specify &quot;utf8&quot; as codepage, only these characters will be known. But if you use non-Latin alphabets, you probably use (or should use) XeLaTeX or LuaLaTeX and then you have a different input markup.</p> </dd> 
<dt>2.</dt> 
<dd>Input markup is &quot;xelatex&quot; or &quot;omega&quot;. <p>Then this option is ignored; codepage &quot;utf8&quot; is enforced.</p> <p><b>texindy</b>'s raw input is assumed to be UTF-8 encoded, LICR is not used.</p> </dd>
</dl> 
<dl> 
<dt>&quot;--module&quot; <i>module</i> / <b>-M</b> <i>module</i></dt> 
<dd>Load the xindy module <i>module.xdy</i>. This option may be specified multiple times. The modules are searched in the xindy search path that can be changed with the environment variable &quot;XINDY_SEARCHPATH&quot;.</dd> 
<dt>&quot;--input-markup&quot; <i>input</i> / <b>-I</b> <i>input</i></dt> 
<dd>Specifies the input markup of the raw index. Supported values for <i>input</i> are &quot;latex&quot;, &quot;xelatex&quot;, and &quot;omega&quot;. <p>&quot;latex&quot; input markup is the one that is emitted by default from the LaTeX kernel, or by the &quot;index&quot; macro package of David Jones, when used with standard LaTeX or pdfLaTeX. ^^-notation of single byte characters is supported. Usage of LaTeX's <i>inputenc</i> package is assumed as well, i.e., raw input is encoded in LICR.</p> <p>&quot;xelatex&quot; input markup is like &quot;latex&quot;, but without <i>inputenc</i> usage. Raw input is encoded in UTF-8. LuaLaTeX has the same input markup, there's no special option value for it.</p> <p>&quot;omega&quot; input markup is like &quot;latex&quot; input markup, but with Omega's ^^-notation as encoding for non-ASCII characters. LICR encoding is not used then, and &quot;utf8&quot; is enforced to be the codepage for sorting and for output of letter group headings.</p> </dd>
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
</pre> <h2>TEXINDY STANDARD MODULES</h2>
<p>There is a set of <b>texindy</b> standard modules that help to process LaTeX index files. Some of them are automatically loaded. Some of them are loaded by default, this can be turned off with a <b>texindy</b> option. Others may be specified as &quot;--module&quot; argument to achieve a specific effect.</p>

<pre> xindy Module    Category  Description
</pre> <h3>Sorting</h3>
<pre> word-order      Default   A space comes before any letter in the
                           alphabet: ``index style'' is listed before
                           ``indexing''. Turn it off with option -l.
 letter-order    Add-on    Spaces are ignored: ``index style''
                           is sorted after ``indexing''.
 keep-blanks     Add-on    Leading and trailing white space (blanks
                           and tabs) are not ignored; intermediate
                           white space is not changed.
 ignore-hyphen   Add-on    Hyphens are ignored:
                           ``ad-hoc'' is sorted as ``adhoc''.
 ignore-punctuation Add-on All kinds of punctuation characters are
                           ignored: hyphens, periods, commas, slashes,
                           parentheses, and so on.
 numeric-sort    Auto      Numbers are sorted numerically, not like
                           characters: ``V64'' appears before ``V128''.
</pre> <h3>Page Numbers</h3>
<pre> page-ranges     Default   Appearances on more than two consecutive
                           pages are listed as a range: ``1--4''.
                           Turn it off with option -r.
 ff-ranges       Add-on    Uses implicit ``ff'' notation for ranges
                           of three pages, and explicit ranges
                           thereafter: 2f, 2ff, 2--6.
 ff-ranges-only  Add-on    Uses only implicit ranges: 2f, 2ff.
 book-order      Add-on    Sorts page numbers with common book numbering
                           scheme correctly -- Roman numerals first, then
                           Arabic numbers, then others: i, 1, A.
</pre> <h3>Markup and Layout</h3>
<pre> tex             Auto      Handles basic TeX conventions.
 latex-loc-fmts  Auto      Provides LaTeX formatting commands
                           for page number encapsulation.
 latex           Auto      Handles LaTeX conventions, both in raw
                           index entries and output markup; implies
                           tex.
 makeindex       Auto      Emulates the default MakeIndex input syntax
                           and quoting behavior.
 latin-lettergroups Auto   Layout contains a single Latin letter
                           above each group of words starting with the
                           same letter.
 german-sty      Add-on    Handles umlaut markup of babel's german
                           and ngerman options.
</pre> <h2>COMPATIBILITY TO MAKEINDEX</h2>
<p><b>xindy</b> does not claim to be completely compatible with MakeIndex, that would prevent some of its enhancements. That said, we strive to deliver as much compatibility as possible. The most important incompatibilities are</p>
<ul> <li>For raw index entries in LaTeX syntax, &quot;\index{aaa|bbb}&quot; is interpreted differently. For MakeIndex &quot;bbb&quot; is markup that is output as a LaTeX tag for this page number. For <b>xindy</b>, this is a location attribute, an abstract identifier that will be later associated with markup that should be output for that attribute. <p>For straight-forward usage, when &quot;bbb&quot; is &quot;textbf&quot; or similar, we supply location attribute definitions that mimic MakeIndex's behaviour.</p> <p>For more complex usage, when &quot;bbb&quot; is not an identifier, no such compatibility definitions exist and may also not been created with current <b>xindy</b>. Such a situation is reported to exist for the &quot;memoir&quot; LaTeX class.</p> <p>Programmers who know Common Lisp and Lex and want to work on a remedy should please contact the author.</p> </li> <li>If you have an index rage and a location attribute, e.g., &quot;\index{key\(attr}&quot; starts the range, one needs (1) to specify that attribute in the range closing entry as well (i.e., as &quot;\index{key\)attr}&quot;) and (2) one needs to declare the index attribute in an <b>xindy</b> style file. <p>MakeIndex will output the markup &quot;\attr{page1--page2}&quot; for such a construct. This is not possible to achieve in <b>xindy</b>, output will be &quot;\attrMarkup{page1}--\attrMarkup{page2}&quot;. (This is actually considered a bug, but not a high priority one.)</p> <p>The difference between MakeIndex page number tags and <b>xindy</b> location attributes was already explained in the previous item.</p> </li> <li>The MakeIndex compatibility definitions support only the default raw index syntax and markup definition. It is not possible to configure raw index parsing or use a MakeIndex style file to describe output markup.</li>
</ul> <h2>ENVIRONMENT</h2>
<dl> 
<dt>&quot;TEXINDY_AUTO_MODULE&quot;</dt> 
<dd>This is the name of the xindy module that loads all auto-loaded modules. The default is &quot;texindy&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>Joachim Schrod</p> <h2>LEGALESE</h2>
<p>Copyright (c) 2004-2014 by Joachim Schrod.</p>
<p><b>texindy</b> is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
