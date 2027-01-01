---
title: "Mojo::ByteStream(3)"
name: "mojo-bytestream"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-bytestream/"
description: "Mojo::ByteStream – ByteStream"
---

<p>Mojo::ByteStream – ByteStream</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::ByteStream;
  # Manipulate bytestream
  my $stream = Mojo::ByteStream-&gt;new('foo_bar_baz');
  say $stream-&gt;camelize;
  # Chain methods
  my $stream = Mojo::ByteStream-&gt;new('foo bar baz')-&gt;quote;
  $stream = $stream-&gt;unquote-&gt;encode('UTF-8')-&gt;b64_encode('');
  say "$stream";
  # Use the alternative constructor
  use Mojo::ByteStream qw(b);
  my $stream = b('foobarbaz')-&gt;b64_encode('')-&gt;say;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::ByteStream is a scalar-based container for bytestreams that provides a more friendly API for many of the functions in Mojo::Util.</p>

<pre>  # Access scalar directly to manipulate bytestream
  my $stream = Mojo::ByteStream-&gt;new('foo');
  $$stream .= 'bar';
</pre> <h2>FUNCTIONS</h2>
<p>Mojo::ByteStream implements the following functions, which can be imported individually.</p> <h3>b</h3>
<pre>  my $stream = b('test123');
</pre>
<p>Construct a new scalar-based Mojo::ByteStream object.</p> <h2>METHODS</h2>
<p>Mojo::ByteStream implements the following methods.</p> <h3>b64_decode</h3>
<pre>  $stream = $stream-&gt;b64_decode;
</pre>
<p>Base64 decode bytestream with &quot;b64_decode&quot; in Mojo::Util.</p> <h3>b64_encode</h3>
<pre>  $stream = $stream-&gt;b64_encode;
  $stream = $stream-&gt;b64_encode(&quot;\n&quot;);
</pre>
<p>Base64 encode bytestream with &quot;b64_encode&quot; in Mojo::Util.</p>

<pre>  # &quot;Zm9vIGJhciBiYXo=&quot;
  b('foo bar baz')-&gt;b64_encode('');
</pre> <h3>camelize</h3>
<pre>  $stream = $stream-&gt;camelize;
</pre>
<p>Camelize bytestream with &quot;camelize&quot; in Mojo::Util.</p> <h3>clone</h3>
<pre>  my $stream2 = $stream-&gt;clone;
</pre>
<p>Return a new Mojo::ByteStream object cloned from this bytestream.</p> <h3>decamelize</h3>
<pre>  $stream = $stream-&gt;decamelize;
</pre>
<p>Decamelize bytestream with &quot;decamelize&quot; in Mojo::Util.</p> <h3>decode</h3>
<pre>  $stream = $stream-&gt;decode;
  $stream = $stream-&gt;decode('iso-8859-1');
</pre>
<p>Decode bytestream with &quot;decode&quot; in Mojo::Util, defaults to using &quot;UTF-8&quot;.</p>

<pre>  # &quot;♥&quot;
  b('%E2%99%A5')-&gt;url_unescape-&gt;decode;
</pre> <h3>encode</h3>
<pre>  $stream = $stream-&gt;encode;
  $stream = $stream-&gt;encode('iso-8859-1');
</pre>
<p>Encode bytestream with &quot;encode&quot; in Mojo::Util, defaults to using &quot;UTF-8&quot;.</p>

<pre>  # &quot;%E2%99%A5&quot;
  b('♥')-&gt;encode-&gt;url_escape;
</pre> <h3>gunzip</h3>
<pre>  $stream = $stream-&gt;gunzip;
</pre>
<p>Uncompress bytestream with &quot;gunzip&quot; in Mojo::Util.</p> <h3>gzip</h3>
<pre>  stream = $stream-&gt;gzip;
</pre>
<p>Compress bytestream with &quot;gzip&quot; in Mojo::Util.</p> <h3>hmac_sha1_sum</h3>
<pre>  $stream = $stream-&gt;hmac_sha1_sum('passw0rd');
</pre>
<p>Generate HMAC-SHA1 checksum for bytestream with &quot;hmac_sha1_sum&quot; in Mojo::Util.</p>

