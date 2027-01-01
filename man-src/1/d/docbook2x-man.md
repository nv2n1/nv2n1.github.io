---
title: "docbook2x-man(1)"
name: "docbook2x-man"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docbook2x-man/"
description: "docbook2x-man – Convert DocBook to man pages"
---

<p>docbook2x-man – Convert DocBook to man pages</p> <h2>SYNOPSIS</h2>
<pre><code>docbook2x-man
[options] xml-document</code></pre><h2>DESCRIPTION</h2>
<p><b>docbook2x-man</b> converts the given DocBook XML document into man pages. By default, the man pages will be output to the current directory.</p>
<p>Only the refentry content in the DocBook document is converted. (To convert content outside of a refentry, stylesheet customization is required. See the docbook2X package for details.)</p>
<p>The <b>docbook2x-man</b> command is a wrapper script for a two-step conversion process. See the section “CONVERSION PROCESS” below for details.</p> <h2>OPTIONS</h2>
<p>The available options are essentially the union of the options from <b><a href="/docs/linux/man/1-db2x_xsltproc/">db2x_xsltproc</a></b>(1) and <b><a href="/docs/linux/man/1-db2x_manxml/">db2x_manxml</a></b>(1).</p>
<p>Some commonly-used options are listed below:</p>
<dl> 
<dt><b>--encoding=</b><i>encoding</i></dt> 
<dd>Sets the character encoding of the output.</dd> 
<dt><b>--string-param </b><i>parameter</i><b>=</b><i>value</i></dt> 
<dd>Sets a stylesheet parameter (options that affect how the output looks). See “Stylesheet parameters” below for the parameters that can be set.</dd> 
<dt><b>--sgml</b></dt> 
<dd>Accept an SGML source document as input instead of XML.</dd> 
<dt><b>--solinks</b></dt> 
<dd>Make stub pages for alternate names for an output man page.</dd>
</dl> <h3>STYLESHEET PARAMETERS</h3>
<dl> 
<dt>uppercase-headings</dt> 
<dd><b>Brief</b>. Make headings uppercase? <p><b>Default setting</b>. 1 (boolean true)</p> <p>Headings in man page content should be or should not be uppercased.</p> </dd> 
<dt>manvolnum-cite-numeral-only</dt> 
<dd><b>Brief</b>. Man page section citation should use only the number <p><b>Default setting</b>. 1 (boolean true)</p> <p>When citing other man pages, the man-page section is either given as is, or has the letters stripped from it, citing only the number of the section (e.g. section 3x becomes 3). This option specifies which style.</p> </dd> 
<dt>quotes-on-literals</dt> 
<dd><b>Brief</b>. Display quotes on literal elements? <p><b>Default setting</b>. 0 (boolean false)</p> <p>If true, render literal elements with quotes around them.</p> </dd> 
<dt>show-comments</dt> 
<dd><b>Brief</b>. Display comment elements? <p><b>Default setting</b>. 1 (boolean true)</p> <p>If true, comments will be displayed, otherwise they are suppressed. Comments here refers to the comment element, which will be renamed remark in DocBook V4.0, not XML comments (&lt;-- like this --&gt;) which are unavailable.</p> </dd> 
<dt>function-parens</dt> 
<dd><b>Brief</b>. Generate parentheses after a function? <p><b>Default setting</b>. 0 (boolean false)</p> <p>If true, the formatting of a &lt;function&gt; element will include generated parenthesis.</p> </dd> 
<dt>xref-on-link</dt> 
<dd><b>Brief</b>. Should link generate a cross-reference? <p><b>Default setting</b>. 1 (boolean true)</p> <p>Man pages cannot render the hypertext links created by link. If this option is set, then the stylesheet renders a cross reference to the target of the link. (This may reduce clutter). Otherwise, only the content of the link is rendered and the actual link itself is ignored.</p> </dd> 
<dt>header-3</dt> 
<dd><b>Brief</b>. Third header text <p><b>Default setting</b>. (blank)</p> <p>Specifies the text of the third header of a man page, typically the date for the man page. If empty, the date content for the refentry is used.</p> </dd> 
<dt>header-4</dt> 
<dd><b>Brief</b>. Fourth header text <p><b>Default setting</b>. (blank)</p> <p>Specifies the text of the fourth header of a man page. If empty, the refmiscinfo content for the refentry is used.</p> </dd> 
<dt>header-5</dt> 
<dd><b>Brief</b>. Fifth header text <p><b>Default setting</b>. (blank)</p> <p>Specifies the text of the fifth header of a man page. If empty, the ‘manual name’, that is, the title of the book or reference container is used.</p> </dd> 
<dt>default-manpage-section</dt> 
<dd><b>Brief</b>. Default man page section <p><b>Default setting</b>. 1</p> <p>The source document usually indicates the sections that each man page should belong to (with manvolnum in refmeta). In case the source document does not indicate man-page sections, this option specifies the default.</p> </dd> 
<dt>custom-localization-file</dt> 
<dd><b>Brief</b>. URI of XML document containing custom localization data <p><b>Default setting</b>. (blank)</p> <p>This parameter specifies the URI of a XML document that describes text translations (and other locale-specific information) that is needed by the stylesheet to process the DocBook document.</p> <p>The text translations pointed to by this parameter always override the default text translations (from the internal parameter localization-file). If a particular translation is not present here, the corresponding default translation is used as a fallback.</p> <p>This parameter is primarily for changing certain punctuation characters used in formatting the source document. The settings for punctuation characters are often specific to the source document, but can also be dependent on the locale.</p> <p>To not use custom text translations, leave this parameter as the empty string.</p> </dd> 
<dt>custom-l10n-data</dt> 
<dd><b>Brief</b>. XML document containing custom localization data <p><b>Default setting</b>. document($custom-localization-file)</p> <p>This parameter specifies the XML document that describes text translations (and other locale-specific information) that is needed by the stylesheet to process the DocBook document.</p> <p>This parameter is internal to the stylesheet. To point to an external XML document with a URI or a file name, you should use the custom-localization-file parameter instead.</p> <p>However, inside a custom stylesheet (<i>not on the command-line</i>) this parameter can be set to the XPath expression document(''), which will cause the custom translations directly embedded inside the custom stylesheet to be read.</p> </dd> 
<dt>author-othername-in-middle</dt> 
<dd><b>Brief</b>. Is othername in author a middle name? <p><b>Default setting</b>. 1</p> <p>If true, the othername of an author appears between the firstname and surname. Otherwise, othername is suppressed.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<pre><b>$ </b>docbook2x-man --solinks manpages.xml
<b>$ </b>docbook2x-man --solinks --encoding=utf-8//TRANSLIT manpages.xml
<b>$ </b>docbook2x-man --string-param header-4=&quot;Free Recode 3.6&quot; document.xml
.fi</pre> <h2>CONVERSION PROCESS</h2> <h3>Converting to man pages</h3>
<p>DocBook documents are converted to man pages in two steps:</p>
<dl> 
<dt>1.</dt> 
<dd>The DocBook source is converted by a XSLT stylesheet into an intermediate XML format, Man-XML. <p>Man-XML is simpler than DocBook and closer to the man page format; it is intended to make the stylesheets’ job easier.</p> <p>The stylesheet for this purpose is in <i>xslt/man/docbook.xsl</i>. For portability, it should always be referred to by the following URI:</p>  <pre>http://docbook2x.sourceforge.net/latest/xslt/man/docbook.xsl</pre> <p>Run this stylesheet with <b><a href="/docs/linux/man/1-db2x_xsltproc/">db2x_xsltproc</a></b>(1).</p> <p><b>Customizing</b>. You can also customize the output by creating your own XSLT stylesheet — changing parameters or adding new templates — and importing <i>xslt/man/docbook.xsl</i>.</p> </dd> 
<dt>2.</dt> 
<dd>Man-XML is converted to the actual man pages by <b><a href="/docs/linux/man/1-db2x_manxml/">db2x_manxml</a></b>(1).</dd>
</dl>
<p>The <b>docbook2x-man</b> command does both steps automatically, but if any problems occur, you can see the errors more clearly if you do each step separately:</p>

