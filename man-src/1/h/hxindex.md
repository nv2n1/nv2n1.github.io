---
title: "hxindex(1)"
name: "hxindex"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxindex/"
description: "hxindex – insert an index into an HTML document"
---

<p>hxindex – insert an index into an HTML document</p> <h2>SYNOPSIS</h2>
<pre><code>hxindex [-t] [-x] [-n|-N] [-f] [-r] [-c class[,class...]] [-b base] [-i indexdb] [-s template] [-u phrase] [-O element[,element...]] [-X element[,element...]] [--] [file-or-URL]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>hxindex</b> looks for terms to be indexed in a document, collects them, turns them into target anchors and creates a sorted index as an HTML list, which is inserted at the place of a placeholder in the document. The resulting document is written to standard output.</p>
<p>The index is inserted at the place of a comment of the form</p>

<pre>&lt;!--index--&gt;
</pre>
<p>or between two comments of the form</p>

<pre>&lt;!--begin-index--&gt;
...
&lt;!--end-index--&gt;
</pre>
<p>In the latter case, all existing content between the two comments is removed first.</p>
<p>Index terms are either elements of type <i>&lt;dfn&gt;</i> or elements with a class attribute of <i>&quot;index&quot;.</i> (For backward compatibility, also class attributes <i>&quot;index-inst&quot;</i> and <i>&quot;index-def&quot;</i> are recognized.) <i>&lt;dfn&gt;</i> elements (and class <i>&quot;index-def&quot;</i>) are considered more important than elements with class <i>&quot;index&quot;</i> and will appear in bold in the generated index.</p>
<p>The option <b>-c</b> adds additional classes, that are aliases for <i>&quot;index&quot;</i>.</p>
<p>By default, the contents of the element are taken as the index term. Here are two examples of occurrences of the index term &quot;shoe&quot;:</p>

<pre>A &lt;dfn&gt;shoe&lt;/dfn&gt; is a piece of clothing that...
completed by a leather &lt;span class=&quot;index&quot;&gt;shoe&lt;/span&gt;...
</pre>

<p>If the term to be indexed is not equal to the contents of the element, the <i>title</i> attribute can be used to give the correct term:</p>

<pre>... &lt;dfn title=&quot;shoe&quot;&gt;Shoes&lt;/dfn&gt; are pieces of clothing that...
... with two leather &lt;span class=&quot;index&quot; title=&quot;shoe&quot;&gt;shoes&lt;/span&gt;...
</pre>

<p>The <i>title</i> attribute must also be used when the index term is a subterm of another. Subterms appear indented in the index, under their head term. To define a subterm, use a <i>title</i> attribute with two exclamation marks (&quot;!!&quot;) between the term and the subterm, like this:</p>

<pre>&lt;dfn title=&quot;shoe!!leather&quot;&gt;...&lt;/dfn&gt;
&lt;dfn title=&quot;shoe!!invention of&quot;&gt;...&lt;/dfn&gt;
&lt;em class=&quot;index&quot; title=&quot;shoe!!protective!!steel nosed&quot;&gt;...&lt;/em&gt;
</pre>
<p>As the last example above shows, there can be multiple levels of sub-subterms.</p>
<p>The <i>title</i> attribute also allows multiple index terms to be associated with a single occurrence. The multiple terms are separated with a vertical bar (&quot;|&quot;). Compare the following examples with the ones above:</p>

