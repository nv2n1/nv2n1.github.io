---
title: "Encode::Encoder(3)"
name: "encode-encoder"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-encoder/"
description: "Encode::Encoder – Object Oriented Encoder"
---

<p>Encode::Encoder -- Object Oriented Encoder</p> <h2>SYNOPSIS</h2>
<pre><code>  use Encode::Encoder;
  # Encode::encode("ISO-8859-1", $data); 
  Encode::Encoder-&gt;new($data)-&gt;iso_8859_1; # OOP way
  # shortcut
  use Encode::Encoder qw(encoder);
  encoder($data)-&gt;iso_8859_1;
  # you can stack them!
  encoder($data)-&gt;iso_8859_1-&gt;base64;  # provided base64() is defined
  # you can use it as a decoder as well
  encoder($base64)-&gt;bytes('base64')-&gt;latin1;
  # stringified
  print encoder($data)-&gt;utf8-&gt;latin1;  # prints the string in latin1
  # numified
  encoder("\x{abcd}\x{ef}g")-&gt;utf8 == 6; # true. bytes::length($data)</code></pre><h2>ABSTRACT</h2>
<p><b>Encode::Encoder</b> allows you to use Encode in an object-oriented style. This is not only more intuitive than a functional approach, but also handier when you want to stack encodings. Suppose you want your UTF-8 string converted to Latin1 then Base64: you can simply say</p>

<pre>  my $base64 = encoder($utf8)-&gt;latin1-&gt;base64;
</pre>
<p>instead of</p>

<pre>  my $latin1 = encode(&quot;latin1&quot;, $utf8);
  my $base64 = encode_base64($utf8);
</pre>
<p>or the lazier and more convoluted</p>

<pre>  my $base64 = encode_base64(encode(&quot;latin1&quot;, $utf8));
</pre> <h2>Description</h2>
<p>Here is how to use this module.</p>
<ul> <li>There are at least two instance variables stored in a hash reference, {data} and {encoding}.</li> <li>When there is no method, it takes the method name as the name of the encoding and encodes the instance <i>data</i> with <i>encoding</i>. If successful, the instance <i>encoding</i> is set accordingly.</li> <li>You can retrieve the result via -&gt;data but usually you don't have to because the stringify operator (&quot;&quot;) is overridden to do exactly that.</li>
</ul> <h3>Predefined Methods</h3>
<p>This module predefines the methods below:</p>
<dl> 
<dt>$e = Encode::Encoder-&gt;new([$data, $encoding]);</dt> 
<dd>returns an encoder object. Its data is initialized with $data if present, and its encoding is set to $encoding if present. <p>When $encoding is omitted, it defaults to utf8 if $data is already in utf8 or &quot;&quot; (empty string) otherwise.</p> </dd> 
<dt><b>encoder()</b></dt> 
<dd>is an alias of Encode::Encoder-&gt;<b>new()</b>. This one is exported on demand.</dd> 
<dt>$e-&gt;data([$data])</dt> 
<dd>When $data is present, sets the instance data to $data and returns the object itself. Otherwise, the current instance data is returned.</dd> 
<dt>$e-&gt;encoding([$encoding])</dt> 
<dd>When $encoding is present, sets the instance encoding to $encoding and returns the object itself. Otherwise, the current instance encoding is returned.</dd> 
<dt>$e-&gt;bytes([$encoding])</dt> 
<dd>decodes instance data from $encoding, or the instance encoding if omitted. If the conversion is successful, the instance encoding will be set to &quot;&quot;. <p>The name <i>bytes</i> was deliberately picked to avoid namespace tainting -- this module may be used as a base class so method names that appear in Encode::Encoding are avoided.</p> </dd>
</dl> <h3>Example: base64 transcoder</h3>
<p>This module is designed to work with Encode::Encoding. To make the Base64 transcoder example above really work, you could write a module like this:</p>

<pre>  package Encode::Base64;
  use parent 'Encode::Encoding';
  __PACKAGE__-&gt;Define('base64');
  use MIME::Base64;
  sub encode{ 
      my ($obj, $data) = @_; 
      return encode_base64($data);
  }
  sub decode{
      my ($obj, $data) = @_; 
      return decode_base64($data);
  }
  1;
  __END__
</pre>
<p>And your caller module would be something like this:</p>

<pre>  use Encode::Encoder;
  use Encode::Base64;
  # now you can really do the following
  encoder($data)-&gt;iso_8859_1-&gt;base64;
  encoder($base64)-&gt;bytes('base64')-&gt;latin1;
</pre> <h3>Operator Overloading</h3>
<p>This module overloads two operators, stringify (&quot;&quot;) and numify (0+).</p>
<p>Stringify dumps the data inside the object.</p>
<p>Numify returns the number of bytes in the instance data.</p>
<p>They come in handy when you want to print or find the size of data.</p> <h2>SEE ALSO</h2>
<p>Encode, Encode::Encoding</p>
