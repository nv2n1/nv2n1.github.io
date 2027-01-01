---
title: "Net::Netmask(3)"
name: "net-netmask"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-netmask/"
description: "Net::Netmask parses and understands IPv4 and IPv6 CIDR blocks (see <https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing> for more information on CIDR blocks)."
---

<pre> Net::Netmask - parse, manipulate and lookup IP network blocks
</pre> <h2>SYNOPSIS</h2>
<pre><code> use Net::Netmask;
 $block = Net::Netmask-&gt;safe_new(network block)
 $block = Net::Netmask-&gt;safe_new(network block, netmask)
 $block = Net::Netmask-&gt;new2(network block)
 $block = Net::Netmask-&gt;new2(network block, netmask)
 $block = Net::Netmask-&gt;new(network block)   # Don't use in new code!
 $block = Net::Netmask-&gt;new(network block, netmask)   # Don't use in new code!
 print $block;                      # a.b.c.d/bits or 1:2:3::4/bits
 print $block-&gt;base()
 print $block-&gt;mask()
 print $block-&gt;hostmask()
 print $block-&gt;bits()
 print $block-&gt;size()
 print $block-&gt;maxblock()
 print $block-&gt;broadcast()
 print $block-&gt;next()
 print $block-&gt;match($ip);
 print $block-&gt;nth(1, [$bitstep]);
 print $block-&gt;protocol();
 if ($block-&gt;sameblock("network block")) ...
 if ($block-&gt;cmpblocks("network block")) ...
 $newblock = $block-&gt;nextblock([count]);
 for $ip ($block-&gt;enumerate([$bitstep])) { }
 for $zone ($block-&gt;inaddr()) { }
 my $table = {};
 $block-&gt;storeNetblock([$table])
 $block-&gt;deleteNetblock([$table])
 @missingblocks = $block-&gt;cidrs2inverse(@blocks)
 $block = findNetblock(ip, [$table])
 $block = findOuterNetblock(ip, [$table])
 @blocks = findAllNetblock(ip, [$table])
 if ($block-&gt;checkNetblock([$table]) ...
 $block2 = $block1-&gt;findOuterNetblock([$table])
 @blocks = dumpNetworkTable([$table])
 @blocks = range2cidrlist($beginip, $endip);
 @blocks = cidrs2cidrs(@blocks_with_dups)
 @listofblocks = cidrs2contiglists(@blocks);
 @blocks = sort @blocks
 @blocks = sort_network_blocks(@blocks)
 @sorted_ip_addrs = sort_by_ip_address(@unsorted_ip_addrs)</code></pre><h2>DESCRIPTION</h2>
<p>Net::Netmask parses and understands IPv4 and IPv6 CIDR blocks (see &lt;https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing&gt; for more information on CIDR blocks). It's built with an object-oriented interface, with functions being methods that operate on a Net::Netmask object.</p>
<p>These methods provide nearly all types of information about a network block that you might want.</p>
<p>There are also functions to insert a network block into a table and then later lookup network blocks by IP address using that table. There are functions to turn a IP address range into a list of CIDR blocks. There are functions to turn a list of CIDR blocks into a list of IP addresses.</p>
<p>There is a function for sorting by text IP address.</p>
<p>All functions understand both IPv4 and IPv6. Matches, finds, etc, will always return false when an IPv4 address is matched against an IPv6 address.</p>
<p>IPv6 support was added in 1.9104.</p> <h2>CONSTRUCTING</h2>
<p>Net::Netmask objects are created with an IP address and optionally a mask. There are many forms that are recognized:</p>
<dl> 
<dt>'216.240.32.0/24'</dt> 
<dd>The preferred IPv4 form.</dd> 
<dt>'216.240.32.0:255.255.255.0'</dt> 
 
<dt>'216.240.32.0-255.255.255.0'</dt> 
 
<dt>'216.240.32.0', '255.255.255.0'</dt> 
 
<dt>'216.240.32.0', '0xffffff00'</dt> 
 
<dt>'216.240.32.0 - 216.240.32.255'</dt> 
 
<dt>'216.240.32.4'</dt> 
<dd>A /32 block.</dd> 
<dt>'default' or 'any'</dt> 
<dd>0.0.0.0/0 (the default route)</dd> 
<dt>'216.240.32.0#0.0.31.255'</dt> 
<dd>A hostmask (as used by Cisco access-lists - that is, the hostmask is the bitwise inverse of a netmask).</dd> 
<dt>'2001:db8:1234:5678::/64'</dt> 
<dd>The preferred IPv6 form.</dd> 
<dt>'2001:db8:1234:5678::9876'</dt> 
<dd>A /128 block.</dd> 
<dt>'default6' or 'any6'</dt> 
<dd>::/0 (the default route)</dd>
</dl>
<p>There are two constructor methods: &quot;new&quot; and &quot;safe_new&quot; (also known as &quot;new2&quot;).</p>
<p>&quot;safe_new&quot; differs from &quot;new&quot; in that it will return undef for invalid netmasks, while &quot;new&quot; will return a netmask object even if the constructor could not figure out what the network block should be.</p>
<p>With &quot;new&quot;, the error string can be found as $block-&gt;{'ERROR'}. With &quot;safe_new&quot; the error can be found as Net::Netmask::errstr or $Net::Netmask::error.</p>
<p>IMPORTANT: You want to use &quot;safe_new&quot; or &quot;new2&quot; (&quot;new2&quot; is a synonym for &quot;safe_new&quot;) in new code!</p>
<p>As of version 2.000, the following abbreviated IPv4 netblocks are not accepted by default, but can be accepted with options.</p>
<dl> 
<dt>'216.240.32'</dt> 
<dd>Always a /24 block.</dd> 
<dt>'216.240'</dt> 
<dd>Always a /16 block.</dd> 
<dt>'140'</dt> 
<dd>Always a /8 block.</dd> 
<dt>'216.240.32/24'</dt> 
 
<dt>'216.240/16'</dt> 

</dl>
<p>To accept these, you can call the constructor with a &quot;shortnet&quot; option set to a true value. Example:</p>

<pre>  my $block = Net::Netmask-&gt;safe_new(&quot;216.240/16&quot;, shortnet =&gt; 1);
</pre>
<p>For compatibility with older codebases, it's also possible to change the default to use the old behavior. To do this, you can set the $Net::Netmask::SHORTNET_DEFAULT variable to a true value. It is recommended that this be done by localizing the variable. Example:</p>

<pre>  local $Net::Netmask::SHORTNET_DEFAULT = 1
  my $block = Net::Netmask-&gt;safe_new(&quot;216.240/16&quot;);
</pre>
<p>Please be aware that there are security implications to this as other Perl modules, system libraries, or utilities may not parse these addresses the same way. This is why the default was changed.</p>
<p>For instance:</p>

<pre>  perl -MNet::Netmask -E &quot;say Net::Netmask-&gt;safe_new(&quot;10.20&quot;, shortnet =&gt; 1)&quot;
</pre>
<p>Will print &quot;10.2.0.0/16&quot;. However:</p>

<pre>  perl -MSocket -E &quot;say inet_ntoa(inet_aton('10.20'))&quot;
</pre>
<p>Will often print &quot;10.0.0.20&quot; which is obviously very different, and if the Net::Netmask module was used to check an IP aggainst an ACL, and then another program was executed (that uses <b>inet_aton()</b>, for instance), the ACL processing might not match the connection.</p>
<p>Thus, it is advised to use this with caution.</p> <h2>METHODS</h2>
<dl> 
<dt>-&gt;<b>desc</b>()</dt> 
<dd>Returns a description of the network block. Eg: &quot;216.240.32.0/19&quot; or &quot;2001:db8:1234::/48&quot;. This is also available as overloaded stringification.</dd> 
<dt>-&gt;<b>base</b>()</dt> 
<dd>Returns base address of the network block as a string. Eg: &quot;216.240.32.0&quot;. or &quot;2001:db8:1234::/48&quot;. <b>Base</b> does not give an indication of the size of the network block.</dd> 
<dt>-&gt;<b>mask</b>()</dt> 
<dd>Returns the netmask as a string. Eg: &quot;255.255.255.0&quot; or &quot;ffff:ffff:ffff:ffff::&quot;</dd> 
<dt>-&gt;<b>hostmask</b>()</dt> 
<dd>Returns the host mask which is the opposite of the netmask. Eg: &quot;0.0.0.255&quot; or &quot;::ffff:ffff:ffff:ffff&quot;.</dd> 
<dt>-&gt;<b>bits</b>()</dt> 
<dd>Returns the netmask as a number of bits in the network portion of the address for this block. Eg: 24.</dd> 
<dt>-&gt;<b>size</b>()</dt> 
<dd>Returns the number of IP addresses in a block. Eg: 256. For IPv6 addresses, this will be a Math::BigInt object.</dd> 
<dt>-&gt;<b>broadcast</b>()</dt> 
<dd>The blocks broadcast address. (The last IP address inside the block.) Eg: 192.168.1.0/24 =&gt; 192.168.1.255 or 2001:db8::/64 =&gt; 2001:db8::ffff:ffff:ffff:ffff</dd> 
<dt>-&gt;<b>next</b>()</dt> 
<dd>The first IP address following the block. (The IP address following the broadcast address.) Eg: 192.168.1.0/24 =&gt; 192.168.2.0 or 2001:db8:0:1::/64 =&gt; 2001:db8:0:2::/64</dd> 
<dt>-&gt;<b>first</b>() &amp; -&gt;<b>last</b>()</dt> 
<dd>Synonyms for -&gt;<b>base</b>() and -&gt;<b>broadcast</b>()</dd> 
<dt>-&gt;<b>protocol</b>()</dt> 
<dd>Added in version 1.9102. <p>Returns the address family/protocol represented by the block. Either 'IPv4' or 'IPv6'.</p> </dd> 
<dt>-&gt;<b>match</b>($ip)</dt> 
<dd>Returns a true if the IP number $ip matches the given network. That is, a true value is returned if $ip is between <b>base()</b> and <b>broadcast()</b>. For example, if we have the network 192.168.1.0/24, then  <pre>  192.168.0.255 =&gt; 0
  192.168.1.0   =&gt; &quot;0 &quot;
  192.168.1.1   =&gt; 1
  ...
  192.168.1.255 =&gt; 255
    </pre> <p>$ip should be a dotted-quad (eg: &quot;192.168.66.3&quot;) or an IPv6 address in standard notation (eg: &quot;2001:db8::1&quot;).</p> <p>It just happens that the return value is the position within the block. Since zero is a legal position, the true string &quot;0 &quot; is returned in it's place. &quot;0 &quot; is numerically zero though. When wanting to know the position inside the block, a good idiom is:</p>  <pre>  $pos = $block-&gt;match($ip) or die;
  $pos += 0;
    </pre> </dd> 
<dt>-&gt;<b>maxblock</b>()</dt> 
<dd>Much of the time, it is not possible to determine the size of a network block just from it's base address. For example, with the network block '216.240.32.0/27', if you only had the '216.240.32.0' portion you wouldn't be able to tell for certain the size of the block. '216.240.32.0' could be anything from a '/23' to a '/32'. The <b>maxblock</b>() method gives the size of the largest block that the current block's address would allow it to be. The size is given in bits. Eg: 23.</dd> 
<dt>-&gt;<b>enumerate</b>([$bitstep)</dt> 
<dd>Returns a list of all the IP addresses in the block. Be very careful not to use this function of large blocks. The IP addresses are returned as strings. Eg: '216.240.32.0', '216.240.32.1', ... '216.240.32.255'. <p>If the optional argument is given, step through the block in increments of a given network size. To step by 4, use a bitstep of 30 (as in a /30 network).</p> <p>Note that for IPv6, this will return failure if more than 1,000,000,000 addresses would be returned.</p> </dd> 
<dt>-&gt;<b>nth</b>($index, [$bitstep])</dt> 
<dd>Returns the nth element of the array that <b>enumerate</b> would return if it were called. So, to get the first usable address in a block, use <b>nth</b>(1). To get the broadcast address, use <b>nth</b>(-1). To get the last usable address, use <b>nth</b>(-2).</dd> 
<dt>-&gt;<b>inaddr</b>()</dt> 
<dd>Returns an inline list of tuples. <p>For IPv4:</p> <p>There is a tuple for each DNS zone name (at the /24 level) in the block. If the block is smaller than a /24, then the zone of the enclosing /24 is returned.</p> <p>Each tuple contains: the DNS zone name, the last component of the first IP address in the block in that zone, the last component of the last IP address in the block in that zone.</p> <p>Examples: the list returned for the block '216.240.32.0/23' would be: '32.240.216.in-addr.arpa', 0, 255, '33.240.216.in-addr.arpa', 0, 255. The list returned for the block '216.240.32.64/27' would be: '32.240.216.in-addr.arpa', 64, 95.</p> <p>For IPv6:</p> <p>A list is returned with each DNS zone name at the shortest-prefix length possible. This is not returned as a tuple, but just a list of strings.</p> <p>Examples: the list returned for the block '2002::/16' would be a one element list, containing just 2.0.0.2.ip6.arpa'. The list for '2002::/17' would return a two element list containing '0.2.0.0.2.ip6.arpa' and '1.2.0.0.2.ip6.arpa'.</p> </dd> 
<dt>-&gt;<b>nextblock</b>([$count])</dt> 
<dd>Without a $count, return the next block of the same size after the current one. With a count, return the Nth block after the current one. A count of -1 returns the previous block. Undef will be returned if out of legal address space.</dd> 
<dt>-&gt;<b>sameblock</b>($block)</dt> 
<dd>Compares two blocks. The second block will be auto-converted from a string if it isn't already a Net::Netmask object. Returns 1 if they are identical.</dd> 
<dt>-&gt;<b>cmpblocks</b>($block)</dt> 
<dd>Compares two blocks. The second block will be auto-converted from a string if it isn't already a Net::Netmask object. Returns -1, 0, or 1 depending on which one has the lower base address or which one is larger if they have the same base address.</dd> 
<dt>-&gt;<b>contains</b>($block)</dt> 
<dd>Compares two blocks. The second block will be auto-converted from a string if it isn't already a Net::Netmask object. Returns 1 if the second block fits inside the first block. Returns 0 otherwise.</dd> 
<dt>-&gt;<b>storeNetblock</b>([$t])</dt> 
<dd>Adds the current block to an table of network blocks. The table can be used to query which network block a given IP address is in. <p>The optional argument allows there to be more than one table. By default, an internal table is used. If more than one table is needed, then supply a reference to a HASH to store the data in.</p> </dd> 
<dt>-&gt;<b>deleteNetblock</b>([$t])</dt> 
<dd>Deletes the current block from a table of network blocks. <p>The optional argument allows there to be more than one table. By default, an internal table is used. If more than one table is needed, then supply a reference to a HASH to store the data in.</p> </dd> 
<dt>-&gt;<b>checkNetblock</b>([$t])</dt> 
<dd>Returns true of the netblock is already in the network table.</dd> 
<dt>-&gt;<b>tag</b>($name [, $value])</dt> 
<dd>Tag network blocks with your own data. The first argument is the name of your tag (hash key) and the second argument (if present) is the new value. The old value is returned.</dd> 
<dt>-&gt;<b>split</b>($parts)</dt> 
<dd>Splits a netmask into a number of sub netblocks. This number must be a base 2 number (2,4,8,16,etc.) and the number must not exceed the number of IPs within this netmask. <p>For instance,</p>  <pre>  Net::Netmask-&gt;safe_new( '10.0.0.0/24' )-&gt;split(2)
    </pre> <p>is equivalent to</p>  <pre>  ( Net::Netmask( '10.0.0.0/25'), Net::Netmask( '10.0.0.128/25' ) )
    </pre> </dd>
</dl> <h2>METHOD/FUNCTION COMBOS</h2>
<dl> 
<dt><b>findOuterNetblock</b>(ip, [$t])</dt> 
<dd>Search the table of network blocks (created with <b>storeNetBlock</b>) to find if any of them contain the given IP address. The IP address can either be a string or a Net::Netmask object (method invocation). If more than one block in the table contains the IP address or block, the largest network block will be the one returned. <p>The return value is either a Net::Netmask object or undef.</p> </dd> 
<dt><b>cidrs2inverse</b>(block, @listOfBlocks)</dt> 
<dd>Given a block and a list of blocks, <b>cidrs2inverse</b>() will return a list of blocks representing the IP addresses that are in the block but not in the list of blocks. It finds the gaps. <p>The block will be auto-converted from a string if it isn't already a Net::Netmask object. The list of blocks should be Net::Netmask objects.</p> <p>The return value is a list of Net::Netmask objects.</p> </dd>
</dl> <h2>OVERLOADING</h2>
<dl> 
<dt><b>&quot;&quot;</b></dt> 
<dd>Strinification is overloaded to be the -&gt;<b>desc</b>() method.</dd> 
<dt><b>cmp</b></dt> 
<dd>Numerical and string comparisons have been overloaded to the -&gt;<b>cmpblocks</b>() method. This allows blocks to be sorted without specifying a sort function.</dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>sort_by_ip_address</b></dt> 
<dd>This function is included in &quot;Net::Netmask&quot; simply because there doesn't seem to be a better place to put it on CPAN. It turns out that there is one method for sorting dotted-quads (&quot;a.b.c.d&quot;) that is faster than all the rest. This is that way. Use it as sort_by_ip_address(@list_of_ips). That was the theory anyway. Someone sent a faster version ... <p>This method also will sort IPv6 addresses, but is not performance optimized. It is correct, however.</p> </dd> 
<dt><b>sort_network_blocks</b></dt> 
<dd>This function is a function to sort Net::Netmask objects. It's faster than the simpler &quot;sort @blocks&quot; that also works.</dd> 
<dt><b>findNetblock</b>(ip, [$t])</dt> 
<dd>Search the table of network blocks (created with <b>storeNetBlock</b>) to find if any of them contain the given IP address. The IP address is expected to be a string. If more than one block in the table contains the IP address, the smallest network block will be the one returned. <p>The return value is either a Net::Netmask object or undef.</p> </dd> 
<dt><b>findAllNetblock</b>(ip, [$t])</dt> 
<dd>Search the table of network blocks (created with <b>storeNetBlock</b>) to find if any of them contain the given IP address. The IP address is expected to be a string. All network blocks in the table that contain the IP address will be returned. <p>The return value is a list of Net::Netmask objects.</p> </dd> 
<dt><b>dumpNetworkTable</b>([$t])</dt> 
<dd>Returns a list of the networks in a network table (as created by -&gt;<b>storeNetblock</b>()).</dd> 
<dt><b>range2cidrlist</b>($startip, $endip)</dt> 
<dd>Given a range of IP addresses, return a list of blocks that span that range. <p>For example, range2cidrlist('216.240.32.128', '216.240.36.127'), will return a list of Net::Netmask objects that correspond to:</p>  <pre>    216.240.32.128/25
    216.240.33.0/24
    216.240.34.0/23
    216.240.36.0/25
    </pre> </dd> 
<dt><b>cidrs2contiglists</b>(@listOfBlocks)</dt> 
<dd>&quot;cidrs2contiglists&quot; will rearrange a list of Net::Netmask objects such that contiguous sets are in sublists and each sublist is discontiguous with the next. <p>For example, given a list of Net::Netmask objects corresponding to the following blocks:</p>  <pre>    216.240.32.128/25
    216.240.33.0/24
    216.240.36.0/25
    </pre> <p>&quot;cidrs2contiglists&quot; will return a list with two sublists:</p>  <pre>    216.240.32.128/25 216.240.33.0/24
    216.240.36.0/25
    </pre> <p>Overlapping blocks will be placed in the same sublist.</p> </dd> 
<dt><b>cidrs2cidrs</b>(@listOfBlocks)</dt> 
<dd>&quot;cidrs2cidrs&quot; will collapse a list of Net::Netmask objects by combining adjacent blocks into larger blocks. It returns a list of blocks that covers exactly the same IP space. Overlapping blocks will be collapsed.</dd>
</dl> <h2>AUTHORS</h2>
<p>Joelle Maslak &lt;jmaslak@antelope.net&gt; (current maintainer)</p>
<p>David Muir Sharnoff (original creator/author)</p> <h2>LICENSE</h2>
<p>Copyright (C) 1998-2006 David Muir Sharnoff.</p>
<p>Copyright (C) 2011-2013 Google, Inc.</p>
<p>Copyright (C) 2018-2021 Joelle Maslak</p>
<p>This module may be used, modified and redistributed under the same terms as Perl itself.</p>
