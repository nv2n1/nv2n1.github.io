---
title: "hxcite(1)"
name: "hxcite"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxcite/"
description: "hxcite – replace bibliographic references by hyperlinks"
---

<p>hxcite – replace bibliographic references by hyperlinks</p> <h2>SYNOPSIS</h2>
<pre><code>hxcite [ -b base ] [ -p pattern ] [ -a auxfile ] [ -m marker ] [ -c ] bibfile [ file ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>hxcite</b> commands copies the <i>file</i> to standard output, looking for strings of the form [[<i>label</i>]]. The label may not include white space and the double pair of square brackets must enclose the label without any spaces in between. If <b>hxcite</b> finds the label in the <i>bibfile</i>, the string is replaced by the <i>pattern</i>. The pattern can include certain variables. If the label is not found in <i>bibfile</i>, it is left unchanged.</p>
<p>The default pattern replaces the string with a hyperlink, but if the <b>-p</b> option is used, the replacement can be any pattern. The input doesn't even have to be HTML.</p>
<p>If the label is enclosed in {{...}} instead of [[...]], it is copied to the output unchanged and not replaced by the pattern, but the label is still searched in the <i>bibfile</i>.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-p</b><i> pattern</i></dt> 
<dd>Specifies the pattern by which the string [[<i>label</i>]] is replaced. The pattern may include the variables <b>%b</b> (which is replaced by the value of the <b>-b</b> option), <b>%m</b> (which is replaced by the value of the <b>-m</b> option) and <b>%L</b> (which is replaced by the <i>label</i>). The default pattern is  <pre>&lt;a href=&quot;%b#%L&quot; rel=&quot;biblioentry&quot;&gt;[%L]&lt;!--&#123;&#123;%m%L}}--&gt;&lt;/a&gt;
    </pre>  </dd> 
<dt><b>-b</b><i> base</i></dt> 
<dd>Sets the value for the <b>%b</b> variable in the pattern. Typically this is set to a relative or absolute URL. By default this value is an empty string.</dd> 
<dt><b>-a</b><i> auxfile</i></dt> 
<dd>All labels that have been found and replaced are also written to a file. This is so that <b>hxmkbib</b>(1) can find them and create a bibliography. The default <i>auxfile</i> is constructed from the name of the <i>file</i> by removing the last extension (if any) and replacing it by &quot;.aux&quot;. If no <i>file</i> is given, the default name is &quot;aux.aux&quot;.</dd> 
<dt><b>-m</b><i> marker</i></dt> 
<dd>By default, the program looks for &quot;[[name]]&quot;, but it can be made to look for &quot;[[#name]]&quot; where # is some string, usually a symbol such as '!' or '='. This allows references to be classified, e.g., &quot;[[!name]]&quot; for normative references and &quot;[[name]]&quot; for non-normative references.</dd> 
<dt><b>-c</b></dt> 
<dd>Causes &quot;[[name]]&quot; to be ignored when it occurs inside XML comments (&quot;&lt;!--...--&gt;&quot;). This is useful for files where such labels occur in comments, to avoid that they be expanded and possibly lead to invalid output; useful also if <b>hxcite</b> is used for non-HTML files which may contain &quot;&lt;!--&quot; that are not comment. Occurrences of &quot;{{name}}&quot; are not affected by <b>-c</b>. (But see warning under BUGS below.)</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operands are supported:</p>
<dl> 
<dt><i>bibfile</i></dt> 
<dd>The name of a bibliographic database must be given. It must be a file in <b><a href="/docs/linux/man/1-refer/">refer</a></b>(1) format and every entry must have at least a <b>%L</b> field, which is used as label. (Entries without such a field will be ignored.) Entries may optionally have a <b>%K</b> line, which should contain whitespace-separated keywords. Those keywords can be used to refer to the entry instead of the label. Thus the <i>foo</i> in [[<i>foo</i>]] can either be the label of an entry (%L line) or one of the keywords of the entry's %K line.</dd> 
<dt><i>file</i></dt> 
<dd>The name of the input file is optional. If absent, <b>hxcite</b> will read from stdin. The file does not have to be an HTML file, but the default pattern (see the <b>-p</b> option) assumes HTML.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful completion.</dd> 
<dt><b>&gt; 0</b></dt> 
<dd>An error occurred. Usually this is because a file could not be opened. Very rarely it may also be an out of memory error.</dd>
</dl> <h2>VERSIONS</h2>
<p>March 2000: created by Bert Bos &lt;bert@w3.org&gt; as &quot;cite&quot;.</p>
<p>August 2008: renamed to &quot;hxcite&quot;.</p>
<p>Currently maintained by Bert Bos.</p> <h2>BUGS</h2>
<p><b>hxcite</b> does not actually parse HTML or XML input and the <b>-c</b> option simply treats every occurrence of &quot;&lt;!--&quot; as the start of an XML comment, even if it occurs inside an attribute value or a CDATA section. Likewise for &quot;--&gt;&quot; for the end of a comment.</p>
<p>There is currently no way to use numbers for references (e.g., &quot;[1]&quot;, &quot;[2]&quot;) instead of the labels (&quot;[Lie1996]&quot;, &quot;[UTN22]&quot;).</p>
<p><b>hxcite</b> requires the <b>%L</b> (label) field to be present in every entry in <i>bibfile</i>, which is not the case for <b><a href="/docs/linux/man/1-refer/">refer</a></b>(1). <b>hxcite</b> does not implement <b>refer</b>'s keyword search.</p> <h2>EXAMPLE</h2>
<p>The following looks for reference of the form &quot;[[!label]]&quot; in &quot;myfile.html&quot;, skipping references that occur inside HTML comments, and looks up the labels in &quot;biblio.ref&quot;. The output is written to &quot;new.html&quot; and the list of recognized labels to &quot;myfile.aux&quot;.</p>

<pre>hxcite -c -m '!' biblio.ref myfile.html &gt; new.html
</pre>
 <h2>SEE ALSO</h2>
<p><b>asc2xml</b>(1), <b><a href="/docs/linux/man/1-refer/">refer</a></b>(1), <b>hxmkbib</b>(1), <b>hxnormalize</b>(1), <b>hxnum</b>(1), <b>hxprune</b>(1), <b>hxtoc</b>(1), <b>hxunent</b>(1), <b>xml2asc</b>(1), <b>UTF-8</b> (RFC 2279)</p>
