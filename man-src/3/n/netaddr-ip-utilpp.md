---
title: "NetAddr::IP::UtilPP(3)"
name: "netaddr-ip-utilpp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netaddr-ip-utilpp/"
description: "NetAddr::IP::UtilPP – pure Perl functions for NetAddr::IP::Util"
---

<p>NetAddr::IP::UtilPP -- pure Perl functions for NetAddr::IP::Util</p> <h2>SYNOPSIS</h2>
<pre><code>  use NetAddr::IP::UtilPP qw(
        hasbits
        shiftleft
        addconst
        add128
        sub128
        notcontiguous
        ipv4to6
        mask4to6
        ipanyto6
        maskanyto6
        ipv6to4
        bin2bcd
        bcd2bin
  );
  use NetAddr::IP::UtilPP qw(:all)
  $rv = hasbits($bits128);
  $bitsX2 = shiftleft($bits128,$n);
  $carry = addconst($ipv6naddr,$signed_32con);
  ($carry,$ipv6naddr)=addconst($ipv6naddr,$signed_32con);
  $carry = add128($ipv6naddr1,$ipv6naddr2);
  ($carry,$ipv6naddr)=add128($ipv6naddr1,$ipv6naddr2);
  $carry = sub128($ipv6naddr1,$ipv6naddr2);
  ($spurious,$cidr) = notcontiguous($mask128);
  ($carry,$ipv6naddr)=sub128($ipv6naddr1,$ipv6naddr2);
  $ipv6naddr = ipv4to6($netaddr);
  $ipv6naddr = mask4to6($netaddr);
  $ipv6naddr = ipanyto6($netaddr);
  $ipv6naddr = maskanyto6($netaddr);
  $netaddr = ipv6to4($pv6naddr);
  $bcdtext = bin2bcd($bits128);
  $bits128 = bcd2bin($bcdtxt);</code></pre><h2>DESCRIPTION</h2>
<p><b>NetAddr::IP::UtilPP</b> provides pure Perl functions for <b>NetAddr::IP::Util</b></p>
<ul> <li>$rv = hasbits($bits128); <p>This function returns true if there are one's present in the 128 bit string and false if all the bits are zero.</p>  <pre>  i.e.  if (hasbits($bits128)) {
          &amp;do_something;
        }
  or    if (hasbits($bits128 &amp; $mask128) {
          &amp;do_something;
        }
    </pre> <p>This allows the implementation of logical functions of the form of:</p>  <pre>        if ($bits128 &amp; $mask128) {
            ...
  input:        128 bit IPv6 string
  returns:      true if any bits are present
    </pre> </li> <li>$bitsXn = shiftleft($bits128,$n);  <pre>  input:        128 bit string variable,
                number of shifts [optional]
  returns:      bits X n shifts
  NOTE: input bits are returned
        if $n is not specified
    </pre> </li> <li>addconst($ipv6naddr,$signed_32con); <p>Add a signed constant to a 128 bit string variable.</p>  <pre>  input:        128 bit IPv6 string,
                signed 32 bit integer
  returns:  scalar      carry
            array       (carry, result)
    </pre> </li> <li>add128($ipv6naddr1,$ipv6naddr2); <p>Add two 128 bit string variables.</p>  <pre>  input:        128 bit string var1,
                128 bit string var2
  returns:  scalar      carry
            array       (carry, result)
    </pre> </li> <li>sub128($ipv6naddr1,$ipv6naddr2); <p>Subtract two 128 bit string variables.</p>  <pre>  input:        128 bit string var1,
                128 bit string var2
  returns:  scalar      carry
            array       (carry, result)
    </pre> <p>Note: The carry from this operation is the result of adding the one's complement of ARG2 +1 to the ARG1. It is logically <b>NOT borrow</b>.</p>  <pre>        i.e.    if ARG1 &gt;= ARG2 then carry = 1
        or      if ARG1  &lt; ARG2 then carry = 0
    </pre> </li> <li>($spurious,$cidr) = notcontiguous($mask128); <p>This function counts the bit positions remaining in the mask when the rightmost '0's are removed.</p>  <pre>        input:  128 bit netmask
        returns true if there are spurious
                    zero bits remaining in the
                    mask, false if the mask is
                    contiguous one's,
                128 bit cidr
    </pre> </li> <li>$ipv6naddr = ipv4to6($netaddr); <p>Convert an ipv4 network address into an ipv6 network address.</p>  <pre>  input:        32 bit network address
  returns:      128 bit network address
    </pre> </li> <li>$ipv6naddr = mask4to6($netaddr); <p>Convert an ipv4 netowrk address into an ipv6 network mask.</p>  <pre>  input:        32 bit network/mask address
  returns:      128 bit network/mask address
    </pre> <p>NOTE: returns the high 96 bits as one's</p> </li> <li>$ipv6naddr = ipanyto6($netaddr); <p>Similar to ipv4to6 except that this function takes either an IPv4 or IPv6 input and always returns a 128 bit IPv6 network address.</p>  <pre>  input:        32 or 128 bit network address
  returns:      128 bit network address
    </pre> </li> <li>$ipv6naddr = maskanyto6($netaddr); <p>Similar to mask4to6 except that this function takes either an IPv4 or IPv6 netmask and always returns a 128 bit IPv6 netmask.</p>  <pre>  input:        32 or 128 bit network mask
  returns:      128 bit network mask
    </pre> </li> <li>$netaddr = ipv6to4($pv6naddr); <p>Truncate the upper 96 bits of a 128 bit address and return the lower 32 bits. Returns an IPv4 address as returned by inet_aton.</p>  <pre>  input:        128 bit network address
  returns:      32 bit inet_aton network address
    </pre> </li> <li>$bcdtext = bin2bcd($bits128); <p>Convert a 128 bit binary string into binary coded decimal text digits.</p>  <pre>  input:        128 bit string variable
  returns:      string of bcd text digits
    </pre> </li> <li>$bits128 = bcd2bin($bcdtxt); <p>Convert a bcd text string to 128 bit string variable</p>  <pre>  input:        string of bcd text digits
  returns:      128 bit string variable
    </pre> </li>
</ul> <h2>EXPORT_OK</h2>
<pre>        hasbits
        shiftleft
        addconst
        add128
        sub128
        notcontiguous
        ipv4to6
        mask4to6
        ipanyto6
        maskanyto6
        ipv6to4
        bin2bcd
        bcd2bin
        comp128
        bin2bcdn
        bcdn2txt
        bcdn2bin
        simple_pack
        threads
</pre> <h2>AUTHOR</h2>
<p>Michael Robinton &lt;michael@bizsystems.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003 - 2012, Michael Robinton &lt;michael@bizsystems.com&gt;</p>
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
</pre> <h2>AUTHOR</h2>
<p>Michael Robinton &lt;michael@bizsystems.com&gt;</p>
