---
title: "Encode::Guess(3)"
name: "encode-guess"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-guess/"
description: "Encode::Guess – Guesses encoding from data"
---

<p>Encode::Guess -- Guesses encoding from data</p> <h2>SYNOPSIS</h2>
<pre><code>  # if you are sure $data won't contain anything bogus
  use Encode;
  use Encode::Guess qw/euc-jp shiftjis 7bit-jis/;
  my $utf8 = decode("Guess", $data);
  my $data = encode("Guess", $utf8);   # this doesn't work!
  # more elaborate way
  use Encode::Guess;
  my $enc = guess_encoding($data, qw/euc-jp shiftjis 7bit-jis/);
  ref($enc) or die "Can't guess: $enc"; # trap error this way
  $utf8 = $enc-&gt;decode($data);
  # or
  $utf8 = decode($enc-&gt;name, $data)</code></pre><h2>ABSTRACT</h2>
<p>Encode::Guess enables you to guess in what encoding a given data is encoded, or at least tries to.</p> <h2>DESCRIPTION</h2>
<p>By default, it checks only ascii, utf8 and UTF-16/32 with BOM.</p>

<pre>  use Encode::Guess; # ascii/utf8/BOMed UTF
</pre>
<p>To use it more practically, you have to give the names of encodings to check (<i>suspects</i> as follows). The name of suspects can either be canonical names or aliases.</p>
<p>CAVEAT: Unlike UTF-(16|32), BOM in utf8 is NOT AUTOMATICALLY STRIPPED.</p>

<pre> # tries all major Japanese Encodings as well
  use Encode::Guess qw/euc-jp shiftjis 7bit-jis/;
</pre>
<p>If the $Encode::Guess::NoUTFAutoGuess variable is set to a true value, no heuristics will be applied to UTF8/16/32, and the result will be limited to the suspects and &quot;ascii&quot;.</p>
<dl> 
<dt>Encode::Guess-&gt;set_suspects</dt> 
<dd>You can also change the internal suspects list via &quot;set_suspects&quot; method.  <pre>  use Encode::Guess;
  Encode::Guess-&gt;set_suspects(qw/euc-jp shiftjis 7bit-jis/);
    </pre> </dd> 
<dt>Encode::Guess-&gt;add_suspects</dt> 
<dd>Or you can use &quot;add_suspects&quot; method. The difference is that &quot;set_suspects&quot; flushes the current suspects list while &quot;add_suspects&quot; adds.  <pre>  use Encode::Guess;
  Encode::Guess-&gt;add_suspects(qw/euc-jp shiftjis 7bit-jis/);
  # now the suspects are euc-jp,shiftjis,7bit-jis, AND
  # euc-kr,euc-cn, and big5-eten
  Encode::Guess-&gt;add_suspects(qw/euc-kr euc-cn big5-eten/);
    </pre> </dd> 
<dt>Encode::decode(&quot;Guess&quot; ...)</dt> 
<dd>When you are content with suspects list, you can now  <pre>  my $utf8 = Encode::decode(&quot;Guess&quot;, $data);
    </pre> </dd> 
<dt>Encode::Guess-&gt;guess($data)</dt> 
<dd>But it will croak if:</dd>
</dl> <ul> <li>Two or more suspects remain</li> <li>No suspects left</li>
</ul> <p>So you should instead try this;</p>

<pre>  my $decoder = Encode::Guess-&gt;guess($data);
</pre>
<p>On success, $decoder is an object that is documented in Encode::Encoding. So you can now do this;</p>

<pre>  my $utf8 = $decoder-&gt;decode($data);
</pre>
<p>On failure, $decoder now contains an error message so the whole thing would be as follows;</p>

<pre>  my $decoder = Encode::Guess-&gt;guess($data);
  die $decoder unless ref($decoder);
  my $utf8 = $decoder-&gt;decode($data);
</pre> <dl> 
<dt>guess_encoding($data, [, <i>list of suspects</i>])</dt> 
<dd>You can also try &quot;guess_encoding&quot; function which is exported by default. It takes $data to check and it also takes the list of suspects by option. The optional suspect list is <i>not reflected</i> to the internal suspects list.  <pre>  my $decoder = guess_encoding($data, qw/euc-jp euc-kr euc-cn/);
  die $decoder unless ref($decoder);
  my $utf8 = $decoder-&gt;decode($data);
  # check only ascii, utf8 and UTF-(16|32) with BOM
  my $decoder = guess_encoding($data);
    </pre> </dd>
</dl> <h2>CAVEATS</h2>
<ul> <li>Because of the algorithm used, ISO-8859 series and other single-byte encodings do not work well unless either one of ISO-8859 is the only one suspect (besides ascii and utf8).  <pre>  use Encode::Guess;
  # perhaps ok
  my $decoder = guess_encoding($data, 'latin1');
  # definitely NOT ok
  my $decoder = guess_encoding($data, qw/latin1 greek/);
    </pre> <p>The reason is that Encode::Guess guesses encoding by trial and error. It first splits $data into lines and tries to decode the line for each suspect. It keeps it going until all but one encoding is eliminated out of suspects list. ISO-8859 series is just too successful for most cases (because it fills almost all code points in \x00-\xff).</p> </li> <li>Do not mix national standard encodings and the corresponding vendor encodings.  <pre>  # a very bad idea
  my $decoder
     = guess_encoding($data, qw/shiftjis MacJapanese cp932/);
    </pre> <p>The reason is that vendor encoding is usually a superset of national standard so it becomes too ambiguous for most cases.</p> </li> <li>On the other hand, mixing various national standard encodings automagically works unless $data is too short to allow for guessing.  <pre> # This is ok if $data is long enough
 my $decoder =  
  guess_encoding($data, qw/euc-cn
                           euc-jp shiftjis 7bit-jis
                           euc-kr
                           big5-eten/);
    </pre> </li> <li>DO NOT PUT TOO MANY SUSPECTS! Don't you try something like this!  <pre>  my $decoder = guess_encoding($data, 
                               Encode-&gt;encodings(&quot;:all&quot;));
    </pre> </li>
</ul>
<p>It is, after all, just a guess. You should alway be explicit when it comes to encodings. But there are some, especially Japanese, environment that guess-coding is a must. Use this module with care.</p> <h2>TO DO</h2>
<p>Encode::Guess does not work on EBCDIC platforms.</p> <h2>SEE ALSO</h2>
<p>Encode, Encode::Encoding</p>
