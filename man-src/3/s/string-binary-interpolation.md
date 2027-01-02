---
title: "String::Binary::Interpolation(3)"
name: "string-binary-interpolation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-binary-interpolation/"
description: "String::Binary::Interpolation – make it easier to interpolate binary bytes into a string"
---

<p>String::Binary::Interpolation – make it easier to interpolate binary bytes into a string</p> <h2>SYNOPSIS</h2>
<p>Where you would previously have had to write something like this ...</p><pre><code>    my $binary = "ABC@{[chr(0b01000100)]}E"</code></pre><p>or ...</p><pre><code>    my $binary = 'ABC'.chr(0b01000100).'E';</code></pre><p>to interpolate some random byte into a string you can now do this ...</p><pre><code>    use String::Binary::Interpolation;
    my $binary = "ABC${b01000100}E";</code></pre><p>which I think you'll agree is much easier to read.</p><h2>BUT WHY!?!?!?</h2>
<p>Bit-fields, dear reader. If you are writing data to a binary file, and that file contains bytes (or even longer words) which are bit-fields, it is easier to have the bits of the bit-field right there in your string instead of having to glue the string together from various parts, and it's far easier to read than the frankly evil hack of embedding an array-ref.</p> <h2>OK, SO WHAT DOES IT DO?</h2>
<p>When you &quot;use&quot; the module all it does is create a bunch of varliables in your namespace. They are named from $b00000000 to $b11111111 and their values are the corresponding characters. NB that when writing files containing characters with the high-bit set you need to be careful that you read and write <b>bytes</b> and not some unicode jibber-jabber.</p> <h2>SOURCE CODE REPOSITORY</h2>
<p>&lt;https://github.com/DrHyde/perl-modules-String-Binary-Interpolation&gt;</p> <h2>BUGS</h2>
<p>Bug reports and requests for extra features should be made on Github.</p> <h2>AUTHOR</h2>
<p>David Cantrell &lt;david@cantrell.org.uk&gt;</p> <h2>COPYRIGHT and LICENCE</h2>
<p>Copyright (c) 2020 David Cantrell. This program is free software; you can redistribute it and/or modify it under the terms of the Artistic Licence or the GNU General Public Licence version 2, the full text of which is included in this distribution, in the files ARTISTIC.txt and GPL2.txt.</p> <h2>SEE ALSO</h2>
<p>perlop's section on quote and quote-like operators</p>
