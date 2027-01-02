---
title: "UUID::URandom(3)"
name: "uuid-urandom"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uuid-urandom/"
description: "UUID::URandom – UUIDs based on /dev/urandom or the Windows Crypto API"
---

<p>UUID::URandom – UUIDs based on /dev/urandom or the Windows Crypto API</p> <h2>VERSION</h2>
<p>version 0.001</p> <h2>SYNOPSIS</h2>
<pre><code>    use UUID::URandom qw/create_uuid/;
    my $uuid = create_uuid();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a portable, secure generator of RFC-4122 &lt;https://tools.ietf.org/html/rfc4122&gt; version 4 (random) UUIDs. It is a thin wrapper around Crypt::URandom to set the UUID version and variant bits required by the RFC.</p> <h2>USAGE</h2>
<p>No functions are exported by default.</p> <h2>FUNCTIONS</h2> <h3>create_uuid</h3>
<pre>    my $uuid = create_uuid();
    # &quot;\x95\x5a\xe4\x96\x8b\xb2\x45\x0b\x9c\x7e\x99\xf5\x01\xdf\x90\xfe&quot;
</pre>
<p>This returns a new UUID as a 16 byte 'binary' string.</p> <h3>create_uuid_hex</h3>
<pre>    my $uuid = create_uuid_hex();
    # &quot;955ae4968bb2450b9c7e99f501df90fe&quot;
</pre>
<p>This returns a new UUID as a 32-byte hexadecimal string.</p> <h3>create_uuid_string</h3>
<pre>    my $uuid = create_uuid_string();
    # &quot;955ae496-8bb2-450b-9c7e-99f501df90fe&quot;
</pre>
<p>This returns a new UUID in the 36-byte RFC-4122 canonical string representation. (N.B. The canonical representation is lower-case.)</p> <h2>FORK AND THREAD SAFETY</h2>
<p>The underlying Crypt::URandom is believed to be fork and thread safe.</p> <h2>SEE ALSO</h2>
<p>There are a number of other modules that provide version 4 UUIDs. Many rely on insecure or non-crypto-strength random number generators.</p>
<ul> <li>Data::GUID::Any</li> <li>Data::UUID::LibUUID</li> <li>UUID</li> <li>UUID::Tiny</li> <li>Data::UUID::MT</li>
</ul> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/UUID-URandom/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/UUID-URandom&gt;</p>

<pre>  git clone https://github.com/dagolden/UUID-URandom.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2018 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
