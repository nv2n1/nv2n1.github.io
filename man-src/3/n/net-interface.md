---
title: "Net::Interface(3)"
name: "net-interface"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-interface/"
description: "Net::Interface – Perl extension to access network interfaces"
---

<p>Net::Interface – Perl extension to access network interfaces</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Interface qw(
        cidr2mask
        full_inet_ntop
        ipV6compress
        mac_bin2hex
        mask2cidr
        net_symbols
        type
        scope
        inet_aton
        inet_ntoa
        inet_pton
        inet_ntop
        :afs
        :pfs
        :ifs
        :iffs
        :iffIN6
        :iftype
        :scope
        :constants
        :inet
        :all
        :lower
        :upper
  );</code></pre><h3>TAGS</h3><pre><code>  Note: tags :afs, :pfs, :constants, :ifs
        include all AF_[family names], PF_[family names] and
        IFxxxx values that exist on this architecture.
        :iffs includes only IFF_xxx values
        :iffIN6 includes IN6_IFF_xxx values on BSD flavored OS's
        :inet includes inet_aton, inet_ntoa,
                inet_pton, inet_ntop
  On platforms that support IPV6, :iftype :scope 
  provide additional attribute screening
  :constants is a deprecated synonym for :ifs</code></pre><p>See Net::Interface::NetSymbols built specifically for this platform for a detailed list and description of all symbols available on this specific architecture and operating systems version.</p><p>By default Net::Interface functions and methods return string IPv6 addresses and MAC addresses in uppercase. To change that to lowercase:</p><pre><code>  use Net::Interface qw(:lower);</code></pre><p>To ensure the current string case behavior even if the default changes:</p><pre><code>  use Net::Interface qw(:upper);</code></pre><h3>FUNCTIONS and METHODS</h3><pre><code>  @all_ifs = Net::Interface-&gt;interfaces();
  $this_if    = Net::Interface-&gt;new('eth0');
  $refresh_if = $any_if-&gt;new();
  $refresh_if = $this_if-&gt;delete($naddr);
  $create_if  = Net::Interface-&gt;new(\%iface_spec);
  @ifnames     = "@all_ifs";
  $if_name_txt = $if-&gt;name;
  print $if,"\n";       # prints the name
  print "@all_ifs\n"    # prints all names
 ---------------------------------------------
        WARNING API CHANGE !
    $naddr = $if-&gt;address([$family],[$index]);
    $naddr = $if-&gt;netmask([$family],[$index]);
    $naddr = $if-&gt;destination([$family],[$index]);
        same as
    $naddr = $if-&gt;broadcast([$family],[$index]);
    @addresses = $if-&gt;address([$family]);
    @netmasks  = $if-&gt;netmask([$family]);
    @destinats = $if-&gt;destination([$family]);
        same as
    @broaddrs  = $if-&gt;broadcast([$family]);
    $bin_mac = $if-&gt;hwaddress($hwaddr);
 ---------------------------------------------
  $val = $if-&gt;flags($val);
  $val = $if-&gt;mtu ($val);
  $val = $if-&gt;metric($val);
  $val = $if=&gt;index();
  $cidr = $if-&gt;mask2cidr([$naddmsk])
  $cidr = mask2cidr($naddrmsk);
  $naddrmsk = cidr2mask($cidr,[family])
  $mac_txt = if-&gt;mac_bin2hex();
  $mac_txt = mac_bin2hex($bin_mac);
  $naddr   = inet_aton($host or $dotquad);
  $dotquad = inet_ntoa($naddr);
  $info = $if-&gt;info();
    for ipV6 only
  $type  = $if-&gt;type([$naddr6]);
  $type  = type($naddr6);
  $scope = $if-&gt;scope([$naddr6]);
  $scope = scope($naddr6);
  $full_ipV6_txt = full_inet_ntop($naddr6);
  $ipV6_txt = inet_ntop($naddr6)
  $naddr6   = inet_pton($ipV6_txt);</code></pre><h2>DESCRIPTION</h2>
