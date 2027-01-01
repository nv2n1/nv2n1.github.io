---
title: "XML::LibXSLT::Quick(3)"
name: "xml-libxslt-quick"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxslt-quick/"
description: "XML::LibXSLT::Quick – an easier to use (= \"quicker\") interface to XML::LibXSLT"
---

<p>XML::LibXSLT::Quick – an easier to use (= &quot;quicker&quot;) interface to XML::LibXSLT</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::LibXSLT::Quick ();
    my $stylesheet =
        XML::LibXSLT::Quick-&gt;new( { location =&gt; 'example/1.xsl', } );
    my $xml1_text = _utf8_slurp('example/1.xml');
    my $out_fn = 'foo.xml';
    $stylesheet-&gt;generic_transform(
        +{
            type =&gt; 'file',
            path =&gt; $out_fn,
        },
        $xml1_text,
    );</code></pre><h2>DESCRIPTION</h2>
<p>This is a module that wraps XML::LibXSLT with an easier to use interface.</p>
<p>It can be used to process XML documents using XSLT (Extensible Stylesheet Language Transformations) &lt;https://en.wikipedia.org/wiki/XSLT&gt; stylesheets.</p> <h2>METHODS</h2> <h3>XML::LibXSLT::Quick-&gt;new({ location=&gt;&quot;./xslt/my.xslt&quot;, });</h3>
<p>TBD.</p> <h3>$obj-&gt;<b>stylesheet()</b></h3>
<p>The result of <b>parse_stylesheet()</b>.</p> <h3>$obj-&gt;<b>xml_parser()</b></h3>
<p>The XML::LibXML instance.</p> <h3>$obj-&gt;generic_transform($dest, $source)</h3>
<p>To be discussed.</p>
<p>See &quot;t/using-quick-wrapper.t&quot; .</p>
<p>$dest can be:</p>
<p>&quot;\$my_string_var&quot;</p>
<p>&quot;{type =&gt; 'dom', }&quot; - the DOM will be returned.</p>
<p>&quot;{type =&gt; 'file', path =&gt; $filepath, }&quot; - the output string will be written to $filepath .</p>
<p>&quot;{type =&gt; 'implicit', }&quot; - the output string will be calculated but implicitly discarded and <b>undef()</b> returned. (Added in version 2.00300 .)</p>
<p>&quot;{type =&gt; 'return', }&quot; - the output string will be returned.</p>
<p>$source can be:</p>
<p>A string.</p>
<p>&quot;{type =&gt; 'file', path =&gt; $filepath, params =&gt; +{}, }&quot; - the file will be parsed.</p>
<p>&quot;{type =&gt; 'string', string =&gt; $my_xml_string, params =&gt; +{}, }&quot; - the string will be parsed.</p> <h3>$obj-&gt;output_as_chars($dom)</h3> <h3>$obj-&gt;transform(...)</h3> <h3>$obj-&gt;transform_into_chars(...)</h3>
<p>Delegating from $obj-&gt;<b>stylesheet()</b> . See XML::LibXSLT .</p> <h2>SEE ALSO</h2>
<p>XML::LibXSLT::Easy by Yuval Kogman - requires some MooseX modules.</p>
<p>XML::LibXSLT - used as the backend of this module.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p><b>NOTE!!! :</b> this licence applies to this file alone. The blanket licence for the distribution is &quot;same as Perl 5&quot;.</p>
<p>(I am not a lawyer (= &quot;IANAL&quot;) / etc. )</p>
<p>For more information, consult:</p>
<ul> <li>&lt;https://www.shlomifish.org/philosophy/computers/open-source/foss-licences-wars/rev2/#which-licence-same-as-perl&gt;</li> <li>&lt;https://github.com/shlomif/perl-XML-LibXSLT/issues/5&gt;</li> <li>&lt;https://en.wikiquote.org/w/index.php?title=Rick_Cook&amp;oldid=3060266&gt; <p>“Programming today is a race between software engineers striving to build bigger and better idiot-proof programs, and the Universe trying to produce bigger and better idiots. So far, the Universe is winning.”</p> </li>
</ul>
<p>Copyright 2022 by Shlomi Fish</p>
<p>This program is distributed under the MIT / Expat License: &lt;http://www.opensource.org/licenses/mit-license.php&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
