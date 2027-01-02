---
title: "Bencode(3)"
name: "bencode"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bencode/"
description: "Bencode – BitTorrent serialisation format"
---

<p>Bencode – BitTorrent serialisation format</p> <h2>SYNOPSIS</h2>
<pre><code> use Bencode qw( bencode bdecode );
 
 my $bencoded = bencode { 'age' =&gt; 25, 'eyes' =&gt; 'blue' };
 print $bencoded, "\n";
 my $decoded = bdecode $bencoded;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the BitTorrent <i>bencode</i> serialisation format, as described in &lt;http://www.bittorrent.org/beps/bep_0003.html#bencoding&gt;.</p> <h2>INTERFACE</h2> <h3>&quot;bencode( $datastructure [, $undef_mode ] )&quot;</h3>
<p>Takes data to be encoded as a single argument which may be a scalar, or may be a reference to either a scalar, an array or a hash. Arrays and hashes may in turn contain values of these same types. Plain scalars that look like canonically represented integers will be serialised as such. To bypass the heuristic and force serialisation as a string, use a reference to a scalar.</p>
<p>The second argument is optional (in which case it defaults to &quot;str&quot;) and specifies how to treat &quot;undef&quot; values. You can pick one of three options:</p>
<dl> 
<dt>&quot;str&quot;</dt> 
<dd>to encode &quot;undef&quot;s as empty strings;</dd> 
<dt>&quot;num&quot;</dt> 
<dd>to encode &quot;undef&quot;s as zeroes;</dd> 
<dt>&quot;die&quot;</dt> 
<dd>to croak upon encountering an &quot;undef&quot; value.</dd>
</dl>
<p>Croaks on unhandled data types.</p> <h3>&quot;bdecode( $string [, $do_lenient_decode [, $max_depth ] ] )&quot;</h3>
<p>Takes a string and returns the corresponding deserialised data structure.</p>
<p>If you pass a true value for the second option, it will disregard the sort order of dict keys. This violation of the <i>bencode</i> format is somewhat common.</p>
<p>If you pass an integer for the third option, it will croak when attempting to parse dictionaries nested deeper than this level, to prevent DoS attacks using maliciously crafted input.</p>
<p>Croaks on malformed data.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;trailing garbage at %s&quot;</dt> 
<dd>Your data does not end after the first <i>bencode</i>-serialised item. <p>You may also get this error if a malformed item follows.</p> </dd> 
<dt>&quot;garbage at %s&quot;</dt> 
<dd>Your data is malformed.</dd> 
<dt>&quot;unexpected end of data at %s&quot;</dt> 
<dd>Your data is truncated.</dd> 
<dt>&quot;unexpected end of string data starting at %s&quot;</dt> 
<dd>Your data includes a string declared to be longer than the available data.</dd> 
<dt>&quot;malformed string length at %s&quot;</dt> 
<dd>Your data contained a string with negative length or a length with leading zeroes.</dd> 
<dt>&quot;malformed integer data at %s&quot;</dt> 
<dd>Your data contained something that was supposed to be an integer but didn't make sense.</dd> 
<dt>&quot;dict key not in sort order at %s&quot;</dt> 
<dd>Your data violates the <i>bencode</i> format constaint that dict keys must appear in lexical sort order.</dd> 
<dt>&quot;duplicate dict key at %s&quot;</dt> 
<dd>Your data violates the <i>bencode</i> format constaint that all dict keys must be unique.</dd> 
<dt>&quot;dict key is not a string at %s&quot;</dt> 
<dd>Your data violates the <i>bencode</i> format constaint that all dict keys be strings.</dd> 
<dt>&quot;dict key is missing value at %s&quot;</dt> 
<dd>Your data contains a dictionary with an odd number of elements.</dd> 
<dt>&quot;nesting depth exceeded at %s&quot;</dt> 
<dd>Your data contains dicts or lists that are nested deeper than the $max_depth passed to &quot;bdecode()&quot;.</dd> 
<dt>&quot;unhandled data type&quot;</dt> 
<dd>You are trying to serialise a data structure that consists of data types other than</dd>
</dl> <ul> <li>scalars</li> <li>references to arrays</li> <li>references to hashes</li> <li>references to scalars</li>
</ul> <p>The format does not support this.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Strings and numbers are practically indistinguishable in Perl, so &quot;bencode()&quot; has to resort to a heuristic to decide how to serialise a scalar. This cannot be fixed.</p> <h2>AUTHOR</h2>
<p>Aristotle Pagaltzis &lt;pagaltzis@gmx.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Aristotle Pagaltzis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