<pre>  # &quot;7fbdc89263974a89210ea71f171c77d3f8c21471&quot;
  b('foo bar baz')-&gt;hmac_sha1_sum('secr3t');
</pre> <h3>html_unescape</h3>
<pre>  $stream = $stream-&gt;html_unescape;
</pre>
<p>Unescape all HTML entities in bytestream with &quot;html_unescape&quot; in Mojo::Util.</p>

<pre>  # &quot;%3Chtml%3E&quot;
  b('&amp;lt;html&amp;gt;')-&gt;html_unescape-&gt;url_escape;
</pre> <h3>humanize_bytes</h3>
<pre>  $stream = $stream-&gt;humanize_bytes;
</pre>
<p>Turn number of bytes into a simplified human readable format for bytestream with &quot;humanize_bytes&quot; in Mojo::Util.</p> <h3>md5_bytes</h3>
<pre>  $stream = $stream-&gt;md5_bytes;
</pre>
<p>Generate binary MD5 checksum for bytestream with &quot;md5_bytes&quot; in Mojo::Util.</p> <h3>md5_sum</h3>
<pre>  $stream = $stream-&gt;md5_sum;
</pre>
<p>Generate MD5 checksum for bytestream with &quot;md5_sum&quot; in Mojo::Util.</p> <h3>new</h3>
<pre>  my $stream = Mojo::ByteStream-&gt;new('test123');
</pre>
<p>Construct a new scalar-based Mojo::ByteStream object.</p> <h3>punycode_decode</h3>
<pre>  $stream = $stream-&gt;punycode_decode;
</pre>
<p>Punycode decode bytestream with &quot;punycode_decode&quot; in Mojo::Util.</p> <h3>punycode_encode</h3>
<pre>  $stream = $stream-&gt;punycode_encode;
</pre>
<p>Punycode encode bytestream with &quot;punycode_encode&quot; in Mojo::Util.</p> <h3>quote</h3>
<pre>  $stream = $stream-&gt;quote;
</pre>
<p>Quote bytestream with &quot;quote&quot; in Mojo::Util.</p> <h3>say</h3>
<pre>  $stream = $stream-&gt;say;
  $stream = $stream-&gt;say(*STDERR);
</pre>
<p>Print bytestream to handle and append a newline, defaults to using &quot;STDOUT&quot;.</p> <h3>secure_compare</h3>
<pre>  my $bool = $stream-&gt;secure_compare($str);
</pre>
<p>Compare bytestream with &quot;secure_compare&quot; in Mojo::Util.</p> <h3>sha1_bytes</h3>
<pre>  $stream = $stream-&gt;sha1_bytes;
</pre>
<p>Generate binary SHA1 checksum for bytestream with &quot;sha1_bytes&quot; in Mojo::Util.</p> <h3>sha1_sum</h3>
<pre>  $stream = $stream-&gt;sha1_sum;
</pre>
<p>Generate SHA1 checksum for bytestream with &quot;sha1_sum&quot; in Mojo::Util.</p> <h3>size</h3>
<pre>  my $size = $stream-&gt;size;
</pre>
<p>Size of bytestream.</p> <h3>slugify</h3>
<pre>  $stream = $stream-&gt;slugify;
  $stream = $stream-&gt;slugify($bool);
</pre>
<p>Generate URL slug for bytestream with &quot;slugify&quot; in Mojo::Util.</p> <h3>split</h3>
<pre>  my $collection = $stream-&gt;split(',');
  my $collection = $stream-&gt;split(',', -1);
</pre>
<p>Turn bytestream into Mojo::Collection object containing Mojo::ByteStream objects.</p>

