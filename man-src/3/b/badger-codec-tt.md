---
title: "Badger::Codec::TT(3)"
name: "badger-codec-tt"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-codec-tt/"
description: "Badger::Codec::TT – encode/decode data using TT data syntax"
---

<p>Badger::Codec::TT – encode/decode data using TT data syntax</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Codec::TT;
    my $codec   = Badger::Codec::TT-&gt;new();
    my $encoded = $codec-&gt;encode({ msg =&gt; "Hello World" });
    my $decoded = $codec-&gt;decode($encoded);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a subclass of Badger::Codec which encodes and decodes data to and from an extended form of the data definition syntax used in the Template Toolkit. It mainly exists for testing purposes (so that we don't require people to install YAML or JSON just to run some of the Badger tests) and to support some legacy systems that use data encoded in this way (mostly dating back to the days before YAML and JSON were around). If you're starting out afresh then you're probably better off using YAML or JSON unless you have good reason not to.</p>
<p>The syntax is similar to Perl in that it uses single quotes for literal strings, square brackets for list definitions and curly braces for hash definitions along with the &quot;=&gt;&quot; &quot;fat comma&quot; operator to separate hash keys and values. Data structures can be nested indefinitely. The unquoted &quot;undef&quot; token can be used to explicitly represent the undefined value.</p>

<pre>    {
        message =&gt; 'Hello World, this is some text',
        things  =&gt; ['a list', 'of some things'],
        stuff   =&gt; {
            pi  =&gt; 3.14,
            foo =&gt; [ { nested =&gt; 'hash' }, ['nested', 'list' ] ],
            nul =&gt; undef,
        },
    }
</pre>
<p>TT syntax is more liberal than Perl. It allows you to use &quot;=&quot; instead of &quot;=&gt;&quot; to separate keys and values in hash arrays, and commas between items are optional.</p>

<pre>    {
        message = 'Hello World, this is some text'
        things  = ['a list' 'of some things']
        stuff   = {
            pi  = 3.14
            foo = [ { nested = 'hash' } ['nested' 'list' ] ]
            nul = undef
        }
    }
</pre>
<p>It will also accept &quot;:&quot; as a delimiter between hash keys and values, thus providing an overlap with a useful subset of JSON syntax:</p>

<pre>    {
        message: 'Hello World, this is some text',
        things: ['a list' 'of some things'],
        stuff: {
            pi:  3.14,
            foo: [ { nested: 'hash' }, ['nested', 'list' ] ],
            nul: undef
        }
    }
</pre>
<p>The decoder is very liberal in what it will accept for delimiters. You can mix and match any of the above styles in the same document if you really want to. However, you would be utterly batshit insane to do such a thing, let alone want for it. Just because we'll accept any of the commonly used formats doesn't mean that you should be using them all at once.</p>

<pre>    {
        perl =&gt; 'Perl looks like this',
        tt   =  'TT looks like this'
        json: 'JSON looks like this
    }
</pre>
<p>Note that while the syntax may be more liberal than either Perl or JSON, the semantics are decidedly stricter. It is not possible to embed arbitrary Perl code, instantiate Javascript objects, or do anything else outside of defining vanilla data structures.</p>
<p>The encoder generates TT syntax by default (&quot;=&quot; for assignment, with a single space to delimiter items). You can change these options using the &quot;assign&quot; and &quot;comma&quot; configuration options.</p>

<pre>    my $codec = Badger::Codec::TT-&gt;new( assign =&gt; '=&gt;', comma =&gt; ',' );
    print $codec-&gt;encode($some_data);
</pre> <h2>METHODS</h2> <h3>encode($data)</h3>
<p>Encodes the Perl data in $data to a TT string.</p>

<pre>    $encoded = Badger::Codec::TT-&gt;encode($data);
</pre> <h3>decode($tt)</h3>
<p>Decodes the encoded TT string in $tt back into a Perl data structure.</p>

<pre>    $decoded = Badger::Codec::TT-&gt;decode($encoded);
</pre> <h3><b>encoder()</b></h3>
<p>This method returns a reference to an encoding subroutine.</p>

<pre>    my $sub = Badger::Codec::TT-&gt;encoder;
    $encoded = $sub-&gt;($data);
</pre> <h3><b>decoder()</b></h3>
<p>This method returns a reference to a decoding subroutine.</p>

<pre>    my $sub = Badger::Codec::TT-&gt;decoder;
    $decoded = $sub-&gt;($encoded);
</pre> <h2>INTERNAL SUBROUTINES</h2> <h3>_encode($data)</h3>
<p>This internal subroutine performs the recursive encoding of the data.</p> <h3>_decode($tt)</h3>
<p>This internal subroutine performs the recursive decoding of the data.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Andy Wardley. All rights reserved.</p> <h2>SEE ALSO</h2>
<p>Badger::Codecs, Badger::Codec, Template</p>
