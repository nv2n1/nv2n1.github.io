---

title: "db2x_manxml(1)"
name: "db2x_manxml"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db2x_manxml/"
description: "db2x_manxml – Make man pages from Man-XML"
---

<p>db2x_manxml – Make man pages from Man-XML</p> <h2>SYNOPSIS</h2>
<pre><code>db2x_manxml
[options] [xml-document]</code></pre><h2>DESCRIPTION</h2>
<p><b>db2x_manxml</b> converts a Man-XML document into one or more man pages. They are written in the current directory.</p>
<p>If <i>xml-document</i> is not given, then the document to convert is read from standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--encoding=</b><i>encoding</i></dt> 
<dd>Select the character encoding used for the output files. The available encodings are those of <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1). The default encoding is us-ascii. <p>The XML source may contain characters that are not representable in the encoding that you select; in this case the program will bomb out during processing, and you should choose another encoding. (This is guaranteed not to happen with any Unicode encoding such as UTF-8, but unfortunately not everyone is able to process Unicode texts.)</p> <p>If you are using GNU’s version of <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1), you can affix //TRANSLIT to the end of the encoding name to attempt transliterations of any unconvertible characters in the output. Beware, however, that the really inconvertible characters will be turned into another of those damned question marks. (Aren’t you sick of this?)</p> <p>The suffix //TRANSLIT applied to a Unicode encoding — in particular, utf-8//TRANSLIT — means that the output files are to remain in Unicode, but markup-level character translations using <b>utf8trans</b> are still to be done. So in most cases, an English-language document, converted using <b>--encoding=</b><b>utf-8//TRANSLIT</b> will actually end up as a US-ASCII document, but any untranslatable characters will remain as UTF-8 without any warning whatsoever. (Note: strictly speaking this is not “transliteration”.) This method of conversion is a compromise over strict <b>--encoding=</b><b>us-ascii</b> processing, which aborts if any untranslatable characters are encountered.</p> <p>Note that man pages and Texinfo documents in non-ASCII encodings (including UTF-8) may not be portable to older (non-internationalized) systems, which is why the default value for this option is us-ascii.</p> <p>To suppress any automatic character mapping or encoding conversion whatsoever, pass the option <b>--encoding=</b><b>utf-8</b>.</p> </dd> 
<dt><b>--list-files</b></dt> 
<dd>Write a list of all the output files to standard output, in addition to normal processing.</dd> 
<dt><b>--output-dir=</b><i>dir</i></dt> 
<dd>Specify the directory where the output files are placed. The default is the current working directory. <p>This option is ignored if the output is to be written to standard output (triggered by the option <b>--to-stdout</b>).</p> </dd> 
<dt><b>--to-stdout</b></dt> 
<dd>Write the output to standard output instead of to individual files. <p>If this option is used even when there are supposed to be multiple output documents, then everything is concatenated to standard output. But beware that most other programs will not accept this concatenated output.</p> <p>This option is incompatible with <b>--list-files</b>, obviously.</p> </dd> 
<dt><b>--help</b></dt> 
<dd>Show brief usage information and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version and exit.</dd>
</dl>
<p>Some man pages may be referenced under two or more names, instead of just one. For example, <b><a href="/docs/linux/man/3-strcpy/">strcpy</a></b>(3) and <b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3) often point to the same man page which describes the two functions together. Choose one of the following options to select how such man pages are to be generated:</p>
<dl> 
<dt><b>--symlinks</b></dt> 
<dd>For each of all the alternate names for a man page, erect symbolic links to the file that contains the real man page content.</dd> 
<dt><b>--solinks</b></dt> 
<dd>Generate stub pages (using .so roff requests) for the alternate names, pointing them to the real man page content.</dd> 
<dt><b>--no-links</b></dt> 
<dd>Do not make any alternative names available. The man page can only be referenced under its principal name.</dd>
</dl>
<p>This program uses certain other programs for its operation. If they are not in their default installed locations, then use the following options to set their location:</p>
<dl> 
<dt><b>--utf8trans-program=</b><i>path</i>, <b>--utf8trans-map=</b><i>charmap</i></dt> 
<dd>Use the character map <i>charmap</i> with the <b><a href="/docs/linux/man/1-utf8trans/">utf8trans</a></b>(1) program, included with docbook2X, found under <i>path</i>.</dd> 
<dt><b>--iconv-program=</b><i>path</i></dt> 
<dd>The location of the <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1) program, used for encoding conversions.</dd>
</dl> <h2>NOTES</h2>
<p>The man pages produced should be compatible with most troff implementations and other tools that process man pages. Some backwards-compatible <b><a href="/docs/linux/man/1-groff/">groff</a></b>(1) extensions are used to make the output look nicer.</p> <h2>AUTHOR</h2>
<p>Steve Cheng &lt;stevecheng@users.sourceforge.net&gt;.</p> <h2>SEE ALSO</h2>
<p>The docbook2X manual (in Texinfo or HTML format) fully describes how to convert DocBook to man pages and Texinfo.</p>
<p>Up-to-date information about this program can be found at the docbook2X Web site ⟨http://docbook2x.sourceforge.net/⟩ .</p>
<p>The input to <b>db2x_manxml</b> is defined by the XML DTD present at <i>dtd/Man-XML</i> in the docbook2X distribution.</p>
