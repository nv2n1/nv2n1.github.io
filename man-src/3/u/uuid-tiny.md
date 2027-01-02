---
title: "UUID::Tiny(3)"
name: "uuid-tiny"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uuid-tiny/"
description: "UUID::Tiny – Pure Perl UUID Support With Functional Interface"
---

<p>UUID::Tiny – Pure Perl UUID Support With Functional Interface</p> <h2>VERSION</h2>
<p>Version 1.04</p> <h2>SYNOPSIS</h2>
<p>Create version 1, 3, 4 and 5 UUIDs:</p><pre><code>    use UUID::Tiny ':std';
    my $v1_mc_UUID      = create_uuid();
    my $v1_mc_UUID_2    = create_uuid(UUID_V1);
    my $v1_mc_UUID_3    = create_uuid(UUID_TIME);
    my $v3_md5_UUID     = create_uuid(UUID_V3, $str);
    my $v3_md5_UUID_2   = create_uuid(UUID_MD5, UUID_NS_DNS, 'caugustin.de');
    my $v4_rand_UUID    = create_uuid(UUID_V4);
    my $v4_rand_UUID_2  = create_uuid(UUID_RANDOM);
    my $v5_sha1_UUID    = create_uuid(UUID_V5, $str);
    my $v5_with_NS_UUID = create_uuid(UUID_SHA1, UUID_NS_DNS, 'caugustin.de');
    my $v1_mc_UUID_string  = create_uuid_as_string(UUID_V1);
    my $v3_md5_UUID_string = uuid_to_string($v3_md5_UUID);
    if ( version_of_uuid($v1_mc_UUID) == 1   ) { ... };
    if ( version_of_uuid($v5_sha1_UUID) == 5 ) { ... };
    if ( is_uuid_string($v1_mc_UUID_string)  ) { ... };
    if ( equal_uuids($uuid1, $uuid2)         ) { ... };
    my $uuid_time    = time_of_uuid($v1_mc_UUID);
    my $uuid_clk_seq = clk_seq_of_uuid($v1_mc_UUID);</code></pre><h2>DESCRIPTION</h2>
