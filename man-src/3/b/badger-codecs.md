---
title: "Badger::Codecs(3)"
name: "badger-codecs"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-codecs/"
description: "Badger::Codecs – modules for encoding and decoding data"
---

<p>Badger::Codecs – modules for encoding and decoding data</p> <h2>SYNOPSIS</h2>
<pre><code>    # using class methods
    use Badger::Codecs;
    $encoded = Badger::Codecs-&gt;encode( base64 =&gt; $original );
    $decoded = Badger::Codecs-&gt;decode( base64 =&gt; $encoded );
    # creating a single codec object
    $codec   = Badger::Codecs-&gt;codec('base64');
    $encoded = $codec-&gt;encode($original);
    $decoded = $codec-&gt;decode($encoded);
    # creating a codecs collection
    $codecs  = Badger::Codecs-&gt;new(
        base   =&gt; ['My::Codec', 'Badger::Codec'],
        codecs =&gt; {
            # most codec names are grokked automatigally from the 
            # base defined above - this hash is for any exceptions
            wibble  =&gt; 'Ferret::Codec::Wibble',
            frusset =&gt; 'Stoat::Codec::Frusset',
        }
    );
    
    # encode/decode via codecs collective
    $encoded = $codecs-&gt;encode( wibble =&gt; $original );
    $decoded = $codecs-&gt;decode( wibble =&gt; $encoded );
    
    # or via a specific codec
    $codec   = $codecs-&gt;codec('wibble');
    $encoded = $codec-&gt;encode($original);
    $decoded = $codec-&gt;decode($encoded);
    # importing a single codec
    use Badger::Codecs 
        codec =&gt; 'url';
    
    # codec() returns a Badger::Codec::URL object
    $encoded = codec-&gt;encode($text);
    $decoded = codec-&gt;decode($encoded);
    
    # encode() and decode() are imported subroutines
    $encoded = encode($text);
    $decoded = decode($encoded);
    # import multiple codecs
    use Badger::Codecs
        codecs =&gt; 'base64 storable';
    
    # codec objects
    base64-&gt;encode(...);    base64-&gt;decode(...);
    storable-&gt;encode(...);  storable-&gt;decode(...);
    
    # imported subroutines
    encode_base64(...);     decode_base64(...);
    encode_storable(...);   decode_storable(...);
    # import a codec chain
    use Badger::Codecs
        codec =&gt; 'storable+base64';
    
    # as before, now both codecs are applied
    codec-&gt;encode(...);
    codec-&gt;decode(...); 
    encode(...); 
    decode(...)
    # multiple codecs with various options
    use Badger::Codecs
        codecs =&gt; {
            link  =&gt; 'url+html',
            str64 =&gt; 'storable+base64',
        };
    
    # codec objects
    link-&gt;encode(...);      link-&gt;decode(...);
    str64-&gt;encode(...);     str64-&gt;decode(...);
    
    # subroutines
    encode_link(...);       decode_link(...);
    encode_str64(...);      decode_str64(...);
    # accessing codecs via Badger::Class
    use Badger::Class 
        codec =&gt; 'base64';
        
    codec();    encode(...);    decode(...);
    use Badger::Class 
        codecs =&gt; 'base64 storable';
    
    base64();   encode_base64(...);    decode_base64(...);
    storable(); encode_storable(...);  decode_storable(...);</code></pre><h2>DESCRIPTION</h2>
<p>A <i>codec</i> is an object responsible for encoding and decoding data. This module implements a codec manager to locate, load and instantiate codec objects.</p> <h3>Using Codecs</h3>
<p>First you need to load the &quot;Badger::Codecs&quot; module.</p>

<pre>    use Badger::Codecs;
</pre>
<p>It can be used in regular OO style by first creating a &quot;Badger::Codecs&quot; object and then calling methods on it.</p>

<pre>    my $codecs  = Badger::Codecs-&gt;new();
    my $codec   = $codecs-&gt;codec('url');
    my $encoded = $codec-&gt;encode($original);
    my $decoded = $codec-&gt;decode($encoded);
