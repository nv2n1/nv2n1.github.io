---
title: "hxpipe(1)"
name: "hxpipe"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxpipe/"
description: "hxpipe – convert XML file to a format easier to parse with Perl or AWK"
---

<p>hxpipe – convert XML file to a format easier to parse with Perl or AWK</p> <h2>SYNOPSIS</h2>
<pre><code>hxpipe [ -l ] [ -- ] [ file-or-URL ]</code></pre><h2>DESCRIPTION</h2>
<p><b>hxpipe</b> parses an HTML or XML file and outputs a line-oriented representation of it that is well suited to further processing with AWK or similar tools. The format is similar to the ESIS (Element Structure Information Set) that is output by nsgmls/onsgmls.</p>
<p>The reverse operation, converting back to mark-up, is performed by the <b>hxunpipe</b> program.</p>
<p>The output format is as follows:</p>
<dl> 
<dt>&lt;!--comment--&gt;</dt> 
<dd>Comments are output as  <pre>*comment
    </pre> <p>I.e., a single line starting with &quot;*&quot; followed by the text of the comment. Line feeds, carriage returns and tabs in the text are written as &quot;\n&quot;, &quot;\r&quot; and &quot;\t&quot;, respectively. Text that looks like a numerical character entity is written with the &quot;&amp;&quot; replaced by &quot;\&quot;. The line ends with a line feed.</p> </dd>
<dd>Note that onsgmls outputs comments starting with a &quot;_&quot; instead of a &quot;*&quot; and doesn't replace the &quot;&amp;&quot; of numerical character entities by &quot;\&quot; (and by default it omits comments altogether).</dd></dl>
<dl> 
<dt>&lt;?processing instruction&gt;</dt> 
<dd>Processing instructions are output as  <pre>?processing instruction
    </pre> <p>I.e., a single line starting with a &quot;?&quot; followed by the text of the processing instruction. The text is escaped as for comments (see above).</p> </dd> 
<dt>&lt;!DOCTYPE root PUBLIC &quot;-//foo//DTD bar//EN&quot; &quot;http://example.org/dtd&quot;&gt;</dt> 
<dd>DOCTYPEs are output as one of the following:  <pre>!root &quot;-//foo//DTD bar//EN&quot; http://example.org/dtd
!root &quot;-//foo//DTD bar//EN&quot;
!root &quot;&quot; http://example.org/dtd
!root &quot;&quot;
    </pre> <p>for respectively: a DOCTYPE with (1) both a public and a system identifier, (2) only a public identifier, (3) only a system identifier, or (4) neither of the two. I.e., a single line starting with a &quot;!&quot;, followed by a space and a possibly empty quoted string, followed optionally by a space and arbitrary text. Note the quotes for the public identifier and the absence of quotes for the system identifier.</p> </dd> 
<dt>&lt;elt att1=&quot;value1&quot; att2=&quot;value2&quot;&gt;</dt> 
<dd>A start tag is output as  <pre>Aatt1 CDATA value1
Aatt2 CDATA value2
(elt
    </pre> <p>I.e., as zero or more lines for the attributes and one line for the element type. Each line for an attribute starts with &quot;A&quot; followed by the name of the attribute, a space, the literal string &quot;CDATA&quot;, another space, and the attribute value. The text of the attribute value is escaped as for comments (see above). The line for the element type starts with &quot;(&quot; followed by the element type.</p> </dd>
<dd><b>hxpipe</b> does not read DTDs and assumes that attributes are always CDATA. It never generates other types (IMPLIED, TOKEN, ID, etc.), unlike onsgmls.</dd></dl>
<dl> 
<dt>&lt;/elt&gt;</dt> 
<dd>End tags are output as  <pre>)elt
    </pre> <p>I.e., as a line starting with &quot;)&quot; followed by the element type.</p> </dd> 
<dt>&lt;empty att1=&quot;val1&quot; att2=&quot;val2&quot;/&gt;</dt> 
<dd>Empty elements (in XML) are output as  <pre>Aatt1 CDATA val1
Aatt2 CDATA val2
|empty
    </pre> <p>I.e., as zero or more lines for attributes and one line starting with &quot;|&quot; followed by the element type.</p> </dd>
<dd>Note that <b>onsgmls</b> never outputs &quot;|&quot;. (However, it can optionally output a line consisting of a single &quot;e&quot; just before the &quot;(&quot; line, to indicate that the element is empty.)</dd></dl>
<dl> 
<dt>text</dt> 
<dd>Text is output as  <pre>-text
    </pre> <p>I.e., as a single line starting with a &quot;-&quot;. The text is escaped as for comments (see above).</p> </dd> 
<dt>line numbers</dt> 
<dd>When the <b>-l</b> option is in effect, <b>hxpipe</b> will intersperse the output with lines of the form  <pre>L12
    </pre> <p>where &quot;12&quot; is replaced with the line number in the source where the next output came from.</p> </dd>
</dl>
<p><b>hxpipe</b> does not normalize the input and does not add mising tags. It is thus possible that there are unequal numbers of &quot;(&quot; and &quot;)&quot; lines. If it is important that every start tag is matched by an end tag, pipe the input through <b>hxnormalize -x</b> first.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-l</b></dt> 
<dd>Add &quot;L&quot; lines to the output to indicate the line numbers in the source.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>file-or-URL</i></dt> 
<dd>The name or URL of an HTML file. If absent, standard input is read instead.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful completion.</dd> 
<dt><b>&gt; 0</b></dt> 
<dd>An error occurred in the parsing of the HTML file. <b>hxpipe</b> will try to correct the error and produce output anyway.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>To use a proxy to retrieve remote files, set the environment variables <b>http_proxy</b> and <b>ftp_proxy</b>. E.g., <b>http_proxy=&quot;http://localhost:8080/&quot;</b></p> <h2>BUGS</h2>
<p>The error recovery for incorrect HTML is primitive. <b>hxnormalize</b> can currently only retrieve remote files over HTTP. It doesn't handle password-protected files, nor files whose content depends on HTTP &quot;cookies.&quot;</p> <h2>SEE ALSO</h2>
<p><b>hxunpipe</b>(1), <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a></b>(1).</p>
