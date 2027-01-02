---
title: "MKDoc::XML::Dumper(3)"
name: "mkdoc-xml-dumper"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mkdoc-xml-dumper/"
description: "MKDoc::XML::Dumper – Same as Data::Dumper, but with XML"
---

<p>MKDoc::XML::Dumper – Same as Data::Dumper, but with XML</p> <h2>SYNOPSIS</h2>
<pre><code>  use MKDoc::XML::Dumper;
  use Test::More 'no_plan';
  
  my $stuff  = [ qw /foo bar baz/, [], { hello =&gt; 'world', yo =&gt; \\'boo' } ];
  my $xml    = MKDoc::XML::Dumper-&gt;perl2xml ($stuff);
  my $stuff2 = MKDoc::XML::Dumper-&gt;xml2perl ($xml);
  is_deeply ($stuff, $stuff2); # prints 'ok'</code></pre><h2>SUMMARY</h2>
<p>MKDoc::XML::Dumper provides functionality equivalent to Data::Dumper except that rather than serializing structures into a Perl string, it serializes them into a generic XML file format.</p>
<p>Of course since XML cannot be evaled, it also provides a mechanism for undumping the xml back into a perl structure.</p>
<p>MKDoc::XML::Dumper supports scalar references, hash references, array references, reference references, and litterals. It also supports circular structures and back references to avoid creating unwanted extra copies of the same object.</p>
<p>That's all there is to it!</p> <h2>API</h2> <h3>my $xml = MKDoc::XML::Dumper-&gt;perl2xml ($perl);</h3>
<p>Turns $perl into an XML string. For instance:</p>

<pre>  my $perl = [ qw /foo bar baz/, { adam =&gt; 'apple', bruno =&gt; 'berry', chris =&gt; 'cherry' } ];
  print MKDoc::XML::Dumper-&gt;perl2xml ($perl);'
</pre>
<p>Will print something like:</p>

<pre>  &lt;array id=&quot;135338912&quot;&gt;
    &lt;item key=&quot;0&quot;&gt;
      &lt;litteral&gt;foo&lt;/litteral&gt;
    &lt;/item&gt;
    &lt;item key=&quot;1&quot;&gt;
      &lt;litteral&gt;bar&lt;/litteral&gt;
    &lt;/item&gt;
    &lt;item key=&quot;2&quot;&gt;
      &lt;litteral&gt;baz&lt;/litteral&gt;
    &lt;/item&gt;
    &lt;item key=&quot;3&quot;&gt;
      &lt;hash id=&quot;135338708&quot;&gt;
        &lt;item key=&quot;bruno&quot;&gt;
          &lt;litteral&gt;berry&lt;/litteral&gt;
        &lt;/item&gt;
        &lt;item key=&quot;adam&quot;&gt;
          &lt;litteral&gt;apple&lt;/litteral&gt;
        &lt;/item&gt;
        &lt;item key=&quot;chris&quot;&gt;
          &lt;litteral&gt;cherry&lt;/litteral&gt;
        &lt;/item&gt;
      &lt;/hash&gt;
    &lt;/item&gt;
  &lt;/array&gt;
</pre>
<p>As you can see, every object has an id. This allows for backreferencing, so:</p>

<pre>  my $perl = undef;
  $perl    = \$perl;
  print MKDoc::XML::Dumper-&gt;perl2xml ($perl);'
</pre>
<p>Prints something like:</p>

<pre>  &lt;ref id=&quot;135338888&quot;&gt;
    &lt;backref id=&quot;135338888&quot; /&gt;
  &lt;/ref&gt;
</pre>
<p>For the curious, these identifiers are computed using some perl black magic:</p>

<pre>  my $id = 0 + $reference;
</pre> <h3>my $perl = MKDoc::XML::Dumper-&gt;perl2xml ($xml);</h3>
<p>Does the exact reverse operation as <b>xml2perl()</b>.</p> <h2>AUTHOR</h2>
<p>Copyright 2003 - MKDoc Holdings Ltd.</p>
<p>Author: Jean-Michel Hiver</p>
<p>This module is free software and is distributed under the same license as Perl itself. Use it at your own risk.</p> <h2>SEE ALSO</h2>
<p>MKDoc::XML::Decode MKDoc::XML::Encode</p>
