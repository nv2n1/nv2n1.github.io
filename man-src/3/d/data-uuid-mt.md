---
title: "Data::UUID::MT(3)"
name: "data-uuid-mt"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-uuid-mt/"
description: "Data::UUID::MT – Fast random UUID generator using the Mersenne Twister algorithm"
---

<p>Data::UUID::MT – Fast random UUID generator using the Mersenne Twister algorithm</p> <h2>VERSION</h2>
<p>version 1.001</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::UUID::MT;
  my $ug1 = Data::UUID::MT-&gt;new( version =&gt; 4 ); # "1", "4" or "4s"
  my $ug2 = Data::UUID::MT-&gt;new();               # default is "4"
  # method interface
  my $uuid1 = $ug-&gt;create();        # 16 byte binary string
  my $uuid2 = $ug-&gt;create_hex();
  my $uuid3 = $ug-&gt;create_string();
  # iterator -- avoids some method call overhead
  my $next = $ug-&gt;iterator;
  my $uuid4 = $next-&gt;();</code></pre><h2>DESCRIPTION</h2>
<p>This UUID generator uses the excellent Math::Random::MT::Auto module as a source of fast, high-quality (pseudo) random numbers.</p>
<p>Three different types of UUIDs are supported. Two are consistent with RFC 4122 and one is a custom variant that provides a 'sequential UUID' that can be advantageous when used as a primary database key.</p>
<p><b>Note</b>: The Mersenne Twister pseudo-random number generator has excellent statistical properties, but it is not considered cryptographically secure. Pseudo-random UUIDs are not recommended for use as security authentication tokens in cookies or other user-visible session identifiers.</p> <h3>Version 1 UUIDs</h3>
<p>The UUID generally follows the &quot;version 1&quot; spec from the RFC, however the clock sequence and MAC address are randomly generated each time. (This is permissible within the spec of the RFC.) The generated MAC address has the the multicast bit set as mandated by the RFC to ensure it does not conflict with real MAC addresses. This UUID has 60 bits of timestamp data, 61 bits of pseudo-random data and 7 mandated bits (multicast bit, &quot;variant&quot; field and &quot;version&quot; field).</p> <h3>Version 4 UUIDs</h3>
<p>The UUID follows the &quot;version 4&quot; spec, with 122 pseudo-random bits and 6 mandated bits (&quot;variant&quot; field and &quot;version&quot; field).</p> <h3>Version 4s UUIDs</h3>
<p>This is a custom UUID form that resembles &quot;version 4&quot; form, but that overlays the first 60 bits with a timestamp akin to &quot;version 1&quot;, Unlike &quot;version 1&quot;, this custom version preserves the ordering of bits from high to low, whereas &quot;version 1&quot; puts the low 32 bits of the timestamp first, then the middle 16 bits, then multiplexes the high bits with version field. This &quot;4s&quot; variant provides a &quot;sequential UUID&quot; with the timestamp providing order and the remaining random bits making collision with other UUIDs created at the exact same microsecond highly unlikely. This UUID has 60 timestamp bits, 62 pseudo-random bits and 6 mandated bits (&quot;variant&quot; field and &quot;version&quot; field).</p> <h3>Unsupported: Versions 2, 3 and 5</h3>
<p>This module focuses on generation of UUIDs with random elements and does not support UUID versions 2, 3 and 5.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $ug = Data::UUID::MT-&gt;new( version =&gt; 4 );
</pre>
<p>Creates a UUID generator object. The only allowed versions are &quot;1&quot;, &quot;4&quot; and &quot;4s&quot;. If no version is specified, it defaults to &quot;4&quot;.</p> <h3>create</h3>
<pre>  my $uuid = $ug-&gt;create;
</pre>
<p>Returns a UUID packed into a 16 byte string.</p> <h3>create_hex</h3>
<pre>  my $uuid = $ug-&gt;create_hex();
</pre>
<p>Returns a UUID as a lowercase hex string, prefixed with &quot;0x&quot;, e.g. 0xb0470602a64b11da863293ebf1c0e05a</p> <h3>create_string</h3>
<pre>  my $uuid = $ug-&gt;create_string(); #
</pre>
<p>Returns UUID as a lowercase string in &quot;standard&quot; format, e.g. &quot;b0470602-a64b-11da-8632-93ebf1c0e05a&quot;</p> <h3>iterator</h3>
<pre>  my $next = $ug-&gt;iterator;
  my $uuid = $next-&gt;();