</pre>
<p>You can also call class methods directly.</p>

<pre>    my $codec   = Badger::Codecs-&gt;codec('url');
    my $encoded = $codec-&gt;encode($original);
    my $decoded = $codec-&gt;decode($encoded);
</pre>
<p>Or like this:</p>

<pre>    my $encoded = Badger::Codecs-&gt;encode(url =&gt; $original);
    my $decoded = Badger::Codecs-&gt;decode(url =&gt; $encoded);
</pre>
<p>These examples are the equivalent of:</p>

<pre>    use Badger::Codec::URL;
    my $codec   = Badger::Codec::URL-&gt;new;
    my $encoded = $codec-&gt;encode($original);
    my $decoded = $codec-&gt;decode($encoded);
</pre>
<p>&quot;Badger::Codecs&quot; will do its best to locate and load the correct codec module for you. It defines a module base path (containing &quot;Badger::Codec&quot; and &quot;BadgerX::Codec&quot; by default) to which the name of the requested codec is appended in various forms.</p>
<p>It first tries the name exactly as specified. If no corresponding codec module is found then it tries a capitalised version of the name, followed by an upper case version of the name. So if you ask for a &quot;foo&quot; codec, then you'll get back a &quot;Badger::Codec::foo&quot;, &quot;Badger::Codec::Foo&quot;, &quot;Badger::Codec::FOO&quot; or an error will be thrown if none of these can be found.</p>
<p>NOTE: the above paragaph is incorrect. It now tries the capitalised version first to work around Apple's case-insensitive file system. This is subject to change.</p>

<pre>    my $codec = Badger::Codecs-&gt;code('url');
        # tries: Badger::Codec + url = Badger::Codec::url   # Nope
        # tries: Badger::Codec + Url = Badger::Codec::Url   # Nope
        # tries: Badger::Codec + URL = Badger::Codec::URL   # Yay!
</pre> <h3>Chained Codecs</h3>
<p>Codecs can be chained together in sequence. Specify the names of the individual codes separated by &quot;+&quot; characters. Whitespace between the names and &quot;+&quot; is optional. The codec chain returned (Badger::Codec::Chain) behaves exactly like any other codec. The only difference being that it is apply several codecs in sequence.</p>

<pre>    my $codec = Badger::Codecs-&gt;codec('storable+base64');
    $encoded = $codec-&gt;encode($data);       # encode storable then base64
    $decoded = $codec-&gt;decode($encoded);    # decode base64 then storable
</pre>
<p>Note that the decoding process for a chain happens in reverse order to ensure that a round trip between <b>encode()</b> and <b>decode()</b> returns the original unencoded data.</p> <h3>Import Hooks</h3>
<p>The &quot;codec&quot; and &quot;codecs&quot; import hooks can be used to load and define codec subroutines into another module.</p>

<pre>    package My::Module;
    
    use Badger::Codecs
        codec =&gt; 'base64';
</pre>
<p>The &quot;codec&quot; import hook defines a codec() subroutine which returns a reference to a codec object. It also defined encode() and decode() subroutines which are mapped to the codec.</p>

<pre>    # using the codec reference
    $encoded = codec-&gt;encode($original);
    $decoded = codec-&gt;decode($encoded);
    # using the encode/decode subs
    $encoded = encode($original);
    $decoded = decode($encoded);
</pre>
<p>The &quot;codecs&quot; import hook allows you to define several codecs at once. A subroutine is generated to reference each codec, along with encoding and decoding subroutines.</p>

<pre>    use Badger::Codecs
        codecs =&gt; 'base64 storable';
    # codec objects
    $encoded = base64-&gt;encode($original);
    $decoded = base64-&gt;decode($encoded);
    $encoded = storable-&gt;encode($original);
    $decoded = storable-&gt;decode($encoded);
    
    # imported subroutines
    $encoded = encode_base64($original);
    $decoded = decode_base64($encoded);
    $encoded = encode_storable($original);
    $decoded = decode_storable($encoded);