<pre><b>$ </b>db2x_xsltproc -s man <i>mydoc</i>.xml -o <i>mydoc</i>.mxml
<b>$ </b>db2x_manxml <i>mydoc</i>.mxml
.fi</pre>
<pre>Options to the conversion stylesheet are described in
the man-pages stylesheets
reference.</pre>
<pre><b>Pure XSLT conversion</b>. 
An alternative to the <b>db2x_manxml</b> Perl script is the XSLT
stylesheet in 
<i>xslt/backend/db2x_manxml.xsl</i>.
This stylesheet performs a similar function
of converting Man-XML to actual man pages.
It is useful if you desire a pure XSLT
solution to man-page conversion.
Of course, the quality of the conversion using this stylesheet
will never be as good as the Perl <b>db2x_manxml</b>,
and it runs slower. 
In particular, the pure XSLT version
currently does not support tables in man pages,
but its Perl counterpart does.</pre> <h3>Character set conversion</h3>
<p>When translating XML to legacy ASCII-based formats with poor support for Unicode, such as man pages and Texinfo, there is always the problem that Unicode characters in the source document also have to be translated somehow.</p>
<p>A straightforward character set conversion from Unicode does not suffice, because the target character set, usually US-ASCII or ISO Latin-1, do not contain common characters such as dashes and directional quotation marks that are widely used in XML documents. But document formatters (man and Texinfo) allow such characters to be entered by a markup escape: for example, \(lq for the left directional quote “. And if a markup-level escape is not available, an ASCII transliteration might be used: for example, using the ASCII less-than sign &lt; for the angle quotation mark ⟨.</p>
<p>So the Unicode character problem can be solved in two steps:</p>
<dl> 
<dt>1.</dt> 
<dd><b><a href="/docs/linux/man/1-utf8trans/">utf8trans</a></b>(1), a program included in docbook2X, maps Unicode characters to markup-level escapes or transliterations. <p>Since there is not necessarily a fixed, official mapping of Unicode characters, <b>utf8trans</b> can read in user-modifiable character mappings expressed in text files and apply them. (Unlike most character set converters.)</p> <p>In <i>charmaps/man/roff.charmap</i> and <i>charmaps/man/texi.charmap</i> are character maps that may be used for man-page and Texinfo conversion. The programs <b><a href="/docs/linux/man/1-db2x_manxml/">db2x_manxml</a></b>(1) and <b><a href="/docs/linux/man/1-db2x_texixml/">db2x_texixml</a></b>(1) will apply these character maps, or another character map specified by the user, automatically.</p> </dd> 
<dt>2.</dt> 
<dd>The rest of the Unicode text is converted to some other character set (encoding). For example, a French document with accented characters (such as é) might be converted to ISO Latin 1. <p>This step is applied after <b>utf8trans</b> character mapping, using the <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1) encoding conversion tool. Both <b><a href="/docs/linux/man/1-db2x_manxml/">db2x_manxml</a></b>(1) and <b><a href="/docs/linux/man/1-db2x_texixml/">db2x_texixml</a></b>(1) can call <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1) automatically when producing their output.</p> </dd>
</dl> <h2>FILES</h2>
<p><i>/usr/local/share/docbook2X/xslt/man/docbook.xsl</i> <br/> <i>/usr/local/share/docbook2X/xslt/backend/db2x_manxml.xsl</i> <br/> <i>/usr/local/share/docbook2X/xslt/catalog.xml</i> <br/> <i>/usr/local/share/docbook2X/charmaps/roff.charmap</i> <br/> <i>/usr/local/share/docbook2X/charmaps/roff.charmap.xml</i></p>
<p>The above files are distributed and installed by the docbook2X package.</p> <h2>NOTES</h2>
<p>The <b>docbook2x-man</b> or the <b>docbook2texi</b> command described in this manual page come from the docbook2X package. It should not be confused with the command of the same name from the obsoleted docbook-utils package.</p> <h2>LIMITATIONS</h2>
<dl> 
<dt>•</dt> 
<dd>Internally there is one long pipeline of programs which your document goes through. If any segment of the pipeline fails (even trivially, like from mistyped program options), the resulting errors can be difficult to decipher — in this case, try running the components of docbook2X separately.</dd>
</dl> <h2>AUTHOR</h2>
<p>Steve Cheng &lt;stevecheng@users.sourceforge.net&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-db2x_xsltproc/">db2x_xsltproc</a></b>(1), <b><a href="/docs/linux/man/1-db2x_manxml/">db2x_manxml</a></b>(1), <b><a href="/docs/linux/man/1-utf8trans/">utf8trans</a></b>(1)</p>
<p>The docbook2X manual (in Texinfo or HTML format) fully describes how to convert DocBook to man pages and Texinfo.</p>
<p>Up-to-date information about this program can be found at the docbook2X Web site ⟨http://docbook2x.sourceforge.net/⟩ .</p>
