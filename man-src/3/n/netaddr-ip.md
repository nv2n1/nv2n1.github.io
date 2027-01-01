---
title: "NetAddr::IP(3)"
name: "netaddr-ip"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netaddr-ip/"
description: "NetAddr::IP – Manages IPv4 and IPv6 addresses and subnets"
---

<p>NetAddr::IP – Manages IPv4 and IPv6 addresses and subnets</p> <h2>SYNOPSIS</h2>
<pre><code>  use NetAddr::IP qw(
        Compact
        Coalesce
        Zeros
        Ones
        V4mask
        V4net
        netlimit
        :aton           DEPRECATED
        :lower
        :upper
        :old_storable
        :old_nth
        :rfc3021
        :nofqdn
  );
  NOTE: NetAddr::IP::Util has a full complement of network address
        utilities to convert back and forth between binary and text.
        inet_aton, inet_ntoa, ipv6_aton, ipv6_ntoa 
        ipv6_n2x, ipv6_n2d inet_any2d, inet_n2dx, 
        inet_n2ad, inetanyto6, ipv6to4</code></pre><p>See NetAddr::IP::Util</p><pre><code>  my $ip = new NetAddr::IP '127.0.0.1';
         or if you prefer
  my $ip = NetAddr::IP-&gt;new('127.0.0.1);
        or from a packed IPv4 address
  my $ip = new_from_aton NetAddr::IP (inet_aton('127.0.0.1'));
        or from an octal filtered IPv4 address
  my $ip = new_no NetAddr::IP '127.012.0.0';
  print "The address is ", $ip-&gt;addr, " with mask ", $ip-&gt;mask, "\n" ;
  if ($ip-&gt;within(new NetAddr::IP "127.0.0.0", "255.0.0.0")) {
      print "Is a loopback address\n";
  }
                                # This prints 127.0.0.1/32
  print "You can also say $ip...\n";</code></pre><p>* The following four functions return ipV6 representations of:</p><pre><code>  ::                                       = Zeros();
  FFFF:FFFF:FFFF:FFFF:FFFF:FFFF:FFFF:FFFF  = Ones();
  FFFF:FFFF:FFFF:FFFF:FFFF:FFFF::          = V4mask();
  ::FFFF:FFFF                              = V4net();
  Will also return an ipV4 or ipV6 representation of a
  resolvable Fully Qualified Domanin Name (FQDN).</code></pre><p>###### DEPRECATED, will be remove in version 5 ############</p><pre><code>  * To accept addresses in the format as returned by
  inet_aton, invoke the module as:
  use NetAddr::IP qw(:aton);</code></pre><p>###### USE new_from_aton instead ##########################</p><p>* To enable usage of legacy data files containing NetAddr::IP objects stored using the Storable module.</p><pre><code>  use NetAddr::IP qw(:old_storable);</code></pre><p>* To compact many smaller subnets (see: "$me-&gt;compact($addr1,$addr2,...)"</p><pre><code>  @compacted_object_list = Compact(@object_list)</code></pre><p>* Return a reference to list of "NetAddr::IP" subnets of $masklen mask length, when $number or more addresses from @list_of_subnets are found to be contained in said subnet.</p><pre><code>  $arrayref = Coalesce($masklen, $number, @list_of_subnets)</code></pre><p>* By default NetAddr::IP functions and methods return string IPv6 addresses in uppercase. To change that to lowercase:</p><p>NOTE: the AUGUST 2010 RFC5952 states:</p><pre><code>    4.3. Lowercase
      The characters "a", "b", "c", "d", "e", and "f" in an IPv6
      address MUST be represented in lowercase.</code></pre><p>It is recommended that all NEW applications using NetAddr::IP be invoked as shown on the next line.</p><pre><code>  use NetAddr::IP qw(:lower);</code></pre><p>* To ensure the current IPv6 string case behavior even if the default changes:</p><pre><code>  use NetAddr::IP qw(:upper);</code></pre><p>* To set a limit on the size of nets processed or returned by NetAddr::IP.</p><p>Set the maximum number of nets beyond which NetAddr::IP will return an error as a power of 2 (default 16 or 65536 nets). Each 2**16 consumes approximately 4 megs of memory. A 2**20 consumes 64 megs of memory, A 2**24 consumes 1 gigabyte of memory.</p><pre><code>  use NetAddr::IP qw(netlimit);
  netlimit 20;</code></pre><p>The maximum netlimit allowed is 2**24. Attempts to set limits below the default of 16 or above the maximum of 24 are ignored.</p><p>Returns true on success, otherwise "undef".</p><h2>INSTALLATION</h2>
<p>Un-tar the distribution in an appropriate directory and type:</p>

<pre>        perl Makefile.PL
        make
        make test
        make install
</pre>
<p><b>NetAddr::IP</b> depends on <b>NetAddr::IP::Util</b> which installs by default with its primary functions compiled using Perl's XS extensions to build a C library. If you do not have a C compiler available or would like the slower Pure Perl version for some other reason, then type:</p>

<pre>        perl Makefile.PL -noxs
        make
        make test
        make install
</pre> <h2>DESCRIPTION</h2>
<p>This module provides an object-oriented abstraction on top of IP addresses or IP subnets that allows for easy manipulations. Version 4.xx of NetAddr::IP will work with older versions of Perl and is compatible with Math::BigInt.</p>
<p>The internal representation of all IP objects is in 128 bit IPv6 notation. IPv4 and IPv6 objects may be freely mixed.</p> <h3>Overloaded Operators</h3>
<p>Many operators have been overloaded, as described below:</p>
<dl> 
<dt><b>Assignment (</b><b>&quot;=&quot;</b><b>)</b></dt> 
<dd>Has been optimized to copy one NetAddr::IP object to another very quickly.</dd> 
<dt><b>&quot;-&gt;copy()&quot;</b><b></b></dt> 
<dd>The <b>assignment (</b><b>&quot;=&quot;</b><b>)</b> operation is only put in to operation when the copied object is further mutated by another overloaded operation. See overload <b>SPECIAL SYMBOLS FOR &quot;use overload&quot;</b> for details. <p><b>&quot;-&gt;copy()&quot;</b><b></b> actually creates a new object when called.</p> </dd> 
<dt><b>Stringification</b></dt> 
<dd>An object can be used just as a string. For instance, the following code  <pre>        my $ip = new NetAddr::IP '192.168.1.123';
        print &quot;$ip\n&quot;;
    </pre> <p>Will print the string 192.168.1.123/32.</p> </dd> 
<dt><b>Equality</b></dt> 
<dd>You can test for equality with either &quot;eq&quot; or &quot;==&quot;. &quot;eq&quot; allows comparison with arbitrary strings as well as NetAddr::IP objects. The following example:  <pre>    if (NetAddr::IP-&gt;new('127.0.0.1','255.0.0.0') eq '127.0.0.1/8')
       { print &quot;Yes\n&quot;; }
    </pre> <p>will print out &quot;Yes&quot;.</p> <p>Comparison with &quot;==&quot; requires both operands to be NetAddr::IP objects.</p> <p>In both cases, a true value is returned if the CIDR representation of the operands is equal.</p> </dd> 
<dt><b>Comparison via &gt;, &lt;, &gt;=, &lt;=, &lt;=&gt; and </b><b>&quot;cmp&quot;</b></dt> 
<dd>Internally, all network objects are represented in 128 bit format. The numeric representation of the network is compared through the corresponding operation. Comparisons are tried first on the address portion of the object and if that is equal then the NUMERIC cidr portion of the masks are compared. This leads to the counterintuitive result that  <pre>        /24 &gt; /16
    </pre> <p>Comparison should not be done on netaddr objects with different CIDR as this may produce indeterminate - unexpected results, rather the determination of which netblock is larger or smaller should be done by comparing</p>  <pre>        $ip1-&gt;masklen &lt;=&gt; $ip2-&gt;masklen
    </pre> </dd> 
<dt><b>Addition of a constant (</b><b>&quot;+&quot;</b><b>)</b></dt> 
<dd>Add a 32 bit signed constant to the address part of a NetAddr object. This operation changes the address part to point so many hosts above the current objects start address. For instance, this code:  <pre>    print NetAddr::IP-&gt;new('127.0.0.1/8') + 5;
    </pre> <p>will output 127.0.0.6/8. The address will wrap around at the broadcast back to the network address. This code:</p>  <pre>    print NetAddr::IP-&gt;new('10.0.0.1/24') + 255;
    outputs 10.0.0.0/24.
    </pre> <p>Returns the the unchanged object when the constant is missing or out of range.</p>  <pre>    2147483647 &lt;= constant &gt;= -2147483648
    </pre> </dd> 
<dt><b>Subtraction of a constant (</b><b>&quot;-&quot;</b><b>)</b></dt> 
<dd>The complement of the addition of a constant.</dd> 
<dt><b>Difference (</b><b>&quot;-&quot;</b><b>)</b></dt> 
<dd>Returns the difference between the address parts of two NetAddr::IP objects address parts as a 32 bit signed number. <p>Returns <b>undef</b> if the difference is out of range.</p> <p>(See range restrictions on Addition above)</p> </dd> 
<dt><b>Auto-increment</b></dt> 
<dd>Auto-incrementing a NetAddr::IP object causes the address part to be adjusted to the next host address within the subnet. It will wrap at the broadcast address and start again from the network address.</dd> 
<dt><b>Auto-decrement</b></dt> 
<dd>Auto-decrementing a NetAddr::IP object performs exactly the opposite of auto-incrementing it, as you would expect.</dd>
</dl> <h3>Serializing and Deserializing</h3>
<p>This module defines hooks to collaborate with Storable for serializing &quot;NetAddr::IP&quot; objects, through compact and human readable strings. You can revert to the old format by invoking this module as</p>

<pre>  use NetAddr::IP ':old_storable';
</pre>
<p>You must do this if you have legacy data files containing NetAddr::IP objects stored using the Storable module.</p> <h3>Methods</h3>
<dl> 
<dt>&quot;-&gt;new([$addr, [ $mask|IPv6 ]])&quot;</dt> 
 
<dt>&quot;-&gt;new6([$addr, [ $mask]])&quot;</dt> 
 
<dt>&quot;-&gt;new_no([$addr, [ $mask]])&quot;</dt> 
 
<dt>&quot;-&gt;new_from_aton($netaddr)&quot;</dt> 
 
<dt>new_cis and new_cis6 are DEPRECATED</dt> 
 
<dt>&quot;-&gt;new_cis(&quot;$addr $mask)&quot;</dt> 
 
<dt>&quot;-&gt;new_cis6(&quot;$addr $mask)&quot;</dt> 
<dd>The first two methods create a new address with the supplied address in $addr and an optional netmask $mask, which can be omitted to get a /32 or /128 netmask for IPv4 / IPv6 addresses respectively. <p>The third method &quot;new_no&quot; is exclusively for IPv4 addresses and filters improperly formatted dot quad strings for leading 0's that would normally be interpreted as octal format by NetAddr per the specifications for inet_aton.</p> <p><b>new_from_aton</b> takes a packed IPv4 address and assumes a /32 mask. This function replaces the DEPRECATED :aton functionality which is fundamentally broken.</p> <p>The last two methods <b>new_cis</b> and <b>new_cis6</b> differ from <b>new</b> and <b>new6</b> only in that they except the common Cisco address notation for address/mask pairs with a <b>space</b> as a separator instead of a slash (/)</p> <p>These methods are DEPRECATED because the functionality is now included in the other &quot;new&quot; methods</p>  <pre>  i.e.  -&gt;new_cis('1.2.3.0 24')
        or
        -&gt;new_cis6('::1.2.3.0 120')
    </pre> <p>&quot;-&gt;new6&quot; and &quot;-&gt;new_cis6&quot; mark the address as being in ipV6 address space even if the format would suggest otherwise.</p>  <pre>  i.e.  -&gt;new6('1.2.3.4') will result in ::102:304
  addresses submitted to -&gt;new in ipV6 notation will
  remain in that notation permanently. i.e.
        -&gt;new('::1.2.3.4') will result in ::102:304
  whereas new('1.2.3.4') would print out as 1.2.3.4
  See &quot;STRINGIFICATION&quot; below.
    </pre> <p>$addr can be almost anything that can be resolved to an IP address in all the notations I have seen over time. It can optionally contain the mask in CIDR notation.</p> <p><b>prefix</b> notation is understood, with the limitation that the range specified by the prefix must match with a valid subnet.</p> <p>Addresses in the same format returned by &quot;inet_aton&quot; or &quot;gethostbyname&quot; can also be understood, although no mask can be specified for them. The default is to not attempt to recognize this format, as it seems to be seldom used.</p> <p>To accept addresses in that format, invoke the module as in</p>  <pre>  use NetAddr::IP ':aton'
    </pre> <p>If called with no arguments, 'default' is assumed.</p> <p>If called with an empty string as the argument, returns 'undef'</p> <p>$addr can be any of the following and possibly more...</p>  <pre>  n.n
  n.n/mm
  n.n.n
  n.n.n/mm
  n.n.n.n
  n.n.n.n/mm            32 bit cidr notation
  n.n.n.n/m.m.m.m
  loopback, localhost, broadcast, any, default
  x.x.x.x/host
  0xABCDEF, 0b111111000101011110, (a bcd number)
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
    </pre> <p>If called with no arguments, 'default' is assumed.</p> <p>If called with an empty string as the argument, returns 'undef'</p> </dd> 
<dt>&quot;-&gt;broadcast()&quot;</dt> 
<dd>Returns a new object referring to the broadcast address of a given subnet. The broadcast address has all ones in all the bit positions where the netmask has zero bits. This is normally used to address all the hosts in a given subnet.</dd> 
<dt>&quot;-&gt;network()&quot;</dt> 
<dd>Returns a new object referring to the network address of a given subnet. A network address has all zero bits where the bits of the netmask are zero. Normally this is used to refer to a subnet.</dd> 
<dt>&quot;-&gt;addr()&quot;</dt> 
<dd>Returns a scalar with the address part of the object as an IPv4 or IPv6 text string as appropriate. This is useful for printing or for passing the address part of the NetAddr::IP object to other components that expect an IP address. If the object is an ipV6 address or was created using -&gt;new6($ip) it will be reported in ipV6 hex format otherwise it will be reported in dot quad format only if it resides in ipV4 address space.</dd> 
<dt>&quot;-&gt;mask()&quot;</dt> 
<dd>Returns a scalar with the mask as an IPv4 or IPv6 text string as described above.</dd> 
<dt>&quot;-&gt;masklen()&quot;</dt> 
<dd>Returns a scalar the number of one bits in the mask.</dd> 
<dt>&quot;-&gt;bits()&quot;</dt> 
<dd>Returns the width of the address in bits. Normally 32 for v4 and 128 for v6.</dd> 
<dt>&quot;-&gt;version()&quot;</dt> 
<dd>Returns the version of the address or subnet. Currently this can be either 4 or 6.</dd> 
<dt>&quot;-&gt;cidr()&quot;</dt> 
<dd>Returns a scalar with the address and mask in CIDR notation. A NetAddr::IP object <i>stringifies</i> to the result of this function. (see comments about -&gt;<b>new6()</b> and -&gt;<b>addr()</b> for output formats)</dd> 
<dt>&quot;-&gt;aton()&quot;</dt> 
<dd>Returns the address part of the NetAddr::IP object in the same format as the inet_aton() or &quot;ipv6_aton&quot; function respectively. If the object was created using -&gt;new6($ip), the address returned will always be in ipV6 format, even for addresses in ipV4 address space.</dd> 
<dt>&quot;-&gt;range()&quot;</dt> 
<dd>Returns a scalar with the base address and the broadcast address separated by a dash and spaces. This is called range notation.</dd> 
<dt>&quot;-&gt;prefix()&quot;</dt> 
<dd>Returns a scalar with the address and mask in ipV4 prefix representation. This is useful for some programs, which expect its input to be in this format. This method will include the broadcast address in the encoding.</dd> 
<dt>&quot;-&gt;nprefix()&quot;</dt> 
<dd>Just as &quot;-&gt;prefix()&quot;, but does not include the broadcast address.</dd> 
<dt>&quot;-&gt;numeric()&quot;</dt> 
<dd>When called in a scalar context, will return a numeric representation of the address part of the IP address. When called in an array contest, it returns a list of two elements. The first element is as described, the second element is the numeric representation of the netmask. <p>This method is essential for serializing the representation of a subnet.</p> </dd> 
<dt>&quot;-&gt;bigint()&quot;</dt> 
<dd>When called in scalar context, will return a Math::BigInt representation of the address part of the IP address. When called in an array context, it returns a list of two elements, The first element is as described, the second element is the Math::BigInt representation of the netmask.</dd> 
<dt>&quot;-&gt;wildcard()&quot;</dt> 
<dd>When called in a scalar context, returns the wildcard bits corresponding to the mask, in dotted-quad or ipV6 format as applicable. <p>When called in an array context, returns a two-element array. The first element, is the address part. The second element, is the wildcard translation of the mask.</p> </dd> 
<dt>&quot;-&gt;short()&quot;</dt> 
<dd>Returns the address part in a short or compact notation.  <pre>  (ie, 127.0.0.1 becomes 127.1).
    </pre> <p>Works with both, V4 and V6.</p> </dd> 
<dt>&quot;-&gt;canon()&quot;</dt> 
<dd>Returns the address part in canonical notation as a string. For ipV4, this is dotted quad, and is the same as the return value from &quot;-&gt;<b>addr()</b>&quot;. For ipV6 it is as per RFC5952, and is the same as the LOWER CASE value returned by &quot;-&gt;<b>short()</b>&quot;.</dd> 
<dt>&quot;-&gt;full()&quot;</dt> 
<dd>Returns the address part in FULL notation for ipV4 and ipV6 respectively.  <pre>  i.e. for ipV4
    0000:0000:0000:0000:0000:0000:127.0.0.1
       for ipV6
    0000:0000:0000:0000:0000:0000:0000:0000
    </pre> <p>To force ipV4 addresses into full ipV6 format use:</p> </dd> 
<dt>&quot;-&gt;full6()&quot;</dt> 
<dd>Returns the address part in FULL ipV6 notation</dd> 
<dt>&quot;-&gt;full6m()&quot;</dt> 
<dd>Returns the mask part in FULL ipV6 notation</dd> 
<dt>&quot;$me-&gt;contains($other)&quot;</dt> 
<dd>Returns true when $me completely contains $other. False is returned otherwise and &quot;undef&quot; is returned if $me and $other are not both &quot;NetAddr::IP&quot; objects.</dd> 
<dt>&quot;$me-&gt;within($other)&quot;</dt> 
<dd>The complement of &quot;-&gt;contains()&quot;. Returns true when $me is completely contained within $other. <p>Note that $me and $other must be &quot;NetAddr::IP&quot; objects.</p> </dd> 
<dt>C-&gt;<b>is_rfc1918()</b>&gt;</dt> 
<dd>Returns true when $me is an RFC 1918 address.  <pre>  10.0.0.0      -   10.255.255.255  (10/8 prefix)
  172.16.0.0    -   172.31.255.255  (172.16/12 prefix)
  192.168.0.0   -   192.168.255.255 (192.168/16 prefix)
    </pre> </dd> 
<dt>&quot;-&gt;is_local()&quot;</dt> 
<dd>Returns true when $me is a local network address.  <pre>        i.e.    ipV4    127.0.0.0 - 127.255.255.255
  or            ipV6    === ::1
    </pre> </dd> 
<dt>&quot;-&gt;splitref($bits,[optional $bits1,$bits2,...])&quot;</dt> 
<dd>Returns a reference to a list of objects, representing subnets of &quot;bits&quot; mask produced by splitting the original object, which is left unchanged. Note that $bits must be longer than the original mask in order for it to be splittable. <p>ERROR conditions:</p>  <pre>  -&gt;splitref will DIE with the message 'netlimit exceeded'
    if the number of return objects exceeds 'netlimit'.
    See function 'netlimit' above (default 2**16 or 65536 nets).
  -&gt;splitref returns undef when C&lt;bits&gt; or the (bits list)
    will not fit within the original object.
  -&gt;splitref returns undef if a supplied ipV4, ipV6, or NetAddr
    mask in inappropriately formatted,
    </pre> <p><b>bits</b> may be a CIDR mask, a dot quad or ipV6 string or a NetAddr::IP object. If &quot;bits&quot; is missing, the object is split for into all available addresses within the ipV4 or ipV6 object ( auto-mask of CIDR 32, 128 respectively ).</p> <p>With optional additional &quot;bits&quot; list, the original object is split into parts sized based on the list. NOTE: a short list will replicate the last item. If the last item is too large to for what remains of the object after splitting off the first parts of the list, a &quot;best fits&quot; list of remaining objects will be returned based on an increasing sort of the CIDR values of the &quot;bits&quot; list.</p>  <pre>  i.e.  my $ip = new NetAddr::IP('192.168.0.0/24');
        my $objptr = $ip-&gt;split(28, 29, 28, 29, 26);
   has split plan 28 29 28 29 26 26 26 28
   and returns this list of objects
        192.168.0.0/28
        192.168.0.16/29
        192.168.0.24/28
        192.168.0.40/29
        192.168.0.48/26
        192.168.0.112/26
        192.168.0.176/26
        192.168.0.240/28
    </pre> <p>NOTE: that /26 replicates twice beyond the original request and /28 fills the remaining return object requirement.</p> </dd> 
<dt>&quot;-&gt;rsplitref($bits,[optional $bits1,$bits2,...])&quot;</dt> 
<dd>&quot;-&gt;rsplitref&quot; is the same as &quot;-&gt;splitref&quot; above except that the split plan is applied to the original object in reverse order.  <pre>  i.e.  my $ip = new NetAddr::IP('192.168.0.0/24');
        my @objects = $ip-&gt;split(28, 29, 28, 29, 26);
   has split plan 28 26 26 26 29 28 29 28
   and returns this list of objects
        192.168.0.0/28
        192.168.0.16/26
        192.168.0.80/26
        192.168.0.144/26
        192.168.0.208/29
        192.168.0.216/28
        192.168.0.232/29
        192.168.0.240/28
    </pre> </dd> 
<dt>&quot;-&gt;split($bits,[optional $bits1,$bits2,...])&quot;</dt> 
<dd>Similar to &quot;-&gt;splitref&quot; above but returns the list rather than a list reference. You may not want to use this if a large number of objects is expected.</dd> 
<dt>&quot;-&gt;rsplit($bits,[optional $bits1,$bits2,...])&quot;</dt> 
<dd>Similar to &quot;-&gt;rsplitref&quot; above but returns the list rather than a list reference. You may not want to use this if a large number of objects is expected.</dd> 
<dt>&quot;-&gt;hostenum()&quot;</dt> 
<dd>Returns the list of hosts within a subnet. <p>ERROR conditions:</p>  <pre>  -&gt;hostenum will DIE with the message 'netlimit exceeded'
    if the number of return objects exceeds 'netlimit'.
    See function 'netlimit' above (default 2**16 or 65536 nets).
    </pre> </dd> 
<dt>&quot;-&gt;hostenumref()&quot;</dt> 
<dd>Faster version of &quot;-&gt;hostenum()&quot;, returning a reference to a list. <p>NOTE: hostenum and hostenumref report zero (0) useable hosts in a /31 network. This is the behavior expected prior to RFC 3021. To report 2 useable hosts for use in point-to-point networks, use <b>:rfc3021</b> tag.</p>  <pre>        use NetAddr::IP qw(:rfc3021);
    </pre> <p>This will cause hostenum and hostenumref to return two (2) useable hosts in a /31 network.</p> </dd> 
<dt>&quot;$me-&gt;compact($addr1, $addr2, ...)&quot;</dt> 
 
<dt>&quot;@compacted_object_list = Compact(@object_list)&quot;</dt> 
<dd>Given a list of objects (including $me), this method will compact all the addresses and subnets into the largest (ie, least specific) subnets possible that contain exactly all of the given objects. <p>Note that in versions prior to 3.02, if fed with the same IP subnets multiple times, these subnets would be returned. From 3.02 on, a more &quot;correct&quot; approach has been adopted and only one address would be returned.</p> <p>Note that $me and all $addr's must be &quot;NetAddr::IP&quot; objects.</p> </dd> 
<dt>&quot;$me-&gt;compactref(\@list)&quot;</dt> 
 
<dt>&quot;$compacted_object_list = Compact(\@list)&quot;</dt> 
<dd>As usual, a faster version of &quot;-&gt;compact()&quot; that returns a reference to a list. Note that this method takes a reference to a list instead. <p>Note that $me must be a &quot;NetAddr::IP&quot; object.</p> </dd> 
<dt>&quot;$me-&gt;coalesce($masklen, $number, @list_of_subnets)&quot;</dt> 
 
<dt>&quot;$arrayref = Coalesce($masklen,$number,@list_of_subnets)&quot;</dt> 
<dd>Will return a reference to list of &quot;NetAddr::IP&quot; subnets of $masklen mask length, when $number or more addresses from @list_of_subnets are found to be contained in said subnet. <p>Subnets from @list_of_subnets with a mask shorter than $masklen are passed &quot;as is&quot; to the return list.</p> <p>Subnets from @list_of_subnets with a mask longer than $masklen will be counted (actually, the number of IP addresses is counted) towards $number.</p> <p>Called as a method, the array will include $me.</p> <p>WARNING: the list of subnet must be the same type. i.e ipV4 or ipV6</p> </dd> 
<dt>&quot;-&gt;first()&quot;</dt> 
<dd>Returns a new object representing the first usable IP address within the subnet (ie, the first host address).</dd> 
<dt>&quot;-&gt;last()&quot;</dt> 
<dd>Returns a new object representing the last usable IP address within the subnet (ie, one less than the broadcast address).</dd> 
<dt>&quot;-&gt;nth($index)&quot;</dt> 
<dd>Returns a new object representing the <i>n</i>-th usable IP address within the subnet (ie, the <i>n</i>-th host address). If no address is available (for example, when the network is too small for $index hosts), &quot;undef&quot; is returned. <p>Version 4.00 of NetAddr::IP and version 1.00 of NetAddr::IP::Lite implements &quot;-&gt;nth($index)&quot; and &quot;-&gt;num()&quot; exactly as the documentation states. Previous versions behaved slightly differently and not in a consistent manner. See the README file for details.</p> <p>To use the old behavior for &quot;-&gt;nth($index)&quot; and &quot;-&gt;num()&quot;:</p>  <pre>  use NetAddr::IP::Lite qw(:old_nth);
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
  NetAddr::IP-&gt;new('10/31')-&gt;nth(0)  == 10.0.0.0/31
  NetAddr::IP-&gt;new('10/31')-&gt;nth(1)  == 10.0.0.1/31
  NetAddr::IP-&gt;new('10/30')-&gt;nth(0) == 10.0.0.1/30 
  NetAddr::IP-&gt;new('10/30')-&gt;nth(1) == 10.0.0.2/30 
  NetAddr::IP-&gt;new('10/30')-&gt;nth(2) == undef
    </pre> <p>Note that a /32 net always has 1 usable address while a /31 has exactly two usable addresses for point-to-point addressing. The first index (0) returns the address immediately following the network address except for a /31 or /127 when it return the network address.</p> </dd> 
<dt>&quot;-&gt;num()&quot;</dt> 
<dd>As of version 4.42 of NetAddr::IP and version 1.27 of NetAddr::IP::Lite a /31 and /127 with return a net <b>num</b> value of 2 instead of 0 (zero) for point-to-point networks. <p>Version 4.00 of NetAddr::IP and version 1.00 of NetAddr::IP::Lite return the number of usable IP addresses within the subnet, not counting the broadcast or network address.</p> <p>Previous versions worked only for ipV4 addresses, returned a maximum span of 2**32 and returned the number of IP addresses not counting the broadcast address. <br/> (one greater than the new behavior)</p> <p>To use the old behavior for &quot;-&gt;nth($index)&quot; and &quot;-&gt;num()&quot;:</p>  <pre>  use NetAddr::IP::Lite qw(:old_nth);
    </pre> <p>WARNING:</p> <p>NetAddr::IP will calculate and return a numeric string for network ranges as large as 2**128. These values are TEXT strings and perl can treat them as integers for numeric calculations.</p> <p>Perl on 32 bit platforms only handles integer numbers up to 2**32 and on 64 bit platforms to 2**64.</p> <p>If you wish to manipulate numeric strings returned by NetAddr::IP that are larger than 2**32 or 2**64, respectively, you must load additional modules such as Math::BigInt, bignum or some similar package to do the integer math.</p> </dd> 
<dt>&quot;-&gt;re()&quot;</dt> 
<dd>Returns a Perl regular expression that will match an IP address within the given subnet. Defaults to ipV4 notation. Will return an ipV6 regex if the address in not in ipV4 space.</dd> 
<dt>&quot;-&gt;re6()&quot;</dt> 
<dd>Returns a Perl regular expression that will match an IP address within the given subnet. Always returns an ipV6 regex.</dd>
</dl> <h2>EXPORT_OK</h2>
<pre>        Compact
        Coalesce
        Zeros
        Ones
        V4mask
        V4net
        netlimit
</pre> <h2>NOTES / BUGS ... FEATURES</h2>
<p>NetAddr::IP only runs in Pure Perl mode on Windows boxes because I don't have the resources or know how to get the &quot;configure&quot; stuff working in the Windows environment. Volunteers WELCOME to port the &quot;C&quot; portion of this module to Windows.</p> <h2>HISTORY</h2>
<p>See the Changes file</p> <h2>AUTHORS</h2>
<p>Luis E. Muñoz &lt;luismunoz@cpan.org&gt;, Michael Robinton &lt;michael@bizsystems.com&gt;</p> <h2>WARRANTY</h2>
<p>This software comes with the same warranty as Perl itself (ie, none), so by using it you accept any and all the liability.</p> <h2>COPYRIGHT</h2>
<p>This software is (c) Luis E. Muñoz, 1999 - 2007, and (c) Michael Robinton, 2006 - 2014.</p>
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

<pre>        Free Software Foundation, Inc.
        51 Franklin Street, Fifth Floor
        Boston, MA 02110-1301 USA.
</pre>
<p>or visit their web page on the internet at:</p>

<pre>        http://www.gnu.org/copyleft/gpl.html.
</pre> <h2>SEE ALSO</h2>
<pre>  perl(1) L&lt;NetAddr::IP::Lite&gt;, L&lt;NetAddr::IP::Util&gt;,
L&lt;NetAddr::IP::InetBase&gt;
</pre>
