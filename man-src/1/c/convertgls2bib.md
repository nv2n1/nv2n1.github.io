---

title: "convertgls2bib(1)"
name: "convertgls2bib"
section: "1"
letter: "c"
url: "/docs/linux/man/1-convertgls2bib/"
description: "convertgls2bib [ option ]+ auxfile"
---

<p> <code>convertgls2bib</code> [<i>option</i>]+ <i>auxfile</i></p>
<h2>DESCRIPTION</h2>
<p> Converts a <code>.tex</code> file containing glossary definitions using commands like <tt>&quot;
ewglossaryentry&quot;</tt> and <tt>&quot;
ewacronym&quot;</tt> to a <code>.bib</code> file in the format required for <code>bib2gls</code>.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>--help</code> or <code>-h</code></dt>
<dd> Display help message and exit.</dd>
<dt><code>--version</code> or <code>-v</code></dt>
<dd> Display version information and exit.</dd>
<dt><code>--silent</code></dt>
<dd> Suppress all messages except for errors.</dd>
<dt><code>--verbose</code></dt>
<dd> Display messages.</dd>
<dt><code>--debug</code></dt>
<dd> Display debugging messages.</dd>
<dt><code>--texenc</code> <i>name</i></dt>
<dd> Set the character encoding to <i>name</i> for the input <code>.tex</code> files.</dd>
<dt><code>--bibenc</code> <i>name</i></dt>
<dd> Set the character encoding to <i>name</i> for the output <code>.bib</code> files.</dd>
<dt><code>--ignore-sort</code></dt>
<dd> Ignore the <code>sort</code> field (default).</dd>
<dt><code>--no-ignore-sort</code></dt>
<dd> Don&#8217;t ignore the <code>sort</code> field.</dd>
<dt><code>--ignore-type</code></dt>
<dd> Omit the <code>type</code> field. Default if <code>--split-on-type</code>.</dd>
<dt><code>--no-ignore-type</code></dt>
<dd> Don&#8217;t omit the <code>type</code> field. Default unless <code>--split-on-type</code>.</dd>
<dt><code>--split-on-type</code> or <code>-t</code></dt>
<dd> Split the entries into separate files according to the <code>type</code> field. This option automatically implements <code>--ignore-type</code> and <code>--no-overwrite</code>.</dd>
<dt><code>--no-split-on-type</code></dt>
<dd> Don&#8217;t split the entries into separate files according to the <code>type</code> field (default).</dd>
<dt><code>--ignore-category</code></dt>
<dd> Omit the <code>category</code> field. Default if <code>--split-on-category</code>.</dd>
<dt><code>--no-ignore-category</code></dt>
<dd> Don&#8217;t omit the <code>category</code> field. Default unless <code>--split-on-category</code>.</dd>
<dt><code>--split-on-category</code> or <code>-t</code></dt>
<dd> Split the entries into separate files according to the <code>category</code> field. This option automatically implements <code>--ignore-category</code> and <code>--no-overwrite</code>.</dd>
<dt><code>--no-split-on-category</code></dt>
<dd> Don&#8217;t split the entries into separate files according to the <code>category</code> field (default).</dd>
<dt><code>--ignore-fields</code> <i>list</i> or <code>-f</code> <i>list</i></dt>
<dd> Ignore all the fields in the comma-separated <i>list</i>. If the list includes <code>sort</code>, <code>type</code> or <code>category</code> it will automatically implement the corresponding <code>--ignore-sort</code>, <code>--ignore-type</code> or <code>--ignore&#8212;category</code> option. </dd>
<p> This option isn&#8217;t cumulative. An empty list will clear a previously set list but won&#8217;t undo the sort, type or category ignore options.</p>
<dt><code>--overwrite</code></dt>
<dd> Overwrite existing .bib files. Default unless <code>--split-on-type</code> used.</dd>
<dt><code>--no-overwrite</code></dt>
<dd> Don&#8217;t overwrite existing .bib files. Default if <code>--split-on-type</code> used.</dd>
<dt><code>--index-conversion</code> or <code>-i</code></dt>
<dd> Any entries that would normally be converted to <tt>@entry</tt> that don&#8217;t have a description or just have the description set to <tt>&quot;
opostdesc&quot;</tt> or <tt>&quot;\glsxtrnopostpunc&quot;</tt> will be converted to <tt>@index</tt> and the <code>description</code> field will be omitted.</dd>
<dt><code>--no-index-conversion</code></dt>
<dd> Don&#8217;t use <tt>@index</tt> instead of <tt>@entry</tt> if the description is empty or just <tt>&quot;
opostdesc&quot;</tt> or <tt>&quot;\glsxtrnopostpunc&quot;</tt> (default).</dd>
<dt><code>--absorb-see</code></dt>
<dd> Absorb <tt>&quot;\glssee&quot;</tt> and <tt>&quot;\glsxtrindexseealso&quot;</tt> into the data (default).</dd>
<dt><code>--no-absorb-see</code></dt>
<dd> Don&#8217;t absorb <tt>&quot;\glssee&quot;</tt> and <tt>&quot;\glsxtrindexseealso&quot;</tt> into the data.</dd>
<dt><code>--preamble-only</code> or <code>-p</code></dt>
<dd> Only parse the document preamble.</dd>
<dt><code>--no-preamble-only</code></dt>
<dd> Parse the entire document (default).</dd>
<dt><code>--space-sub</code> <i>value</i> or <code>-s</code> <i>value</i></dt>
<dd> Substitute spaces in labels with <i>value</i>.</dd>
<dt><code>--locale</code> <i>lang tag</i></dt>
<dd> Use the language resource files associated with the given language tag <i>lang tag</i>. If there isn&#8217;t an appropriate file, the <code>en</code> (English) file will be used.</dd></dl>
<h2>REQUIRES</h2>
<p> Java 8 and a TeX distribution.</p>
<h2>LICENSE</h2>
<p> License GPLv3+: GNU GPL version 3 or later &lt;<a rel="nofollow" href="http://gnu.org/licenses/gpl.html">http://gnu.org/licenses/gpl.html</a>&gt; This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<h2>RECOMMENDED READING</h2>
<p> The bib2gls manual: </p>
<pre>
        texdoc bib2gls
</pre>
<p> The glossaries-extra manual: </p>
<pre>
        texdoc glossaries-extra
</pre>
<p> The glossaries manual: </p>
<pre>
        texdoc glossaries
</pre>
<h2>AUTHOR</h2>
<p> Nicola L. C. Talbot, &lt;<a rel="nofollow" href="http://www.dickimaw-books.com/">http://www.dickimaw-books.com/</a>&gt; </p>