<pre>&lt;dfn title=&quot;shoe|boot&quot;&gt;...&lt;/dfn&gt;
&lt;dfn title=&quot;shoe!!invention of|inventions!!shoe&quot;&gt;...&lt;/dfn&gt;
</pre>
<p>These two elements both insert two terms into the index. Note that the second example above combines subterms and multiple terms.</p>
<p>It is possible to run index on a file that already has an index. The old target anchors and the old index will be removed before being re-generated.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-t</b></dt> 
<dd>By default, <b>hxindex</b> adds an ID attribute to the element that contains the occurrence of a term and <i>also</i> inserts an <i>&lt;a&gt;</i> element inside it with a <i>name</i> attribute equal to the ID. This is to allow old browsers that ignore ID attributes, such as Netscape 4, to find the target as well. The <b>-t</b> option suppresses the <i>&lt;a&gt;</i> element.</dd> 
<dt><b>-x</b></dt> 
<dd>This option turns on XML syntax conventions: empty elements will end in <i>/&gt;</i> instead of <i>&gt;</i> as in HTML. <b>-x</b> implies <b>-t.</b></dd> 
<dt><b>-i</b><i> indexdb</i></dt> 
<dd><b>hxindex</b> can read an initial index from a file and write the merged collection of index terms back to that file. This allows an index to span several documents. The <b>-i</b> option is used to give the name of the file that contains the index.</dd> 
<dt><b>-b</b><i> base</i></dt> 
<dd>This option is useful in combination with <b>-i</b> to give the base URL reference of the document. By default, <b>hxindex</b> will store links to occurrences in the <i>indexdb</i> file in the form <i>#anchor</i>, but when <b>-b</b> is given, the links will look like <i>base#anchor</i> instead.</dd>
<dd>When used in combination with <b>-n</b>, the title attributes of the links will contain the title of the document that contains the term. The title is inserted before the <i>template</i> (see option <b>-s</b>) and separated from it with a comma and a space. E.g., if <b>hxindex</b> is called with  <pre>hxindex -i termdb -n -base myfile.html myfile.html
    </pre> <p>and the termdb already contains an entry for &quot;foo&quot; in in section &quot;3.1&quot; of a document called &quot;file2.html&quot; with title &quot;The foos&quot;, then the generated index will contain an entry such as this:</p>  <pre>foo, &lt;a href=&quot;file2.html#foo&quot;
  title=&quot;The foos, section 3.1&quot;&gt;3.1&lt;/a&gt;
    </pre>  </dd></dl>
<dl> 
<dt><b>-c</b> <i>class</i><b>,</b><i>class</i><b>,</b>...</dt> 
<dd>Normal index terms are recognized because they have a class of <i>&quot;index&quot;.</i> The <b>-c</b> option adds additional, comma-separated class names that will be considered aliases for <i>&quot;index&quot;</i>. E.g., <b>-c instance</b> will make sure that <b>&lt;span class=&quot;instance&quot;&gt;term&lt;/span&gt;</b> is recognized as a term for the index.</dd> 
<dt><b>-n</b></dt> 
<dd>By default, the index consists of links with &quot;#&quot; as the anchor text. Option <b>-n</b> causes the link text to consist of the section numbers of the sections in which the terms occur, falling back to &quot;without number&quot; (see option <b>-u</b> below) if no section number could be found. Section numbers are found by looking for the nearest preceding start tag with a class of &quot;secno&quot; or &quot;no-num&quot;. In the case of &quot;secno&quot;, the contents of that element are taken as the section number. In the case of &quot;no-num&quot; the section is assumed to have no number and <b>hxindex</b> will print &quot;without number&quot; instead. These classes are also used by <b>hxnum</b>(1), so it is useful to run <b>hxindex</b> <i>after</i> <b>hxnum</b>, e.g.,  <pre>hxnum myfile.html | hxindex -n &gt;mynewfile.html
    </pre>  </dd> 
<dt><b>-N</b></dt> 
<dd>With this option, the anchor text of the links in the index is the full title of the section in which the term occurs. The title of the section is the nearest preceding H1, H2, H3, H4, H5 or H6 element, or the document's title if there is no preceding H* element. This option cannot be used together with <b>-n</b>. If both are used, the last one specified wins.</dd> 
<dt><b>-s</b><i> template</i></dt> 
<dd>When option <b>-n</b> is used, the link will have a title attribute and the <i>template</i> determines what it contains. The default is &quot;section %s&quot;, where the %s is a placeholder for the section number. In other words, the index will contain entries like this:  <pre>term, &lt;a href=&quot;#term&quot; title=&quot;section 7.8&quot;&gt;7.8&lt;/a&gt;
    </pre>  </dd>
<dd>Some examples:  <pre>hxindex -n -s 'chapter %s'
hxindex -n -s 'part %s'
hxindex -n -s 'hoofdstuk %s' -u 'zonder nummer'
    </pre>  </dd> 
 
<dd>This option is only useful in combination with <b>-n</b></dd></dl>
<dl> 
<dt><b>-u</b><i> phrase</i></dt> 
<dd>When option <b>-n</b> is used to display section numbers, references for which no section number can be found are shown as <i>phrase</i> instead. The default is &quot;??&quot;.</dd>
<dd>This option is only useful in combination with <b>-n</b></dd></dl>
<dl> 
<dt><b>-f</b></dt> 
<dd>Remove <i>title</i> attributes that were used for the index as well as the comments that delimit the inserted index. This avoids that browsers display these attributes. Note that <b>hxindex</b> cannot be run again on its own output if this option is used. (Mnemonic: &quot;<b>f</b>reeze&quot; or &quot;<b>f</b>inal&quot;.)</dd> 
<dt><b>-r</b></dt> 
<dd>Do not ignore trailing punctuation when sorting index terms. E.g., if two terms are written as  <pre>&lt;dfn&gt;foo,&lt;/dfn&gt;... &lt;span class=index&gt;foo&lt;/span&gt;
    </pre> <p><b>hxindex</b> will normally ignore the comma and treat them as the same term, but with <b>-r,</b> they are treated as different. This affects trailing commas (,), semicolons (;), colons (:), exclamations mark (!), question marks (?) and full stops (.). A final full stop is never ignored if there are two or more in the term, to protect abbreviations (&quot;B.C.&quot;) and ellipsis (&quot;more...&quot;). This does <i>not</i> affect how the index term is printed (it is always printed as it appears in the text), only how it is compared to similar terms. (Mnemonic: &quot;<b>r</b>aw&quot;.)</p> </dd> 
