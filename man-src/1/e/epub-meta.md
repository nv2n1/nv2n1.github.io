---

title: "epub-meta(1)"
name: "epub-meta"
section: "1"
letter: "e"
url: "/docs/linux/man/1-epub-meta/"
description: "epub-meta – read and write metadata from an EPUB ebook file"
---

<p> <code> epub-meta </code>&#8211; read and write metadata from an EPUB ebook file </p>
<h2>USAGE</h2>
<p> epub-meta [options] myfile.epub</p>
<h2>DESCRIPTION</h2>
<p> Read and write metadata from an ebook file. </p>
<p> Whenever you pass arguments to epub-meta that have spaces in them, enclose the arguments in quotation marks.</p>
<h2>MAIN OPTIONS</h2>
<dl>
<dt><code>--version</code></dt>
<dd> show program&#8217;s version number and exit</dd>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> show this help message and exit</dd>
<dt><code>-t</code> TITLE, <code>--title</code>=TITLE</dt>
<dd> Set the book title</dd>
<dt><code>-a</code> AUTHORS, <code>--authors</code>=AUTHORS</dt>
<dd> Set the authors</dd>
<dt><code>--comment</code>=COMMENT</dt>
<dd> Set the comment</dd>
<dt><code>--tags</code>=TAGS</dt>
<dd> A comma separated list of tags to set</dd>
<dt><code>--series</code>=SERIES</dt>
<dd> The series to which this book belongs</dd>
<dt><code>--series-index</code>=SERIES_INDEX</dt>
<dd> The series index</dd>
<dt><code>--language</code>=LANGUAGE</dt>
<dd> The book language</dd>
<dt><code>--get-cover</code></dt>
<dd> Extract the cover</dd></dl>
<h2>AUTHOR</h2>
<p> Created by Kovid Goyal &lt;kovid [at] kovidgoyal.net&gt; </p>
