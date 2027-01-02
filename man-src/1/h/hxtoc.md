---
title: "hxtoc(1)"
name: "hxtoc"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxtoc/"
description: "hxtoc – insert a table of contents in an HTML file"
---

<p>hxtoc – insert a table of contents in an HTML file</p> <h2>SYNOPSIS</h2>
<pre><code>hxtoc [ -x ] [ -l low ] [ -h high ] [ -t ] [ -d ] [ -c class ] [ -f ] [ file-or-URL ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>hxtoc</b> command reads an HTML file, inserts missing ID attributes in all H1 to H6 elements between the levels <b>-l</b> and <b>-h</b> (unless the option <b>-d</b> is in effect, see below) and also inserts A elements with NAME attributes, so old browsers will recognize the H1 to H6 headers as target anchors as well (unless the option <b>-t</b> is in effect). The output is written to stdout.</p>
<p>If there is a comment of the form</p>

<pre>&lt;!--toc--&gt;
</pre>
<p>or a pair of comments</p>

<pre>&lt;!--begin-toc--&gt;
...
&lt;!--end-toc--&gt;
</pre>
<p>then the comment, or the pair with everything in between, will be replaced by a table of contents, consisting of a list (UL) of links to all headers in the document.</p>
<p>The text of headers is copied to this table of contents, including any inline markup, except that ID attributes, DFN tags and SPAN tags with a CLASS of &quot;index&quot; are omitted (but the elements' content is copied).</p>
<p>The copied text can optionally be &quot;flattened&quot; first, see option <b>-f</b>.</p>
<p>If a header has a CLASS attribute with as value (or one of its values) the keyword &quot;no-toc&quot;, then that header will not appear in the table of contents.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-x</b></dt> 
<dd>Use XML conventions: empty elements are written with a slash at the end: &lt;IMG /&gt;</dd> 
<dt><b>-l</b><i> low</i></dt> 
<dd>Sets the lowest numbered header to appear in the table of content. Default is 1 (i.e., H1).</dd> 
<dt><b>-h</b><i> high</i></dt> 
<dd>Sets the highest numbered header to appear in the table of content. Default is 6 (i.e., H6).</dd> 
<dt><b>-t</b></dt> 
<dd>Normally, <b>hxtoc</b> adds both ID attributes and empty A elements with a NAME attribute and CLASS=&quot;bctarget&quot;, so that older browsers that do no understand ID will still find the target. With this option, the A elements will not be generated.</dd> 
<dt><b>-c</b><i> class</i></dt> 
<dd>The generated UL elements in the table of contents will have a CLASS attribute with the value <i>class.</i> The default is &quot;toc&quot;.</dd> 
<dt><b>-d</b></dt> 
<dd>Tries to use sectioning elements as targets in the table of contents instead of H1 to H6. A sectioning elements is a DIV, SECTION, ARTICLE, ASIDE or NAV element whose first child is a heading element (H1 to H6) or an HGROUP. The sectioning element will be given an ID if it doesn't have one yet. With this option, the level of any H1 to H6 that is the first child of a sectioning element (or of an HGROUP that is itself the first child of a sectioning element) is not determined by its name, but by the nesting depth of the sectioning elements. (Any H1 to H6 that are not the first child of a sectioning element still have their level implied by their name.)</dd> 
<dt><b>-f</b></dt> 
<dd>Flatten the text of the table of contents. Without <b>-f</b>, the contents of header elements are copied to the table of contents almost unchanged, i.e., including any child elements and their attributes (except for ID attributes, DFN elements and certain SPAN elements, as explained above). With <b>-f</b>, the contents are flattened instead: All child elements are removed and only their contents are copied to the table of contents. Additionally elements with an ALT attribute, such as IMG, are replaced by the contents of the ALT attribute. Exception: BDO tags are copied unchanged and elements with a DIR attribute are replaced by a SPAN with that DIR attribute. (BDO and DIR may occur in languages written right-to-left.)</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>file-or-URL</i></dt> 
<dd>The name or URL of an HTML file. If absent, standard input is read instead.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful completion.</dd> 
<dt><b>&gt; 0</b></dt> 
<dd>An error occurred in the parsing of the HTML file. <b>hxtoc</b> will try to correct the error and produce output anyway.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>asc2xml</b>(1), <b>hxnormalize</b>(1), <b>hxnum</b>(1), <b>xml2asc</b>(1)</p> <h2>BUGS</h2>
<p>The error recovery for incorrect HTML is primitive.</p>
