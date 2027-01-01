---
title: "Net::CIDR(3)"
name: "net-cidr"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cidr/"
description: "Net::CIDR – Manipulate IPv4/IPv6 netblocks in CIDR notation"
---

<p>Net::CIDR – Manipulate IPv4/IPv6 netblocks in CIDR notation</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::CIDR;
    use Net::CIDR ':all';
    my $var;
    if ($var = Net::CIDR::cidrvalidate($var))
    {
         // ... do something
    }
    print join("\n",
          Net::CIDR::range2cidr("192.168.0.0-192.168.255.255",
                                "10.0.0.0-10.3.255.255"))
               . "\n";
    #
    # Output from above:
    #
    # 192.168.0.0/16
    # 10.0.0.0/14
    print join("\n",
          Net::CIDR::range2cidr(
                "dead:beef::-dead:beef:ffff:ffff:ffff:ffff:ffff:ffff"))
               . "\n";
    #
    # Output from above:
    #
    # dead:beef::/32
    print join("\n",
             Net::CIDR::range2cidr("192.168.1.0-192.168.2.255"))
                  . "\n";
    #
    # Output from above:
    #
    # 192.168.1.0/24
    # 192.168.2.0/24
    print join("\n", Net::CIDR::cidr2range("192.168.0.0/16")) . "\n";
    #
    # Output from above:
    #
    # 192.168.0.0-192.168.255.255
    print join("\n", Net::CIDR::cidr2range("dead::beef::/46")) . "\n";
    #
    # Output from above:
    #
    # dead:beef::-dead:beef:3:ffff:ffff:ffff:ffff:ffff
    @list=("192.168.0.0/24");
    @list=Net::CIDR::cidradd("192.168.1.0-192.168.1.255", @list);
    print join("\n", @list) . "\n";
    #
    # Output from above:
    #
    # 192.168.0.0/23
    print join("\n", Net::CIDR::cidr2octets("192.168.0.0/22")) . "\n";
    #
    # Output from above:
    #
    # 192.168.0
    # 192.168.1
    # 192.168.2
    # 192.168.3
    print join("\n", Net::CIDR::cidr2octets("dead::beef::/46")) . "\n";
    #
    # Output from above:
    #
    # dead:beef:0000
    # dead:beef:0001
    # dead:beef:0002
    # dead:beef:0003
    @list=("192.168.0.0/24");
    print Net::CIDR::cidrlookup("192.168.0.12", @list);
    #
    # Output from above:
    #
    # 1
    @list = Net::CIDR::addr2cidr("192.168.0.31");
    print join("\n", @list);
    #
    # Output from above:
    #
    # 192.168.0.31/32
    # 192.168.0.30/31
    # 192.168.0.28/30
    # 192.168.0.24/29
    # 192.168.0.16/28
    # 192.168.0.0/27
    # 192.168.0.0/26
    # 192.168.0.0/25
    # 192.168.0.0/24
    # 192.168.0.0/23
    # [and so on]
    print Net::CIDR::addrandmask2cidr("195.149.50.61", "255.255.255.248")."\n";
    #
    # Output from above:
    #
    # 195.149.50.56/29</code></pre><h2>DESCRIPTION</h2>
<p>The Net::CIDR package contains functions that manipulate lists of IP netblocks expressed in CIDR notation. The Net::CIDR functions handle both IPv4 and IPv6 addresses.</p>
<p>The <b>cidrvalidate()</b> function, described below, checks that its argument is a single, valid IP address or a CIDR. The remaining functions expect that their parameters consist of validated IPs or CIDRs. See <b>cidrvalidate()</b> and BUGS, below, for more information.</p> <h3>@cidr_list=Net::CIDR::range2cidr(@range_list);</h3>
<p>Each element in the @range_list is a string &quot;start-finish&quot;, where &quot;start&quot; is the first IP address and &quot;finish&quot; is the last IP address. <b>range2cidr()</b> converts each range into an equivalent CIDR netblock. It returns a list of netblocks except in the case where it is given only one parameter and is called in scalar context.</p>
<p>For example:</p>