<dt><b>-O</b> <i>element</i><b>,</b><i>element</i><b>,</b>...</dt> 
<dd>If <b>-O</b> is present, only elements with the given names will be indexed. E.g.,  <pre>hxindex -O span,i,em
    </pre> <p>means that <b>hxindex</b> will only look for <i>class=&quot;index&quot;</i> (and other classes, according to <b>-c</b>) on the elements <b>span, i</b> and <b>em.</b> The argument of <b>-O</b> must be a comma-separated list of element names. Note that this does not affect the element <b>dfn.</b> It will always be indexed as a defining instance.</p> </dd> 
<dt><b>-X</b> <i>element</i><b>,</b><i></i><i>element</i><i></i><b>,</b><i>...</i></dt> 
<dd>The option <b>-X</b> excludes the given elements from being indexed. E.g.,  <pre>hxindex -X ul,ol
    </pre> <p>makes sure that <b>ul</b> and <b>ol</b> elements are not indexed, even if they have a <i>class=&quot;index&quot;</i> attribute. This does not exclude their children from being indexed. E.g.,</p>  <pre>&lt;ul class=index&gt;
 &lt;li class=index&gt;foo
 &lt;li class=index&gt;bar
 &lt;li&gt;baz
&lt;/ul&gt;
    </pre> <p>will add <i>foo</i> and <i>bar</i> to the index, but not the whole content of the <b>ul</b> element (<i>foo bar baz</i>). If both <b>-O</b> and <b>-X</b> are given and an element occurs in both options, it will be excluded. E.g.,</p>  <pre>hxindex -X p,h1,ul -O em,span,h1,h2
    </pre> <p>will cause <b>hxindex</b> to only look for class attributes on <b>em, span</b> and <b>h2,</b> because <b>h1</b> is excluded.</p> </dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>file-or-URL</i></dt> 
<dd>The name of an HTML or XML file or the URL of one. If absent, or if the file is &quot;-&quot;, standard input is read instead.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful completion.</dd> 
<dt><b>&gt;0</b></dt> 
<dd>An error occurred in parsing the HTML file.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The input is assumed to be in UTF-8, but the current locale is used to determine the sorting order of the index terms. I.e., <b>hxindex</b> looks at the LANG, LC_ALL and/or LC_COLLATE environment variables. See <b><a href="/docs/linux/man/1-locale/">locale</a></b>(1).</p>
<p>To use a proxy to retrieve remote files, set the environment variables <b>http_proxy</b> or <b>ftp_proxy</b>. E.g., <b>http_proxy=&quot;http://localhost:8080/&quot;</b></p> <h2>BUGS</h2>
<p>Assumes UTF-8 as input. Doesn't expand character entities (apart from the standard ones: &quot;&amp;amp;&quot;, &quot;&amp;lt;&quot;, &quot;&amp;gt&quot; and &quot;&amp;quot&quot;). Instead, pipe the input through <b>hxunent</b>(1) and, if needed, <b>asc2xml</b>(1) to convert it to UTF-8.</p>
<p>Remote files (specified with a URL) are currently only supported for HTTP. Password-protected files or files that depend on HTTP &quot;cookies&quot; are not handled. (You can use tools such as <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) or <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1) to retrieve such files.)</p>
<p>The accessibility of an index, even when generated with option <b>-n</b>, is poor.</p> <h2>SEE ALSO</h2>
<p><b>asc2xml</b>(1), <b>hxnormalize</b>(1), <b>hxnum</b>(1), <b>hxprune</b>(1), <b>hxtoc</b>(1), <b>hxunent</b>(1), <b>xml2asc</b>(1), <b><a href="/docs/linux/man/1-locale/">locale</a></b>(1), <b>UTF-8</b> (RFC 2279)</p>
