---
title: "Digest::Whirlpool(3)"
name: "digest-whirlpool"
section: "3"
letter: "d"
url: "/docs/linux/man/3-digest-whirlpool/"
description: "Digest::Whirlpool – A 512-bit, collision-resistant, one-way hash function"
---

<p>Digest::Whirlpool – A 512-bit, collision-resistant, one-way hash function</p> <h2>ABSTRACT</h2>
<p>WHIRLPOOL is a 512-bit, collision-resistant, one-way hash function developed by Paulo S. L. M. Barreto and Vincent Rijmen. It has been recommended by the NESSIE project (along with SHA-256/384/512) and adopted as ISO/IEC 10118-3.</p> <h2>SYNOPSIS</h2>
<p>In programs:</p><pre><code>    # Using L&lt;Digest&gt; (recommended)
    use Digest;
    my $whirlpool = Digest-&gt;new( 'Whirlpool' );
    # Get a hash and reset the object
    $whirlpool-&gt;add( "hash this" );
    my $hexdigest = $whirlpool-&gt;hexdigest;
    # Populate the object again, and clone it before getting the
    # digest to avoid resetting
    $whirlpool-&gt;add( "hash this" );
    my $b64digest = $whirlpool-&gt;clone-&gt;b64digest;
    $whirlpool-&gt;add( "add this to the hash" );
    # Using this module directly (same interface)
    use Digest::Whirlpool;
    my $whirlpool = Digest-&gt;new( 'Whirlpool' );
    $whirlpool-&gt;add( ... );
    ....</code></pre><p>From the command line:</p><pre><code>    whirlpoolsum files
    whirlpoolsum --help</code></pre><h2>DESCRIPTION</h2>
<p>Provides an interface to the WHIRLPOOL hash algorithm. This module subclasses Digest::base and can be used either directly or through the Digest meta-module. Using the latter is recommended.</p> <h2>EXPORT</h2>
<p>None.</p> <h2>METHODS</h2>
<p>Since this module implements the standard Digest interface and should be used through the Digest module you should look at that documentation for the general interface, below is a description of methods that differ.</p> <h3>clone</h3>
<p>Copy the internal state of the current object into a new object and return it.</p> <h3>reset</h3>
<p>Resets the object to the same internal state it was in when it was constructed.</p>
<p>This works exactly like &quot;new&quot; except it doesn't allocate new memory for its internal state.</p> <h3>base64digest</h3>
<p>An legacy alias for the <b>b64digest</b> method which should be used instead.</p> <h3>hashsize</h3>
<p>Returns the size (in bits) of a WHIRLPOOL hash, i.e. 512.</p> <h2>SEE ALSO</h2>
<ul> <li>NESSIE consortium, <i>Portfolio of recommended cryptographic primitives</i>, February 27, 2003.</li> <li>&lt;http://paginas.terra.com.br/informatica/paulobarreto/WhirlpoolPage.html&gt;</li>
</ul> <h2>AUTHORS &amp; HISTORY</h2>
<p>The original version of this package was written by Julius C. Duque in 2003. It was rewritten by Ævar Arnfjörð Bjarmason &lt;avar@cpan.org&gt; in January 2007 who added compatability with the Digest interface, improved documentation and a <b><a href="/docs/linux/man/1-whirlpoolsum/">whirlpoolsum</a></b>(1) command-line utility amongst other things.</p> <h2>BUGS</h2>
<p>Please report any bugs that aren't already listed at &lt;http://rt.cpan.org/Dist/Display.html?Queue=Digest-Whirlpool&gt; to &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=Digest-Whirlpool&gt;</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Copyright 2003 Julius C. Duque and 2007 and 2009 Ævar Arnfjörð Bjarmason.</p>