</pre>
<p>You can define alternate names for codecs by providing a reference to a hash array.</p>

<pre>    use Badger::Codecs
        codecs =&gt; {
            text =&gt; 'base64',
            data =&gt; 'storable+base64',
        };
    
    # codec objects
    $encoded = text-&gt;encode($original);
    $decoded = text-&gt;decode($encoded);
    $encoded = data-&gt;encode($original);
    $decoded = data-&gt;decode($encoded);
    # imported subroutines
    $encoded = encode_text($original);
    $decoded = decode_text($encoded);
    $encoded = encode_data($original);
    $decoded = decode_data($encoded);
</pre> <h2>IMPORTABLE SUBROUTINES</h2> <h3><b>Codec()</b></h3>
<p>This subroutine can be used as a shortcut to the codec method.</p>

<pre>    use Badger::Codecs 'Codec';
    
    my $yaml = Codec('YAML');
    print $yaml-&gt;encode($some_data);
</pre> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Constructor method to create a new &quot;Badger::Codecs&quot; object.</p>

<pre>    my $codecs  = Badger::Codecs-&gt;new();
    my $encoded = $codecs-&gt;encode( url =&gt; $source );
</pre>
<p>See &quot;CONFIGURATION OPTIONS&quot; for details of the configuration options that can be specified.</p> <h3>base(@modules)</h3>
<p>The <b>base()</b> method can be used to set the base module path. It can be called as an object or class method.</p>

<pre>    # object method
    my $codecs = Badger::Codecs-&gt;new;
    $codecs-&gt;base('My::Codec');
    $codecs-&gt;encode( Foo =&gt; $data );            # My::Codec::Foo
    
    # class method
    Badger::Codecs-&gt;base('My::Codec');
    Badger::Codecs-&gt;encode( Foo =&gt; $data );     # My::Codec::Foo
</pre>
<p>Multiple items can be specified as a list of arguments or by reference to a list.</p>

<pre>    $codecs-&gt;base('Ferret::Codec', 'Stoat::Codec');     
    $codecs-&gt;base(['Ferret::Codec', 'Stoat::Codec']);
</pre> <h3>codecs(\%new_codecs)</h3>
<p>The <b>codecs()</b> method can be used to add specific codec mappings to the internal &quot;codecs&quot; lookup table. It can be called as an object method or a class method.</p>

<pre>    # object method
    $codecs-&gt;codecs(
        wam =&gt; 'Ferret::Codec::Wam', 
        bam =&gt; 'Stoat::Codec::Bam',
    );
    my $codec = $codecs-&gt;codec('wam');          # Ferret::Codec::Wam
    
    # class method
    Badger::Codecs-&gt;codecs(
        wam =&gt; 'Ferret::Codec::Wam', 
        bam =&gt; 'Stoat::Codec::Bam',
    );
    my $codec = Badger::Codecs-&gt;codec('bam');   # Stoat::Codec::Bam
</pre> <h3>codec($type, %config)</h3>
<p>Creates and returns a &quot;Badger::Codec&quot; object for the specified $type. Any additional arguments are forwarded to the codec's constructor method.</p>

<pre>    my $codec   = Badger::Codecs-&gt;codec('storable');
    my $encoded = $codec-&gt;encode($original);
    my $decoded = $codec-&gt;decode($encoded);
</pre>
<p>If the named codec cannot be found then an error is thrown.</p> <h3>chain($type, %config)</h3>
<p>Creates a new Badger::Codec::Chain object to represent a chain of codecs.</p> <h3>encode($type, $data)</h3>
<p>All-in-one method for encoding data via a particular codec.</p>

<pre>    # class method
    Badger::Codecs-&gt;encode( url =&gt; $source );
    
    # object method
    my $codecs = Badger::Codecs-&gt;new();
    $codecs-&gt;encode( url =&gt; $source );
</pre> <h3>decode($type, $data)</h3>
<p>All-in-one method for decoding data via a particular codec.</p>

