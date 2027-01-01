---
title: "Net::IP(3)"
name: "net-ip"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ip/"
description: "Net::IP – Perl extension for manipulating IPv4/IPv6 addresses"
---

<p>Net::IP – Perl extension for manipulating IPv4/IPv6 addresses</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::IP;
  
  my $ip = new Net::IP ('193.0.1/24') or die (Net::IP::Error());
  print ("IP  : ".$ip-&gt;ip()."\n");
  print ("Sho : ".$ip-&gt;short()."\n");
  print ("Bin : ".$ip-&gt;binip()."\n");
  print ("Int : ".$ip-&gt;intip()."\n");
  print ("Mask: ".$ip-&gt;mask()."\n");
  print ("Last: ".$ip-&gt;last_ip()."\n");
  print ("Len : ".$ip-&gt;prefixlen()."\n");
  print ("Size: ".$ip-&gt;size()."\n");
  print ("Type: ".$ip-&gt;iptype()."\n");
  print ("Rev:  ".$ip-&gt;reverse_ip()."\n");</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions to deal with <b>IPv4/IPv6</b> addresses. The module can be used as a class, allowing the user to instantiate IP objects, which can be single IP addresses, prefixes, or ranges of addresses. There is also a procedural way of accessing most of the functions. Most subroutines can take either <b>IPv4</b> or <b>IPv6</b> addresses transparently.</p> <h2>OBJECT-ORIENTED INTERFACE</h2> <h3>Object Creation</h3>
<p>A Net::IP object can be created from a single IP address:</p>

<pre>  $ip = new Net::IP ('193.0.1.46') || die ...
</pre>
<p>Or from a Classless Prefix (a /24 prefix is equivalent to a C class):</p>

<pre>  $ip = new Net::IP ('195.114.80/24') || die ...
</pre>
<p>Or from a range of addresses:</p>

<pre>  $ip = new Net::IP ('20.34.101.207 - 201.3.9.99') || die ...
</pre>
<p>Or from a address plus a number:</p>

<pre>  $ip = new Net::IP ('20.34.10.0 + 255') || die ...
</pre>
<p>The <b>new()</b> function accepts IPv4 and IPv6 addresses:</p>

<pre>  $ip = new Net::IP ('dead:beef::/32') || die ...
</pre>
<p>Optionally, the function can be passed the version of the IP. Otherwise, it tries to guess what the version is (see <b>_is_ipv4()</b> and <b>_is_ipv6()</b>).</p>

