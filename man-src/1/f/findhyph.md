---

title: "findhyph(1)"
name: "findhyph"
section: "1"
letter: "f"
url: "/docs/linux/man/1-findhyph/"
description: "findhyph – find words hyphenated by TeX in a document"
---

<p>findhyph – find words hyphenated by TeX in a document</p> <h2>INSTALLATION</h2>
<p>Copy <b>findhyph</b> or <b>findhyph.bat</b> (depending on OS used) to a directory included in system PATH. Perl interpreter is required to be in &quot;/usr/bin/&quot; for Unix-like systems or in PATH when using <b>findhyph.bat</b>.</p> <h2>SYNOPSIS</h2>
<pre><code>findhyph [options] foo.log</code></pre><h2>DESCRIPTION</h2>
<p>To use this program:</p>
<dl> 
<dt>1)</dt> 
<dd>set &quot;\tracingparagraphs=1&quot; in a TeX document <i>foo.tex</i> and run:</dd> 
<dt>2)</dt> 
<dd><b>tex</b> <i>foo.tex</i></dd> 
<dt>3)</dt> 
<dd><b>findhyph [options]</b> <i>foo.log</i></dd>
</dl>
<p>If you are setting &quot;\looseness=&lt;N&gt;&quot; to optimize paragraphs, you need to pass that information to the file <i>foo.log</i> in a form &quot;@looseness=&lt;N&gt;&quot; (on a separate line). You can use a macro like &quot;\def\setlooseness#1{\looseness=#1 \immediate\write-1{@looseness=#1}}&quot; for this purpose. If the paragraph contains material in display math mode, you need to use the macro in all split parts of the paragraph.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>display hyphenated words in context</dd> 
<dt><b>-f</b></dt> 
<dd>display font selectors and other strings starting with a backslash character</dd> 
<dt><b>-v</b></dt> 
<dd>display program version</dd> 
<dt><b>-p</b></dt> 
<dd>generate file containing information about one-letter prepositions and conjunctions left at the end of line</dd> 
<dt><b>-l=STRING</b></dt> 
<dd>use prepositions/conjunctions listed in STRING instead of default list of prepositions and conjunctions &quot;kKsSvVzZoOuUiIA&quot; used for Slovak and Czech language</dd>
</dl> <h2>OUTPUT FILES</h2>
<dl> 
<dt><i>foo.hyph</i></dt> 
<dd>List of hyphenated words. All punctuation characters, parentheses and other character immediately preceding or following displayed words are included in this list. TeX constructs which are too difficult to display (&quot;\hbox{}&quot;, &quot;\mark{}&quot; etc.) are shown as &quot;[]&quot;. Math mode is indicated by &quot;$&quot; sign. <p>Page numbers in square brackets refer to LOG file and may occasionally differ from the typeset document. The reason is that TeX may need to break more paragraphs than it would eventually fit on the page in order to find a page break.</p> <p>Words hyphenated in footnotes are listed before the words hyphenated in the paragraph in which the footnote is referenced.</p> </dd> 
<dt><i>foo.prep</i></dt> 
<dd>List of prepositions if option <b>-p</b> is used.</dd>
</dl> <h2>HISTORY</h2>
<p>1.0 (2001-04-08)</p>
<dl> 
<dt>•</dt> 
<dd>public release</dd>
</dl>
<p>2.0 (2009-08-10)</p>
<ul> <li>fixes in line breaks detection algorithm; support for the third pass of line breaking algorithm in TeX (positive &quot;\emergencystretch&quot;); support for discretionary breaks in the first pass</li> <li>page number detection improved (recognized negative page numbers, compound page numbers when &quot;\count1&quot; to &quot;\count9&quot; registers are non-zero and &quot;[nn{mapfile}]&quot;, &quot;[nn&lt;picture&gt;]&quot; and &quot;[nn&lt;newline&gt;&quot; formats used by pdfTeX; false page number detection should be much more rare)</li> <li>configurable list of prepositions and conjunctions</li> <li>hyphenated words can be displayed in context</li> <li>suggestions and testing by Pavel Stříž</li>
</ul>
<p>3.0 (2012-02-01)</p>
<ul> <li>fixed a bug when total paragraph demerits are negative</li> <li>&quot;\looseness&quot; setting is now taken into account (thanks to Karel Horák for identifying the issue)</li>
</ul>
<p>3.1 (2012-11-03)</p>
<dl> 
<dt>•</dt> 
<dd>fixed displaying of hyphenated ligatures (bug reported by Karel Horák)</dd>
</dl>
<p>3.2 (2012-11-21)</p>
<dl> 
<dt>•</dt> 
<dd>improved example definition of the &quot;\setlooseness&quot; macro (thanks to Karl Berry)</dd>
</dl>
<p>3.3 (2013-06-18)</p>
<dl> 
<dt>•</dt> 
<dd>fixed the manual page as suggested by Eric S. Raymond</dd>
</dl>
<p>3.4 (2015-10-18)</p>
<ul> <li>fixed processing of logs produced using ε-TeX's &quot;\lastlinefit&quot; option (bug reported by Karel Horák)</li> <li>fixed cross-platform handling of linebreaks in the input file</li>
</ul> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or any later version.</p> <h2>AUTHOR</h2>
<p>Copyright (c) Martin Budaj &lt;m.b@speleo.sk&gt; 2000, 2001, 2009, 2012, 2015</p>
