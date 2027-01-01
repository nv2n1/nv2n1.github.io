---
title: "Hash::Flatten(3)"
name: "hash-flatten"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hash-flatten/"
description: "Hash::Flatten – flatten/unflatten complex data hashes"
---

<p>Hash::Flatten – flatten/unflatten complex data hashes</p> <h2>SYNOPSIS</h2>
<pre><code>        # Exported functions
        use Hash::Flatten qw(:all);
        $flat_hash = flatten($nested_hash);
        $nested_hash = unflatten($flat_hash);
        
        # OO interface
        my $o = new Hash::Flatten({
                HashDelimiter =&gt; '-&gt;', 
                ArrayDelimiter =&gt; '=&gt;',
                OnRefScalar =&gt; 'warn',
        });
        $flat_hash = $o-&gt;flatten($nested_hash);
        $nested_hash = $o-&gt;unflatten($flat_hash);</code></pre><h2>DESCRIPTION</h2>
<p>Converts back and forth between a nested hash structure and a flat hash of delimited key-value pairs. Useful for protocols that only support key-value pairs (such as CGI and DBMs).</p> <h3>Functional interface</h3>
<dl> 
<dt>$flat_hash = flatten($nested_hash, \%options)</dt> 
<dd>Reduces a nested data-structure to key-value form. The top-level container must be hashref. For example:  <pre>        $nested = {
                'x' =&gt; 1,
                'y' =&gt; {
                        'a' =&gt; 2,
                        'b' =&gt; 3
                },
                'z' =&gt; [
                        'a', 'b', 'c'
                ]
        }
        $flat = flatten($nested);
        use Data::Dumper;
        print Dumper($flat);
        $VAR1 = {
                'y.a' =&gt; 2,
                'x' =&gt; 1,
                'y.b' =&gt; 3,
                'z:0' =&gt; 'a',
                'z:1' =&gt; 'b',
                'z:2' =&gt; 'c'
        };
    </pre> <p>The &quot;\%options&quot; hashref can be used to override the default behaviour (see &quot;OPTIONS&quot;).</p> </dd> 
<dt>$nested_hash = unflatten($flat_hash, \%options)</dt> 
<dd>The <b>unflatten()</b> routine takes the flattened hash and returns the original nested hash (see &quot;CAVEATS&quot; though).</dd>
</dl> <h3>OO interface</h3>
<dl> 
<dt>$o = new Hash::Flatten(\%options)</dt> 
<dd>Options can be squirreled away in an object (see &quot;OPTIONS&quot;)</dd> 
<dt>$flat = $o-&gt;flatten($nested)</dt> 
<dd>Flatten the structure using the options stored in the object.</dd> 
<dt>$nested = $o-&gt;unflatten($flat)</dt> 
<dd>Unflatten the structure using the options stored in the object.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>HashDelimiter and ArrayDelimiter</dt> 
<dd>By default, hash dereferences are denoted by a dot, and array dereferences are denoted by a colon. However you may change these characters to any string you want, because you don't want there to be any confusion as to which part of a string is the 'key' and which is the 'delimiter'. You may use multicharacter strings if you prefer.</dd> 
<dt>OnRefScalar and OnRefRef and OnRefGlob</dt> 
<dd>Behaviour if a reference of this type is encountered during flattening. Possible values are 'die', 'warn' (default behaviour but warns) or a coderef which is passed the reference and should return the flattened value. <p>By default references to references, and references to scalars, are followed silently.</p> </dd> 
<dt>EscapeSequence</dt> 
<dd>This is the character or sequence of characters that will be used to escape the hash and array delimiters. The default escape sequence is '\\'. The escaping strategy is to place the escape sequence in front of delimiter sequences; the escape sequence itself is escaped by replacing it with two instances.</dd> 
<dt>DisableEscapes</dt> 
<dd>Stop the escaping from happening. No escape sequences will be added to flattened output, nor interpreted on the way back. <p><b>WARNING:</b> If your structure has keys that contain the delimiter characters, it will not be possible to unflatten the structure correctly.</p> </dd>
</dl> <h2>CAVEATS</h2>
<p>Any blessings will be discarded during flattening, so that if you flatten an object you must re-<b>bless()</b> it on unflattening.</p>
<p>Note that there is no delimiter for scalar references, or references to references. If your structure to be flattened contains scalar, or reference, references these will be followed by default, i.e. &quot;'foo' =&gt; \\\\\\$foo&quot; will be collapsed to &quot;'foo' =&gt; $foo&quot;. You can override this behaviour using the OnRefScalar and OnRefRef constructor option.</p>
<p>Recursive structures are detected and cause a fatal error.</p> <h2>SEE ALSO</h2>
<p>The perlmonks site has a helpful introduction to when and why you might want to flatten a hash: http://www.perlmonks.org/index.pl?node_id=234186</p>
<dl> 
<dt>CGI::Expand</dt> 
<dd>Unflattens hashes using &quot;.&quot; as a delimiter, similar to Template::Toolkit's behaviour.</dd> 
<dt>Tie::MultiDim</dt> 
<dd>This provides a tie interface to unflattening a data structure if you specify a &quot;template&quot; for the structure of the data.</dd> 
<dt>MLDBM</dt> 
<dd>This also provides a tie interface but reduces a nested structure to key-value form by serialising the values below the top level.</dd>
</dl> <h2>VERSION</h2>
<p>$Id: Flatten.pm,v 1.19 2009/05/09 12:42:02 jamiel Exp $</p> <h2>AUTHOR</h2>
<p>John Alden &amp; P Kent &lt;cpan _at_ bbc _dot_ co _dot_ uk&gt;</p> <h2>COPYRIGHT</h2>
<p>(c) BBC 2005. This program is free software; you can redistribute it and/or modify it under the GNU GPL.</p>
<p>See the file COPYING in this distribution, or http://www.gnu.org/licenses/gpl.txt</p>
