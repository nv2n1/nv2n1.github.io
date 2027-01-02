---
title: "hxcite-mkbib(1)"
name: "hxcite-mkbib"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxcite-mkbib/"
description: "hxcite-mkbib – expand references and create bibliography"
---

<p>hxcite-mkbib – expand references and create bibliography</p> <h2>SYNOPSIS</h2>
<pre><code>hxcite-mkbib [ -b base ] [ -p pattern ] [ -s separator ] bibfile [ file ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>hxcite-mkbib</b> commands copies <i>file</i> to standard output, looking for strings of the form &quot;[[<i>label</i>]]&quot; and for a template for a bibliography. The label may not include white space and the double pair of square brackets must enclose the label without any spaces in between. If <b>hxcite-mkbib</b> finds the label in the <i>bibfile</i>, the string is replaced by the <i>pattern</i>. The pattern can include certain variables. If the label is not found in <i>bibfile</i>, it is left unchanged.</p>
<p>The default pattern replaces the string with a hyperlink, but if the <b>-p</b> option is used, the replacement can be any pattern. The input doesn't even have to be HTML.</p>
<p>The <i>file</i> consists of three parts:</p>
<dl> 
<dt><b>preamble</b></dt> 
<dd>The preamble is the part up to the first occurrence of <b>%{</b>. The preamble is copied to the output once (with bracketed labels (&quot;[[<i>label</i>]]&quot;) expanded). The character <b>%</b> is treated specially. To create a single % in the output, there must be two in the preamble (%%). All other occurrences of % followed by another letter are not copied, but are collected into a string called the &quot;sort order.&quot; and used to sort the entries, as explained below.</dd> 
<dt><b>template</b></dt> 
<dd>The template starts with <b>%{L:</b> and ends with a matching <b>%}</b>. The text in between is copied as often as there are bibliographic entries in <i>bibfile</i> that correspond to bracketed labels in <i>file</i>. Variables in the template are replaced by the corresponding field in the bibliographic entry: all occurrences of <b>%</b><i>x</i> will be replaced by the field <b>%</b><i>x</i> of the entry. Parts of the text may be enclosed in <b>%{</b><i>x</i><b>:</b> and <b>%}</b>. This means that the text in between should only be output if the current entry has a field <i>x</i>. Text that is enclosed in <b>%{!</b><i>x</i><b>:</b> and <b>%}</b> will only be output if the entry does <b>not</b> have a field <i>x</i>. Both kinds of conditional sections may also be nested.</dd> 
<dt><b>postamble</b></dt> 
<dd>The text after the <b>%}</b> is copied unchanged to the output, after all bibliographic entries have been processed.</dd>
</dl>
<p>By default bibliographic entries are copied to the output in the order of the labels in <i>file</i>, except that labels that occur more than once are only used once. If the preamble contains occurrences of <b>%</b><i>x</i> (where <i>x</i> is neither &quot;%&quot; nor &quot;{&quot;) then these together determine the sort order. E.g., if the preamble contains %A%D then the entries will be sorted first on field A (author) and then on field D (date).</p>
<p>Here is an example of a file that creates a bibliography in HTML format:</p>

<pre>&lt;html&gt;
&lt;title&gt;Bibliography&lt;/title&gt;
... text with [[references]] here...
&lt;!--%A%D sorted on author, then date --&gt;
&lt;dl&gt;
%{L:
&lt;dt id=&quot;%L&quot;&gt;%{A:A%}%{!A:%{E:E%}%{!E:%{Q:Q%}%{!Q:-%}%}%}&lt;/dt&gt;
&lt;dd&gt;%{B:&quot;%T&quot;
  in: %{E:%E (eds)
  %}&lt;cite&gt;%B.&lt;/cite&gt;%{V: %V.%}
  %}%{J:&quot;%T&quot;
  in: %{E:%E (eds)
  %}&lt;cite&gt;%J.&lt;/cite&gt;%{V: %V.%}%{N: %N.%}%{P: pp. %P.%}
  %}%{!B:%{!J:&lt;cite&gt;%T.&lt;/cite&gt;
  %}%}%{I:%I.
  %}%{D:%D.
  %}%{C:%C.
  %}%{R:%R.
  %}%{S:%S.
  %}%{O:%O
  %}%{U:&lt;a href=&quot;%U&quot;&gt;%U&lt;/a&gt;
  %}&lt;/dd&gt;
%}
&lt;/dl&gt;
&lt;/html&gt;
</pre>
<p>This template starts with four lines of preamble, including the sort string %A%D on line 3. The sort string itself will not be output, but the rest of the comment will.</p>
<p>From the line <b>%{L:</b> to the line <b>%}</b> is the template. E.g., the line that starts with <b>&lt;dt id=...</b> contains a complex conditional text that prints the authors (%A) if there are any, otherwise the editors (%E) if there are any, otherwise the institution that is the author (%Q), if any, and a dash otherwise. Note how the parts are nested, Most of the text is inside <b>%{!A:...%}</b>, meaning that that part will only be effective if there is no author field (%A).</p>
<p>The final two lines are the postamble and will simply be copied unchanged.</p>
<p>A bibliographic entry that looks like this in <i>bibfile</i>:</p>

<pre>%L Java
%A Gosling, James
%A Joy, Bill
%A Steele, Guy
%T The Java language specification
%D 1998
%I Addison-Wesley
%U http://java.sun.com/docs/books/jls/index.html
</pre>
<p>will be printed by the template above as:</p>

<pre>&lt;dt id=&quot;Java&quot;&gt;Gosling, James; Joy, Bill; Steele, Guy&lt;/dt&gt;
&lt;dd&gt;&lt;cite&gt;The Java language specification.&lt;/cite&gt;
  Addison-Wesley.
  1998.
  &lt;a href=&quot;http://java.sun.com/docs/books/jls/index.html&quot;&gt;http://java.sun.com/docs/books/jls/index.html&lt;/a&gt;
  &lt;/dd&gt;
</pre>
 <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-p</b><i> pattern</i></dt> 
<dd>Specifies the pattern by which the string [[<i>label</i>]] is replaced. The pattern may include the variables <b>%b</b> (which will be replaced by the value of the <b>-b</b> option) and <b>%L</b> (which will be replaced by the <i>label</i>). The default pattern is  <pre>&lt;a href=&quot;%b#%L&quot; rel=&quot;biblioentry&quot;&gt;[%L]&lt;/a&gt;
    </pre>  </dd> 
<dt><b>-b</b><i> base</i></dt> 
<dd>Sets the value for the <b>%b</b> variable in the pattern. Typically this is set to a relative or absolute URL. By default this value is an empty string.</dd> 
<dt><b>-s</b><i> separator</i></dt> 
<dd>If there are multiple authors or editors in an entry, their names will be listed with a separator in between. By default the separator is &quot;; &quot; (i.e., a semicolon and a space). With this option the separator can be changed.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operands are supported:</p>
<dl> 
<dt><i>bibfile</i></dt> 
<dd>The name of a bibliographic database must be given. It must be a file in <b><a href="/docs/linux/man/1-refer/">refer</a></b>(1) format and every entry must have at least a <b>%L</b> field, which is compared to the bracketed labels. (Entries without such a field will be ignored.)</dd> 
<dt><i>file</i></dt> 
<dd>The name of the input file is optional. If absent, <b>hxmkbib</b>(1) will read the template from stdin.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful completion.</dd> 
<dt><b>&gt; 0</b></dt> 
<dd>An error occurred. Usually this is because a file could not be opened or because the %{ and %} pairs are not properly nested. Very rarely it may also be an out of memory error. Some of the possible error messages:</dd> 
<dt><i>missing ':' in pattern</i></dt> 
<dd><b>hxmkbib</b> found a %{ but the second or third letter after it was not a colon.</dd> 
<dt><i>no '%{' in template file</i></dt> 
<dd>The template file is unusable, because it contains no template.</dd> 
<dt><i>unbalanced %{..%} in pattern</i></dt> 
<dd>There are more %{ than %}.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>asc2xml</b>(1), <b>hxcite</b>(1), <b>hxmkbib</b>(1), <b>hxnormalize</b>(1), <b>hxnum</b>(1), <b>hxprune</b>(1), <b>hxtoc</b>(1), <b>hxunent</b>(1), <b>xml2asc</b>(1), <b>UTF-8</b> (RFC 2279)</p> <h2>BUGS</h2>
<p>Sorting is primitive: the program doesn't parse dates or names and simply sorts &quot;Jan 2000&quot; under the letter &quot;J&quot; and &quot;Albert Camus&quot; under the letter &quot;A&quot;. For the moment the only work-around is to put names in the <i>bibfile</i> as &quot;Camus, Albert&quot;.</p>
<p>The program simply lists all authors or editors. There is no way to generate an &quot;et. al.&quot; after the third one. The work-around is to put the &quot;et. al.&quot; in the <i>bibfile</i>. Putting commas between the first authors and the word &quot;and&quot; before the final one is also not possible.</p>
<p>The program doesn't try to interpret names of authors or editors and they cannot be reformatted. It is impossible to write a name that is specified as &quot;Sartre, Jean-Paul&quot; in the <i>bibfile</i> as &quot;J. Sartre&quot; or as &quot;Jean-Paul Sartre&quot; in the output.</p>
<p>There is no way to suppress a period after a field if the field already ends with a period. E.g., the template &quot;%{A:A.%}&quot; may generate &quot;A. Person Jr..&quot; if the author is &quot;A. Person Jr.&quot; The only option is to either not put periods in the <i>bibfile</i> or not put periods in the template.</p>
<p>Entries in the <i>bibfile</i> can only be used if they have a <b>%L</b> (label) field. The program cannot find entries by searching for keywords, like <b><a href="/docs/linux/man/1-refer/">refer</a></b>(1).</p>
<p><b>hxmkbib</b> will replace any ampersands (&amp;) and less-than (&lt;) and greater-than (&gt;) signs that occur in the <i>bibfile</i> by their XML entities &amp;amp; &amp;lt; &amp;gt; on the assumption that the template is HTML/XML. This may not be appropriate for other formats.</p>
<p><b>hxcite-mkbib</b> is a (bash) shell script that calls <b>hxcite</b>(1) and <b>hxmkbib</b>(1), and is therefore not portable to all platforms.</p>