<pre>    @a=Net::CIDR::range2cidr(&quot;192.168.0.0-192.168.255.255&quot;);
</pre>
<p>The result is a one-element array, with $a[0] being &quot;192.168.0.0/16&quot;. <b>range2cidr()</b> processes each &quot;start-finish&quot; element in @range_list separately. But if invoked like so:</p>

<pre>    $a=Net::CIDR::range2cidr(&quot;192.168.0.0-192.168.255.255&quot;);
</pre>
<p>The result is a scalar &quot;192.168.0.0/16&quot;.</p>
<p>Where each element cannot be expressed as a single CIDR netblock <b>range2cidr()</b> will generate as many CIDR netblocks as are necessary to cover the full range of IP addresses. Example:</p>

<pre>    @a=Net::CIDR::range2cidr(&quot;192.168.1.0-192.168.2.255&quot;);
</pre>
<p>The result is a two element array: (&quot;192.168.1.0/24&quot;,&quot;192.168.2.0/24&quot;);</p>

<pre>    @a=Net::CIDR::range2cidr(
                   &quot;d08c:43::-d08c:43:ffff:ffff:ffff:ffff:ffff:ffff&quot;);
</pre>
<p>The result is an one element array: (&quot;d08c:43::/32&quot;) that reflects this IPv6 netblock in CIDR notation.</p>
<p><b>range2cidr()</b> does not merge adjacent or overlapping netblocks in @range_list.</p> <h3>@range_list=Net::CIDR::cidr2range(@cidr_list);</h3>
<p>The <b>cidr2range()</b> functions converts a netblock list in CIDR notation to a list of &quot;start-finish&quot; IP address ranges:</p>

<pre>    @a=Net::CIDR::cidr2range(&quot;10.0.0.0/14&quot;, &quot;192.168.0.0/24&quot;);
</pre>
<p>The result is a two-element array: (&quot;10.0.0.0-10.3.255.255&quot;, &quot;192.168.0.0-192.168.0.255&quot;).</p>

<pre>    @a=Net::CIDR::cidr2range(&quot;d08c:43::/32&quot;);
</pre>
<p>The result is a one-element array: (&quot;d08c:43::-d08c:43:ffff:ffff:ffff:ffff:ffff:ffff&quot;).</p>
<p><b>cidr2range()</b> does not merge adjacent or overlapping netblocks in @cidr_list.</p> <h3>@netblock_list = Net::CIDR::addr2cidr($address);</h3>
<p>The addr2cidr function takes an IP address and returns a list of all the CIDR netblocks it might belong to:</p>

<pre>    @a=Net::CIDR::addr2cidr('192.168.0.31');
</pre>
<p>The result is a thirtythree-element array: ('192.168.0.31/32', '192.168.0.30/31', '192.168.0.28/30', '192.168.0.24/29', <br/> [and so on]) consisting of all the possible subnets containing this address from 0.0.0.0/0 to address/32.</p>
<p>Any addresses supplied to addr2cidr after the first will be ignored. It works similarly for IPv6 addresses, returning a list of one hundred and twenty nine elements.</p> <h3>$cidr=Net::CIDR::addrandmask2cidr($address, $netmask);</h3>
<p>The addrandmask2cidr function takes an IP address and a netmask, and returns the CIDR range whose size fits the netmask and which contains the address. It is an error to supply one parameter in IPv4-ish format and the other in IPv6-ish format, and it is an error to supply a netmask which does not consist solely of 1 bits followed by 0 bits. For example, '255.255.248.192' is an invalid netmask, as is '255.255.255.32' because both contain 0 bits in between 1 bits.</p>
<p>Technically speaking both of those *are* valid netmasks, but a) you'd have to be insane to use them, and b) there's no corresponding CIDR range.</p> <h3>@octet_list=Net::CIDR::cidr2octets(@cidr_list);</h3>
<p><b>cidr2octets()</b> takes @cidr_list and returns a list of leading octets representing those netblocks. Example:</p>

