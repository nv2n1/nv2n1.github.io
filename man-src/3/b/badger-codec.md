---
title: "Badger::Codec(3)"
name: "badger-codec"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-codec/"
description: "Badger::Codec – base class for encoding/decoding data"
---

<p>Badger::Codec – base class for encoding/decoding data</p> <h2>SYNOPSIS</h2>
<pre><code>    # creating a Badger::Codec subclass
    package My::Codec;
    use base 'Badger::Codec';
    
    sub encode {
        my ($self, $data) = @_;
        # do something
        return $encoded_data;
    }
    
    sub decode {
        my ($self, $encoded_data) = @_;
        # do something
        return $decoded_data;
    }
    # using the subclass:
    use My::Codec;
    
    my $codec   = My::Codec-&gt;new();
    my $encoded = $codec-&gt;encode($some_data);
    my $decoded = $codec-&gt;decode($encoded);</code></pre><h2>INTRODUCTION</h2>
<p>This documentation describes the inner working of codec modules. You should only need to consult this documentation if you're writing a codec subclass. For a general introduction to codecs and examples of use, please see Badger::Codecs.</p> <h2>DESCRIPTION</h2>
<p>This module implements a base class codec module for encoding and decoding data to and from different formats. It must be subclassed to provide useful implementations of the encode() and decode() methods.</p>
<p>In most, if not all cases, subclasses will simply delegate to subroutines provided by other modules. For example, the Badger::Codec::Storable module delegates to the freeze() and thaw() methods provided by the Storable module.</p> <h2>METHODS</h2> <h3>encode($data)</h3>
<p>Method for encoding data. This must be redefined in subclassed modules.</p> <h3>decode($data)</h3>
<p>Method for decoding data. This must be redefined in subclassed modules.</p> <h3><b>encoder()</b></h3>
<p>Returns a reference to a subroutine which performs the encoding operation.</p> <h3><b>decoder()</b></h3>
<p>Returns a reference to a subroutine which performs the decoding operation.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Andy Wardley. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
