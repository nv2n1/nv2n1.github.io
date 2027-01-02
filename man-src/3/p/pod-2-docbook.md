---
title: "Pod::2::DocBook(3)"
name: "pod-2-docbook"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-2-docbook/"
description: "Pod::2::DocBook – Convert Pod data to DocBook SGML"
---

<p>Pod::2::DocBook – Convert Pod data to DocBook SGML</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pod::2::DocBook;
    my $parser = Pod::2::DocBook-&gt;new(
        title             =&gt; 'My Article',
        doctype           =&gt; 'article',
        base_id           =&gt; 'article42'
        fix_double_quotes =&gt; 1,
        spaces            =&gt; 3,
        id_version        =&gt; 2,
    );
  $parser-&gt;parse_from_file ('my_article.pod', 'my_article.sgml');</code></pre><h2>DESCRIPTION</h2>
<p>Pod::2::DocBook is a module for translating Pod-formatted documents to DocBook 4.2 SGML (see &lt;http://www.docbook.org/&gt;). It is primarily a back end for <b>pod2docbook</b>, but, as a Pod::Parser subclass, it can be used on its own. The only public extensions to the Pod::Parser interface are options available to &quot;new()&quot;:</p>
<dl> 
<dt>doctype</dt> 
<dd>This option sets the output document's doctype. The currently supported types are <b>article</b>, <b>chapter</b>, <b>refentry</b> and <b>section</b>. Special processing is performed when the doctype is set to <b>refentry</b> (see &quot;Document Types&quot;). You <i>must</i> set this option in order to get valid DocBook output.</dd> 
<dt>fix_double_quotes</dt> 
<dd>If this option is set to a true value, pairs of double quote characters ('&quot;') in ordinary paragraphs will be replaced with <b>&lt;quote&gt;</b> and <b>&lt;/quote&gt;</b>. See &quot;Ordinary Paragraphs&quot; for details.</dd> 
<dt>header</dt> 
<dd>If this option is set to a true value, Pod::2::DocBook will emit a DOCTYPE as the first line of output.</dd> 
<dt>spaces</dt> 
<dd>Pod::2::DocBook produces pretty-printed output. This option sets the number of spaces per level of indentation in the output.</dd> 
<dt>title</dt> 
<dd>This option sets the output document's title.</dd>
</dl>
<p>The rest of this document only describes issues specific to Pod::2::DocBook; for details on invoking the parser, specifically the &quot;new()&quot;, &quot;parse_from_file()&quot; and &quot;parse_from_filehandle()&quot; methods, see Pod::Parser.</p> <h2>METHODS</h2>
<pre>    use base 'Pod::Parser';
</pre> <h3><b>initialize()</b></h3>
<p>Initialize parser.</p> <h3><b>begin_pod()</b></h3>
<p>Output docbook header stuff.</p> <h3><b>end_pod()</b></h3>
<p>Output docbook footer. Will print also errors if any in a comment block.</p> <h3>commans($command, $paragraph, $line_num)</h3>
<p>Process POD commands.</p> <h3>textblock ($paragraph, $line_num)</h3>
<p>Process text block.</p> <h3>verbatim($paragraph, $line_num)</h3>
<p>Process verbatim text block.</p> <h3>interior_sequence($command, $argument, $seq)</h3>
<p>Process formatting commands.</p> <h3>error_msg</h3>
<p>Returns parser error message(s) if any occured.</p> <h3>make_id($text)</h3>
<p>default id format -</p>
<p>Function will construct an element id string. Id string is composed of &quot;join (':', $parser-&gt;{base_id}, $text)&quot;, where $text in most cases is the pod heading text.</p>
<p>version 2 id format -</p>
<p>having ':' in id was not a best choice. (Xerces complains - Attribute value &quot;lib.Moose.Manual.pod:NAME&quot; of type ID must be an NCName when namespaces are enabled.) To not break backwards compatibity switch with <i>&lt;id_version =</i> 2&gt;&gt; in constructor for using '-' instead.</p>
<p>The xml id string has strict format. Checkout &quot;cleanup_id&quot; function for specification.</p> <h3>make_uniq_id($text)</h3>
<p>Calls &quot;$parser-&gt;make_id($text)&quot; and checks if such id was already generated. If so, generates new one by adding _i1 (or _i2, i3, ...) to the id string. Return value is new uniq id string.</p> <h3>cleanup_id($id_string)</h3>
<p>This function is used internally to remove/change any illegal characters from the elements id string. (see http://www.w3.org/TR/2000/REC-xml-20001006#NT-Name for the id string specification)</p>

<pre>    $id_string =~ s/&lt;!\[CDATA\[(.+?)\]\]&gt;/$1/g;   # keep just inside of CDATA
    $id_string =~ s/&lt;.+?&gt;//g;                     # remove tags
    $id_string =~ s/^\s*//;                       # ltrim spaces
    $id_string =~ s/\s*$//;                       # rtrim spaces
    $id_string =~ tr{/ }{._};                     # replace / with . and spaces with _
    $id_string =~ s/[^\-_a-zA-Z0-9\.: ]//g;       # closed set of characters allowed in id string
</pre>
<p>In the worst case when the $id_string after clean up will not conform with the specification, warning will be printed out and random number with leading colon will be used.</p> <h2>POD TO DOCBOOK TRANSLATION</h2>
<p>Pod is a deceptively simple format; it is easy to learn and very straightforward to use, but it is suprisingly expressive. Nevertheless, it is not nearly as expressive or complex as DocBook. In most cases, given some Pod, the analogous DocBook markup is obvious, but not always. This section describes how Pod::2::DocBook treats Pod input so that Pod authors may make informed choices. In every case, Pod::2::DocBook strives to make easy things easy and hard things possible.</p>
<p>The primary motivation behind Pod::2::DocBook is to facilitate single-source publishing. That is, you should be able to generate man pages, web pages, PDF and PostScript documents, or any other format your SGML and/or Pod tools can produce, from the same Pod source, without the need for hand-editing any intermediate files. This may not always be possible, or you may simply choose to render Pod to DocBook and use that as your single source. To satisfy the first requirement, Pod::2::DocBook always processes the entire Pod source and tries very hard to produce valid DocBook markup, even in the presence of malformed Pod (see &quot;DIAGNOSTICS&quot;). To satisfy the second requirement (and to be a little nifty), Pod::2::DocBook pretty-prints its output. If you're curious about what specific output to expect, read on.</p> <h3>Document Types</h3>
<p>DocBook's structure is very modular; many of its document types can be embedded directly into other documents. Accordingly, Pod::2::DocBook will generate four different document types: <b>article</b>, <b>chapter</b>, <b>refentry</b>, and <b>section</b>. This makes it easy, for instance, to write all the chapters of a book in separate Pod documents, translate them into DocBook markup and later glue them together before processing the entire book. You could do the same with each section in an article, or you could write the entire article in a single Pod document. Other document types, such as <b>book</b> and <b>set</b>, do not map easily from Pod, because they require structure for which there is no Pod equivalent. But given sections and chapters, making larger documents becomes much simpler.</p>
<p>The <b>refentry</b> document type is a little different from the others. Sections, articles, and chapters are essentially composed of nested sections. But a refentry has specialized elements for the <i>NAME</i> and <i>SYNOPSIS</i> sections. To accommodate this, Pod::2::DocBook performs extra processing on the Pod source when the <b>doctype</b> is set to <b>refentry</b>. You probably don't have to do anything to your document to assist the processing; typical man page conventions cover the requirements. Just make sure that the <i>NAME</i> and <i>SYNOPSIS</i> headers are both <b>=head1</b>s, that &quot;NAME&quot; and &quot;SYNOPSIS&quot; are both uppercase, and that <b>=head1 NAME</b> is the first line of Pod source.</p> <h3>Ordinary Paragraphs</h3>
<p>Ordinary paragraphs in a Pod document translate naturally to DocBook paragraphs. Specifically, after any formatting codes are processed, the characters &quot;&lt;&quot;, &quot;&gt;&quot; and &quot;&amp;&quot; are translated to their respective SGML character entities, and the paragraph is wrapped in <b>&lt;para&gt;</b> and <b>&lt;/para&gt;</b>.</p>
<p>For example, given this Pod paragraph:</p>

<pre>  Here is some text with I&lt;italics&gt; &amp; an ampersand.
</pre>
<p>Pod::2::DocBook would produce DocBook markup similar to this:</p>

<pre>  &lt;para&gt;
    Here is some text with &lt;emphasis role=&quot;italic&quot;&gt;italics&lt;/emphasis&gt;
    &amp;amp; an ampersand.
  &lt;/para&gt;
</pre>
<p>Depending on your final output format, you may sometimes want double quotes in ordinary paragraphs to show up ultimately as &quot;smart quotes&quot; (little 66s and 99s). Pod::2::DocBook offers a convenient mechanism for handling double quotes in ordinary paragraphs and letting your SGML toolchain manage their presentation: the <b>fix_double_quotes</b> option to &quot;new()&quot;. If this option is set to a true value, Pod::2::DocBook will replace pairs of double quotes in ordinary paragraphs (and <i>only</i> in ordinary paragraphs) with <b>&lt;quote&gt;</b> and <b>&lt;/quote&gt;</b>.</p>
<p>For example, given this Pod paragraph:</p>

<pre>  Here is some text with I&lt;italics&gt; &amp; an &quot;ampersand&quot;.
</pre>
<p>Pod::2::DocBook, with <b>fix_double_quotes</b> set, would produce DocBook markup similar to this:</p>

<pre>  &lt;para&gt;
    Here is some text with &lt;emphasis role=&quot;italic&quot;&gt;italics&lt;/emphasis&gt;
    &amp;amp; an &lt;quote&gt;ampersand&lt;/quote&gt;.
  &lt;/para&gt;
</pre>
<p>If you have a paragraph with an odd number of double quotes, the last one will be left untouched, which may or may not be what you want. If you have such a document, replace the unpaired double quote character with <b>E&lt;quot&gt;</b>, and Pod::2::DocBook should be able to give you the output you expect. Also, if you have any <b>=begin docbook</b> ... <b>=end docbook</b> regions (see &quot;Embedded DocBook Markup&quot;) in your Pod, you are responsible for managing your own quotes in those regions.</p> <h3>Verbatim Paragraphs</h3>
<p>Verbatim paragraphs translate even more naturally; perlpodspec mandates that absolutely no processing should be performed on them. So Pod::2::DocBook simply marks them as CDATA and wraps them in <b>&lt;screen&gt;</b> and <b>&lt;/screen&gt;</b>. They are not indented the way ordinary paragraphs are, because they treat whitespace as significant.</p>
<p>For example, given this verbatim paragraph (imagine there's leading whitespace in the source):</p>

<pre>  my $i = 10;
  while (&lt;&gt; &amp;&amp; $i--) {
      print &quot;$i: $_&quot;;
  }
</pre>
<p>Pod::2::DocBook would produce DocBook markup similar to this:</p>

<pre>  &lt;screen&gt;&lt;![CDATA[my $i = 10;
  while (&lt;&gt; &amp;&amp; $i--) {
      print &quot;$i: $_&quot;;
  }]] &gt;&lt;/screen&gt;
</pre>
<p>Multiple contiguous verbatim paragraphs are treated as a single <i>screen</i> element, with blank lines separating the paragraphs, as dictated by perlpodspec.</p> <h3>Command Paragraphs</h3>
<dl> 
<dt>&quot;=head1 Heading Text&quot;</dt> 
 
<dt>&quot;=head2 Heading Text&quot;</dt> 
 
<dt>&quot;=head3 Heading Text&quot;</dt> 
 
<dt>&quot;=head4 Heading Text&quot;</dt> 
<dd>All of the Pod heading commands produce DocBook <i>section</i> elements, with the heading text as titles. Pod::2::DocBook (perlpod) only allows for 4 heading levels, but DocBook allows arbitrary nesting; see &quot;Embedded DocBook Markup&quot; if you need more than 4 levels. Pod::2::DocBook only looks at relative heading levels to determine nesting. For example, this bit of Pod:  <pre>  =head1 1
  Contents of section 1
  =head2 1.1
  Contents of section 1.1
    </pre> <p>and this bit of Pod:</p>  <pre>  =head1 1
  Contents of section 1
  =head3 1.1
  Contents of section 1.1
    </pre> <p>both produce the same DocBook markup, which will look something like this:</p>  <pre>  &lt;section id=&quot;article-My-Article-1&quot;&gt;&lt;title&gt;1&lt;/title&gt;
    &lt;para&gt;
      Contents of section 1
    &lt;/para&gt;
    &lt;section id=&quot;article-My-Article-1-1&quot;&gt;&lt;title&gt;1.1&lt;/title&gt;
      &lt;para&gt;
        Contents of section 1.1
      &lt;/para&gt;
    &lt;/section&gt;
  &lt;/section&gt;
    </pre> <p>Note that Pod::2::DocBook automatically generates section identifiers from your doctype, document title and section title. It does the same when you make internal links (see &quot;Formatting Codes&quot;, ensuring that if you supply the same link text as you did for the section title, the resulting identifiers will be the same.</p> </dd> 
<dt>&quot;=over indentlevel&quot;</dt> 
 
<dt>&quot;=item stuff...&quot;</dt> 
 
<dt>&quot;=back&quot;</dt> 
<dd>&quot;=over&quot; ... &quot;=back&quot; regions are somewhat complex, in that they can lead to a variety of DocBook constructs. In every case, <i>indentlevel</i> is ignored by Pod::2::DocBook, since that's best left to your stylesheets. <p>An &quot;=over&quot; ... &quot;=back&quot; region with no &quot;=item&quot;s represents indented text and maps directly to a DocBook <i>blockquote</i> element. Given this source:</p>  <pre>  =over 4
  This text should be indented.
  =back
    </pre> <p>Pod::2::DocBook will produce DocBook markup similar to this:</p>  <pre>  &lt;blockquote&gt;
    &lt;para&gt;
      This text should be indented.
    &lt;/para&gt;
  &lt;/blockquote&gt;
    </pre> <p>Inside an &quot;=over&quot; ... &quot;=back&quot; region, &quot;=item&quot; commands generate lists. The text that follows the first &quot;=item&quot; determines the type of list that will be output:</p> </dd>
</dl> <ul> <li>&quot;*&quot; (an asterisk) produces <b>&lt;itemizedlist&gt;</b></li> <li>&quot;1&quot; or &quot;1.&quot; produces <b>&lt;orderedlist numeration=&quot;arabic&quot;&gt;</b></li> <li>&quot;a&quot; or &quot;a.&quot; produces <b>&lt;orderedlist numeration=&quot;loweralpha&quot;&gt;</b></li> <li>&quot;A&quot; or &quot;A.&quot; produces <b>&lt;orderedlist numeration=&quot;upperalpha&quot;&gt;</b></li> <li>&quot;i&quot; or &quot;i.&quot; produces <b>&lt;orderedlist numeration=&quot;lowerroman&quot;&gt;</b></li> <li>&quot;I&quot; or &quot;I.&quot; produces <b>&lt;orderedlist numeration=&quot;upperroman&quot;&gt;</b></li> <li>anything else produces <b>&lt;variablelist&gt;</b></li>
</ul> <p>Since the output from each of these is relatively verbose, the best way to see examples is to actually render some Pod into DocBook.</p> <dl> 
<dt>&quot;=pod&quot;</dt> 
 
<dt>&quot;=cut&quot;</dt> 
<dd>Pod::Parser recognizes these commands, and, therefore, so does Pod::2::DocBook, but they don't produce any output.</dd> 
<dt>&quot;=begin formatname&quot;</dt> 
 
<dt>&quot;=end formatname&quot;</dt> 
 
<dt>&quot;=for formatname text...&quot;</dt> 
<dd>Pod::2::DocBook supports two formats: <b>docbook</b>, explained in &quot;Embedded DocBook Markup&quot;, and <b>table</b>, explained in &quot;Simple Tables&quot;.</dd> 
<dt>&quot;=encoding encodingname&quot;</dt> 
<dd>This command is currently not supported. If Pod::2::DocBook encounters a document that contains &quot;=encoding&quot;, it will ignore the command and report an error (&quot;unknown command `%s' at line %d in file %s&quot;).</dd>
</dl>
<p><i>Embedded DocBook Markup</i></p>
<p>There are a wide range of DocBook structures for which there is no Pod equivalent. For these, you will have to provide your own markup using <b>=begin docbook</b> ... <b>=end docbook</b> or <b>=for docbook ...</b>. Pod::2::DocBook will directly output whatever text you provide, unprocessed, so it's up to you to ensure that it's valid DocBook.</p>
<p>Images, footnotes and many inline elements are obvious candidates for embedded markup. Another possible use is nesting sections more than four-deep. For example, given this source:</p>

<pre>  =head1  1
  This is Section 1
  =head2 1.1
  This is Section 1.1
  =head3 1.1.1
  This is Section 1.1.1
  =head4 1.1.1.1
  This is Section 1.1.1.1
  =begin docbook
  &lt;section&gt;
  &lt;title&gt;1.1.1.1.1&lt;/title&gt;
  &lt;para&gt;This is Section 1.1.1.1.1&lt;/para&gt;
  &lt;/section&gt;
  =end docbook
</pre>
<p>Pod::2::DocBook will generate DocBook markup similar to this:</p>

<pre>    &lt;section id=&quot;article-My-Article-1&quot;&gt;&lt;title&gt;1&lt;/title&gt;
      &lt;para&gt;
        This is Section 1
      &lt;/para&gt;
      &lt;section id=&quot;article-My-Article-1-1&quot;&gt;&lt;title&gt;1.1&lt;/title&gt;
        &lt;para&gt;
      This is Section 1.1
        &lt;/para&gt;
        &lt;section id=&quot;article-My-Article-1-1-1&quot;&gt;&lt;title&gt;1.1.1&lt;/title&gt;
          &lt;para&gt;
        This is Section 1.1.1
          &lt;/para&gt;
          &lt;section id=&quot;article-My-Article-1-1-1-1&quot;&gt;&lt;title&gt;1.1.1.1&lt;/title&gt;
            &lt;para&gt;
          This is Section 1.1.1.1
            &lt;/para&gt;
  &lt;section&gt;
  &lt;title&gt;1.1.1.1.1&lt;/title&gt;
  &lt;para&gt;This is Section 1.1.1.1.1&lt;/para&gt;
  &lt;/section&gt;
          &lt;/section&gt;
        &lt;/section&gt;
      &lt;/section&gt;
    &lt;/section&gt;
</pre>
<p><i>Simple Tables</i></p>
<p>Pod::2::DocBook also provides a mechanism for generating basic tables with <b>=begin table</b> and <b>=end docbook</b>. If you have simple tabular data or a CSV file exported from some application, Pod::2::DocBook makes it easy to generate a table from your data. The syntax is intended to be simple, so DocBook's entire table feature set is not represented, but even if you do need more complex table markup than Pod::2::DocBook produces, you can rapidly produce some markup which you can hand-edit and then embed directly in your Pod with <b>=begin docbook</b> ... <b>=end docbook</b>. Each table definition spans multiple lines, so there is no equivalent <b>=for table</b> command.</p>
<p>The first line of a table definition gives the table's title. The second line gives a list of comma-separated column specifications (really just column alignments), each of which can be <b>left</b>, <b>center</b> or <b>right</b>. The third line is a list of comma-separated column headings, and every subsequent line consists of comma-separated row data. If any of your data actually contain commas, you can enclose them in double quotes; if they also contain double quotes, you must escape the inner quotes with backslashes (typical CSV stuff).</p>
<p>Here's an example:</p>

<pre>  =begin table
  Sample Table
  left,center,right
  Powers of Ten,Planets,Dollars
  10,Earth,$1
  100,Mercury,$5
  1000,Mars,$10
  10000,Venus,$20
  100000,&quot;Jupiter, Saturn&quot;,$50
  =end table
</pre>
<p>And here's what Pod::2::DocBook would do with it:</p>

<pre>  &lt;table&gt;
    &lt;title&gt;Sample Table&lt;/title&gt;
    &lt;tgroup cols=&quot;3&quot;&gt;
      &lt;colspec align=&quot;left&quot;&gt;
      &lt;colspec align=&quot;center&quot;&gt;
      &lt;colspec align=&quot;right&quot;&gt;
      &lt;thead&gt;
        &lt;row&gt;
          &lt;entry&gt;Powers of Ten&lt;/entry&gt;
          &lt;entry&gt;Planets&lt;/entry&gt;
          &lt;entry&gt;Dollars&lt;/entry&gt;
        &lt;/row&gt;
      &lt;/thead&gt;
      &lt;tbody&gt;
        &lt;row&gt;
          &lt;entry&gt;10&lt;/entry&gt;
          &lt;entry&gt;Earth&lt;/entry&gt;
          &lt;entry&gt;$1&lt;/entry&gt;
        &lt;/row&gt;
        &lt;row&gt;
          &lt;entry&gt;100&lt;/entry&gt;
          &lt;entry&gt;Mercury&lt;/entry&gt;
          &lt;entry&gt;$5&lt;/entry&gt;
        &lt;/row&gt;
        &lt;row&gt;
          &lt;entry&gt;1000&lt;/entry&gt;
          &lt;entry&gt;Mars&lt;/entry&gt;
          &lt;entry&gt;$10&lt;/entry&gt;
        &lt;/row&gt;
        &lt;row&gt;
          &lt;entry&gt;10000&lt;/entry&gt;
          &lt;entry&gt;Venus&lt;/entry&gt;
          &lt;entry&gt;$20&lt;/entry&gt;
        &lt;/row&gt;
        &lt;row&gt;
          &lt;entry&gt;100000&lt;/entry&gt;
          &lt;entry&gt;Jupiter, Saturn&lt;/entry&gt;
          &lt;entry&gt;$50&lt;/entry&gt;
        &lt;/row&gt;
      &lt;/tbody&gt;
    &lt;/tgroup&gt;
  &lt;/table&gt;
</pre> <h3>Formatting Codes</h3>
<p>Pod formatting codes render directly into DocBook as inline elements:</p>
<ul> <li>&quot;I&lt;text&gt;&quot;  <pre>  &lt;emphasis role=&quot;italic&quot;&gt;text&lt;/emphasis&gt;
    </pre> </li> <li>&quot;B&lt;text&gt;&quot;  <pre>  &lt;emphasis role=&quot;bold&quot;&gt;text&lt;/emphasis&gt;
    </pre> </li> <li>&quot;C&lt;code&gt;&quot;  <pre>  &lt;literal role=&quot;code&quot;&gt;&lt;![CDATA[code]] &gt;&lt;/literal&gt;
    </pre> </li> <li>&quot;L&lt;name&gt;&quot;  <pre>  &lt;citerefentry&gt;&lt;refentrytitle&gt;name&lt;/refentrytitle&gt;&lt;/citerefentry&gt;
    </pre> </li> <li>&quot;L&lt;name(n)&gt;&quot;  <pre>  &lt;citerefentry&gt;&lt;refentrytitle&gt;name&lt;/refentrytitle&gt;
  &lt;manvolnum&gt;n&lt;/manvolnum&gt;&lt;/citerefentry&gt;
    </pre> </li> <li>&quot;L&lt;name/&quot;sec&quot;&gt;&quot; or &quot;L&lt;name/sec&gt;&quot;  <pre>  &lt;quote&gt;sec&lt;/quote&gt; in &lt;citerefentry&gt;
  &lt;refentrytitle&gt;name&lt;/refentrytitle&gt;&lt;/citerefentry&gt;
    </pre> </li> <li>&quot;L&lt;name(n)/&quot;sec&quot;&gt;&quot; or &quot;L&lt;name(n)/sec&gt;&quot;  <pre>  &lt;quote&gt;sec&lt;/quote&gt; in &lt;citerefentry&gt;
  &lt;refentrytitle&gt;name&lt;/refentrytitle&gt;&lt;manvolnum&gt;n&lt;/manvolnum&gt;
  &lt;/citerefentry&gt;
    </pre> </li> <li>&quot;L&lt;/&quot;sec&quot;&gt;&quot; or &quot;L&lt;/sec&gt;&quot; or &quot;L&lt;&quot;sec&quot;&gt;&quot;  <pre>  &lt;link linkend=&quot;article-My-Article-sec&quot;&gt;&lt;quote&gt;sec&lt;/quote&gt;&lt;/link&gt;
    </pre> </li> <li>&quot;L&lt;text|name&gt;&quot;  <pre>  text
    </pre> </li> <li>&quot;L&lt;text|name/&quot;sec&quot;&gt;&quot; or &quot;L&lt;text|name/sec&gt;&quot;  <pre>  text
    </pre> </li> <li>&quot;L&lt;text|/&quot;sec&quot;&gt;&quot; or &quot;L&lt;text|/sec&gt;&quot; or &quot;L&lt;text|&quot;sec&quot;&gt;&quot;  <pre>  &lt;link linkend=&quot;article-My-Article-sec&quot;&gt;&lt;quote&gt;text&lt;/quote&gt;&lt;/link&gt;
    </pre> </li> <li>&quot;L&lt;scheme:...&gt;&quot;  <pre>  &lt;ulink url=&quot;scheme:...&quot;&gt;scheme:...&lt;/ulink&gt;
    </pre> </li> <li>&quot;E&lt;verbar&gt;&quot;  <pre>  |
    </pre> </li> <li>&quot;E&lt;sol&gt;&quot;  <pre>  /
    </pre> </li> <li>&quot;E&lt;number&gt;&quot;  <pre>  &amp;#number;
    </pre> </li> <li>any other &quot;E&lt;escape&gt;&quot;  <pre>  &amp;escape;
    </pre> </li> <li>&quot;F&lt;filename&gt;&quot; <p>&lt;filename&gt;filename&lt;/filename&gt;</p> </li> <li>&quot;S&lt;text with spaces&gt;&quot;  <pre> text&amp;nbsp;with&amp;nbsp;spaces
    </pre> </li> <li>&quot;X&lt;topic name&gt;&quot; <p>&lt;indexterm&gt;&lt;primary&gt;topic name&lt;/primary&gt;&lt;/indexterm&gt;</p> </li>
</ul> <h2>DIAGNOSTICS</h2>
<p>Pod::2::DocBook makes every possible effort to produce valid DocBook markup, even with malformed POD source. Any processing errors will be noted in comments at the end of the output document. Even when errors occur, Pod::2::DocBook always reads the entire input document and never exits with a non-zero status.</p>
<dl> 
<dt>unknown command `%s' at line %d in file %s</dt> 
<dd>See &quot;Command Paragraph&quot; in perlpod for a list of valid commands. The command referenced in the error message was ignored.</dd> 
<dt>formatting code `%s' nested within `%s' at line %d in file %s</dt> 
<dd>See &quot;Formatting Codes&quot; in perlpod for details on which formatting codes can be nested. The offending code was translated into the output document as the raw text inside its angle brackets.</dd> 
<dt>unknown formatting code `%s' at line in file %s</dt> 
<dd>The input contained a formatting code not listed in perlpod; it was translated into the output document as the raw text inside the angle brackets.</dd> 
<dt>empty L&lt;&gt; at line %d in file %s</dt> 
<dd>Self-explanatory.</dd> 
<dt>invalid escape `%s' at line %d in file %s</dt> 
<dd>Self-explanatory; it was translated into the output document as the raw text inside the angle brackets.</dd> 
<dt>=item must be inside an =over ... =back section at line %d in file %s</dt> 
<dd>Self-explanatory. The `=item' referenced in the error was ignored.</dd> 
<dt>`=end %s' found but current region opened with `=begin %s'</dt> 
<dd>The closest `=end' command to the referenced `=begin' didn't match; processing continued as if the mismatched `=end' wasn't there.</dd> 
<dt>no matching `=end' for `=begin %s'</dt> 
<dd>Pod::2::DocBook reached the end of its input without finding an `=end' command to match the `=begin' referenced in the error; end-of-file processing continued.</dd> 
<dt>unknown colspec `%s' in table at line %d in file %s</dt> 
<dd>See &quot;Simple Tables&quot; for a list of supported column specifications.</dd> 
<dt>encountered unknown state `%s' (this should never happen)</dt> 
<dd>The state referred to is an internal variable used to properly manage nested DocBook structures. You should indeed never see this message, but if you do, you should contact the module's author.</dd>
</dl> <h2>SEE ALSO</h2>
<p>pod2docbook, perlpod, Pod::DocBook, SVN repo - &lt;https://cle.sk/repos/pub/cpan/Pod-2-DocBook/&gt;, &lt;http://www.ohloh.net/projects/pod-2-docbook&gt;, <i>doc/</i> + <i>examples/pod2docbook-docbook/</i> for Pod::2::DocBook DocBook documentation</p>
<p>DocBook related links: &lt;http://www.docbook.org/&gt;, &lt;http://www.sagehill.net/docbookxsl/&gt;, &lt;http://developers.cogentrts.com/cogent/prepdoc/pd-axfrequentlyuseddocbooktags.html&gt;</p> <h2>AUTHOR</h2>
<p>Alligator Descartes &lt;descarte@symbolstone.org&gt; wrote a module called Pod::2::DocBook, which was later maintained by Jan Iven &lt;jan.iven@cern.ch&gt;. That module was based on the original pod2html by Tom Christiansen &lt;tchrist@mox.perl.com&gt;.</p>
<p>Nandu Shah &lt;nandu@zvolve.com&gt; wrote Pod::DocBook, which is unrelated to the previous module (even though they both perform the same function). (&lt;http://search.cpan.org/~nandu/Pod-DocBook-1.2/&gt;)</p>
<p>Jozef Kutej &lt;jkutej@cpan.org&gt; renamed the module to Pod::2::DocBook because Nandus version was buried in the CPAN archive as an &quot;UNAUTHORIZED RELEASE&quot;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004, Nandu Shah &lt;nandu@zvolve.com&gt;</p>
<p>Copyright 2008, Jozef Kutej &lt;jkutej@cpan.org&gt;</p>
<p>This library is free software; you may redistribute it and/or modify it under the same terms as Perl itself</p>
