---
title: "Acme::Morse(3)"
name: "acme-morse"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acme-morse/"
description: "Acme::Morse – Perl programming in morse code"
---

<p>Acme::Morse – Perl programming in morse code</p> <h2>SYNOPSIS</h2>
<pre><code>        use Acme::Morse;
        print "S-O-S\n";</code></pre><h2>DESCRIPTION</h2>
<p>The first time you run a program under &quot;use Acme::Morse&quot;, the module converts your program to Morse code. The code continues to work exactly as it did before, but now it looks like this:</p>

<pre>        use Acme::Morse;
        .--.-..--..---.-.--..--.-..--..---.-.--.
        .-.-........---..-..---.-..-.--..---.--.
        ..-.---......-...-...-..--..-.-.-.--.-..
        ----..-.-.--.-..--..-.-...---.-..---.--.
        .-...-..--.---...-.-....
</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Can't encode '%s'&quot;</dt> 
<dd>Acme::Morse could not access the source file to modify it.</dd> 
<dt>&quot;Can't transmit '%s'&quot;</dt> 
<dd>Acme::Morse could not access the source file to execute it.</dd>
</dl> <h2>AUTHOR</h2>
<p>Damian Conway (as if you couldn't guess)</p> <h2>COPYRIGHT</h2>
<pre>   Copyright (c) 2001, Damian Conway. All Rights Reserved.
 This module is free software. It may be used, redistributed
and/or modified under the terms of the Perl Artistic License
     (see http://www.perl.com/perl/misc/Artistic.html)
</pre>
