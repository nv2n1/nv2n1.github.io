---
title: "Mail::Milter::Wrapper::DecodeSRS(3)"
name: "mail-milter-wrapper-decodesrs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-wrapper-decodesrs/"
description: "Mail::Milter::Wrapper::DecodeSRS – milter wrapper to decode SRS-encoded return path"
---

<p>Mail::Milter::Wrapper::DecodeSRS – milter wrapper to decode SRS-encoded return path</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::Wrapper::DecodeSRS;
    my $milter = ...;
    my $wrapper = new Mail::Milter::Wrapper::DecodeSRS($milter);
    my $wrapper2 = &amp;DecodeSRS($milter); # convenience</code></pre><h2>DESCRIPTION</h2>
<p>Mail::Milter::Wrapper::DecodeSRS is a convenience milter wrapper which decodes MAIL FROM: return paths which have been encoded by the Sender Rewrite Scheme, SRS. (More information: http://www.libsrs2.org/) This wrapper internally understands both the SRS0 and SRS1 encoding schemes documented by the Mail::SRS author.</p>
<p>The decoded address is made available to the contained milter via the &quot;envfrom&quot; callback, in the same way that a raw address would.</p>
<p>NOTE: If the address is not SRS encoded, the contained milter is NOT called for the duration of the message; instead, SMFIS_ACCEPT is returned. This is because the milter writer is expected to use this wrapper in a chain that also includes the contained milter without wrapping, in order to prevent a malicious sender from using SRS to bypass access checks.</p>
<p>For instance, the following is a proper usage of this wrapper in a chain:</p>

<pre>    my $envfrommilter = ...;
    my $combinedmilter = new Mail::Milter::Chain(
        new Mail::Milter::Wrapper::UnwrapSRS($envfrommilter),
        $envfrommilter
    );
</pre>
<p>This behavior can also be used if, e.g., the MTA already does one form of MAIL FROM: check, and the contained milter repeats that same database check against SRS rewritten addresses. (A good example would be a milter emulating Sendmail's access_db map.)</p> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter::Wrapper</p>
