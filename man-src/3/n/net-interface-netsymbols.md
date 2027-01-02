---
title: "Net::Interface::NetSymbols(3)"
name: "net-interface-netsymbols"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-interface-netsymbols/"
description: "Net::Interface::NetSymbols – AF_ PF_ IFxxx type symbols"
---

<p>Net::Interface::NetSymbols – AF_ PF_ IFxxx type symbols</p> <h2>SYNOPSIS</h2>
<p>This module is built for this specific architecture during the make process using inst/netsymbols.pl. Do not edit this module, edit inst/netsymbols.pl instead.</p><p>This module contains symbols arrays only for use by Net::Interface, in all other respects it is NOT functional. It contains documentation and data arrays for this specific architecture.</p><p>NOTE: WARNING !!</p><pre><code>     usage is Net::Interface</code></pre><p>NOT Net::Interface::NetSymbols</p><p>use Net::Interface qw(</p><pre><code>        Net::Interface::NetSymbols::NI_ENDVAL();
        Net::Interface::NetSymbols::NI_UNIQUE();
AF_UNSPEC AF_FILE AF_LOCAL AF_UNIX AF_INET AF_AX25 AF_IPX AF_APPLETALK AF_X25 AF_INET6 AF_ROSE AF_DECnet AF_PACKET AF_ROUTE AF_ASH AF_ECONET AF_MAX</code></pre><p>PF_UNSPEC PF_FILE PF_LOCAL PF_UNIX PF_INET PF_AX25 PF_IPX PF_APPLETALK PF_X25 PF_INET6 PF_ROSE PF_DECnet PF_PACKET PF_ROUTE PF_ASH PF_ECONET PF_MAX</p><p>IFF_ALLMULTI IFF_AUTOMEDIA IFF_BROADCAST IFF_DEBUG IFF_DYNAMIC IFF_LOOPBACK IFF_MASTER IFF_MULTICAST IFF_NOARP IFF_NOTRAILERS IFF_POINTOPOINT IFF_PORTSEL IFF_PROMISC IFF_RUNNING IFF_SLAVE IFF_UP IFHWADDRLEN IFNAMSIZ IF_NAMESIZE</p><p>IFF_ALLMULTI IFF_AUTOMEDIA IFF_BROADCAST IFF_DEBUG IFF_DYNAMIC IFF_LOOPBACK IFF_MASTER IFF_MULTICAST IFF_NOARP IFF_NOTRAILERS IFF_POINTOPOINT IFF_PORTSEL IFF_PROMISC IFF_RUNNING IFF_SLAVE IFF_UP</p><p>:all :afs :pfs :ifs :iffs :iftype :scope</p><pre><code>);</code></pre><h2>DESCRIPTION</h2>
<p>All of the AF_XXX and PF_XXX symbols available in local &quot;sys/socket.h&quot; plus usual aliases for AF_LOCAL i.e. (AF_FILE AF_UNIX PF_LOCAL PF_FILE PF_UNIX)</p>
<p>All of the IFxxxx and IN6_IF symbols in &quot;net/if.h, netinet/in.h, netinet/in_var.h&quot; and their includes.</p>
<p>Symbols may be accessed for their numeric value or their string name.</p>

<pre>  i.e.  if ($family == AF_INET)
            do something...
    or  print AF_INET
    will product the string &quot;inet&quot;
</pre>
<p>The same holds true for:</p>

<pre>        printf(&quot;family is %s&quot;,AF_INET);
    or  sprint(&quot;family is %s&quot;,AF_INET);
</pre>
<p>To print the numeric value of the SYMBOL do:</p>

<pre>        print (0 + SYMBOL), &quot;\n&quot;;
</pre>
<p>On systems supporting IPV6, these additional symbols are available which may be applied to the address <i>type</i> to determine the address attributes.</p>

<pre>    IPV6_ADDR_ANY               unknown
    IPV6_ADDR_UNICAST           unicast
    IPV6_ADDR_MULTICAST         multicast
    IPV6_ADDR_ANYCAST           anycast
    IPV6_ADDR_LOOPBACK          loopback
    IPV6_ADDR_LINKLOCAL         link-local
    IPV6_ADDR_SITELOCAL         site-local
    IPV6_ADDR_COMPATv4          compat-v4
    IPV6_ADDR_SCOPE_MASK        scope-mask
    IPV6_ADDR_MAPPED            mapped
    IPV6_ADDR_RESERVED          reserved
    IPV6_ADDR_ULUA              uniq-lcl-unicast
    IPV6_ADDR_6TO4              6to4
    IPV6_ADDR_6BONE             6bone
    IPV6_ADDR_AGU               global-unicast
    IPV6_ADDR_UNSPECIFIED       unspecified
    IPV6_ADDR_SOLICITED_NODE    solicited-node
    IPV6_ADDR_ISATAP            ISATAP
    IPV6_ADDR_PRODUCTIVE        productive
    IPV6_ADDR_6TO4_MICROSOFT    6to4-ms
    IPV6_ADDR_TEREDO            teredo
    IPV6_ADDR_ORCHID            orchid
    IPV6_ADDR_NON_ROUTE_DOC     non-routeable-doc
    if ($type &amp; IPV6_ADDR_xxxx) {
        print IPV6_ADDR_xxxx,&quot;\n&quot;;
    }
</pre>
<p>These symbols may be equated to the <i>scope</i> of the address.</p>

<pre>    RFC2373_GLOBAL              global-scope
    RFC2373_ORGLOCAL            org-local
    RFC2373_SITELOCAL           site-local
    RFC2373_LINKLOCAL           link-local
    RFC2373_NODELOCAL           loopback
    LINUX_COMPATv4              lx-compat-v4
    if ($scope eq RFC2373_xxxx) {
        print RFC2373_xxxx,&quot;\n&quot;;
    }
</pre>
<ul> <li>:all	Import all symbols</li> <li>:afs	Import all AF_XXX symbols</li> <li>:pfs	Import all PF_XXX symbols</li> <li>:ifs	Import all IFxxxx symbols</li> <li>:iffs	Import all IFF symbols</li> <li>:iftype	Import all IPV6 type symbols</li> <li>:scope	Import all IPV6 scope symbols</li>
</ul> <h2>non EXPORT functions</h2>
<ul> <li><b>Net::Interface::NetSymbols::NI_ENDVAL()</b>; <p>Reports the highest symbol value +1 of :all symbols above. Used for testing.</p> </li> <li><b>Net::Interface::NetSymbols::NI_UNIQUE()</b>; <p>Returns a hash pointer to the AF_ or PF_ symbol values mapped to their character strings as defined for this architecture.</p>  <pre>  i.e.
        0       =&gt; 'PF_UNSPEC',
        1       =&gt; 'PF_LOCAL',
        2       =&gt; 'PF_INET',
        3       =&gt; 'PF_AX25',
        4       =&gt; 'PF_IPX',
        5       =&gt; 'PF_APPLETALK',
        9       =&gt; 'PF_X25',
        10      =&gt; 'PF_INET6',
        11      =&gt; 'PF_ROSE',
        12      =&gt; 'PF_DECnet',
        17      =&gt; 'PF_PACKET',
        18      =&gt; 'PF_ASH',
        19      =&gt; 'PF_ECONET',
        46      =&gt; 'PF_MAX',
    </pre> </li>
</ul>  <h2>COPYRIGHT	2008-2009</h2>
<p>Michael Robinton, all rights reserved.</p>
<p>This library is free software. You can distribute it and/or modify it under the same terms as Perl itself.</p>