<p>UUID::Tiny is a lightweight, low dependency Pure Perl module for UUID creation and testing. This module provides the creation of version 1 time based UUIDs (using random multicast MAC addresses), version 3 MD5 based UUIDs, version 4 random UUIDs, and version 5 SHA-1 based UUIDs.</p>
<p>ATTENTION! UUID::Tiny uses Perl's &quot;rand()&quot; to create the basic random numbers, so the created v4 UUIDs are <b>not</b> cryptographically strong!</p>
<p>No fancy OO interface, no plethora of different UUID representation formats and transformations - just string and binary. Conversion, test and time functions equally accept UUIDs and UUID strings, so don't bother to convert UUIDs for them!</p>
<p>Continuing with 1.0x versions all constants and public functions are exported by default, but this will change in the future (see below).</p>
<p>UUID::Tiny deliberately uses a minimal functional interface for UUID creation (and conversion/testing), because in this case OO looks like overkill to me and makes the creation and use of UUIDs unnecessarily complicated.</p>
<p>If you need raw performance for UUID creation, or the real MAC address in version 1 UUIDs, or an OO interface, and if you can afford module compilation and installation on the target system, then better look at other CPAN UUID modules like Data::UUID.</p>
<p>This module is &quot;fork safe&quot;, especially for random UUIDs (it works around Perl's <b>rand()</b> problem when forking processes).</p>
<p>This module is currently <b>not</b> &quot;thread safe&quot;. Even though I've incorporated some changes proposed by Michael G. Schwern (thanks!), Digest::MD5 and Digest::SHA seem so have trouble with threads. There is a test file for threads, but it is de-activated. So use at your own risk!</p> <h2>DEPENDENCIES</h2>
<p>This module should run from Perl 5.8 up and uses mostly standard (5.8 core) modules for its job. No compilation or installation required. These are the modules UUID::Tiny depends on:</p>

<pre>    Carp
    Digest::MD5   Perl 5.8 core
    Digest::SHA   Perl 5.10 core (or Digest::SHA1, or Digest::SHA::PurePerl)
    MIME::Base64  Perl 5.8 core
    Time::HiRes   Perl 5.8 core
    POSIX         Perl 5.8 core
</pre>
<p>If you are using this module on a Perl prior to 5.10 and you don't have Digest::SHA1 installed, you can use Digest::SHA::PurePerl instead.</p> <h2>ATTENTION! NEW STANDARD INTERFACE</h2>
<p>After some debate I'm convinced that it is more Perlish (and far easier to write) to use all-lowercase function names - without exceptions. And that it is more polite to export symbols only on demand.</p>
<p>While the 1.0x versions will continue to export the old, &quot;legacy&quot; interface on default, the future standard interface is available using the &quot;:std&quot; tag on import from version 1.02 on:</p>

<pre>    use UUID::Tiny ':std';
    my $md5_uuid = create_uuid(UUID_MD5, $str);
</pre>
<p>In preparation for future version of UUID::Tiny you have to use the &quot;:legacy&quot; tag if you want to stay with the version 1.0 interface:</p>

<pre>    use UUID::Tiny ':legacy';
    my $md5_uuid = create_UUID(UUID_V3, $str);
</pre> <h2>CONSTANTS</h2>
<dl> 
<dt><b>NIL UUID</b></dt> 
<dd>This module provides the NIL UUID (shown with its string representation):  <pre>    UUID_NIL: '00000000-0000-0000-0000-000000000000'
    </pre> </dd> 
<dt><b>Pre-defined Namespace UUIDs</b></dt> 
<dd>This module provides the common pre-defined namespace UUIDs (shown with their string representation):  <pre>    UUID_NS_DNS:  '6ba7b810-9dad-11d1-80b4-00c04fd430c8'
    UUID_NS_URL:  '6ba7b811-9dad-11d1-80b4-00c04fd430c8'
    UUID_NS_OID:  '6ba7b812-9dad-11d1-80b4-00c04fd430c8'
    UUID_NS_X500: '6ba7b814-9dad-11d1-80b4-00c04fd430c8'
    </pre> </dd> 
<dt><b>UUID versions</b></dt> 
<dd>This module provides the UUID version numbers as constants:  <pre>    UUID_V1
    UUID_V3
    UUID_V4
    UUID_V5
    </pre> <p>With &quot;use UUID::Tiny ':std';&quot; you get additional, &quot;speaking&quot; constants:</p>  <pre>    UUID_TIME
    UUID_MD5
    UUID_RANDOM
    UUID_SHA1
    </pre> </dd> 
<dt><b>UUID_SHA1_AVAIL</b></dt> 
<dd> <pre>    my $uuid = create_UUID( UUID_SHA1_AVAIL? UUID_V5 : UUID_V3, $str );
    </pre> <p>This function returns 1 if a module to create SHA-1 digests could be loaded, 0 otherwise.</p> <p>UUID::Tiny (since version 1.02) tries to load Digest::SHA, Digest::SHA1 or Digest::SHA::PurePerl, but does not die if none of them is found. Instead &quot;create_UUID()&quot; and &quot;create_UUID_as_string()&quot; die when trying to create an SHA-1 based UUID without an appropriate module available.</p> </dd>
</dl> <h2>FUNCTIONS</h2>
<p>All public functions are exported by default (they should not collide with other functions).</p>
<p>&quot;create_UUID()&quot; creates standard binary UUIDs in network byte order (MSB first), &quot;create_UUID_as_string()&quot; creates the standard string representation of UUIDs.</p>
<p>All query and test functions (except &quot;is_UUID_string&quot;) accept both representations.</p>
<dl> 
<dt><b></b><b>create_UUID()</b><b></b>, <b></b><b>create_uuid()</b><b></b> (:std)</dt> 
<dd> <pre>    my $v1_mc_UUID   = create_UUID();
    my $v1_mc_UUID   = create_UUID(UUID_V1);
    my $v3_md5_UUID  = create_UUID(UUID_V3, $ns_uuid, $name_or_filehandle);
    my $v3_md5_UUID  = create_UUID(UUID_V3, $name_or_filehandle);
    my $v4_rand_UUID = create_UUID(UUID_V4);
    my $v5_sha1_UUID = create_UUID(UUID_V5, $ns_uuid, $name_or_filehandle);
    my $v5_sha1_UUID = create_UUID(UUID_V5, $name_or_filehandle);
    </pre> <p>Creates a binary UUID in network byte order (MSB first). For v3 and v5 UUIDs a &quot;SCALAR&quot; (normally a string), &quot;GLOB&quot; (&quot;classic&quot; file handle) or &quot;IO&quot; object (i.e. &quot;IO::File&quot;) can be used; files have to be opened for reading.</p> <p>I found no hint if and how UUIDs should be created from file content. It seems to be undefined, but it is useful - so I would suggest to use UUID_NIL as the namespace UUID, because no &quot;real name&quot; is used; UUID_NIL is used by default if a namespace UUID is missing (only 2 arguments are used).</p> </dd> 
<dt><b></b><b>create_UUID_as_string()</b><b></b>, <b></b><b>create_uuid_as_string()</b><b></b> (:std)</dt> 
<dd>Similar to &quot;create_UUID&quot;, but creates a UUID string.</dd> 
<dt><b></b><b>is_UUID_string()</b><b></b>, <b></b><b>is_uuid_string()</b><b></b> (:std)</dt> 
<dd> <pre>    my $bool = is_UUID_string($str);
    </pre> </dd> 
<dt><b></b><b>UUID_to_string()</b><b></b>, <b></b><b>uuid_to_string()</b><b></b> (:std)</dt> 
<dd> <pre>    my $uuid_str = UUID_to_string($uuid);
    </pre> <p>This function returns $uuid unchanged if it is a UUID string already.</p> </dd> 
<dt><b></b><b>string_to_UUID()</b><b></b>, <b></b><b>string_to_uuid()</b><b></b> (:std)</dt> 
<dd> <pre>    my $uuid = string_to_UUID($uuid_str);
    </pre> <p>This function returns $uuid_str unchanged if it is a UUID already.</p> <p>In addition to the standard UUID string representation and its URN forms (starting with &quot;urn:uuid:&quot; or &quot;uuid:&quot;), this function accepts 32 digit hex strings, variants with different positions of &quot;-&quot; and Base64 encoded UUIDs.</p> <p>Throws an exception if string can't be interpreted as a UUID.</p> <p>If you want to make sure to have a &quot;pure&quot; standard UUID representation, check with &quot;is_UUID_string&quot;!</p> </dd> 
<dt><b></b><b>version_of_UUID()</b><b></b>, <b></b><b>version_of_uuid()</b><b></b> (:std)</dt> 
<dd> <pre>    my $version = version_of_UUID($uuid);
    </pre> <p>This function accepts binary and string UUIDs.</p> </dd> 
<dt><b></b><b>time_of_UUID()</b><b></b>, <b></b><b>time_of_uuid()</b><b></b> (:std)</dt> 
<dd> <pre>    my $uuid_time = time_of_UUID($uuid);
    </pre> <p>This function accepts UUIDs and UUID strings. Returns the time as a floating point value, so use &quot;int()&quot; to get a &quot;time()&quot; compatible value.</p> <p>Returns &quot;undef&quot; if the UUID is not version 1.</p> </dd> 
<dt><b></b><b>clk_seq_of_UUID()</b><b></b>, <b></b><b>clk_seq_of_uuid()</b><b></b> (:std)</dt> 
<dd> <pre>    my $uuid_clk_seq = clk_seq_of_UUID($uuid);
    </pre> <p>This function accepts UUIDs and UUID strings. Returns the clock sequence for a version 1 UUID. Returns &quot;undef&quot; if UUID is not version 1.</p> </dd> 
<dt><b></b><b>equal_UUIDs()</b><b></b>, <b></b><b>equal_uuids()</b><b></b> (:std)</dt> 
<dd> <pre>    my $bool = equal_UUIDs($uuid1, $uuid2);
    </pre> <p>Returns true if the provided UUIDs are equal. Accepts UUIDs and UUID strings (can be mixed).</p> </dd>
</dl> <h2>DISCUSSION</h2>
<dl> 
<dt><b>Why version 1 only with random multi-cast MAC addresses?</b></dt> 
<dd>The random multi-cast MAC address gives privacy, and getting the real MAC address with Perl is really dirty (and slow);</dd> 
<dt><b>Should version 3 or version 5 be used?</b></dt> 
<dd>Using SHA-1 reduces the probability of collisions and provides a better &quot;randomness&quot; of the resulting UUID compared to MD5. Version 5 is recommended in RFC 4122 if backward compatibility is not an issue. <p>Using MD5 (version 3) has a better performance. This could be important with creating UUIDs from file content rather than names.</p> </dd>
</dl> <h2>UUID DEFINITION</h2>
<p>See RFC 4122 (&lt;http://www.ietf.org/rfc/rfc4122.txt&gt;) for technical details on UUIDs. Wikipedia gives a more palatable description at &lt;http://en.wikipedia.org/wiki/Universally_unique_identifier&gt;.</p> <h2>AUTHOR</h2>
<p>Christian Augustin, &quot;&lt;mail at caugustin.de&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<p>Some of this code is based on UUID::Generator by ITO Nobuaki &lt;banb@cpan.org&gt;. But that module is announced to be marked as &quot;deprecated&quot; in the future and it is much too complicated for my liking.</p>
<p>So I decided to reduce it to the necessary parts and to re-implement those parts with a functional interface ...</p>
<p>Jesse Vincent, &quot;&lt;jesse at bestpractical.com&gt;&quot;, improved version 1.02 with his tips and a heavy refactoring.</p>
<p>Michael G. Schwern provided a patch for better thread support (as far as UUID::Tiny can be improved itself) that is incorporated in version 1.04.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-uuid-tiny at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=UUID-Tiny&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc UUID::Tiny
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=UUID-Tiny&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/UUID-Tiny&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/UUID-Tiny&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/UUID-Tiny/&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Kudos to ITO Nobuaki &lt;banb@cpan.org&gt; for his UUID::Generator::PurePerl module! My work is based on his code, and without it I would've been lost with all those incomprehensible RFC texts and C codes ...</p>
<p>Thanks to Jesse Vincent (&quot;&lt;jesse at bestpractical.com&gt;&quot;) for his feedback, tips and refactoring!</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009, 2010, 2013 Christian Augustin, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>ITO Nobuaki has very graciously given me permission to take over copyright for the portions of code that are copied from or resemble his work (see rt.cpan.org #53642 &lt;https://rt.cpan.org/Public/Bug/Display.html?id=53642&gt;).</p>
