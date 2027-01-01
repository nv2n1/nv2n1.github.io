---
title: "Data::MessagePack(3)"
name: "data-messagepack"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-messagepack/"
description: "Data::MessagePack – MessagePack serializing/deserializing"
---

<p>Data::MessagePack – MessagePack serializing/deserializing</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::MessagePack;
    my $mp = Data::MessagePack-&gt;new();
    $mp-&gt;canonical-&gt;utf8-&gt;prefer_integer if $needed;
    my $packed   = $mp-&gt;pack($dat);
    my $unpacked = $mp-&gt;unpack($dat);</code></pre><h2>DESCRIPTION</h2>
<p>This module converts Perl data structures to MessagePack and vice versa.</p> <h2>ABOUT MESSAGEPACK FORMAT</h2>
<p>MessagePack is a binary-based efficient object serialization format. It enables to exchange structured objects between many languages like JSON. But unlike JSON, it is very fast and small.</p> <h3>ADVANTAGES</h3>
<dl> 
<dt>PORTABLE</dt> 
<dd>The MessagePack format does not depend on language nor byte order.</dd> 
<dt>SMALL IN SIZE</dt> 
<dd> <pre>    say length(JSON::XS::encode_json({a=&gt;1, b=&gt;2}));   # =&gt; 13
    say length(Storable::nfreeze({a=&gt;1, b=&gt;2}));       # =&gt; 21
    say length(Data::MessagePack-&gt;pack({a=&gt;1, b=&gt;2})); # =&gt; 7
    </pre> <p>The MessagePack format saves memory than JSON and Storable format.</p> </dd> 
<dt>STREAMING DESERIALIZER</dt> 
<dd>MessagePack supports streaming deserializer. It is useful for networking such as RPC. See Data::MessagePack::Unpacker for details.</dd>
</dl>
<p>If you want to get more information about the MessagePack format, please visit to &lt;http://msgpack.org/&gt;.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;my $packed = Data::MessagePack-&gt;pack($data[, $max_depth]);&quot;</dt> 
<dd>Pack the $data to messagepack format string. <p>This method throws an exception when the perl structure is nested more than $max_depth levels(default: 512) in order to detect circular references.</p> <p>Data::MessagePack-&gt;<b>pack()</b> throws an exception when encountering a blessed perl object, because MessagePack is a language-independent format.</p> </dd> 
<dt>&quot;my $unpacked = Data::MessagePack-&gt;unpack($msgpackstr);&quot;</dt> 
<dd>unpack the $msgpackstr to a MessagePack format string.</dd> 
<dt>&quot;my $mp = Data::MesssagePack-&gt;new()&quot;</dt> 
<dd>Creates a new MessagePack instance.</dd> 
<dt>&quot;$mp = $mp-&gt;prefer_integer([ $enable ])&quot;</dt> 
 
<dt>&quot;$enabled = $mp-&gt;get_prefer_integer()&quot;</dt> 
<dd>If <i>$enable</i><i></i> is true (or missing), then the &quot;pack&quot; method tries a string as an integer if the string looks like an integer.</dd> 
<dt>&quot;$mp = $mp-&gt;canonical([ $enable ])&quot;</dt> 
 
<dt>&quot;$enabled = $mp-&gt;get_canonical()&quot;</dt> 
<dd>If <i>$enable</i><i></i> is true (or missing), then the &quot;pack&quot; method will output packed data by sorting their keys. This is adding a comparatively high overhead.</dd> 
<dt>&quot;$mp = $mp-&gt;utf8([ $enable ])&quot;</dt> 
 
<dt>&quot;$enabled = $mp-&gt;get_utf8()&quot;</dt> 
<dd>If <i>$enable</i><i></i> is true (or missing), then the &quot;pack&quot; method will apply utf8::encode() to all the string values. <p>In other words, this property tell $mp to deal with <b>text strings</b>. See perlunifaq for the meaning of <b>text string</b>.</p> </dd> 
<dt>&quot;$packed = $mp-&gt;pack($data)&quot;</dt> 
 
<dt>&quot;$packed = $mp-&gt;encode($data)&quot;</dt> 
<dd>Same as &quot;Data::MessagePack-&gt;pack()&quot;, but properties are respected.</dd> 
<dt>&quot;$data = $mp-&gt;unpack($data)&quot;</dt> 
 
