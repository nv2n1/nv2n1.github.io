---
title: "Wx::Perl::TextValidator(3)"
name: "wx-perl-textvalidator"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wx-perl-textvalidator/"
description: "Wx::Perl::TextValidator – Perl replacement for wxTextValidator"
---

<p>Wx::Perl::TextValidator – Perl replacement for wxTextValidator</p> <h2>SYNOPSIS</h2>
<pre><code>    my $storage = '';
    my $validator1 = Wx::Perl::TextValidator-&gt;new( '\d', \$storage );
    my $validator2 = Wx::Perl::TextValidator-&gt;new( '[abcdef]' );
    my $validator3 = Wx::Perl::TextValidator-&gt;new( qr/[a-zA-Z]/ );
    my $textctrl = Wx::TextCtrl-&gt;new( $parent, -1, "", $pos, $size, $style,
                                      $validator1 );</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;Wx::Validator&quot; subclass that allows filtering user input to a &quot;Wx::TextCtrl&quot;.</p> <h2>METHODS</h2>
<pre>    my $validator1 = Wx::Perl::TextValidator-&gt;new( $regexp, \$storage );
    my $validator2 = Wx::Perl::TextValidator-&gt;new( $regexp );
</pre>
<p>Constructs a new &quot;Wx::Perl::Validator&quot;. The first argument must be a regular expression matching a single-character string and is used to validate the field contents and user input. The second argument, if present, is used in TransferDataToWindow/TransferDataToWindow as the source/destination for the fields contents.</p>

<pre>  The first argument can be a string as well as a reqular expression
object created using C&lt;qr//&gt;.
</pre>