<p><b>Net::Interface</b> is a module that allows access to the host network interfaces in a manner similar to <b><i>ifconfig</i></b><i>(8)</i>. Version 1.00 is a complete re-write and includes support for IPV6 as well as the traditional IPV4.</p>
<p>Both read and write access to network device attributes including the creation of new logical and physical interfaces is available where supported by the OS and this module.</p>
<p>NOTE: if your OS is not supported, please feel free to contribute new capabilities, patches, etc.... see: Net::Interface::Developer</p>
<p>ANOTHER NOTE: Many of the operations of <b>Net::Interface</b>, particularly those that set interface values require privileged access to OS resources. Wherever possible, <b>Net::Interface</b> will simply fail <i>softly</i> when there are not adequate privileges to perform the requested operation or where the operation is not supported.</p> <h2>OPERATION</h2>
<p><b>Net::Interface</b> retrieves information about the network devices on its host in a fashion similar to <b><i>ifconfig</i></b><i>(8)</i> running in a terminal window. With <i></i><b><i>ifconfig</i></b><i>(8)</i>, the information is returned to the screen and any additional activity on a particular network device goes on without the knowledge of the user. Similarly, <b>Net::Interface</b> only retrieves information about network devices when methods <i>interfaces</i> and <i>new</i> are invoked. Calls to <i>interfaces</i> retrieves information about all network devices known to the host. Calls to <i>new</i> make the same function call to the host library but rather than returning all the interface net device information to the user, it selects out only information for the specified device. The function call to the OS is the same. This information is cached in the object returned to the user interface and it is from this object that data is returned to the user program.</p>
<p>To continually monitor a particular device, it is necessary to issue repeat calls to <i>new</i>.</p> <h2>SYMBOLS</h2>
<p><b>Net::Interface</b> provide a large number of network interface symbols with a module generated on its build host. These symbols include all of the available AF_xxxx, PF_xxx, IFF_xxx symbols and many more. For a detailed list of all of these symbols, see Net::Interface::NetSymbols.</p> <h3>HINTS and TIPS for use SYMBOLS</h3>
<p>Most of the symbols provided by <b>Net::Interface</b> have dual values.</p>
<p>1) a numeric value when use in arithmetic context and</p>
<p>2) a text value when used in string/text context</p>
<p>Symbols are actually calls to functions. Because of this certain usage rules apply that are not necessarily obvious.</p>
<p>If you make it a practice to build your Perl modules using:</p>

<pre>  #!/usr/bin/perl
  use strict;
</pre>
<p>Then usage of symbols will require that they explicitly be called as functions. i.e.</p>

<pre>  $functval = &amp;AF_INET          is OK
  $functval = AF_INET()         is better
</pre>
<p>The first calling method allows the function to pick up the contents of <b>@_</b><b></b>. This works fine as long as <b></b><b>@_</b><b></b> is empty. Since symbols do not take arguments, when <b></b><b>@_</b><b></b> contains something the symbol call will fail with a message from Perl about inappropriate calling syntax.</p>
<p>If you do not &quot;use strict;&quot; (not recommended) then bare symbols will work just fine in your Perl scripts. You can also imbed your symbols in blocks where <b>strict;</b> is not enforced.</p>

<pre>  {
        no strict;
        $functval = AF_INET
  }
</pre>
<p>Lastly, to access the numeric value of a symbol unconditionally:</p>

<pre>  $numeric = 0 + AF_INET
</pre> <h2>WARNING - API CHANGES</h2>
<p>The following changes have been made to the API. This may <i>BREAK</i> existing code. If you have been using a previous version of Net::Interface you should verify that these API changes do not break your code.</p>
<p><b>NO LONGER SUPPORTED</b></p>
<ul> <li><i>$naddr</i><i>=$if-&gt;address($naddr);</i></li> <li><i>$naddr</i><i>=$if-&gt;netmask($naddr);</i></li> <li><i>$naddr</i><i>=$if-&gt;destination($naddr);</i></li> <li><i>$naddr</i><i>=$if-&gt;broadcast($naddr);</i></li> <li><i>$mac</i><i> = </i><i>$if</i><i>-</i>hwaddress($hwaddr);&gt;</li>
</ul>
<p>Setting address values was never implemented in previous versions of Net::Interface. With this version (where supported) changing an address will be implemented using a hash argument containing the required and optional elements in a manner similar to <b><i>ifconfig</i></b><i>(8)</i>. See:</p>

<pre>        Net::Interface-&gt;new(\%iface_spec);
</pre>
<p><b>NO LONGER SUPPORTED</b></p>
<dl> 
<dt>•</dt> 
<dd><i>($sa_family,$size,$naddr)=$if-&gt;address($naddr);</i></dd>
</dl>
<p>On most platforms, multiple addresses and multiple address families can be assigned to the same interface. The returned data described above conflicts with the requirement to report multiple addresses for a particular interface. In addition, the returned information only reflected the attributes of the <i>FIRST</i> address assigned to the device where there could be many of mixed families. i.e. AF_INET, AF_INET6, and perhaps more as the capabilities of this module are enhanced to support additional address families.</p>
<p>The API has been changed to reflect this reality and the need to report multiple addresses on the same interface.</p>

