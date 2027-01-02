---
title: "JSON::MultiValueOrdered(3)"
name: "json-multivalueordered"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-multivalueordered/"
description: "JSON::MultiValueOrdered – handle JSON like {\"a\":1, \"a\":2}"
---

<p>JSON::MultiValueOrdered – handle JSON like {&quot;a&quot;:1, &quot;a&quot;:2}</p> <h2>SYNOPSIS</h2>
<pre><code>   use Test::More tests =&gt; 4;
   use JSON::MultiValueOrdered;
   
   my $j = JSON::MultiValueOrdered-&gt;new;
   isa_ok $j, 'JSON::Tiny';
   
   my $data = $j-&gt;decode(&lt;&lt;'JSON');
   {
      "a": 1,
      "b": 2,
      "a": 3,
      "b": 4
   }
   JSON
   
   # As you'd expect, for repeated values, the last value is used
   is_deeply(
      $data,
      { a =&gt; 3, b =&gt; 4 },
    );
   
   # But hashes within the structure are tied to Tie::Hash::MultiValueOrdered
   is_deeply(
      [ tied(%$data)-&gt;get('b') ],
      [ 2, 4 ],
    );
   
   # And the extra information from the tied hash is used when re-encoding
   is(
      $j-&gt;encode($data),
      q({"a":1,"b":2,"a":3,"b":4}),
   );
   
   done_testing;</code></pre><h2>DESCRIPTION</h2>
<p>The JSON specification allows keys to be repeated within objects. It remains silent on how repeated keys should be interpreted. Most JSON implementations end up choosing just one of the values; sometimes the first, sometimes the last.</p>
<p>JSON::MultiValueOrdered is a subclass of JSON::Tiny which treats objects as ordered lists of key-value pairs, with duplicate keys allowed. It achieves this by returning all hashes as tied using Tie::Hash::MultiValueOrdered. While these hashes behave like standard Perl hashes (albeit while preserving the original order of the keys), they provide a tied object interface allowing you to retrieve additional values for each key.</p>
<p>JSON::MultiValueOrdered serialisation also serialises these additional values and preserves order.</p>
<p>JSON::MultiValueOrdered is a subclass of JSON::Tiny::Subclassable and JSON::Tiny, which is itself a fork of Mojo::JSON. Except where noted, the methods listed below behave identically to the methods of the same names in the superclasses.</p> <h3>Constructor</h3>
<dl> 
<dt>&quot;new(%attributes)&quot;</dt> 

</dl> <h3>Attributes</h3>
<dl> 
<dt>&quot;pretty&quot;</dt> 
 
<dt>&quot;error&quot;</dt> 

</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;decode($bytes)&quot;</dt> 
 
<dt>&quot;encode($ref)&quot;</dt> 
 
<dt>&quot;false&quot;</dt> 
 
<dt>&quot;true&quot;</dt> 

</dl> <h3>Functions</h3>
<dl> 
<dt>&quot;j(\@array)&quot; / &quot;j(\%hash)&quot; / &quot;j($bytes)&quot;</dt> 
<dd>Encode or decode JSON as applicable. <p>This function may be exported, but is not exported by default. You may request to import it with a different name:</p>  <pre>   use JSON::MultiValueOrdered j =&gt; { -as =&gt; 'quick_json' };
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=JSON-MultiValueOrdered&gt;.</p> <h2>SEE ALSO</h2>
<p>JSON::Tiny::Subclassable, JSON::Tiny, Mojo::JSON.</p>
<p>Tie::Hash::MultiValueOrdered.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012-2013 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
