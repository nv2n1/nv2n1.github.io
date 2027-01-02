---
title: "Parse::Binary(3)"
name: "parse-binary"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-binary/"
description: "Parse::Binary – Unpack binary data structures into object hierarchies"
---

<p>Parse::Binary – Unpack binary data structures into object hierarchies</p> <h2>VERSION</h2>
<p>This document describes version 0.11 of Parse::Binary, released January 25, 2009.</p> <h2>SYNOPSIS</h2>
<p># This class represents a Win32 .ico file:</p><pre><code>    package IconFile;
    use base 'Parse::Binary';
    use constant FORMAT =&gt; (
        Magic           =&gt; 'a2',
        Type            =&gt; 'v',
        Count           =&gt; 'v',
        'Icon'          =&gt; [ 'a16', '{$Count}', 1 ],
        Data            =&gt; 'a*',
    );</code></pre><p># An individual icon resource:</p><pre><code>    package Icon;
    use base 'Parse::Binary';
    use constant FORMAT =&gt; (
        Width           =&gt; 'C',
        Height          =&gt; 'C',
        ColorCount      =&gt; 'C',
        Reserved        =&gt; 'C',
        Planes          =&gt; 'v',
        BitCount        =&gt; 'v',
        ImageSize       =&gt; 'V',
        ImageOffset     =&gt; 'v',
    );
    sub Data {
        my ($self) = @_;
        return $self-&gt;parent-&gt;substr($self-&gt;ImageOffset, $self-&gt;ImageSize);
    }</code></pre><p># Simple .ico file dumper that uses them:</p><pre><code>    use IconFile;
    my $icon_file = IconFile-&gt;new('input.ico');
    foreach my $icon ($icon_file-&gt;members) {
        print "Dimension: ", $icon-&gt;Width, "x", $icon-&gt;Height, $/;
        print "Colors: ", 2 ** $icon-&gt;BitCount, $/;
        print "Image Size: ", $icon-&gt;ImageSize, " bytes", $/;
        print "Actual Size: ", length($icon-&gt;Data), " bytes", $/, $/;
    }
    $icon_file-&gt;write('output.ico'); # save as another .ico file</code></pre><h2>DESCRIPTION</h2>
<p>This module makes parsing binary data structures much easier, by serving as a base class for classes that represents the binary data, which may contain objects of other classes to represent parts of itself.</p>
<p>Documentation is unfortunately a bit lacking at this moment. Please read the tests and source code of Parse::AFP and Win32::Exe for examples of using this module.</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2009 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