<dt>&quot;$data = $mp-&gt;decode($data)&quot;</dt> 
<dd>Same as &quot;Data::MessagePack-&gt;unpack()&quot;, but properties are respected.</dd>
</dl> <h2>Configuration Variables (DEPRECATED)</h2>
<dl> 
<dt>$Data::MessagePack::PreferInteger</dt> 
<dd>Packs a string as an integer, when it looks like an integer. <p>This variable is <b>deprecated</b>. Use &quot;$msgpack-&gt;prefer_integer&quot; property instead.</p> </dd>
</dl> <h2>SPEED</h2>
<p>This is a result of <i>benchmark/serialize.pl</i> and <i>benchmark/deserialize.pl</i> on my SC440(Linux 2.6.32-23-server #37-Ubuntu SMP). (You should benchmark them with <b>your</b> data if the speed matters, of course.)</p>

<pre>    -- serialize
    JSON::XS: 2.3
    Data::MessagePack: 0.24
    Storable: 2.21
    Benchmark: running json, mp, storable for at least 1 CPU seconds...
          json:  1 wallclock secs ( 1.00 usr +  0.01 sys =  1.01 CPU) @ 141939.60/s (n=143359)
            mp:  1 wallclock secs ( 1.06 usr +  0.00 sys =  1.06 CPU) @ 355500.94/s (n=376831)
      storable:  1 wallclock secs ( 1.12 usr +  0.00 sys =  1.12 CPU) @ 38399.11/s (n=43007)
                 Rate storable     json       mp
    storable  38399/s       --     -73%     -89%
    json     141940/s     270%       --     -60%
    mp       355501/s     826%     150%       --
    -- deserialize
    JSON::XS: 2.3
    Data::MessagePack: 0.24
    Storable: 2.21
    Benchmark: running json, mp, storable for at least 1 CPU seconds...
          json:  0 wallclock secs ( 1.05 usr +  0.00 sys =  1.05 CPU) @ 179442.86/s (n=188415)
            mp:  0 wallclock secs ( 1.01 usr +  0.00 sys =  1.01 CPU) @ 212909.90/s (n=215039)
      storable:  2 wallclock secs ( 1.14 usr +  0.00 sys =  1.14 CPU) @ 114974.56/s (n=131071)
                 Rate storable     json       mp
    storable 114975/s       --     -36%     -46%
    json     179443/s      56%       --     -16%
    mp       212910/s      85%      19%       --
</pre> <h2>CAVEAT</h2> <h3>Unpacking 64 bit integers</h3>
<p>This module can unpack 64 bit integers even if your perl does not support them (i.e. where &quot;perl -V:ivsize&quot; is 4), but you cannot calculate these values unless you use &quot;Math::BigInt&quot;.</p> <h2>TODO</h2>
<dl> 
<dt>Error handling</dt> 
<dd>MessagePack cannot deal with complex scalars such as object references, filehandles, and code references. We should report the errors more kindly.</dd> 
<dt>Streaming deserializer</dt> 
<dd>The current implementation of the streaming deserializer does not have internal buffers while some other bindings (such as Ruby binding) does. This limitation will astonish those who try to unpack byte streams with an arbitrary buffer size (e.g. &quot;while(read($socket, $buffer, $arbitrary_buffer_size)) { ... }&quot;). We should implement the internal buffer for the unpacker.</dd>
</dl> <h2>FAQ</h2>
<dl> 
<dt>Why does Data::MessagePack have pure perl implementations?</dt> 
<dd>msgpack C library uses C99 feature, VC++6 does not support C99. So pure perl version is needed for VC++ users.</dd>
</dl> <h2>AUTHORS</h2>
<p>Tokuhiro Matsuno</p>
<p>Makamaka Hannyaharamitu</p>
<p>gfx</p> <h2>THANKS TO</h2>
<p>Jun Kuriyama</p>
<p>Dan Kogai</p>
<p>FURUHASHI Sadayuki</p>
<p>hanekomu</p>
<p>Kazuho Oku</p>
<p>syohex</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>&lt;http://msgpack.org/&gt; is the official web site for the MessagePack format.</p>
<p>Data::MessagePack::Unpacker</p>
<p>AnyEvent::MPRPC</p>