<pre>  $ip = new Net::IP ('195/8',4); # Class A
</pre> <h2>OBJECT METHODS</h2>
<p>Most of these methods are front-ends for the real functions, which use a procedural interface. Most functions return undef on failure, and a true value on success. A detailed description of the procedural interface is provided below.</p> <h3>set</h3>
<p>Set an IP address in an existing IP object. This method has the same functionality as the <b>new()</b> method, except that it reuses an existing object to store the new IP.</p>
<p>&quot;$ip-&gt;set('130.23.1/24',4);&quot;</p>
<p>Like <b>new()</b>, <b>set()</b> takes two arguments - a string used to build an IP address, prefix, or range, and optionally, the IP version of the considered address.</p>
<p>It returns an IP object on success, and undef on failure.</p> <h3>error</h3>
<p>Return the current object error string. The error string is set whenever one of the methods produces an error. Also, a global, class-wide <b>Error()</b> function is available.</p>
<p>&quot;warn ($ip-&gt;error());&quot;</p> <h3>errno</h3>
<p>Return the current object error number. The error number is set whenever one of the methods produces an error. Also, a global <b>$ERRNO</b><b></b> variable is set when an error is produced.</p>
<p>&quot;warn ($ip-&gt;errno());&quot;</p> <h3>ip</h3>
<p>Return the IP address (or first IP of the prefix or range) in quad format, as a string.</p>
<p>&quot;print ($ip-&gt;ip());&quot;</p> <h3>binip</h3>
<p>Return the IP address as a binary string of 0s and 1s.</p>
<p>&quot;print ($ip-&gt;binip());&quot;</p> <h3>prefixlen</h3>
<p>Return the length in bits of the current prefix.</p>
<p>&quot;print ($ip-&gt;prefixlen());&quot;</p> <h3>version</h3>
<p>Return the version of the current IP object (4 or 6).</p>
<p>&quot;print ($ip-&gt;version());&quot;</p> <h3>size</h3>
<p>Return the number of IP addresses in the current prefix or range. Use of this function requires Math::BigInt.</p>
<p>&quot;print ($ip-&gt;size());&quot;</p> <h3>binmask</h3>
<p>Return the binary mask of the current prefix, if applicable.</p>
<p>&quot;print ($ip-&gt;binmask());&quot;</p> <h3>mask</h3>
<p>Return the mask in quad format of the current prefix.</p>
<p>&quot;print ($ip-&gt;mask());&quot;</p> <h3>prefix</h3>
<p>Return the full prefix (ip+prefix length) in quad (standard) format.</p>
<p>&quot;print ($ip-&gt;prefix());&quot;</p> <h3>print</h3>
<p>Print the IP object (IP/Prefix or First - Last)</p>
<p>&quot;print ($ip-&gt;print());&quot;</p> <h3>intip</h3>
<p>Convert the IP in integer format and return it as a Math::BigInt object.</p>
<p>&quot;print ($ip-&gt;intip());&quot;</p> <h3>hexip</h3>
<p>Return the IP in hex format</p>
<p>&quot;print ($ip-&gt;hexip());&quot;</p> <h3>hexmask</h3>
<p>Return the mask in hex format</p>
<p>&quot;print ($ip-&gt;hexmask());&quot;</p> <h3>short</h3>
<p>Return the IP in short format: 	IPv4 addresses: 194.5/16 	IPv6 addresses: ab32:f000::</p>
<p>&quot;print ($ip-&gt;short());&quot;</p> <h3>iptype</h3>
<p>Return the IP Type - this describes the type of an IP (Public, Private, Reserved, etc.) See procedural interface ip_iptype for more details.</p>
<p>&quot;print ($ip-&gt;iptype());&quot;</p> <h3>reverse_ip</h3>
<p>Return the reverse IP for a given IP address (in.addr. format).</p>
<p>&quot;print ($ip-&gt;reserve_ip());&quot;</p> <h3>last_ip</h3>
<p>Return the last IP of a prefix/range in quad format.</p>
<p>&quot;print ($ip-&gt;last_ip());&quot;</p> <h3>last_bin</h3>
<p>Return the last IP of a prefix/range in binary format.</p>
<p>&quot;print ($ip-&gt;last_bin());&quot;</p> <h3>last_int</h3>
<p>Return the last IP of a prefix/range in integer format.</p>
<p>&quot;print ($ip-&gt;last_int());&quot;</p> <h3>find_prefixes</h3>
<p>This function finds all the prefixes that can be found between the two addresses of a range. The function returns a list of prefixes.</p>
<p>&quot;@list = $ip-&gt;find_prefixes($other_ip));&quot;</p> <h3>bincomp</h3>
<p>Binary comparaison of two IP objects. The function takes an operation and an IP object as arguments. It returns a boolean value.</p>
<p>The operation can be one of: lt: less than (smaller than) le: smaller or equal to gt: greater than ge: greater or equal to</p>
<p>&quot;if ($ip-&gt;bincomp('lt',$ip2) {...}&quot;</p> <h3>binadd</h3>
<p>Binary addition of two IP objects. The value returned is an IP object.</p>
<p>&quot;my $sum = $ip-&gt;binadd($ip2);&quot;</p> <h3>aggregate</h3>
<p>Aggregate 2 IPs - Append one range/prefix of IPs to another. The last address of the first range must be the one immediately preceding the first address of the second range. A new IP object is returned.</p>
<p>&quot;my $total = $ip-&gt;aggregate($ip2);&quot;</p> <h3>overlaps</h3>
<p>Check if two IP ranges/prefixes overlap each other. The value returned by the function should be one of: $IP_PARTIAL_OVERLAP (ranges overlap) $IP_NO_OVERLAP (no overlap) $IP_A_IN_B_OVERLAP (range2 contains range1) $IP_B_IN_A_OVERLAP (range1 contains range2) $IP_IDENTICAL (ranges are identical) 	undef (problem)</p>
<p>&quot;if ($ip-&gt;overlaps($ip2)==$IP_A_IN_B_OVERLAP) {...};&quot;</p> <h3>looping</h3>
<p>The &quot;+&quot; operator is overloaded in order to allow looping though a whole range of IP addresses:</p>

<pre>  my $ip = new Net::IP ('195.45.6.7 - 195.45.6.19') || die;
  # Loop
  do {
      print $ip-&gt;ip(), &quot;\n&quot;;
  } while (++$ip);
</pre>
<p>The ++ operator returns undef when the last address of the range is reached.</p> <h3>auth</h3>
<p>Return IP authority information from the IP::Authority module</p>
<p>&quot;$auth = ip-&quot;auth ();&gt;</p>
<p>Note: IPv4 only</p> <h2>PROCEDURAL INTERFACE</h2>
<p>These functions do the real work in the module. Like the OO methods, most of these return undef on failure. In order to access error codes and strings, instead of using $ip-&gt;<b>error()</b> and $ip-&gt;<b>errno()</b>, use the global functions Error() and Errno().</p>
<p>The functions of the procedural interface are not exported by default. In order to import these functions, you need to modify the use statement for the module:</p>
<p>&quot;use Net::IP qw(:PROC);&quot;</p> <h3>Error</h3>
<p>Returns the error string corresponding to the last error generated in the module. This is also useful for the OO interface, as if the <b>new()</b> function fails, we cannot call $ip-&gt;<b>error()</b> and so we have to use <b>Error()</b>.</p>
<p>warn <b>Error()</b>;</p> <h3>Errno</h3>
<p>Returns a numeric error code corresponding to the error string returned by Error.</p> <h3>ip_iptobin</h3>
<p>Transform an IP address into a bit string.</p>

<pre>    Params  : IP address, IP version
    Returns : binary IP string on success, undef otherwise
</pre>
<p>&quot;$binip = ip_iptobin ($ip,6);&quot;</p> <h3>ip_bintoip</h3>
<p>Transform a bit string into an IP address</p>

<pre>    Params  : binary IP, IP version
    Returns : IP address on success, undef otherwise
</pre>
<p>&quot;$ip = ip_bintoip ($binip,6);&quot;</p> <h3>ip_bintoint</h3>
<p>Transform a bit string into a BigInt.</p>

<pre>    Params  : binary IP
    Returns : BigInt
</pre>
<p>&quot;$bigint = new Math::BigInt (ip_bintoint($binip));&quot;</p> <h3>ip_inttobin</h3>
<p>Transform a BigInt into a bit string. <i>Warning</i>: sets warnings (&quot;-w&quot;) off. This is necessary because Math::BigInt is not compliant.</p>

<pre>    Params  : BigInt, IP version
    Returns : binary IP
</pre>
<p>&quot;$binip = ip_inttobin ($bigint);&quot;</p> <h3>ip_get_version</h3>
<p>Try to guess the IP version of an IP address.</p>

<pre>    Params  : IP address
    Returns : 4, 6, undef(unable to determine)
</pre>
<p>&quot;$version = ip_get_version ($ip)&quot;</p> <h3>ip_is_ipv4</h3>
<p>Check if an IP address is of type 4.</p>

<pre>    Params  : IP address
    Returns : 1 (yes) or 0 (no)
</pre>
<p>&quot;ip_is_ipv4($ip) and print &quot;$ip is IPv4&quot;;&quot;</p> <h3>ip_is_ipv6</h3>
<p>Check if an IP address is of type 6.</p>

<pre>    Params            : IP address
    Returns           : 1 (yes) or 0 (no)
</pre>
<p>&quot;ip_is_ipv6($ip) and print &quot;$ip is IPv6&quot;;&quot;</p> <h3>ip_expand_address</h3>
<p>Expand an IP address from compact notation.</p>

<pre>    Params  : IP address, IP version
    Returns : expanded IP address or undef on failure
</pre>
<p>&quot;$ip = ip_expand_address ($ip,4);&quot;</p> <h3>ip_get_mask</h3>
<p>Get IP mask from prefix length.</p>

<pre>    Params  : Prefix length, IP version
    Returns : Binary Mask
</pre>
<p>&quot;$mask = ip_get_mask ($len,6);&quot;</p> <h3>ip_last_address_bin</h3>
<p>Return the last binary address of a prefix.</p>

<pre>    Params  : First binary IP, prefix length, IP version
    Returns : Binary IP
</pre>
<p>&quot;$lastbin = ip_last_address_bin ($ip,$len,6);&quot;</p> <h3>ip_splitprefix</h3>
<p>Split a prefix into IP and prefix length. If it was passed a simple IP, it just returns it.</p>

<pre>    Params  : Prefix
    Returns : IP, optionally length of prefix
</pre>
<p>&quot;($ip,$len) = ip_splitprefix ($prefix)&quot;</p> <h3>ip_prefix_to_range</h3>
<p>Get a range of IPs from a prefix.</p>

<pre>    Params  : Prefix, IP version
    Returns : First IP, last IP
</pre>
<p>&quot;($ip1,$ip2) = ip_prefix_to_range ($prefix,6);&quot;</p> <h3>ip_bincomp</h3>
<p>Compare binary Ips with &lt;, &gt;, &lt;=, &gt;=. <br/> Operators are lt(&lt;), le(&lt;=), gt(&gt;), and ge(&gt;=)</p>

<pre>    Params  : First binary IP, operator, Last binary IP
    Returns : 1 (yes), 0 (no), or undef (problem)
</pre>
<p>&quot;ip_bincomp ($ip1,'lt',$ip2) == 1 or do {}&quot;</p> <h3>ip_binadd</h3>
<p>Add two binary IPs.</p>

<pre>    Params  : First binary IP, Last binary IP
    Returns : Binary sum or undef (problem)
</pre>
<p>&quot;$binip = ip_binadd ($bin1,$bin2);&quot;</p> <h3>ip_get_prefix_length</h3>
<p>Get the prefix length for a given range of 2 IPs.</p>

<pre>    Params  : First binary IP, Last binary IP
    Returns : Length of prefix or undef (problem)
</pre>
<p>&quot;$len = ip_get_prefix_length ($ip1,$ip2);&quot;</p> <h3>ip_range_to_prefix</h3>
<p>Return all prefixes between two IPs.</p>

<pre>    Params  : First IP (binary format), Last IP (binary format), IP version
    Returns : List of Prefixes or undef (problem)
</pre>
<p>The prefixes returned have the form q.q.q.q/nn.</p>
<p>&quot;@prefix = ip_range_to_prefix ($ip1,$ip2,6);&quot;</p> <h3>ip_compress_v4_prefix</h3>
<p>Compress an IPv4 Prefix.</p>

<pre>    Params  : IP, Prefix length
    Returns : Compressed Prefix
</pre>
<p>&quot;$ip = ip_compress_v4_prefix ($ip, $len);&quot;</p> <h3>ip_compress_address</h3>
<p>Compress an IPv6 address. Just returns the IP if it is an IPv4.</p>

<pre>    Params  : IP, IP version
    Returns : Compressed IP or undef (problem)
</pre>
<p>&quot;$ip = ip_compress_adress ($ip, $version);&quot;</p> <h3>ip_is_overlap</h3>
<p>Check if two ranges of IPs overlap.</p>

<pre>    Params  : Four binary IPs (begin of range 1,end1,begin2,end2), IP version
        $IP_PARTIAL_OVERLAP (ranges overlap) 
        $IP_NO_OVERLAP      (no overlap)
        $IP_A_IN_B_OVERLAP  (range2 contains range1)
        $IP_B_IN_A_OVERLAP  (range1 contains range2)
        $IP_IDENTICAL       (ranges are identical)
        undef               (problem)
</pre>
<p>&quot;(ip_is_overlap($rb1,$re1,$rb2,$re2,4) eq $IP_A_IN_B_OVERLAP) and do {};&quot;</p> <h3>ip_get_embedded_ipv4</h3>
<p>Get an IPv4 embedded in an IPv6 address</p>

<pre>    Params  : IPv6
    Returns : IPv4 string or undef (not found)
</pre>
<p>&quot;$ip4 = ip_get_embedded($ip6);&quot;</p> <h3>ip_check_mask</h3>
<p>Check the validity of a binary IP mask</p>

<pre>    Params  : Mask
    Returns : 1 or undef (invalid)
</pre>
<p>&quot;ip_check_mask($binmask) or do {};&quot;</p>
<p>Checks if mask has only 1s followed by 0s.</p> <h3>ip_aggregate</h3>
<p>Aggregate 2 ranges of binary IPs</p>

<pre>    Params  : 1st range (1st IP, Last IP), last range (1st IP, last IP), IP version
    Returns : prefix or undef (invalid)
</pre>
<p>&quot;$prefix = ip_aggregate ($bip1,$eip1,$bip2,$eip2) || die ...&quot;</p> <h3>ip_iptypev4</h3>
<p>Return the type of an IPv4 address.</p>

<pre>    Params:  binary IP
    Returns: type as of the following table or undef (invalid ip)
</pre>
<p>See RFC 5735 and RFC 6598</p>
<p>Address Block       Present Use                Reference ------------------------------------------------------------------- 0.0.0.0/8           &quot;This&quot; Network             RFC 1122 PRIVATE 10.0.0.0/8          Private-Use Networks       RFC 1918 PRIVATE 100.64.0.0/10       CGN Shared Address Space   RFC 6598 SHARED 127.0.0.0/8         Loopback                   RFC 1122 LOOPBACK 169.254.0.0/16      Link Local                 RFC 3927 LINK-LOCAL 172.16.0.0/12       Private-Use Networks       RFC 1918 PRIVATE 192.0.0.0/24        IETF Protocol Assignments  RFC 5736 RESERVED 192.0.2.0/24        TEST-NET-1                 RFC 5737 TEST-NET 192.88.99.0/24      6to4 Relay Anycast         RFC 3068 6TO4-RELAY 192.168.0.0/16      Private-Use Networks       RFC 1918 PRIVATE 198.18.0.0/15       Network Interconnect                     Device Benchmark Testing   RFC 2544 RESERVED 198.51.100.0/24     TEST-NET-2                 RFC 5737 TEST-NET 203.0.113.0/24      TEST-NET-3                 RFC 5737 TEST-NET 224.0.0.0/4         Multicast                  RFC 3171 MULTICAST 240.0.0.0/4         Reserved for Future Use    RFC 1112 RESERVED 255.255.255.255/32  Limited Broadcast          RFC 919  BROADCAST                                                RFC 922</p> <h3>ip_iptypev6</h3>
<p>Return the type of an IPv6 address.</p>

<pre>    Params:  binary ip
    Returns: type as of the following table or undef (invalid)
</pre>
<p>See IANA Internet Protocol Version 6 Address Space &lt;http://www.iana.org/assignments/ipv6-address-space/ipv6-address-space.txt&gt; and IANA IPv6 Special Purpose Address Registry &lt;http://www.iana.org/assignments/iana-ipv6-special-registry/iana-ipv6-special-registry.txt&gt;</p>
<p>Prefix      Allocation           Reference ------------------------------------------------------------- 0000::/8    Reserved by IETF     [RFC4291] RESERVED 0100::/8    Reserved by IETF     [RFC4291] RESERVED 0200::/7    Reserved by IETF     [RFC4048] RESERVED 0400::/6    Reserved by IETF     [RFC4291] RESERVED 0800::/5    Reserved by IETF     [RFC4291] RESERVED 1000::/4    Reserved by IETF     [RFC4291] RESERVED 2000::/3    Global Unicast       [RFC4291] GLOBAL-UNICAST 4000::/3    Reserved by IETF     [RFC4291] RESERVED 6000::/3    Reserved by IETF     [RFC4291] RESERVED 8000::/3    Reserved by IETF     [RFC4291] RESERVED A000::/3    Reserved by IETF     [RFC4291] RESERVED C000::/3    Reserved by IETF     [RFC4291] RESERVED E000::/4    Reserved by IETF     [RFC4291] RESERVED F000::/5    Reserved by IETF     [RFC4291] RESERVED F800::/6    Reserved by IETF     [RFC4291] RESERVED FC00::/7    Unique Local Unicast [RFC4193] UNIQUE-LOCAL-UNICAST FE00::/9    Reserved by IETF     [RFC4291] RESERVED FE80::/10   Link Local Unicast   [RFC4291] LINK-LOCAL-UNICAST FEC0::/10   Reserved by IETF     [RFC3879] RESERVED FF00::/8    Multicast            [RFC4291] MULTICAST</p>
<p>Prefix          Assignment            Reference --------------------------------------------------------------------- ::1/128         Loopback Address      [RFC4291] UNSPECIFIED ::/128          Unspecified Address   [RFC4291] LOOPBACK ::FFFF:0:0/96   IPv4-mapped Address   [RFC4291] IPV4MAP 0100::/64       Discard-Only Prefix   [RFC6666] DISCARD 2001:0000::/32  TEREDO                [RFC4380] TEREDO 2001:0002::/48  BMWG                  [RFC5180] BMWG 2001:db8::/32   Documentation Prefix  [RFC3849] DOCUMENTATION 2001:10::/28    ORCHID                [RFC4843] ORCHID 2002::/16       6to4                  [RFC3056] 6TO4 FC00::/7        Unique-Local          [RFC4193] UNIQUE-LOCAL-UNICAST FE80::/10       Linked-Scoped Unicast [RFC4291] LINK-LOCAL-UNICAST FF00::/8        Multicast             [RFC4291] MULTICAST</p> <h3>ip_iptype</h3>
<p>Return the type of an IP (Public, Private, Reserved)</p>

<pre>    Params  : Binary IP to test, IP version (defaults to 6)
    Returns : type (see ip_iptypev4 and ip_iptypev6 for details) or undef (invalid)
</pre>
<p>&quot;$type = ip_iptype ($ip);&quot;</p> <h3>ip_check_prefix</h3>
<p>Check the validity of a prefix</p>

<pre>    Params  : binary IP, length of prefix, IP version
    Returns : 1 or undef (invalid)
</pre>
<p>Checks if the variant part of a prefix only has 0s, and the length is correct.</p>
<p>&quot;ip_check_prefix ($ip,$len,$ipv) or do {};&quot;</p> <h3>ip_reverse</h3>
<p>Get a reverse name from a prefix</p>

<pre>    Params  : IP, length of prefix, IP version
    Returns : Reverse name or undef (error)
</pre>
<p>&quot;$reverse = ip_reverse ($ip);&quot;</p> <h3>ip_normalize</h3>
<p>Normalize data to a range/prefix of IP addresses</p>

<pre>    Params  : Data String (Single IP, Range, Prefix)
    Returns : ip1, ip2 (if range/prefix) or undef (error)
</pre>
<p>&quot;($ip1,$ip2) = ip_normalize ($data);&quot;</p> <h3>ip_auth</h3>
<p>Return IP authority information from the IP::Authority module</p>

<pre>    Params  : IP, version
    Returns : Auth info (RI for RIPE, AR for ARIN, etc)
</pre>
<p>&quot;$auth = ip_auth ($ip,4);&quot;</p>
<p>Note: IPv4 only</p> <h2>BUGS</h2>
<p>The Math::BigInt library is needed for functions that use integers. These are ip_inttobin, ip_bintoint, and the size method. In a next version, Math::BigInt will become optional.</p> <h2>AUTHORS</h2>
<p>Manuel Valente &lt;manuel.valente@gmail.com&gt;.</p>
<p>Original IPv4 code by Monica Cortes Sack &lt;mcortes@ripe.net&gt;.</p>
<p>Original IPv6 code by Lee Wilmot &lt;lee@ripe.net&gt;.</p> <h2>BASED ON</h2>
<p>ipv4pack.pm, iplib.pm, iplibncc.pm.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), IP::Authority</p>