</pre>
<p>Returns a reference to the internal UUID generator function. Because this avoids method call overhead, it is slightly faster than calling &quot;create&quot;.</p> <h3>reseed</h3>
<pre>  $ug-&gt;reseed;
</pre>
<p>Reseeds the internal pseudo-random number generator. This happens automatically after a fork or thread creation (assuming Scalar::Util::weaken), but may be called manually if desired for some reason.</p>
<p>Any arguments provided are passed to <b>Math::Random::MT::Auto::srand()</b> for custom seeding.</p>

<pre>  $ug-&gt;reseed('hotbits' =&gt; 250, '/dev/random');
</pre> <h2>UUID STRING REPRESENTATIONS</h2>
<p>A UUID contains 16 bytes. A hex string representation looks like 0xb0470602a64b11da863293ebf1c0e05a. A &quot;standard&quot; representation looks like &quot;b0470602-a64b-11da-8632-93ebf1c0e05a&quot;. Sometimes these are seen in upper case and on Windows the standard format is often seen wrapped in parentheses.</p>
<p>Converting back and forth is easy with &quot;pack&quot; and &quot;unpack&quot;.</p>

<pre>  # string to 16 bytes
  $string =~ s/^0x//i;            # remove leading &quot;0x&quot;
  $string =~ tr/()-//d;           # strip '-' and parentheses
  $binary = pack(&quot;H*&quot;, $string);
  # 16 bytes to uppercase string formats
  $hex = &quot;0x&quot; . uc unpack(&quot;H*&quot;, $binary);
  $std = uc join &quot;-&quot;, unpack(&quot;H8H4H4H4H12&quot;, $binary);
