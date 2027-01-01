---
title: "Net::IPv6Addr(3)"
name: "net-ipv6addr"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ipv6addr/"
description: "Net::IPv6Addr – Check and manipulate IPv6 addresses"
---

<p>Net::IPv6Addr – Check and manipulate IPv6 addresses</p> <h2>VERSION</h2>
<p>This documents version 1.02 of Net::IPv6Addr corresponding to git commit f9065cb7b044da442df16443d65593a5a3fc6baa &lt;https://github.com/benkasminbullock/net-ipv6addr/commit/f9065cb7b044da442df16443d65593a5a3fc6baa&gt; released on Wed Mar 31 11:11:47 2021 +0900.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::IPv6Addr;
    my $addr = "dead:beef:cafe:babe::f0ad";
    Net::IPv6Addr::ipv6_parse($addr);
    my $x = Net::IPv6Addr-&gt;new($addr);
    print $x-&gt;to_string_preferred(), "\n";</code></pre><p>produces output</p><pre><code>    dead:beef:cafe:babe:0:0:0:f0ad
(This example is included as synopsis.pl &lt;https://fastapi.metacpan.org/source/BKB/Net-IPv6Addr-1.02/examples/synopsis.pl&gt; in the distribution.)</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::IPv6Addr&quot; checks whether strings contain valid IPv6 addresses, and converts IPv6 addresses into various formats.</p>
<p>All of &quot;new&quot;, &quot;is_ipv6&quot;, and &quot;ipv6_parse&quot; can process the following formats:</p>
<dl> 
<dt>Preferred form: x:x:x:x:x:x:x:x</dt> 
<dd>&quot;2001:db8:0:0:0:ff00:42:8329&quot; <p>This is the form described as the &quot;preferred form&quot; in section 2.2 of &quot;RFC1884&quot; et al. Output with &quot;to_string_preferred&quot;.</p> </dd> 
<dt>Compressed form with double colon: x::x etc.</dt> 
<dd>&quot;2001:db8::ff00:42:8329&quot; <p>This is the &quot;canonical text representation format&quot; of &quot;RFC5952&quot;. Output with &quot;to_string_compressed&quot;.</p> </dd> 
<dt>Mixed IPv4/IPv6 format: x:x:x:x:x:x:d.d.d.d</dt> 
<dd>&quot;2001:db8:0:0:0:ff00:0.66.131.41&quot; <p>Output with &quot;to_string_ipv4&quot;.</p> </dd> 
<dt>Mixed IPv4/IPv6 with compression: x::x:d.d.d.d, etc.</dt> 
<dd>&quot;2001:db8::ff00:0.66.131.41&quot; <p>Output with &quot;to_string_ipv4_compressed&quot;.</p> </dd> 
<dt>Big integers</dt> 
<dd>An IPv6 can be changed to a Math::BigInt object or a digit string using &quot;to_bigint&quot;. Big integers can also be input with &quot;from_bigint&quot;.</dd> 
<dt>Base-85-encoded: [0-9A-Za-z!#$%&amp;()*+;&lt;=&gt;?@^_`{|}~-]{20}</dt> 
<dd>&quot;9R}vSQ9RqiCvG6zn?Zyh&quot; <p>This encoding was given in &quot;RFC1924&quot; as an April Fool's joke. Output with &quot;to_string_base85&quot;.</p> </dd>
</dl>
<p>In addition, the following formats can be output:</p>
<dl> 
<dt>Arrays</dt> 
<dd>An IPv6 can be processed into its component pieces with &quot;to_array&quot; or &quot;to_intarray&quot;.</dd> 
<dt>Reverse-address pointer</dt> 
<dd>An IPv6 can be processed into its reverse-address pointer, as defined by &quot;RFC1886&quot;, using &quot;to_string_ip6_int&quot;.</dd>
</dl> <h2>METHODS AND FUNCTIONS</h2>
<p>The methods and functions are listed in alphabetical order. All except &quot;new&quot; serve as both object methods and standalone functions.</p> <h3>from_bigint</h3>
<pre>    use Net::IPv6Addr 'from_bigint';
    print from_bigint ('12345678901234567890')-&gt;to_string_compressed ();
</pre>
<p>produces output</p>

<pre>    ::ab54:a98c:eb1f:ad2
</pre>
<p>(This example is included as <i>from-bigint.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Net-IPv6Addr-1.02/examples/from-bigint.pl&gt; in the distribution.)</p>
<p>Given a string or a Math::BigInt object containing a number, this converts it into a Net::IPv6Addr object.</p>
<p><i>Parameters</i></p>
<p>A string or a Math::BigInt object. If the input is a scalar, it's converted into a Math::BigInt object.</p>
<p><i>Returns</i></p>
<p>A Net::IPv6Addr object</p>
<p><i>Notes</i></p>
<p>Invalid input will generate an exception.</p>
<p>This function was added in &quot;0.95&quot;.</p> <h3>in_network</h3>
<pre>    use Net::IPv6Addr;
    my $obj = Net::IPv6Addr-&gt;new ('dead:beef:cafe:babe:dead:beef:cafe:babe');
    if ($obj-&gt;in_network ('dead:beef:ca0::/21')) {
        print $obj-&gt;to_string_compressed, &quot; is in network.\n&quot;;
    }
</pre>
<p>produces output</p>

<pre>    dead:beef:cafe:babe:dead:beef:cafe:babe is in network.
</pre>
<p>(This example is included as <i>inet.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Net-IPv6Addr-1.02/examples/inet.pl&gt; in the distribution.)</p>
<p><i>Parameters</i></p>
<p>If used as an object method, a network and its size in bits</p>

<pre>    my $ok = $x-&gt;in_network (&quot;aa:bb:cc:dd::&quot;, 64);
</pre>
<p>If used as a subroutine, an IPv6 address string in any format, followed by a network address string and its size in bits.</p>

<pre>    my $addr = 'fd00::54:20c:29fe:fe14:ab4b';
    my $ok = Net::IPv6Addr::in_network ($addr, &quot;aa:bb:cc:dd::&quot;, 64);
</pre>
<p>The network size may also be given with the / notation after the network address string:</p>

<pre>    my $ok = $x-&gt;in_network(&quot;aa:bb:cc:dd::/64&quot;);
</pre>
<p><i>Returns</i></p>
<p>A true value if the address $x is a member of the network given as the argument, or false otherwise.</p>
<p><i>Notes</i></p>
<p>Invalid input will generate an exception.</p>
<p>Prior to version &quot;0.9&quot;, this did not work correctly unless the net size was a multiple of sixteen.</p> <h3>in_network_of_size</h3>
<pre>    use Net::IPv6Addr 'in_network_of_size';
    my $obj = in_network_of_size ('dead:beef:cafe:babe:dead:beef:cafe:babe', 42);
    print $obj-&gt;to_string_compressed ();
</pre>
<p>produces output</p>

<pre>    dead:beef:cac0::
</pre>
<p>(This example is included as <i>inos.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Net-IPv6Addr-1.02/examples/inos.pl&gt; in the distribution.)</p>
<p>Given an input IPv6 address $x, this returns the $n most-significant bits of $x as a new Net::IPv6Addr object.</p>
<p><i>Parameters</i></p>
<p>If used as an object method, network size in bits:</p>

<pre>    my $obj = $x-&gt;in_network_of_size (64);
</pre>
<p>If used as a subroutine, an IPv6 address string in any format and a network size in bits:</p>

<pre>    my $obj = in_network_of_size ($addr, 64);
</pre>
<p>Network size may also be given with &quot;/&quot; notation:</p>

<pre>    my $obj = in_network_of_size (&quot;$addr/64&quot;);
</pre>
<p><i>Returns</i></p>
<p>The $n most-significant bits of $x as a new Net::IPv6Addr object.</p>
<p><i>Notes</i></p>
<p>Invalid input will generate an exception.</p>
<p>Prior to version &quot;0.9&quot;, this did not work correctly unless the net size was a multiple of sixteen.</p> <h3>ipv6_chkip</h3>
<pre>    my $niok = ipv6_chkip ('dead:beef:cafe:babe::f0ad');
</pre>
<p><i>Parameters</i></p>
<p>An IPv6 address string, without a prefix.</p>
<p><i>Returns</i></p>
<p>A true value (a code reference for the parser for this IP) if it's a valid address; a false value (&quot;undef&quot;) if not.</p> <h3>ipv6_parse</h3>
<pre>    my ($ni, $pl) = ipv6_parse ('dead:beef:cafe:babe::f0ad');
</pre>
<p><i>Parameters</i></p>
<p>Either a string containing an IPv6 address string, which may also include a &quot;/&quot; character and a numeric prefix length,</p>

<pre>    my ($x, $y) = ipv6_parse (&quot;a::/24&quot;);
</pre>
<p>or an IPv6 address string, with an optional second argument consisting of a numeric prefix length:</p>

<pre>    my ($x, $y) = ipv6_parse('a::', '24');
</pre>
<p><i>Returns</i></p>
<p>Called in array context, the return value is a list consisting of the address string and the prefix, if it parses correctly. Called in scalar context, the address and prefix are concatenated with &quot;/&quot;.</p>
<p><i>Notes</i></p>
<p>Throws an exception on malformed input.</p> <h3>is_ipv6</h3>
<pre>    my $niok = is_ipv6 ('dead:beef:cafe:babe::f0ad');
</pre>
<p><i>Parameters</i></p>
<p>Identical to &quot;ipv6_parse&quot;.</p>
<p><i>Returns</i></p>
<p>This returns the return value of &quot;ipv6_parse&quot;, called in scalar context, if it does parse out correctly, otherwise it returns &quot;undef&quot;. Unlike &quot;ipv6_parse&quot;, &quot;is_ipv6&quot; does not throw exceptions.</p> <h3>new</h3>
<pre>    my $ni = Net::IPv6Addr-&gt;new ('dead:beef:cafe:babe::f0ad');
</pre>
<p>Create a new Net::IPv6Addr object from a string. Internally, the object is a blessed array reference containing the eight parts of the address as integers.</p>
<p><i>Parameters</i></p>
<p>A string to be interpreted as an IPv6 address.</p>
<p><i>Returns</i></p>
<p>A &quot;Net::IPv6Addr&quot; object if successful.</p>
<p><i>Notes</i></p>
<p>Throws an exception if the string isn't a valid address.</p> <h3>to_array</h3>
<pre>    use Net::IPv6Addr 'to_array';
    my @int = to_array ('dead::beef');
    my $ipobj = Net::IPv6Addr-&gt;new ('dead::beef');
    my @int2 = $ipobj-&gt;to_array ();
    print &quot;@int\n@int2\n&quot;;
</pre>
<p>produces output</p>

<pre>    dead 0000 0000 0000 0000 0000 0000 beef
    dead 0000 0000 0000 0000 0000 0000 beef
</pre>
<p>(This example is included as <i>array.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Net-IPv6Addr-1.02/examples/array.pl&gt; in the distribution.)</p>
<p>Convert an IPv6 address into an array of eight hexadecimal numbers.</p>
<p><i>Parameters</i></p>
<p>If used as an object method, none; if used as a subroutine, an IPv6 address string in any format.</p>
<p><i>Returns</i></p>
<p>An array [0..7] of 16-bit hexadecimal numbers (strings).</p>
<p><i>Notes</i></p>
<p>Invalid input will generate an exception.</p>
<p>See also &quot;to_intarray&quot; and &quot;to_bigint&quot;.</p> <h3>to_bigint</h3>
<pre>    use Net::IPv6Addr 'to_bigint';
    my $int = to_bigint ('dead::beef');
    my $ipobj = Net::IPv6Addr-&gt;new ('dead::beef');
    my $int2 = $ipobj-&gt;to_bigint ();
    print &quot;$int\n$int2\n&quot;;
</pre>
<p>produces output</p>

<pre>    295986882420777848964380943247191621359
    295986882420777848964380943247191621359
</pre>
<p>(This example is included as <i>bigint.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Net-IPv6Addr-1.02/examples/bigint.pl&gt; in the distribution.)</p>
<p>Convert an IPv6 address into a Math::BigInt object containing the IP address as a single number.</p>
<p><i>Parameters</i></p>
<p>If used as an object method, none; if used as a subroutine, an IPv6 address string in any format.</p>
<p><i>Returns</i></p>
<p>The BigInt representation of the given IPv6 address.</p>
<p><i>Notes</i></p>
<p>Invalid input will generate an exception.</p>
<p>See also &quot;from_bigint&quot;, &quot;to_intarray&quot; and &quot;to_array&quot;.</p> <h3>to_intarray</h3>
<pre>    use Net::IPv6Addr 'to_array';
    my @int = to_array ('dead::beef');
    my $ipobj = Net::IPv6Addr-&gt;new ('dead::beef');
    my @int2 = $ipobj-&gt;to_array ();
    print &quot;@int\n@int2\n&quot;;
</pre>
<p>produces output</p>

<pre>    dead 0000 0000 0000 0000 0000 0000 beef
    dead 0000 0000 0000 0000 0000 0000 beef
</pre>
<p>(This example is included as <i>array.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Net-IPv6Addr-1.02/examples/array.pl&gt; in the distribution.)</p>
<p>Convert an IPv6 address into an array of eight integer numbers.</p>
<p><i>Parameters</i></p>
<p>If used as an object method, none; if used as a subroutine, an IPv6 address string in any format.</p>
<p><i>Returns</i></p>
<p>An array [0..7] of numbers.</p>
<p><i>Notes</i></p>
<p>Invalid input will generate an exception.</p>
<p>See also &quot;to_array&quot; and &quot;to_bigint&quot;.</p> <h3>to_string_base85</h3>
<p><i>Parameters</i></p>
<p>If used as an object method, none; if used as a subroutine, an IPv6 address string in any format.</p>
<p><i>Returns</i></p>
<p>The IPv6 address in the style detailed by &quot;RFC1924&quot;.</p>
<p><i>Notes</i></p>
<p>Invalid input will generate an exception.</p>
<p>The base 85 encoding described in &quot;RFC1924&quot; was an April Fool's joke.</p> <h3>to_string_compressed</h3>
<pre>    use Net::IPv6Addr 'to_string_compressed';
    print to_string_compressed ('dead:beef:0000:0000:0000:0000:cafe:babe');
</pre>
<p>produces output</p>

<pre>    dead:beef::cafe:babe
</pre>
<p>(This example is included as <i>compressed.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Net-IPv6Addr-1.02/examples/compressed.pl&gt; in the distribution.)</p>
<p>This provides the &quot;canonical text representation format&quot; of &quot;RFC5952&quot;.</p>
<p><i>Parameters</i></p>
<p>If used as an object method, none; if used as a subroutine, an IPv6 address string in any format.</p>
<p><i>Returns</i></p>
<p>The IPv6 address in the &quot;compressed&quot; (&quot;RFC1884&quot; et al.) or &quot;canonical&quot; (&quot;RFC5952&quot;) format. Hexadecimal numbers are reduced to lower case, consecutive zero elements are reduced to double colons, and leading zeros are removed from strings of hexadecimal digits. All treatment of ambiguities is as per RFC5952. (See <i>t/rfc5952.t</i> &lt;https://fastapi.metacpan.org/source/BKB/Net-IPv6Addr-1.02/t/rfc5952.t&gt; for tests.)</p>
<p><i>Notes</i></p>
<p>Invalid input will generate an exception.</p> <h3>to_string_ip6_int</h3>
<pre>    use Net::IPv6Addr 'to_string_ip6_int';
    my $s = to_string_ip6_int ('dead::beef');
    my $ipobj = Net::IPv6Addr-&gt;new ('dead::beef');
    my $s2 = $ipobj-&gt;to_string_ip6_int ();
    print &quot;$s\n$s2\n&quot;;
</pre>
<p>produces output</p>

<pre>    f.e.e.b.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.d.a.e.d.IP6.INT.
    f.e.e.b.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.d.a.e.d.IP6.INT.
</pre>
<p>(This example is included as <i>string-ip6-int.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Net-IPv6Addr-1.02/examples/string-ip6-int.pl&gt; in the distribution.)</p>
<p><i>Parameters</i></p>
<p>If used as an object method, none; if used as a subroutine, an IPv6 address string in any format.</p>
<p><i>Returns</i></p>
<p>The reverse-address pointer as defined by &quot;RFC1886&quot;.</p>
<p><i>Notes</i></p>
<p>Invalid input will generate an exception.</p>
<p>The reverse process of converting these into Net::IPv6Addr objects is not supported.</p> <h3>to_string_ipv4</h3>
<pre>    use Net::IPv6Addr ':all';
    print to_string_ipv4_compressed ('dead:beef:0:3:2:1:cafe:babe');
</pre>
<p>produces output</p>

<pre>    dead:beef::3:2:1:202.254.186.190
</pre>
<p>(This example is included as <i>to-string-ipv4.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Net-IPv6Addr-1.02/examples/to-string-ipv4.pl&gt; in the distribution.)</p>
<p><i>Parameters</i></p>
<p>If used as an object method, none; if used as a subroutine, an IPv6 address string in any format.</p>
<p><i>Returns</i></p>
<p>The IPv6 address in the IPv4 format detailed by &quot;RFC1884&quot; et al.</p>
<p><i>Notes</i></p>
<p>When used as a subroutine, invalid input will generate an exception.</p>
<p>From version &quot;0.95&quot;, this allows any IPv6 address to be produced, not just the restricted forms allowed previously.</p> <h3>to_string_ipv4_compressed</h3>
<pre>    use Net::IPv6Addr ':all';
    print to_string_ipv4_compressed ('dead:beef:0:3:2:1:cafe:babe');
</pre>
<p>produces output</p>

<pre>    dead:beef::3:2:1:202.254.186.190
</pre>
<p>(This example is included as <i>to-string-ipv4-comp.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Net-IPv6Addr-1.02/examples/to-string-ipv4-comp.pl&gt; in the distribution.)</p>
<p><i>Parameters</i></p>
<p>If used as an object method, none; if used as a subroutine, an IPv6 address string in any format.</p>
<p><i>Returns</i></p>
<p>The IPv6 address in the compressed IPv4 format detailed by &quot;RFC1884&quot; et al.</p>
<p><i>Notes</i></p>
<p>When used as a subroutine, invalid input will generate an exception.</p>
<p>From version &quot;0.95&quot;, this allows any IPv6 address to be produced, not just the restricted forms allowed previously.</p> <h3>to_string_preferred</h3>
<pre>    use Net::IPv6Addr 'to_string_preferred';
    print to_string_preferred ('dead:beef:cafe:babe::f0ad');
</pre>
<p>produces output</p>

<pre>    dead:beef:cafe:babe:0:0:0:f0ad
</pre>
<p>(This example is included as <i>preferred.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Net-IPv6Addr-1.02/examples/preferred.pl&gt; in the distribution.)</p>
<p><i>Parameters</i></p>
<p>If used as an object method, none; if used as a subroutine, an IPv6 address string in any format.</p>
<p><i>Returns</i></p>
<p>The IPv6 address, formatted in the &quot;preferred&quot; way (as detailed by &quot;RFC1884&quot; et al).</p>
<p><i>Notes</i></p>
<p>Invalid input will generate an exception.</p> <h2>EXPORTS</h2>
<p>As of version 1.02, &quot;from_bigint&quot;, &quot;in_network&quot;, &quot;in_network_of_size&quot;, &quot;ipv6_chkip&quot;, &quot;ipv6_parse&quot;, &quot;is_ipv6&quot;, &quot;to_array&quot;, &quot;to_bigint&quot;, &quot;to_intarray&quot;, &quot;to_string_base85&quot;, &quot;to_string_compressed&quot;, &quot;to_string_ip6_int&quot;, &quot;to_string_ipv4&quot;, &quot;to_string_ipv4_compressed&quot;, &quot;to_string_preferred&quot; may be exported on demand. All the exported functions may be exported using</p>

<pre>    use Net::IPv6Addr ':all';
</pre> <h2>DEPENDENCIES</h2>
<dl> 
<dt>Math::BigInt</dt> 
<dd>This is used by &quot;to_bigint&quot; and &quot;from_bigint&quot;.</dd>
</dl> <h3>Reverse dependencies</h3>
<p>Search grep.cpan.me for uses of this module &lt;http://grep.cpan.me/?q=Net%3A%3AIPv6Addr%5Cb&gt;</p> <h2>SEE ALSO</h2> <h3>RFCs</h3>
<p>The following RFCs (requests for comment, internet standards documentation) contain information on IPv6.</p>
<p><i>Addressing Architecture series</i></p>
<p>These are all the same standard, with updates. The most recent one is the active one.</p>
<dl> 
<dt>RFC1884 &lt;https://www.rfc-editor.org/rfc/rfc1884.txt&gt;</dt> 
<dd><i>IPv6 Addressing Architecture</i> - December 1995</dd> 
<dt>RFC2373 &lt;https://www.rfc-editor.org/rfc/rfc2373.txt&gt;</dt> 
<dd><i>IP Version 6 Addressing Architecture</i> - July 1998</dd> 
<dt>RFC3513 &lt;https://www.rfc-editor.org/rfc/rfc3513.txt&gt;</dt> 
<dd><i>Internet Protocol Version 6 (IPv6) Addressing Architecture</i> - April 2003</dd> 
<dt>RFC4291 &lt;https://www.rfc-editor.org/rfc/rfc4291.txt&gt;</dt> 
<dd><i>IP Version 6 Addressing Architecture</i> - February 2006</dd>
</dl>
<p><i>Other</i></p>
<dl> 
<dt>RFC1886 &lt;https://www.rfc-editor.org/rfc/rfc1886.txt&gt;</dt> 
<dd><i>DNS Extensions to support IP version 6</i> - December 1995</dd> 
<dt>RFC1924 &lt;https://www.rfc-editor.org/rfc/rfc1924.txt&gt;</dt> 
<dd><i>A Compact Representation of IPv6 Addresses</i> - 1 April 1996 <p>This was an April Fool's joke.</p> </dd> 
<dt>RFC5952 &lt;https://www.rfc-editor.org/rfc/rfc5952.txt&gt;</dt> 
<dd><i>A Recommendation for IPv6 Address Text Representation</i> - August 2010 <p>This contains a &quot;recommendation for a canonical text representation format of IPv6 addresses&quot; which corresponds to the output of &quot;to_string_compressed&quot; in this module.</p> </dd>
</dl>
<p>The links go to the plain text online versions of the RFCs.</p> <h3>Other CPAN modules</h3>
<p>There are a very large number of CPAN modules which deal with IPv6 addresses. The following list gives all the ones I know about which overlap with this module, in alphabetical order.</p>
<dl> 
<dt>Data::Validate::IP</dt> 
<dd>This module uses Socket to validate IP addresses. It offers a number of facilities for special-purpose sub networks, like &quot;is_discard_ipv6&quot;, which are not offered in Net::IPv6Addr.</dd> 
<dt>IPv6::Address</dt> 
<dd>Its description says &quot;A pure Perl IPv6 address manipulation library. Emphasis on manipulation of prefixes and addresses.&quot; <p>It insists on having a prefix with the IP address, so</p>  <pre>    my $ipv6 = IPv6::Address-&gt;new ('2001:0:0:1:0:0:0:1');
    </pre> <p>actually fails, you have to use</p>  <pre>    my $ipv6 = IPv6::Address-&gt;new ('2001:0:0:1:0:0:0:1/64');
    </pre> </dd> 
<dt>Net::IP</dt> 
<dd>Features binary IPs (strings like '101001'), etc.</dd> 
<dt>Net::IP::Minimal</dt> 
<dd>It's a simplified version of &quot;Net::IP&quot;.</dd> 
<dt>Net::IPAddress::Util</dt> 
<dd>It's a &quot;Version-agnostic representation of an IP address&quot;. I have not tried this module.</dd> 
<dt>Net::IPv6Address</dt> 
<dd>This module is broken and strongly not recommended.</dd> 
<dt>NetAddr::IP</dt> 
 
<dt>NetAddr::IP::Lite</dt> 
<dd>These are two things in the same distribution. The documentation is quite offputting, but there are a lot of users of the module and stars on metacpan.</dd> 
<dt>Regexp::IPv6</dt> 
<dd>This module consists of a regex for validating IPv6s. Because this module had a lot more and better tests than Net::IPv6Addr, I included the tests and one regex from &quot;Regexp::IPv6&quot; in this module. (See <i>t/Regexp-IPv6.t</i> &lt;https://fastapi.metacpan.org/source/BKB/Net-IPv6Addr-1.02/t/Regexp-IPv6.t&gt;) Unlike &quot;Net::IPv6Addr&quot;, &quot;Regexp::IPv6&quot; disallows &quot;::&quot;, &quot;the unspecified addresses&quot;. See the module's documentation for details.</dd>
</dl> <h3>Other</h3>
<dl> 
<dt>Online validator</dt> 
<dd>&lt;https://www.helpsystems.com/intermapper/ipv6-test-address-validation&gt;</dd>
</dl> <h2>HISTORY</h2>
<p>This module was originally written by Tony Monroe in 2001 to simplify the task of maintaining DNS records after he set himself up with Freenet6.</p>
<p>In 2017 the module was adopted by Ben Bullock with the help of Neil Bowers as part of &quot;CPAN day&quot;. Significant changes to the module since then include the following:</p>
<dl> 
<dt>1.02</dt> 
<dd>Net::IPv4Addr dependence removed. This module suffered from the &quot;octal bug&quot;. This module had only been used to validate ipv4 addresses and was easy to remove. <p>Math::Base85 dependence removed. This module is only needed to support the April Fool's joke method of IPv6 addresses, so if the user doesn't already have Math::Base85, the module now disables support for the April Fool addresses.</p> </dd> 
<dt>1.0</dt> 
<dd>Checking of base 85 addresses and prefixes was made stricter in response to user complaints.</dd> 
<dt>0.95</dt> 
<dd>The &quot;from_bigint&quot; method was added and the documentation updated to reflect the current internet standards. <p>The restriction on mixed address inputs removed in &quot;0.92&quot; was also removed in the output routines &quot;to_string_ipv4&quot; and &quot;to_string_ipv4_compressed&quot;.</p> </dd> 
<dt>0.92</dt> 
<dd>The valid format consisting of a compressed-but-non-zero six-element IPv6 followed by an IPv4, such as &quot;fe80::204:61ff:254.157.241.86&quot;, is accepted by the module.</dd> 
<dt>0.9</dt> 
<dd>&quot;in_network&quot; and &quot;in_network_of_size&quot; were fixed to allow more kinds of previxes.</dd> 
<dt>0.8</dt> 
<dd>Exporting of some functions was added. Prior to this, everything had to be done fully-qualified, as in &quot;Net::IPv6Addr::to_string_compressed&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tony Monroe(*)</p>
<p>The module's interface resembles Net::IPv4Addr by Francis J. Lacoste &lt;francis dot lacoste at iNsu dot COM&gt;.</p>
<p>Some fixes and subroutines from Jyrki Soini &lt;jyrki dot soini at sonera dot com&gt;.</p>
<p>(*) The current module maintainer (BKB) does not have any contact information for Tony Monroe. Those wishing to contact him can do so via Neil Bowers (see his CPAN user page for contact details &lt;https://metacpan.org/author/NEILB&gt;).</p> <h2>LICENSE</h2>
<p>This distribution is copyright (c) 2001-2002 Tony Monroe. All rights reserved. This software is distributed under the same license terms as Perl itself. This software comes with NO WARRANTIES WHATSOEVER, express, implied, or otherwise.</p>