<pre>    # class method
    Badger::Codecs-&gt;decode( url =&gt; $encoded );
    
    # object method
    my $codecs = Badger::Codecs-&gt;new();
    $codecs-&gt;decode( url =&gt; $encoded );
</pre> <h3>export_codec($package,$name,$alias)</h3>
<p>Loads a single codec identified by $name and exports the &quot;codec&quot;, &quot;encode&quot; and &quot;decode&quot; functions into the $package namespace.</p>

<pre>    package Your::Module;
    use Badger::Codecs;
    Badger::Codecs-&gt;export_code('Your::Module', 'base64');
    
    # base64() returns the codec
    base64-&gt;encode($data);
    base64-&gt;decode($data)
    
    # encode() and decode() are shortcuts
    encode($data)
    decode($data);
</pre>
<p>An $alias can be provided which will be used instead of &quot;codec&quot; and appended to the names of the &quot;encode&quot; and &quot;decode&quot; functions.</p>

<pre>    package Your::Module;
    use Badger::Codecs;
    Badger::Codecs-&gt;export_codec('Your::Module', 'base64', 'munger');
    
    # munged() returns the codec
    munger-&gt;encode($data);
    munger-&gt;decode($data)
    
    # encode_munger() and decode_munger() are shortcuts
    encode_munger($data)
    decode_munger($data);
</pre> <h3>export_codecs($package,$names)</h3>
<p>Loads and exports multiple codecs into $package. The codec $names can be specified as a a string of whitespace delimited codec names, a reference to a list of codec names, or a reference to a hash array mapping codec names to aliases (see <b>export_codec()</b>).</p>

<pre>    Badger::Codecs-&gt;export_codecs('Your::Module', 'base64 storable');
    Badger::Codecs-&gt;export_codecs('Your::Module', ['base64', 'storable']);
    Badger::Codecs-&gt;export_codecs('Your::Module', {
        base64   =&gt; 'alias_for_base64',
        storable =&gt; 'alias_for_storage',
    });
</pre> <h3>load($name)</h3>
<p>Loads a codec module identified by the $name argument. Returns the name of the module implementing the codec.</p>

<pre>    print Badger::Codecs-&gt;load('base64');       # Badger::Codec::Base64
</pre> <h3>found($name,$codec)</h3>
<p>This is an internal method called by the base class Badger::Factory module when a codec is located and loaded.</p> <h3>found_object($name,$codec)</h3>
<p>This is an internal method called by the base class Badger::Factory module when a cached codec object is found.</p> <h3>result($name,$codec,\@args)</h3>
<p>This is an internal method called by the base class Badger::Factory module to return a final result for the requested code. This method caches the codec object if no configuration arguments were provided.</p> <h2>CONFIGURATION OPTIONS</h2> <h3>path</h3>
<p>This option can be used to specify the name(s) of one or more modules which define a search path for codec modules. The default path contains &quot;Badger::Codec&quot; and &quot;BadgerX::Codec&quot;.</p>

<pre>    my $codecs = Badger::Codecs-&gt;new( 
        path =&gt; 'My::Codec' 
    );
    my $codec = $codecs-&gt;codec('Foo');      # My::Codec::Foo
</pre>
<p>Multiple paths can be specified using a reference to a list.</p>

<pre>    my $codecs = Badger::Codecs-&gt;new( 
        path =&gt; ['My::Codec', 'Badger::Codec'],
    );
    my $codec = $codecs-&gt;codec('Bar');      # either My::Codec::Bar
                                            # or Badger::Codec::Bar
</pre> <h3>codecs</h3>
<p>The &quot;codecs&quot; configuration option can be used to define specific codec mappings to bypass the automagical name grokking mechanism.</p>

<pre>    my $codecs = Badger::Codecs-&gt;new( 
        codecs =&gt; {
            foo =&gt; 'Ferret::Codec::Foo', 
            bar =&gt; 'Stoat::Codec::Bar',
        },
    );
    my $codec = $codecs-&gt;codec('foo');      # Ferret::Codec::Foo
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Andy Wardley. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