</pre>
<p>If you need a module that provides these conversions for you, consider UUID::Tiny.</p> <h2>COMPARISON TO OTHER UUID MODULES</h2>
<p>At the time of writing, there are five other general purpose UUID generators on CPAN that I consider potential alternatives. Data::UUID::MT is included in the discussion below for comparison.</p>
<ul> <li>Data::GUID - version 1 UUIDs (wrapper around Data::UUID)</li> <li>Data::UUID - version 1 or 3 UUIDs (derived from RFC 4122 code)</li> <li>Data::UUID::LibUUID - version 1 or 4 UUIDs (libuuid)</li> <li>UUID - version 1 or 4 UUIDs (libuuid)</li> <li>UUID::Tiny - versions 1, 3, 4, or 5 (pure perl)</li> <li>Data::UUID::MT - version 1 or 4 (or custom sequential &quot;4s&quot;)</li>
</ul>
<p>&quot;libuuid&quot; based UUIDs may generally be either version 4 (preferred) or version 1 (fallback), depending on the availability of a good random bit source (e.g. /dev/random). &quot;libuuid&quot; version 1 UUIDs could also be provided by the &quot;uuidd&quot; daemon if available.</p>
<p>UUID.pm leaves the choice of version up to &quot;libuuid&quot;. Data::UUID::LibUUID does so by default, but also allows specifying a specific version. Note that Data::UUID::LibUUID incorrectly refers to version 1 UUIDs as version 2 UUIDs. For example, to get a version 1 binary UUID explicitly, you would call Data::UUID::LibUUID::new_uuid_binary(2).</p>
<p>In addition to differences mentioned below, there are additional slight difference in how the modules (or &quot;libuuid&quot;) treat the &quot;clock sequence&quot; field and otherwise attempt to keep state between calls, but this is generally immaterial.</p> <h3>Use of Ethernet MAC addresses</h3>
<p>Version 1 UUID generators differ in whether they include the Ethernet MAC address as a &quot;node identifier&quot; as specified in RFC 4122. Including the MAC has security implications as Version 1 UUIDs can then be traced to a particular machine at a particular time.</p>
<p>For &quot;libuuid&quot; based modules, Version 1 UUIDs will include the actual MAC address, if available, or will substitute a random MAC (with multicast bit set).</p>
<p>Data::UUID version 1 UUIDs do not contain the MAC address, but replace it with an MD5 hash of data including the hostname and host id (possibly just the IP address), modified with the multicast bit.</p>
<p>Both UUID::Tiny and Data::UUID::MT version 1 UUIDs do not contain the actual MAC address, but replace it with a random multicast MAC address.</p> <h3>Source of random bits</h3>
<p>All the modules differ in the source of random bits.</p>
<p>&quot;libuuid&quot; based modules get random bits from &quot;/dev/random&quot; or &quot;/dev/urandom&quot; or fall back to a pseudo-random number generator.</p>
<p>Data::UUID only uses random data to see the clock sequence and gets bits from the C &quot;rand()&quot; function.</p>
<p>UUID::Tiny uses Perl's &quot;rand()&quot; function.</p>
<p>Data::UUID::MT gets random bits from Math::Random::MT::Auto, which uses the Mersenne Twister algorithm. Math::Random::MT::Auto seeds from system sources (including Win32 specific ones on that platform) if available and falls back to other less ideal sources if not.</p> <h3>Fork and thread safety</h3>
<p>Pseudo-random number generators used in generating UUIDs should be reseeded if the process forks or if threads are created.</p>
<p>Data::UUID::MT checks if the process ID has changed before generating a UUID and reseeds if necessary. If Scalar::Util is installed and provides &quot;weaken()&quot;, Data::UUID::MT will also reseed its objects on thread creation.</p>
<p>Data::UUID::LibUUID will reseed on fork on Mac OSX.</p>
<p>I have not explored further whether other UUID generators are fork/thread safe.</p> <h3>Benchmarks</h3>
<p>The <i>examples/bench.pl</i> program included with this module does some simple benchmarking of UUID generation speeds. Here is the output from my desktop system (AMD Phenom II X6 1045T CPU). Note that &quot;v?&quot; is used where the choice is left to &quot;libuuid&quot; -- which will result in version 4 UUIDs on my system.</p>

<pre> Benchmark on Perl v5.14.0 for x86_64-linux with 8 byte integers.
 Key:
   U     =&gt; UUID 0.02
   UT    =&gt; UUID::Tiny 1.03
   DG    =&gt; Data::GUID 0.046
   DU    =&gt; Data::UUID 1.217
   DULU  =&gt; Data::UUID::LibUUID 0.05
   DUMT  =&gt; Data::UUID::MT 0.001
 Benchmarks are marked as to which UUID version is generated.
 Some modules offer method ('meth') and function ('func') interfaces.
         UT|v1    85229/s
         UT|v4   110652/s
       DULU|v1   177495/s
       DULU|v?   178629/s
 DUMT|v4s|meth   274905/s
  DUMT|v1|meth   281942/s
          U|v?   288136/s
       DULU|v4   295107/s
 DUMT|v4s|func   307575/s
  DUMT|v1|func   313538/s
    DG|v1|func   335333/s
    DG|v1|meth   373515/s
  DUMT|v4|meth   450845/s
  DUMT|v4|func   588573/s
         DU|v1  1312946/s
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>RFC 4122 A Universally Unique IDentifier (UUID) URN Namespace &lt;http://www.apps.ietf.org/rfc/rfc4122.html&gt;</dd>
</dl> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/data-uuid-mt/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/data-uuid-mt&gt;</p>

<pre>  git clone git://github.com/dagolden/data-uuid-mt.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Matt Koscica &lt;matt.koscica@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2011 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