<pre>  # &quot;One,Two,Three&quot;
  b(&quot;one,two,three&quot;)-&gt;split(',')-&gt;map('camelize')-&gt;join(',');
  # &quot;One,Two,Three,,,&quot;
  b(&quot;one,two,three,,,&quot;)-&gt;split(',', -1)-&gt;map('camelize')-&gt;join(',');
</pre> <h3>tap</h3>
<pre>  $stream = $stream-&gt;tap(sub {...});
</pre>
<p>Alias for &quot;tap&quot; in Mojo::Base.</p> <h3>term_escape</h3>
<pre>  $stream = $stream-&gt;term_escape;
</pre>
<p>Escape POSIX control characters in bytestream with &quot;term_escape&quot; in Mojo::Util.</p>

<pre>  # Print binary checksum to terminal
  b('foo')-&gt;sha1_bytes-&gt;term_escape-&gt;say;
</pre> <h3>to_string</h3>
<pre>  my $str = $stream-&gt;to_string;
</pre>
<p>Stringify bytestream.</p> <h3>trim</h3>
<pre>  $stream = $stream-&gt;trim;
</pre>
<p>Trim whitespace characters from both ends of bytestream with &quot;trim&quot; in Mojo::Util.</p> <h3>unindent</h3>
<pre>  $stream = $stream-&gt;unindent;
</pre>
<p>Unindent bytestream with &quot;unindent&quot; in Mojo::Util.</p> <h3>unquote</h3>
<pre>  $stream = $stream-&gt;unquote;
</pre>
<p>Unquote bytestream with &quot;unquote&quot; in Mojo::Util.</p> <h3>url_escape</h3>
<pre>  $stream = $stream-&gt;url_escape;
  $stream = $stream-&gt;url_escape('^A-Za-z0-9\-._~');
</pre>
<p>Percent encode all unsafe characters in bytestream with &quot;url_escape&quot; in Mojo::Util.</p>

<pre>  # &quot;%E2%98%83&quot;
  b('☃')-&gt;encode-&gt;url_escape;
</pre> <h3>url_unescape</h3>
<pre>  $stream = $stream-&gt;url_unescape;
</pre>
<p>Decode percent encoded characters in bytestream with &quot;url_unescape&quot; in Mojo::Util.</p>

<pre>  # &quot;&amp;lt;html&amp;gt;&quot;
  b('%3Chtml%3E')-&gt;url_unescape-&gt;xml_escape;
</pre> <h3>with_roles</h3>
<pre>  my $new_class = Mojo::ByteStream-&gt;with_roles('Mojo::ByteStream::Role::One');
  my $new_class = Mojo::ByteStream-&gt;with_roles('+One', '+Two');
  $stream       = $stream-&gt;with_roles('+One', '+Two');
</pre>
<p>Alias for &quot;with_roles&quot; in Mojo::Base.</p> <h3>xml_escape</h3>
<pre>  $stream = $stream-&gt;xml_escape;
</pre>
<p>Escape only the characters &quot;&amp;&quot;, &quot;&lt;&quot;, &quot;&gt;&quot;, &quot;&quot;&quot; and &quot;'&quot; in bytestream with &quot;xml_escape&quot; in Mojo::Util.</p> <h3>xor_encode</h3>
<pre>  $stream = $stream-&gt;xor_encode($key);
</pre>
<p>XOR encode bytestream with &quot;xor_encode&quot; in Mojo::Util.</p>

<pre>  # &quot;%04%0E%15B%03%1B%10&quot;
  b('foo bar')-&gt;xor_encode('baz')-&gt;url_escape;
</pre> <h2>OPERATORS</h2>
<p>Mojo::ByteStream overloads the following operators.</p> <h3>bool</h3>
<pre>  my $bool = !!$bytestream;
</pre>
<p>Always true.</p> <h3>stringify</h3>
<pre>  my $str = &quot;$bytestream&quot;;
</pre>
<p>Alias for &quot;to_string&quot;.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