<pre>        @addresses = $if-&gt;address([$family]);
</pre>
<p>The new API is described in detail later in this document.</p>
<p><b>NO LONGER SUPPORTED</b></p>
<dl> 
<dt>•</dt> 
<dd><i>($sa_family,$size,$hwaddr)=$if-&gt;hwaddress($hwaddr);</i></dd>
</dl>
<p>As in the preceding case, it is not possible to accurately report the address family attributes of an interface which may support assignments of more than one address from differing address families.</p>

<pre>        see: if-&gt;info();
</pre> <h2>METHODS</h2>
<p>Brackets [] indicates an optional parameter.</p>
<p>The return value for <i>SET</i> attempts on systems that do not support the operation is not settled. Current practice is to silently ignore the set request. This may change so don't count on this behavior.</p>
<p>Unless otherwise specified, errors for all methods return either <b>undef</b> or and empty array depending on the expected return context.</p>
<ul> <li><i>-&gt;</i><b><i>interfaces()</i></b><i>;</i> <p>Returns a list of interface objects for each interface that supports IPV4 or IPV6.</p> <p>On failure, returns an empty list.</p>  <pre>    usage:
        @all_ifs = Net::Interface-&gt;interfaces();
        foreach my $if (@all_ifs) {
          $if_name = $if-&gt;name;
            or
          print $if, &quot;\n&quot;;      # (overloaded)
        }
    Get or Set (where supported)
        $old_mtu = $if-&gt;mtu($new_mtu);
        $old_metric = $if-&gt;metric($new_metric);
    etc...
    </pre> </li> <li><i>-&gt;</i><b><i>new()</i></b><i>;</i> has multiple calling invocations. <p>This method will refresh the data for an existing interface OR it can modify and existing interface OR it can create a new interface or alias.</p> </li>
