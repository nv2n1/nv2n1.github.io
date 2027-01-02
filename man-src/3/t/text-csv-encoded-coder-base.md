---
title: "Text::CSV::Encoded::Coder::Base(3)"
name: "text-csv-encoded-coder-base"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-csv-encoded-coder-base/"
description: "Text::CSV::Encoded::Coder::Base – Interface for Text::CSV::Encoded coder base class"
---

<p>Text::CSV::Encoded::Coder::Base – Interface for Text::CSV::Encoded coder base class</p> <h2>VERSION</h2>
<p>version 0.25</p> <h2>SYNOPSIS</h2>
<pre><code>    package Text::CSV::Encoded::Coder::YourCoder;
    use base qw( Text::CSV::Encoded::Coder::Base );
    sub decode {
        ...
    }
    sub encode {
        ...
    }
    sub upgrade {
        ...
    }
    sub decode_fields_ref {
        ...
    }
    sub encode_fields_ref {
        ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module is used by Text::CSV::Encoded internally.</p> <h2>INTERFACS</h2> <h3>decode</h3>
<pre>    ( $self, $encoding, $str ) = @_;
    ....
    return $decoded_str;
</pre>
<p>Takes an encoding and a CSV string. It must return a Perl string decoded in $encoding. In Perl 5.8 or later, if $enc is &quot;undef&quot; or false, the encoding should be utf8.</p> <h3>encode</h3>
<pre>    ( $self, $encoding, $str ) = @_;
    ....
    return $encoded_str;
</pre>
<p>Takes an encoding and a Perl string. It must return a CSV string encoded in $encoding. In Perl 5.8 or later, if $enc is &quot;undef&quot; or false, the encoding should be utf8.</p> <h3>decode_fields_ref</h3>
<pre>    ( $self, $encoding, $arrayref ) = @_;
</pre>
<p>Takes an encoding and an array reference. It must decoded each array entries in $encoding.</p> <h3>encode_fields_ref</h3>
<pre>    ( $self, $encoding, $arrayref ) = @_;
</pre>
<p>Takes an encoding and an array reference. It must encoded each array entries in $encoding.</p> <h3>upgrade</h3>
<pre>    ( $self, $str ) = @_;
</pre>
<p>In Perl 5.8 or later, it is expected to do &quot;utf8::upgrade&quot; against $str. In older versions, this method may be meaningless and there is no need to implement. See to utf8.</p> <h3>encode_check_value</h3>
<p>Setter/Getter for an argument passing to encode.</p>

<pre>    $coder-&gt;encode_check_value( Encode::FB_PERLQQ );
</pre> <h3>decode_check_value</h3>
<p>Setter/Getter for an argument passing to decode.</p>

<pre>    $coder-&gt;encode_check_value( Encode::FB_PERLQQ );
</pre> <h2>EXAMPLE</h2>
<p>Use with Jcode.</p>

<pre>    package Text::CSV::Encoded::Coder::Jcode;
    
    use strict;
    use base qw( Text::CSV::Encoded::Coder::Base );
    
    use Jcode ();
    
    my $Jcode = Jcode-&gt;new;
    
    my %alias = (
        'shiftjis' =&gt; 'sjis',
        'euc-jp'   =&gt; 'euc',
        'sjis'     =&gt; 'sjis',
        'euc'      =&gt; 'euc',
    );
    
    
    sub decode {
        my ( $self, $encoding, $str ) = @_;
        my $enc = $alias{ $encoding };
        $Jcode-&gt;set( $str, $enc )-&gt;euc;
    }
    
    
    sub encode {
        my ( $self, $encoding, $str ) = @_;
        my $enc = $alias{ $encoding };
        $Jcode-&gt;set( $str, 'euc' )-&gt;$enc();
    }
    
    
    sub decode_fields_ref {
        my ( $self, $encoding, $arrayref ) = @_;
        my $enc = $alias{ $encoding };
        for ( @$arrayref ) {
            $_ = $Jcode-&gt;set( $_, $enc )-&gt;euc;
        }
    }
    
    
    sub encode_fields_ref {
        my ( $self, $encoding, $arrayref ) = @_;
        my $enc = $alias{ $encoding };
        for ( @$arrayref ) {
            $_ = $Jcode-&gt;set( $_, 'euc' )-&gt;$enc();
        }
    }
</pre> <h2>AUTHOR</h2>
<p>Makamaka Hannyaharamitu, &lt;makamaka[at]cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2013 by Makamaka Hannyaharamitu</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
