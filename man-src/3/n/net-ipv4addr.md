---
title: "Net::IPv4Addr(3)"
name: "net-ipv4addr"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ipv4addr/"
description: "Net::IPv4Addr – Perl extension for manipulating IPv4 addresses."
---

<p>Net::IPv4Addr – Perl extension for manipulating IPv4 addresses.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::IPv4Addr qw( :all );
  my ($ip,$cidr) = ipv4_parse( "127.0.0.1/24" );
  my ($ip,$cidr) = ipv4_parse( "192.168.100.10 / 255.255.255.0" );
  my ($net,$msk) = ipv4_network( "192.168.100.30" );
  my $broadcast  = ipv4_broadcast( "192.168.100.30/26" );
  if ( ipv4_in_network( "192.168.100.0", $her_ip ) ) {
    print "Welcome !";
  }
  etc.</code></pre><h2>DESCRIPTION</h2>
<p>Net::IPv4Addr provides functions for parsing IPv4 addresses both in traditional address/netmask format and in the new CIDR format. There are also methods for calculating the network and broadcast address and also to check if a given address is in a specific network.</p> <h2>ADDRESSES</h2>
<p>All of Net::IPv4Addr functions accept addresses in many formats. The parsing is very liberal.</p>
<p>All these addresses would be accepted:</p>

<pre>    127.0.0.1
    192.168.001.010/24
    192.168.10.10/255.255.255.0
    192.168.30.10 / 21
    10.0.0.0 / 255.0.0.0
    255.255.0.0
</pre>
<p>Those wouldn't though:</p>

<pre>    272.135.234.0
    192.168/16
</pre>
<p>Most functions accepts the address and netmask or masklength in the same scalar value or as separate values. That is either</p>

<pre>    my($ip,$masklength) = ipv4_parse($cidr_str);
    my($ip,$masklength) = ipv4_parse($ip_str,$msk_str);
</pre> <h2>USING</h2>
<p>No functions are exported by default. Either use the &quot;:all&quot; tag to import them all or explicitly import those you need.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>ipv4_parse</dt> 
<dd> <pre>    my ($ip,$msklen) = ipv4_parse($cidr_str);
    my $cidr = ipv4_parse($ip_str,$msk_str);
    my ($ip) = ipv4_parse($ip_str,$msk_str);
    </pre> <p>Parse an IPv4 address and return in scalar context the address in CIDR format, in an array context the address and the mask length.</p> <p>If the parameters doesn't contains a netmask or a mask length, in scalar context only the IPv4 address is returned and in an array context the mask length is undefined.</p> <p>If the function cannot parse its input, it croaks. Trap it using &quot;eval&quot; if you don't like that.</p> </dd> 
<dt>ipv4_broadcast</dt> 
<dd> <pre>    my ($broadcast) = ipv4_broadcast($ip_str);
    my $broadcast   = ipv4_broadcast($ip_str,$msk_str);
    </pre> <p>This function returns the broadcast address. If the input doesn't contain a netmask or mask length, the default netmask is assumed.</p> <p>This function croaks if the input is invalid.</p> </dd> 
<dt>ipv4_network</dt> 
<dd> <pre>    my $cidr = ipv4_network($ip_str);
    my $cidr = ipv4_network($cidr_str);
    my ($net,$msk) = ipv4_network( $net_str, $msk_str);
    </pre> <p>In scalar context, this function returns the network in CIDR format in which the address is. In array context, it returns the network address and its mask length as a two elements array. If the input is a host without a netmask or mask length, the default netmask is assumed.</p> <p>Again, the function croaks if the input is invalid.</p> </dd> 
<dt>ipv4_in_network</dt> 
<dd> <pre>    print &quot;Yes&quot; if ipv4_in_network( $cidr_str1, $cidr_str2);
    print &quot;Yes&quot; if ipv4_in_network( $ip_str1, $mask_str1, $cidr_str2 );
    print &quot;Yes&quot; if ipv4_in_network( $ip1, $mask1, $ip2, $msk2 );
    </pre> <p>This function checks if the second network is contained in the first one and it implements the following semantics :</p>  <pre>   If net1 or net2 is a magic address (0.0.0.0 or 255.255.255.255)
   then this function returns true.
   If net1 is a host, net2 will be in the same net only if
   it is the same host.
   If net2 is a host, it will be contained in net1 only if
   it is part of net1.
   net2 is only part of net1 if it is entirely contained in
   net1.
    </pre> <p>Trap bad input with &quot;eval&quot; or else.</p> </dd> 
<dt>ipv4_chkip</dt> 
<dd> <pre>    if ($ip = ipv4_chkip($str) ) {
        # Do something
    }
    </pre> <p>Return the IPv4 address in the string or undef if the input doesn't contain a valid IPv4 address.</p> </dd> 
<dt>ipv4_cidr2msk</dt> 
<dd> <pre>    my $netmask = ipv4_cidr2msk( $cidr );
    </pre> <p>Returns the netmask corresponding to the mask length given in the input. As usual, croaks if it doesn't like your input (in this case a number between 0 and 32).</p> </dd> 
<dt>ipv4_msk2cidr</dt> 
<dd> <pre>    my $masklen = ipv4_msk2cidr( $msk );
    </pre> <p>Returns the mask length of the netmask in the input. As usual, croaks if it doesn't like your input.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Francis J. Lacoste &lt;francis.lacoste@iNsu.COM&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999, 2000 iNsu Innovations Inc. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms as perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) <b><a href="/docs/linux/man/1-ipv4calc/">ipv4calc</a></b>(1).</p>
