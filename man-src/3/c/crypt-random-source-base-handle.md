---
title: "Crypt::Random::Source::Base::Handle(3)"
name: "crypt-random-source-base-handle"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-random-source-base-handle/"
description: "Crypt::Random::Source::Base::Handle – IO::Handle based random data sources"
---

<p>Crypt::Random::Source::Base::Handle – IO::Handle based random data sources</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>    use Moo;
    extends qw(Crypt::Random::Source::Base::Handle);
    sub open_handle {
        # invoked as needed
    }
    # this class can also be used directly
    Crypt::Random::Source::Base::Handle-&gt;new( handle =&gt; $file_handle );
    # it supports some standard methods:
    $p-&gt;blocking(0);
    $p-&gt;read( my $buf, $n ); # no error handling here</code></pre><h2>DESCRIPTION</h2>
<p>This is a concrete base class for all IO::Handle based random data sources.</p>
<p>It implements error handling</p> <h2>ATTRIBUTES</h2> <h3>handle</h3>
<p>An IO::Handle or file handle to read from.</p> <h3>blocking</h3>
<p>This is actually handled by &quot;handle&quot;, and is documented in IO::Handle.</p> <h3>allow_under_read</h3>
<p>Whether or not under reading is considered an error.</p>
<p>Defaults to false.</p> <h3>reread_attempts</h3>
<p>The number of attempts to make at rereading if the handle did not provide enough bytes on the first attempt.</p>
<p>Defaults to 1.</p>
<p>Only used if &quot;allow_under_read&quot; is enabled.</p> <h2>METHODS</h2> <h3>get</h3>
<p>See &quot;get&quot; in Crypt::Random::Source::Base.</p>
<p>When &quot;blocking&quot; or &quot;allow_under_read&quot; are set to a true value this method may return fewer bytes than requested.</p> <h3>read</h3>
<p>This delegates directly to &quot;handle&quot;.</p>
<p>It <b>DOES NOT</b> provide the same validation as &quot;get&quot; would have, so no checking for underreads is done.</p> <h3>close</h3>
<p>Close the handle and clear it.</p> <h3>_read</h3>
<p>&quot;$self-&gt;handle-&gt;read&quot; but with additional error checking and different calling conventions.</p> <h3>_read_too_short</h3>
<p>Called by &quot;_read&quot; when not enough data was read from the handle. Normally it will either die with an error or attempt to reread. When &quot;allow_under_read&quot; is true it will just return the partial buffer.</p> <h3>open_handle</h3>
<p>Abstract method, should return an IO::Handle to use.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Crypt-Random-Source&gt; (or bug-Crypt-Random-Source@rt.cpan.org &lt;mailto:bug-Crypt-Random-Source@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2008 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