<pre>    @octet_list=Net::CIDR::cidr2octets(&quot;10.0.0.0/14&quot;, &quot;192.168.0.0/24&quot;);
</pre>
<p>The result is the following five-element array: (&quot;10.0&quot;, &quot;10.1&quot;, &quot;10.2&quot;, &quot;10.3&quot;, &quot;192.168.0&quot;).</p>
<p>For IPv6 addresses, the hexadecimal words in the resulting list are zero-padded:</p>

<pre>    @octet_list=Net::CIDR::cidr2octets(&quot;::dead:beef:0:0/110&quot;);
</pre>
<p>The result is a four-element array: (&quot;0000:0000:0000:0000:dead:beef:0000&quot;, &quot;0000:0000:0000:0000:dead:beef:0001&quot;, &quot;0000:0000:0000:0000:dead:beef:0002&quot;, &quot;0000:0000:0000:0000:dead:beef:0003&quot;). Prefixes of IPv6 CIDR blocks should be even multiples of 16 bits, otherwise they can potentially expand out to a 32,768-element array, each!</p> <h3>@cidr_list=Net::CIDR::cidradd($block, @cidr_list);</h3>
<p>The <b>cidradd()</b> functions allows a CIDR list to be built one CIDR netblock at a time, merging adjacent and overlapping ranges. $block is a single netblock, expressed as either &quot;start-finish&quot;, or &quot;address/prefix&quot;. Example:</p>

<pre>    @cidr_list=Net::CIDR::range2cidr(&quot;192.168.0.0-192.168.0.255&quot;);
    @cidr_list=Net::CIDR::cidradd(&quot;10.0.0.0/8&quot;, @cidr_list);
    @cidr_list=Net::CIDR::cidradd(&quot;192.168.1.0-192.168.1.255&quot;, @cidr_list);
</pre>
<p>The result is a two-element array: (&quot;10.0.0.0/8&quot;, &quot;192.168.0.0/23&quot;). IPv6 addresses are handled in an analogous fashion.</p> <h3>$found=Net::CIDR::cidrlookup($ip, @cidr_list);</h3>
<p>Search for $ip in @cidr_list. $ip can be a single IP address, or a netblock in CIDR or start-finish notation. <b>lookup()</b> returns 1 if $ip overlaps any netblock in @cidr_list, 0 if not.</p> <h3>$ip=Net::CIDR::cidrvalidate($ip);</h3>
<p>Validate whether $ip is a valid IPv4 or IPv6 address, or a CIDR. Returns its validated argument or undef. Spaces are removed, and IPv6 hexadecimal address are converted to lowercase.</p>
<p>$ip with less than four octets gets filled out with additional octets, and the modified value gets returned. This turns &quot;192.168/16&quot; into a proper &quot;192.168.0.0/16&quot;.</p>
<p>If $ip contains a &quot;/&quot;, it must be a valid CIDR, otherwise it must be a valid IPv4 or an IPv6 address.</p>
<p>A technically invalid CIDR, such as &quot;192.168.0.1/24&quot; fails validation, returning undef.</p> <h2>BUGS</h2>
<p>Garbage in, garbage out. Always use <b>cidrvalidate()</b> before doing anything with untrusted input. Otherwise, &quot;slightly&quot; invalid input will work (extraneous whitespace is generally OK), but the functions will croak if you're totally off the wall.</p> <h2>AUTHOR</h2>
<p>Sam Varshavchik &lt;sam@email-scan.com&gt;</p>
<p>With some contributions from David Cantrell &lt;david@cantrell.org.uk&gt; and brian d foy &lt;briandfoy@pobox.com&gt;.</p>