</ul> <ul> <li>$this_if = <i>-&gt;new('eth0');</i> <p>Same as <i>-&gt;interfaces</i> above except for a single known interface. An interface object is returned for the specific logical device requested.</p> <p>On failure return <b>undef</b></p> </li> <li>$refresh_if = <i>-&gt;</i><b><i>new()</i></b><i>;</i> <p>The a new (refreshed) interface object is returned for the same logical device.</p> </li> <li>$new_if = <i>-&gt;new(%iface_spec);</i></li> <li>$new_if = <i>-&gt;new(\%iface_spec);</i> <p>A logical device is created or updated. The specification is contained in a hash table that is passed to <i>new</i> either directly or as a reference.</p> <p>The interface specification is architecture dependent. For example, adding an address to an existing interface.</p>  <pre>        i.e.    Linux
  $iface_spec = {
        name      =&gt; 'eth0:0',
        address   =&gt; inet_aton('192.168.1.2'),
        netmask   =&gt; inet_aton('255.255.255.0),
  # netmask may be optionally specified as:
  #     cidr      =&gt; 24,
        broadcast =&gt; inet_aton('192.168.1.255),
  # optional values, defaults shown
        metric    =&gt; 1,
        mtu       =&gt; 1500,
  };
    </pre> <p>The address family is determined by inspection of the size of the address.</p>  <pre>        i.e.    BSD variants
  $iface_spec = {
        name      =&gt; 'eth0',    # primary interface
        alias     =&gt; inet_aton('192.168.1.2'),
        netmask   =&gt; inet_aton('255.255.255.255),
  # netmask may be optionally specified as:
  #     cidr      =&gt; 32,
  # optional values, defaults shown
        metric    =&gt; 1,
        mtu       =&gt; 1500,
  };
    </pre> <p>The keyword <b>alias</b> says not to change the primary interface but instead to add an address to the interface.</p> </li>
</ul> 
<ul> <li>$refresh_if = <i>-&gt;delete($naddr);</i> <p>Removes and address from an interface where supported.</p> </li> <li><i>-&gt;</i><b><i>name()</i></b><i>;</i> <p>Return the <b>name</b> of the interface.</p> </li> <li><i>-&gt;address([$family],[$index]);</i> <p><b>SCALAR context</b></p> <p>Get the interface specified by the optional $family and $index.</p> <p>Absent a $family and $index, the first available interface for the family AF_INET (or if not present AF_INET6) will be returned.</p> <p>NOTE: this is not a definitive response. The OS may report the interfaces in any order. Usually the primary interface is reported first but this is not guaranteed. Use ARRAY context instead to get all addresses.</p> <p><b>ARRAY context</b></p> <p>Returns a list of addresses assigned to this interface.</p> <p>If a $family is not specified then AF_INET is assumed or AF_INET6 if there are no AF_INET addresses present.</p> </li> <li><i>-&gt;netmask([$family],[$index]);</i> <p>Similar to <i>-&gt;address([$family],[$index]);</i> above. Netmasks are reported in the same order as the addresses above, in matching positions in the returned array.</p> </li> <li><i>-&gt;destination([$family],[$index]);</i></li> <li><i>-&gt;broadcast([$family],[$index]);</i> <p>These to methods are identical in execution. The returned address attribute(s) will be destination or broadcast addresses depending on the status of the POINTOPOINT flag.</p> <p>Similar to <i>-&gt;address([$family],[$index]);</i> above. If an address attribute is unknown, the array slot will contain <i>undef</i>.</p> </li> <li><i>-&gt;hwaddress([$hwaddr]);</i> <p>Returns the binary value of the MAC address for the interface. Optionally, where supported, it allows setting of the MAC address.</p>  <pre>  i.e.  $old_binmac = $if-&gt;hwaddress($new_binmac);
        $new_binmac = $if-&gt;hwaddress();
    </pre> </li> <li><i>-&gt;flags([$new_flags]);</i> <p>Get or Set (where supported) the flags on the interface.</p>  <pre>        i.e. down an interface.
        $flags  = $if-&gt;flags();
        $mask   = ~IFF_UP;
        $old_fg = $if-&gt;flags($flags &amp; $mask);
        $flags  = $if-&gt;flags();
        UPDATES the if object
    </pre> <p>NOTE: returns undef if the interface is down or not configured.</p> </li> <li><i>-&gt;mtu([$new_mtu]);</i> <p>Get or Set (where supported) the mtu of the interface.</p>  <pre>        $mtu = $if-&gt;mtu();
        $old_mtu = $if-&gt;mtu($new_mtu);
        UPDATES the if object
    </pre> <p>NOTE: returns undef if the interface is down or not configured.</p> </li> <li><i>-&gt;metric([$new_metric]);</i> <p>Get or Set (where supported) the metric for the interface.</p>  <pre>        $metric = $if-&gt;metric();
        $old_metric = $if-&gt;metric($new_metric);
        UPDATES the if object
    </pre> <p>NOTE: returns undef if the interface is down or not configured.</p> </li> <li><i>-&gt;</i><b><i>index()</i></b><i>;</i> <p>Get the interface index, not to be confused with the index number of the IP assigned to a particular index.</p> <p>There is no provision to SET the index.</p>  <pre>        $index = $if-&gt;index();
    </pre> </li> <li><i>-&gt;mask2cidr([$naddrmsk]);</i></li> <li>$cidr = mask2cidr($naddrmsk); <p>Returns the CIDR (prefix length) for the netmask $naddrmsk.</p> <p>When no <i>$naddrmsk</i><i></i> is specified the method will return the first address in the first family starting with AF_INET, AF_INET6, etc... This is particularly useful for interfaces with only a single address assigned.</p> <p>May be called as a METHOD or a FUNCTION.</p> </li> <li><i>-&gt;</i><b><i>mac_bin2hex()</i></b><i>;</i></li> <li>$mac_txt = mac_bin2hex($bin_mac); <p>Converts a binary MAC address into hex text.</p>  <pre>  i.e. A1:B2:C3:D4:E5:F6
    </pre> <p>May be called as a METHOD or a FUNCTION.</p> </li> <li><i>-&gt;</i><b><i>info()</i></b><i>;</i> <p>Returns a pointer to a hash containing information about the interface as follows:</p>  <pre>  $info = {
        name    =&gt; 'eth0',
        index   =&gt; 1,
        mtu     =&gt; 1500,
        metric  =&gt; 1,
        flags   =&gt; 1234,
        mac     =&gt; binary_mac_address,
        $fam0   =&gt; {
                number  =&gt; of_addresses,
                size    =&gt; of_address,
        },
        $fam1   =&gt; etc....
  };
  where $famX is one of AF_INET, AF_INET6, etc...
    </pre> </li> <li><i>-&gt;type([$naddr6]);</i></li> <li>$type = type($naddr6); <p><b>ipV6</b> method. Returns attributes of an IPV6 address that may be tested with these bit masks:</p>  <pre>  IPV6_ADDR_ANY                 unknown
  IPV6_ADDR_UNICAST             unicast
  IPV6_ADDR_MULTICAST           multicast
  IPV6_ADDR_ANYCAST             anycast
  IPV6_ADDR_LOOPBACK            loopback
  IPV6_ADDR_LINKLOCAL           link-local
  IPV6_ADDR_SITELOCAL           site-local
  IPV6_ADDR_COMPATv4            compat-v4
  IPV6_ADDR_SCOPE_MASK          scope-mask
  IPV6_ADDR_MAPPED              mapped
  IPV6_ADDR_RESERVED            reserved
  IPV6_ADDR_ULUA                uniq-lcl-unicast
  IPV6_ADDR_6TO4                6to4
  IPV6_ADDR_6BONE               6bone
  IPV6_ADDR_AGU                 global-unicast
  IPV6_ADDR_UNSPECIFIED         unspecified
  IPV6_ADDR_SOLICITED_NODE      solicited-node
  IPV6_ADDR_ISATAP              ISATAP
  IPV6_ADDR_PRODUCTIVE          productive
  IPV6_ADDR_6TO4_MICROSOFT      6to4-ms
  IPV6_ADDR_TEREDO              teredo
  IPV6_ADDR_ORCHID              orchid
  IPV6_ADDR_NON_ROUTE_DOC       non-routeable-doc
    i.e.  if ($type &amp; $mask) {
              print $mask,&quot;\n&quot;;
          ...
    </pre> <p>... will print the string shown to the right of the bit mask.</p> <p>When no <i>$naddr6</i><i></i> is specified the method will return the first AF_INET6 address found. This is particularly useful for interfaces with only a single address assigned.</p> <p>May be called as a METHOD or a FUNCTION with an $naddr6 argument.</p> </li> <li><i>-&gt;scope([$naddr6]);</i></li> <li>$scope = scope($naddr6); <p>Returns the RFC-2373 scope of an IPV6 address that may be equated to these constants.</p>  <pre>  RFC2373_GLOBAL        global-scope    0xE
  RFC2373_ORGLOCAL      org-local       0x8
  RFC2373_SITELOCAL     site-local      0x5
  RFC2373_LINKLOCAL     link-local      0x2
  RFC2373_NODELOCAL     loopback        0x1
    </pre> <p>One additional constant is provided as there is an out of band scope value mapped returned when determining scope. If you want <b>standard</b> RFC2373 scope only, &amp;&amp; the return value with 0xF</p>  <pre>  LINUX_COMPATv4        lx-compat-v4    0x10
    i.e.  if ($scope = $const) {
              print $const,&quot;\n&quot;;
          ...
    </pre> <p>... will print the string shown to the right of the constant.</p> <p>When no <i>$naddr6</i><i></i> is specified the method will return the first AF_INET6 address found. This is particularly useful for interfaces with only a single address assigned.</p> <p>May be called as a METHOD or a FUNCTION with an $naddr6 argument.</p> </li>
</ul> <h2>FUNCTIONS</h2>
<p>Unless otherwise specified, errors for all methods return either <b>undef</b> or and empty array depending on the expected return context.</p>
<ul> <li>$naddr = inet_aton($host or $dotquad); <p>Converts a hostname or dotquad ipV4 address into a packed network address.</p> </li> <li>$dotquad = inet_ntoa($naddr); <p>Convert a binary IPV4 address into a dotquad text string.</p> </li> <li>$ipV6_txt = full_inet_ntop($naddr6);  <pre>  Returns an uncompressed text string for a net6 address.
  i.e.   FE80:02A0:0000:0000:0000:0000:0123:4567
    </pre> </li> <li>$minimized = ipV6compress($ipV6_txt); <p>Compress an ipV6 address to the minimum RFC-1884 format</p>  <pre>  i.e.  FE80:02A0:0000:0000:0000:0000:0123:4567
  to    FE80:2A0::123:4567
    </pre> </li> <li>$ipV6_txt = inet_ntop($naddr6)  <pre>  Returns a minimized RFC-1884 IPV6 address
    </pre> </li> <li>$naddr6 = inet_pton($ipV6_txt); <p>Takes an IPv6 text address of the form described in rfc1884 and returns a naddr6 128 bit binary address string in network order.</p> </li> <li>$cidr = mask2cidr($naddrmsk);</li> <li><i>-&gt;mask2cidr($naddrmsk);</i> <p>Returns the CIDR (prefix length) for the netmask $naddrmsk.</p> <p>May be called as a FUNCTION or a METHOD.</p> </li> <li>$mac_txt = mac_bin2hex($bin_mac);</li> <li><i>-&gt;</i><b><i>mac_bin2hex()</i></b><i>;</i> <p>Converts a binary MAC address into hex text.</p>  <pre>  i.e. A1:B2:C3:D4:E5:F6
    </pre> <p>May be called as a FUNCTION or a METHOD.</p> </li> <li>$type = type($naddr6);</li> <li><i>-&gt;type($naddr6);</i> <p><b>ipV6</b> method. Returns attributes of an IPV6 address that may be tested with the bit masks described in detail in the METHOD section above.</p> <p>May be called as a FUNCTION or a METHOD with an $naddr6 argument.</p> </li> <li>$scope = scope($naddr6);</li> <li><i>-&gt;scope($naddr6);</i> <p>Returns the RFC-2373 scope of an IPV6 address that may be equated module constants described in detail in the METHOD section above.</p> <p>May be called as a FUNCTION or a METHOD with an $naddr6 argument.</p> </li> <li>$symbolptr = <b>net_symbols()</b>; <p>Returns a hash containing most of the network symbols available for this architecture.</p>  <pre>  where $symbolptr = {
        SYMBOL_TEXT =&gt; value,
        ...
  };
    </pre> <p>Most all of these symbols have both a numeric and text value. Perl does the <b>right</b> thing and uses the numeric value in all logic and arithmetic operations and provides the text value for print requests.</p> <p>To print the numeric value:</p>  <pre>  print (0 + &amp;SYMBOL),&quot;\n&quot;;
  i.e.  print (0 + AF_INET()),&quot;\n&quot;;
    </pre> <p>results in the digit <b>2</b> being printed, whereas:</p>  <pre>        print AF_INET,&quot;\n&quot;;
    </pre> <p>results in the string &quot;<b>inet</b>&quot; being printed.</p>  <pre>  NOTE: that many symbols are OS dependent. Do not use 
        numeric values in your code, instead use the symbol.
  i.e. AF_INET, AF_INET6, AF_LINK, etc...
    </pre> </li>
</ul> <h2>PREREQUISITES</h2>
<p>To build Net::Interface, it is necessary to have kernel development libriaries installed on the build system. Systems such as Ubuntu, FreeBSD, etc... do NOT come with these libraries installed.</p>
<p>Your build system must have a fully populated directory</p>

<pre>    /usr/include/sys
</pre>
<p>Missing header files in the above directory will produce errors saying that symbols such as AF_INET and PF_INET are missing.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This version of Net::Interface has been completely rewritten and updated to include support for IPV6. Credit should be given to the original author</p>

<pre>        Stephen Zander &lt;gibreel@pobox.com&gt;
</pre>
<p>for conceiving the idea behind Net::Interface and to the work done by</p>

<pre>        Jerrad Pierce jpierce@cpan.org
</pre>
<p>on the maintenance and improvements to the original version.</p>
<p>Thanks also go to</p>

<pre>        Jens Rehsack &lt;rehsack@web.de&gt;
</pre>
<p>for inspiring me to create this updated version and for his assistance in vetting the design concepts and loads of other helpful things.</p>
<p>The following functions are used in whole or in part as include files to Interface.xs. The copyright (same as Perl itself) is include in the file.</p>

<pre>    file:              functions:
  miniSocketXS.c  inet_aton, inet_ntoa
</pre>
<p>inet_aton, inet_ntoa are from the perl-5.8.0 release by Larry Wall, copyright 1989-2002. inet_aton, inet_ntoa code is current through perl-5.9.3 release. Thank you Larry for making PERL possible for all of us.</p> <h2>COPYRIGHT 2008-2016 Michael Robinton &lt;michael@bizsystems.com&gt;</h2>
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
        59 Temple Place, Suite 330
        Boston, MA  02111-1307, USA
</pre>
<p>or visit their web page on the internet at:</p>

<pre>        http://www.gnu.org/copyleft/gpl.html.
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8), Net::Interface::NetSymbols, Net::Interface::Developer</p>
