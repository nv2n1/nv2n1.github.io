---
title: "Data::Entropy(3)"
name: "data-entropy"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-entropy/"
description: "Data::Entropy – entropy (randomness) management"
---

<p>Data::Entropy – entropy (randomness) management</p> <h2>SYNOPSIS</h2>
<pre><code>        use Data::Entropy qw(entropy_source);
        $i = entropy_source-&gt;get_int(12345);
        use Data::Entropy qw(with_entropy_source);
        with_entropy_source $source, sub {
                @a = shuffle(@a);
        };</code></pre><h2>STATUS</h2>
<p>This module is deprecated.</p>
<p>For most purposes (including cryptography and security), modules like Crypt::URandom, Crypt::SysRandom or Crypt::PRNG are more than adequate.</p>
<p>Modern operating systems provide good sources of random bytes, and the above mentioned modules work on many kinds of systems, including Windows.</p>
<p>There is no need to choose an entropy source, and some users of this module have omitted that step, and prior to version 0.008 they may have been relying on Perl's builtin &quot;rand&quot; function.</p>
<p>Please see CPAN Author's Guide to Random Data for Security &lt;https://security.metacpan.org/docs/guides/random-data-for-security.html&gt;.</p> <h2>DESCRIPTION</h2>
<p>This module maintains a concept of a current selection of entropy source. Algorithms that require entropy, such as those in Data::Entropy::Algorithms, can use the source nominated by this module, avoiding the need for entropy source objects to be explicitly passed around. This is convenient because usually one entropy source will be used for an entire program run and so an explicit entropy source parameter would rarely vary. There is also a default entropy source, avoiding the need to explicitly configure a source at all.</p>
<p>If nothing is done to set a source then it defaults to the use of Rijndael (AES) in counter mode (see Data::Entropy::RawSource::CryptCounter and Crypt::Rijndael), keyed using Crypt::URandom.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>entropy_source</dt> 
<dd>Returns the current entropy source, a &quot;Data::Entropy::Source&quot; object. This will be the source passed to the innermost call to &quot;with_entropy_source&quot;, if any, or otherwise the default entropy source.</dd> 
<dt>with_entropy_source SOURCE, CLOSURE</dt> 
<dd>The SOURCE is selected, so that it will be returned by &quot;entropy_source&quot;, and CLOSURE is called (with no arguments). The SOURCE is selected only during the dynamic scope of the call; after CLOSURE finishes, by whatever means, the previously selected entropy source is restored. <p>SOURCE is normally a &quot;Data::Entropy::Source&quot; object. Alternatively, it may be &quot;undef&quot; to cause use of the default entropy source. It may also be a reference to a function of no arguments, which will be called to generate the actual source only if required. This avoids unnecessarily initialising the source object if it is uncertain whether any entropy will be required. The source-generating closure may return a normal source or &quot;undef&quot;, but not another function reference.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Data::Entropy::Algorithms, Data::Entropy::Source</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p>
<p>Maintained by Robert Rothenberg &lt;rrwo@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2011, 2025 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
