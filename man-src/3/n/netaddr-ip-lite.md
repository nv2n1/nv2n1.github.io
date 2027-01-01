---
title: "NetAddr::IP::Lite(3)"
name: "netaddr-ip-lite"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netaddr-ip-lite/"
description: "NetAddr::IP::Lite – Manages IPv4 and IPv6 addresses and subnets"
---

<p>NetAddr::IP::Lite – Manages IPv4 and IPv6 addresses and subnets</p> <h2>SYNOPSIS</h2>
<pre><code>  use NetAddr::IP::Lite qw(
        Zeros
        Ones
        V4mask
        V4net
        :aton           DEPRECATED !
        :old_nth
        :upper
        :lower
        :nofqdn
  );
  my $ip = new NetAddr::IP::Lite '127.0.0.1';
        or if your prefer
  my $ip = NetAddr::IP::Lite-&gt;new('127.0.0.1);
        or from a packed IPv4 address
  my $ip = new_from_aton NetAddr::IP::Lite (inet_aton('127.0.0.1'));
        or from an octal filtered IPv4 address
  my $ip = new_no NetAddr::IP::Lite '127.012.0.0';
  print "The address is ", $ip-&gt;addr, " with mask ", $ip-&gt;mask, "\n" ;
  if ($ip-&gt;within(new NetAddr::IP::Lite "127.0.0.0", "255.0.0.0")) {
      print "Is a loopback address\n";
  }
                                # This prints 127.0.0.1/32
  print "You can also say $ip...\n";
  The following four functions return ipV6 representations of:
  ::                                       = Zeros();
  FFFF:FFFF:FFFF:FFFF:FFFF:FFFF:FFFF:FFFF  = Ones();
  FFFF:FFFF:FFFF:FFFF:FFFF:FFFF::          = V4mask();
  ::FFFF:FFFF                              = V4net();
  Will also return an ipV4 or ipV6 representation of a
  resolvable Fully Qualified Domanin Name (FQDN).</code></pre><h2>INSTALLATION</h2>
<p>Un-tar the distribution in an appropriate directory and type:</p>

<pre>        perl Makefile.PL
        make
        make test
        make install
</pre>
<p><b>NetAddr::IP::Lite</b> depends on <b>NetAddr::IP::Util</b> which installs by default with its primary functions compiled using Perl's XS extensions to build a 'C' library. If you do not have a 'C' compiler available or would like the slower Pure Perl version for some other reason, then type:</p>

<pre>        perl Makefile.PL -noxs
        make
        make test
        make install
</pre> <h2>DESCRIPTION</h2>
<p>This module provides an object-oriented abstraction on top of IP addresses or IP subnets, that allows for easy manipulations. Most of the operations of NetAddr::IP are supported. This module will work with older versions of Perl and is compatible with Math::BigInt.</p>
<p>* By default <b>NetAddr::IP</b> functions and methods return string IPv6 addresses in uppercase. To change that to lowercase:</p>
<p>NOTE: the AUGUST 2010 RFC5952 states:</p>

<pre>    4.3. Lowercase
      The characters &quot;a&quot;, &quot;b&quot;, &quot;c&quot;, &quot;d&quot;, &quot;e&quot;, and &quot;f&quot; in an IPv6
      address MUST be represented in lowercase.
</pre>
<p>It is recommended that all NEW applications using NetAddr::IP::Lite be invoked as shown on the next line.</p>

<pre>  use NetAddr::IP::Lite qw(:lower);
</pre>
<p>* To ensure the current IPv6 string case behavior even if the default changes:</p>

<pre>  use NetAddr::IP::Lite qw(:upper);
</pre>
<p>The internal representation of all IP objects is in 128 bit IPv6 notation. IPv4 and IPv6 objects may be freely mixed.</p>
<p>The supported operations are described below:</p> <h3>Overloaded Operators</h3>
<dl> 
<dt><b>Assignment (</b><b>&quot;=&quot;</b><b>)</b></dt> 
<dd>Has been optimized to copy one NetAddr::IP::Lite object to another very quickly.</dd> 
<dt><b>&quot;-&gt;copy()&quot;</b><b></b></dt> 
<dd>The <b>assignment (</b><b>&quot;=&quot;</b><b>)</b> operation is only put in to operation when the copied object is further mutated by another overloaded operation. See overload <b>SPECIAL SYMBOLS FOR &quot;use overload&quot;</b> for details. <p><b>&quot;-&gt;copy()&quot;</b><b></b> actually creates a new object when called.</p> </dd> 
<dt><b>Stringification</b></dt> 
<dd>An object can be used just as a string. For instance, the following code  <pre>        my $ip = new NetAddr::IP::Lite '192.168.1.123';
        print &quot;$ip\n&quot;;
    </pre> <p>Will print the string 192.168.1.123/32.</p>  <pre>        my $ip = new6 NetAddr::IP::Lite '192.168.1.123';
        print &quot;$ip\n&quot;;
    </pre> <p>Will print the string 0:0:0:0:0:0:C0A8:17B/128</p> </dd> 
<dt><b>Equality</b></dt> 
<dd>You can test for equality with either &quot;eq&quot;, &quot;ne&quot;, &quot;==&quot; or &quot;!=&quot;. &quot;eq&quot;, &quot;ne&quot; allows the comparison with arbitrary strings as well as NetAddr::IP::Lite objects. The following example:  <pre>    if (NetAddr::IP::Lite-&gt;new('127.0.0.1','255.0.0.0') eq '127.0.0.1/8')
       { print &quot;Yes\n&quot;; }
    </pre> <p>Will print out &quot;Yes&quot;.</p> <p>Comparison with &quot;==&quot; and &quot;!=&quot; requires both operands to be NetAddr::IP::Lite objects.</p> </dd> 
<dt><b>Comparison via &gt;, &lt;, &gt;=, &lt;=, &lt;=&gt; and </b><b>&quot;cmp&quot;</b></dt> 
<dd>Internally, all network objects are represented in 128 bit format. The numeric representation of the network is compared through the corresponding operation. Comparisons are tried first on the address portion of the object and if that is equal then the NUMERIC cidr portion of the masks are compared. This leads to the counterintuitive result that  <pre>        /24 &gt; /16
    </pre> <p>Comparison should not be done on netaddr objects with different CIDR as this may produce indeterminate - unexpected results, rather the determination of which netblock is larger or smaller should be done by comparing</p>  <pre>        $ip1-&gt;masklen &lt;=&gt; $ip2-&gt;masklen
    </pre> </dd> 
<dt><b>Addition of a constant (</b><b>&quot;+&quot;</b><b>)</b></dt> 
<dd>Add a 32 bit signed constant to the address part of a NetAddr object. This operation changes the address part to point so many hosts above the current objects start address. For instance, this code:  <pre>    print NetAddr::IP::Lite-&gt;new('127.0.0.1/8') + 5;
    </pre> <p>will output 127.0.0.6/8. The address will wrap around at the broadcast back to the network address. This code:</p>  <pre>    print NetAddr::IP::Lite-&gt;new('10.0.0.1/24') + 255;
    </pre> <p>outputs 10.0.0.0/24.</p> <p>Returns the the unchanged object when the constant is missing or out of range.</p>  <pre>    2147483647 &lt;= constant &gt;= -2147483648
    </pre> </dd> 
<dt><b>Subtraction of a constant (</b><b>&quot;-&quot;</b><b>)</b></dt> 
<dd>The complement of the addition of a constant.</dd> 
<dt><b>Difference (</b><b>&quot;-&quot;</b><b>)</b></dt> 
<dd>Returns the difference between the address parts of two NetAddr::IP::Lite objects address parts as a 32 bit signed number. <p>Returns <b>undef</b> if the difference is out of range.</p> </dd> 
<dt><b>Auto-increment</b></dt> 
<dd>Auto-incrementing a NetAddr::IP::Lite object causes the address part to be adjusted to the next host address within the subnet. It will wrap at the broadcast address and start again from the network address.</dd> 
<dt><b>Auto-decrement</b></dt> 
<dd>Auto-decrementing a NetAddr::IP::Lite object performs exactly the opposite of auto-incrementing it, as you would expect.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;-&gt;new([$addr, [ $mask|IPv6 ]])&quot;</dt> 
 
<dt>&quot;-&gt;new6([$addr, [ $mask]])&quot;</dt> 
 
<dt>&quot;-&gt;new6FFFF([$addr, [ $mask]])&quot;</dt> 
 
<dt>&quot;-&gt;new_no([$addr, [ $mask]])&quot;</dt> 
 
<dt>&quot;-&gt;new_from_aton($netaddr)&quot;</dt> 
 
<dt>new_cis and new_cis6 are DEPRECATED</dt> 
 
<dt>&quot;-&gt;new_cis(&quot;$addr $mask)&quot;</dt> 
 
<dt>&quot;-&gt;new_cis6(&quot;$addr $mask)&quot;</dt> 
<dd>The first three methods create a new address with the supplied address in $addr and an optional netmask $mask, which can be omitted to get a /32 or /128 netmask for IPv4 / IPv6 addresses respectively. <p>new6FFFF specifically returns an IPv4 address in IPv6 format according to RFC4291</p>  <pre>  new6               ::xxxx:xxxx
  new6FFFF      ::FFFF:xxxx:xxxx
    </pre> <p>The third method &quot;new_no&quot; is exclusively for IPv4 addresses and filters improperly formatted dot quad strings for leading 0's that would normally be interpreted as octal format by NetAddr per the specifications for inet_aton.</p> <p><b>new_from_aton</b> takes a packed IPv4 address and assumes a /32 mask. This function replaces the DEPRECATED :aton functionality which is fundamentally broken.</p> <p>The last two methods <b>new_cis</b> and <b>new_cis6</b> differ from <b>new</b> and <b>new6</b> only in that they except the common Cisco address notation for address/mask pairs with a <b>space</b> as a separator instead of a slash (/)</p> <p>These methods are DEPRECATED because the functionality is now included in the other &quot;new&quot; methods</p>  <pre>  i.e.  -&gt;new_cis('1.2.3.0 24')
        or
        -&gt;new_cis6('::1.2.3.0 120')
    </pre> <p>&quot;-&gt;new6&quot; and &quot;-&gt;new_cis6&quot; mark the address as being in ipV6 address space even if the format would suggest otherwise.</p>  <pre>  i.e.  -&gt;new6('1.2.3.4') will result in ::102:304
  addresses submitted to -&gt;new in ipV6 notation will
  remain in that notation permanently. i.e.
        -&gt;new('::1.2.3.4') will result in ::102:304
  whereas new('1.2.3.4') would print out as 1.2.3.4
  See &quot;STRINGIFICATION&quot; below.
    </pre> <p>$addr can be almost anything that can be resolved to an IP address in all the notations I have seen over time. It can optionally contain the mask in CIDR notation. If the OPTIONAL perl module Socket6 is available in the local library it will autoload and ipV6 host6 names will be resolved as well as ipV4 hostnames.</p> <p><b>prefix</b> notation is understood, with the limitation that the range specified by the prefix must match with a valid subnet.</p> <p>Addresses in the same format returned by &quot;inet_aton&quot; or &quot;gethostbyname&quot; can also be understood, although no mask can be specified for them. The default is to not attempt to recognize this format, as it seems to be seldom used.</p> <p>###### DEPRECATED, will be remove in version 5 ############ To accept addresses in that format, invoke the module as in</p>  <pre>  use NetAddr::IP::Lite ':aton'
    </pre> <p>###### USE new_from_aton instead ##########################</p> <p>If called with no arguments, 'default' is assumed.</p> <p>If called with an empty string as the argument, returns 'undef'</p> <p>$addr can be any of the following and possibly more...</p>  <pre>  n.n
  n.n/mm
  n.n mm
  n.n.n
  n.n.n/mm
  n.n.n mm
  n.n.n.n
  n.n.n.n/mm            32 bit cidr notation
  n.n.n.n mm
  n.n.n.n/m.m.m.m
  n.n.n.n m.m.m.m
  loopback, localhost, broadcast, any, default
  x.x.x.x/host
  0xABCDEF, 0b111111000101011110, (or a bcd number)
  a netaddr as returned by 'inet_aton'
    </pre> <p>Any RFC1884 notation</p>  <pre>  ::n.n.n.n
  ::n.n.n.n/mmm         128 bit cidr notation
  ::n.n.n.n/::m.m.m.m
  ::x:x
  ::x:x/mmm
  x:x:x:x:x:x:x:x
  x:x:x:x:x:x:x:x/mmm
  x:x:x:x:x:x:x:x/m:m:m:m:m:m:m:m any RFC1884 notation
  loopback, localhost, unspecified, any, default
  ::x:x/host
  0xABCDEF, 0b111111000101011110 within the limits
  of perl's number resolution
  123456789012  a 'big' bcd number (bigger than perl likes)
  and Math::BigInt
    </pre> <p>A Fully Qualified Domain Name which returns an ipV4 address or an ipV6 address, embodied in that order. This previously undocumented feature may be disabled with:</p>  <pre>        use NetAddr::IP::Lite ':nofqdn';
    </pre> <p>If called with no arguments, 'default' is assumed.</p> <p>If called with and empty string as the argument, 'undef' is returned;</p> </dd> 
<dt>&quot;-&gt;broadcast()&quot;</dt> 
<dd>Returns a new object referring to the broadcast address of a given subnet. The broadcast address has all ones in all the bit positions where the netmask has zero bits. This is normally used to address all the hosts in a given subnet.</dd> 
<dt>&quot;-&gt;network()&quot;</dt> 
<dd>Returns a new object referring to the network address of a given subnet. A network address has all zero bits where the bits of the netmask are zero. Normally this is used to refer to a subnet.</dd> 
<dt>&quot;-&gt;addr()&quot;</dt> 
<dd>Returns a scalar with the address part of the object as an IPv4 or IPv6 text string as appropriate. This is useful for printing or for passing the address part of the NetAddr::IP::Lite object to other components that expect an IP address. If the object is an ipV6 address or was created using -&gt;new6($ip) it will be reported in ipV6 hex format otherwise it will be reported in dot quad format only if it resides in ipV4 address space.</dd> 
<dt>&quot;-&gt;mask()&quot;</dt> 
<dd>Returns a scalar with the mask as an IPv4 or IPv6 text string as described above.</dd> 
<dt>&quot;-&gt;masklen()&quot;</dt> 
<dd>Returns a scalar the number of one bits in the mask.</dd> 
<dt>&quot;-&gt;bits()&quot;</dt> 
<dd>Returns the width of the address in bits. Normally 32 for v4 and 128 for v6.</dd> 
<dt>&quot;-&gt;version()&quot;</dt> 
<dd>Returns the version of the address or subnet. Currently this can be either 4 or 6.</dd> 
<dt>&quot;-&gt;cidr()&quot;</dt> 
<dd>Returns a scalar with the address and mask in CIDR notation. A NetAddr::IP::Lite object <i>stringifies</i> to the result of this function. (see comments about -&gt;<b>new6()</b> and -&gt;<b>addr()</b> for output formats)</dd> 
<dt>&quot;-&gt;aton()&quot;</dt> 
<dd>Returns the address part of the NetAddr::IP::Lite object in the same format as the inet_aton() or &quot;ipv6_aton&quot; function respectively. If the object was created using -&gt;new6($ip), the address returned will always be in ipV6 format, even for addresses in ipV4 address space.</dd> 
<dt>&quot;-&gt;range()&quot;</dt> 
<dd>Returns a scalar with the base address and the broadcast address separated by a dash and spaces. This is called range notation.</dd> 
<dt>&quot;-&gt;numeric()&quot;</dt> 
<dd>When called in a scalar context, will return a numeric representation of the address part of the IP address. When called in an array context, it returns a list of two elements. The first element is as described, the second element is the numeric representation of the netmask. <p>This method is essential for serializing the representation of a subnet.</p> </dd> 
<dt>&quot;-&gt;bigint()&quot;</dt> 
<dd>When called in a scalar context, will return a Math::BigInt representation of the address part of the IP address. When called in an array contest, it returns a list of two elements. The first element is as described, the second element is the Math::BigInt representation of the netmask.</dd> 
<dt>&quot;$me-&gt;contains($other)&quot;</dt> 
<dd>Returns true when $me completely contains $other. False is returned otherwise and &quot;undef&quot; is returned if $me and $other are not both &quot;NetAddr::IP::Lite&quot; objects.</dd> 
<dt>&quot;$me-&gt;within($other)&quot;</dt> 
<dd>The complement of &quot;-&gt;contains()&quot;. Returns true when $me is completely contained within $other, undef if $me and $other are not both &quot;NetAddr::IP::Lite&quot; objects.</dd> 
<dt>C-&gt;<b>is_rfc1918()</b>&gt;</dt> 
<dd>Returns true when $me is an RFC 1918 address.  <pre>     10.0.0.0        -   10.255.255.255  (10/8 prefix)
     172.16.0.0      -   172.31.255.255  (172.16/12 prefix)
     192.168.0.0     -   192.168.255.255 (192.168/16 prefix)
    </pre> </dd> 
<dt>&quot;-&gt;is_local()&quot;</dt> 
<dd>Returns true when $me is a local network address.  <pre>        i.e.    ipV4    127.0.0.0 - 127.255.255.255
  or            ipV6    === ::1
    </pre> </dd> 
<dt>&quot;-&gt;first()&quot;</dt> 
<dd>Returns a new object representing the first usable IP address within the subnet (ie, the first host address).</dd> 
<dt>&quot;-&gt;last()&quot;</dt> 
<dd>Returns a new object representing the last usable IP address within the subnet (ie, one less than the broadcast address).</dd> 
<dt>&quot;-&gt;nth($index)&quot;</dt> 
<dd>Returns a new object representing the <i>n</i>-th usable IP address within the subnet (ie, the <i>n</i>-th host address). If no address is available (for example, when the network is too small for $index hosts), &quot;undef&quot; is returned. <p>Version 4.00 of NetAddr::IP and version 1.00 of NetAddr::IP::Lite implements &quot;-&gt;nth($index)&quot; and &quot;-&gt;num()&quot; exactly as the documentation states. Previous versions behaved slightly differently and not in a consistent manner.</p> <p>To use the old behavior for &quot;-&gt;nth($index)&quot; and &quot;-&gt;num()&quot;:</p>  <pre>  use NetAddr::IP::Lite qw(:old_nth);
  old behavior:
  NetAddr::IP-&gt;new('10/32')-&gt;nth(0) == undef
  NetAddr::IP-&gt;new('10/32')-&gt;nth(1) == undef
  NetAddr::IP-&gt;new('10/31')-&gt;nth(0) == undef
  NetAddr::IP-&gt;new('10/31')-&gt;nth(1) == 10.0.0.1/31
  NetAddr::IP-&gt;new('10/30')-&gt;nth(0) == undef
  NetAddr::IP-&gt;new('10/30')-&gt;nth(1) == 10.0.0.1/30
  NetAddr::IP-&gt;new('10/30')-&gt;nth(2) == 10.0.0.2/30
  NetAddr::IP-&gt;new('10/30')-&gt;nth(3) == 10.0.0.3/30
    </pre> <p>Note that in each case, the broadcast address is represented in the output set and that the 'zero'th index is alway undef except for a point-to-point /31 or /127 network where there are exactly two addresses in the network.</p>  <pre>  new behavior:
  NetAddr::IP-&gt;new('10/32')-&gt;nth(0)  == 10.0.0.0/32
  NetAddr::IP-&gt;new('10.1/32'-&gt;nth(0) == 10.0.0.1/32
  NetAddr::IP-&gt;new('10/31')-&gt;nth(0)  == 10.0.0.0/32
  NetAddr::IP-&gt;new('10/31')-&gt;nth(1)  == 10.0.0.1/32
  NetAddr::IP-&gt;new('10/30')-&gt;nth(0) == 10.0.0.1/30
  NetAddr::IP-&gt;new('10/30')-&gt;nth(1) == 10.0.0.2/30
  NetAddr::IP-&gt;new('10/30')-&gt;nth(2) == undef
    </pre> <p>Note that a /32 net always has 1 usable address while a /31 has exactly two usable addresses for point-to-point addressing. The first index (0) returns the address immediately following the network address except for a /31 or /127 when it return the network address.</p> </dd> 
<dt>&quot;-&gt;num()&quot;</dt> 
<dd>As of version 4.42 of NetAddr::IP and version 1.27 of NetAddr::IP::Lite a /31 and /127 with return a net <b>num</b> value of 2 instead of 0 (zero) for point-to-point networks. <p>Version 4.00 of NetAddr::IP and version 1.00 of NetAddr::IP::Lite return the number of usable IP addresses within the subnet, not counting the broadcast or network address.</p> <p>Previous versions worked only for ipV4 addresses, returned a maximum span of 2**32 and returned the number of IP addresses not counting the broadcast address. 	(one greater than the new behavior)</p> <p>To use the old behavior for &quot;-&gt;nth($index)&quot; and &quot;-&gt;num()&quot;:</p>  <pre>  use NetAddr::IP::Lite qw(:old_nth);
    </pre> <p>WARNING:</p> <p>NetAddr::IP will calculate and return a numeric string for network ranges as large as 2**128. These values are TEXT strings and perl can treat them as integers for numeric calculations.</p> <p>Perl on 32 bit platforms only handles integer numbers up to 2**32 and on 64 bit platforms to 2**64.</p> <p>If you wish to manipulate numeric strings returned by NetAddr::IP that are larger than 2**32 or 2**64, respectively, you must load additional modules such as Math::BigInt, bignum or some similar package to do the integer math.</p> </dd>
</dl> <h2>EXPORT_OK</h2>
<pre>        Zeros
        Ones
        V4mask
        V4net
        :aton           DEPRECATED
        :old_nth
        :upper
        :lower
        :nofqdn
</pre> <h2>AUTHORS</h2>
<p>Luis E. Muñoz &lt;luismunoz@cpan.org&gt;, Michael Robinton &lt;michael@bizsystems.com&gt;</p> <h2>WARRANTY</h2>
<p>This software comes with the same warranty as perl itself (ie, none), so by using it you accept any and all the liability.</p> <h2>COPYRIGHT</h2>
<pre> This software is (c) Luis E. Muñoz, 1999 - 2005
 and (c) Michael Robinton, 2006 - 2014.
</pre>
<p>All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either:</p>

<pre>  a) the GNU General Public License as published by the Free
  Software Foundation; either version 2, or (at your option) any
  later version, or
  b) the &quot;Artistic License&quot; which comes with this distribution.
</pre>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See either the GNU General Public License or the Artistic License for more details.</p>
<p>You should have received a copy of the Artistic License with this distribution, in the file named &quot;Artistic&quot;. If not, I'll be glad to provide one.</p>
<p>You should also have received a copy of the GNU General Public License along with this program in the file named &quot;Copying&quot;. If not, write to the</p>

<pre>        Free Software Foundation, Inc.,
        51 Franklin Street, Fifth Floor
        Boston, MA 02110-1301 USA
</pre>
<p>or visit their web page on the internet at:</p>

<pre>        http://www.gnu.org/copyleft/gpl.html.
</pre> <h2>SEE ALSO</h2>
<p><b>NetAddr::IP</b>(3), <b>NetAddr::IP::Util</b>(3), <b>NetAddr::IP::InetBase</b>(3)</p>
