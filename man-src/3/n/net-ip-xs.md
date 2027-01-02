---
title: "Net::IP::XS(3)"
name: "net-ip-xs"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ip-xs/"
description: "Net::IP::XS – IPv4/IPv6 address library"
---

<p>Net::IP::XS – IPv4/IPv6 address library</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::IP::XS;
  my $ip = new Net::IP::XS ('193.0.1/24') or die (Net::IP::XS::Error());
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
<p>An XS (C) implementation of Net::IP. See Net::IP's documentation (as at version 1.25) for the functions and methods that are available.</p> <h2>DIFFERENCES BETWEEN NET::IP AND NET::IP::XS</h2>
<dl> 
<dt>Exports</dt> 
<dd>Nothing is exported by default.</dd> 
<dt>Error messages</dt> 
<dd>In some instances this won't set error codes or messages where &quot;Net::IP&quot; would, though it should be mostly the same.</dd> 
<dt>Object-oriented interface</dt> 
<dd>The object-oriented interface uses function calls and hashref lookups internally, such that subclassing &quot;Net::IP::XS&quot; will not have the same effect as it does with &quot;Net::IP&quot;.</dd> 
<dt>ip_auth</dt> 
<dd>Returns &quot;undef&quot; on failure, instead of dying.</dd> 
<dt>ip_binadd</dt> 
<dd>Returns &quot;undef&quot; if either of the bitstring arguments is more than 128 characters in length. <p>Any character of the bitstring that is not a 0 is treated as a 1. The &quot;Net::IP&quot; version returns different results for different digits, and treats non-digits as 0.</p> </dd> 
<dt>ip_bintoint</dt> 
<dd>The integer returned will be at most ((1 &lt;&lt; 128) - 1) (i.e. the largest possible IPv6 address). &quot;Net::IP&quot; handles bitstrings of arbitrary length.</dd> 
<dt>ip_compress_address</dt> 
<dd>Returns &quot;undef&quot; if the IPv6 address argument is invalid.</dd> 
<dt>ip_compress_v4_prefix</dt> 
<dd>Returns &quot;undef&quot; if the &quot;len&quot; argument is negative or greater than 32.</dd> 
<dt>ip_expand_address</dt> 
<dd>Does not set &quot;Error&quot; or &quot;Errno&quot; where there is a problem with an embedded IPv4 address within an IPv6 address. <p>Returns the zero IP address if the empty string is provided. The &quot;Net::IP&quot; version returns &quot;undef&quot;.</p> <p>Returns a full IPv6 address if a partial address is provided (e.g. returns 'ffff:ffff:0000:0000:0000:0000:0000:0000' if 'ffff:ffff' is provided). The &quot;Net::IP&quot; version returns the partial address.</p> <p>Returns &quot;undef&quot; on an invalid IPv4/IPv6 address. The &quot;Net::IP&quot; version returns the zero address for IPv4 and whatever was provided for IPv6.</p> </dd> 
<dt>ip_get_mask</dt> 
<dd>The mask returned will always have a length equal to the number of bits in an address of the specified IP version (e.g. an IPv4 mask will always comprise 32 characters). The &quot;Net::IP&quot; version will return a longer mask when the &quot;len&quot; argument is larger than the number of bits in the specified IP version. <p>If a negative &quot;len&quot; is provided, it will be treated as zero.</p> </dd> 
<dt>ip_inttobin</dt> 
<dd>The bitstring returned will always be either 32 or 128 characters in length, and it returns &quot;undef&quot; if the integer argument would require more than 128 characters to represent as a bitstring. If an invalid version is provided, the returned bitstring will be 128 characters in length. The &quot;Net::IP&quot; version handles arbitrary integers and expands to accommodate those integers, regardless of the version argument. Also, if an invalid version is provided, the returned bitstring is only as long as is necessary to accommodate the bitstring.</dd> 
<dt>ip_iptobin</dt> 
<dd>Returns &quot;undef&quot; on an invalid IPv4/IPv6 address.</dd> 
<dt>ip_last_address_bin</dt> 
<dd>Returns an empty string if an invalid version (i.e. not 4 or 6) is provided. If the bitstring provided is longer than the number of bits in the specified version, then only the first 32/128 bits will be used in determining the last address. If the &quot;len&quot; provided is invalid (negative or more than 32/128 depending on the version), it will be treated as the maximum length of the specified version.</dd> 
<dt>ip_normalize</dt> 
<dd>For the 'plus' style of string (e.g. '1.0.0.0 + 255'), whitespace between the plus character and the parts before and after it is optional. In the &quot;Net::IP&quot; version, there has to be some whitespace before and after the plus character. Also, &quot;undef&quot; will be returned if the part after the plus sign is not a number. The &quot;Net::IP&quot; version will return two copies of the single address in this instance. <p>For the 'prefix range' style of string (e.g. '1.0.0.0/8'), the part after the slash must be a number. If it is not, &quot;undef&quot; will be returned. The &quot;Net::IP&quot; version will return two copies of the single address in this instance.</p> </dd> 
<dt>ip_range_to_prefix</dt> 
<dd>Returns &quot;undef&quot; if the version argument is invalid.</dd> 
<dt>ip_reverse</dt> 
<dd>The &quot;len&quot; argument determines the length of the reverse domain - e.g., if the arguments are '127.0.0.1', '16' and '4', the reverse domain will be '0.127.in-addr.arpa.'. The &quot;Net::IP&quot; version does not take the &quot;len&quot; argument into account for IPv4 addresses. For IPv6 addresses, a compressed IP address string may be provided.</dd> 
<dt>ip_splitprefix</dt> 
<dd>Returns &quot;undef&quot; unless the first component of the string is less than or equal to 64 characters in length. The &quot;Net::IP&quot; version handles strings of arbitrary length.</dd> 
<dt>prefix</dt> 
<dd>Returns a string with a prefix length of zero (e.g. '127.0.0.1/0') where &quot;prefixlen&quot; is not defined in the object. The &quot;Net::IP&quot; version will not include any prefix length in the returned string (e.g. '127.0.0.1/').</dd>
</dl> <h2>AUTHOR</h2>
<p>Tom Harrison, &quot;&lt;tomhrr@cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-net-ip-xs at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Net-IP-XS&gt;.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Manuel Valente (&quot;&lt;manuel.valente@gmail.com&gt;&quot;) and the other authors of Net::IP.</p> <h2>SEE ALSO</h2>
<p>Net::IP, IP::Authority.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2010-2023 Tom Harrison &lt;tomhrr@cpan.org&gt;.</p>
<p>Original inet_pton4 and inet_pton6 functions are copyright (C) 2006 Free Software Foundation.</p>
<p>Original interface, and the auth and ip_auth functions, are copyright (C) 1999-2002 RIPE NCC.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>
