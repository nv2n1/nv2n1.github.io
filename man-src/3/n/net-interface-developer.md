---
title: "Net::Interface::Developer(3)"
name: "net-interface-developer"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-interface-developer/"
description: "Net::Interface::Developer – api, notes, hints"
---

<p>Net::Interface::Developer – api, notes, hints</p> <h2>DESCRIPTION</h2>
<p>This contains development notes and API documentation for the Net::Interface module. It is hoped that others will help fill in the missing pieces for OS's and address families that are currently unsupported.</p> <h2>ARCHITECTURE</h2>
<p>Net::Interface gathers information about the network interfaces in an OS independent fashion by first attempting to use &quot;getifaddrs&quot; if &quot;getifaddrs&quot; is not supported on the OS it falls back to using system &quot;ioctl's&quot; and the &quot;ifreq, in6_ifreq, lifreq&quot; structures defined on the local host. Linux differs somewhat since ipV6 information is available only directly from the kernel on older versions where &quot;getifaddrs&quot; is not available. The &quot;ifreq&quot; and friends information is used to generate a &quot;getifaddrs&quot; response.</p>
<p>Herein lies the need for continued development by the opensource community. Many OS's have peculiar &quot;ioctl&quot; variants and SIOC's variants that require unique code solutions. I'm sure that all of them are not presently included.</p>
<p>Net::Interface is built in 5 layers, listed below from the base up.</p> <h3>description:	files		code</h3> <h3>1) AF_xxx families: ni_af_inetcommon.c	(C)</h3>
<p>Code modules for AF families. Currently supported are AF_INET, AF_INET6. There is partial support for AF_LINK and AF_PACKET for retrieval of MAC address from the interface where it is needed. Where the code is reasonably universal for a particular address family and the methods used to retrieve the information from the OS, it resides in an af_xxxx.c file.</p> <h3>2) IFREQ families: ni_xx_ifreq.c	(C)</h3>
<p>Code modules for IFREQ families. Currently supported are:</p>
<ul> <li>&quot;ifreq&quot; ni_ifreq.c <p>Provides support for retrieval of ipV4 information. The structure &quot;ifreq&quot; does not provide enough space to return data about socket address families larger than &quot;struct sockaddr&quot;. All known operating systems support this flavor of data retrieval. ni_ifreq.c makes use of calls to ni_af_inet.c</p> </li> <li>&quot;in6_ifreq&quot; ni_in6_ifreq.c <p>Provides support for retrieval of both ipV4 and ipV6 information. &quot;in6_ifreq&quot; uses &quot;struct sockaddr_storage&quot; rather than the smaller &quot;struct sockaddr&quot; that is used in &quot;ifreq&quot;. This code modules support variants of the BSD operating system and a few others. ni_in6_ifreq makes use of calls to ni_af_inetcommon.c</p> </li> <li>&quot;lifreq&quot; ni_lifreq.c <p>Provides support for retrieval of both ipV4 and ipV6 information. &quot;lifreq&quot; has a custom format unique to the SUN operating systems. Pretty much everything in it, while similar to the two previous code modules, is custom.</p> </li> <li>&quot;linuxproc&quot; ni_linuxproc.c <p>Provides support for retrieval of both ipV4 and ipV6 information. &quot;linuxproc&quot; uses calls to ni_af_inet.c to get ipV4 information int &quot;getifaddrs&quot; format and custom code to collect similarly formatted ipV6 information directly from the /proc file system. It then performs a merge on these two data sets to put them into proper order and add <b>fake</b> AF_LINK or AF_PACKET records to provide &quot;getifaddrs&quot; compatiable access to the MAC address through the returned &quot;struct ifaddrs&quot; array.</p> </li>
</ul> <h3>3) &quot;getifaddrs&quot; ni_getifaddrs.c	(C)</h3>
<p>The &quot;getifaddrs&quot; code module contains the decision mechanism for how data is retrieved for a particular build of Net::Interface. At build time, portions of the code are #ifdef'd in/out depending on the availabiltiy of resource from the underlying OS. In addition, at run time, if the system does not have native &quot;getifaddrs&quot; then a decision tree is used depending on the response to calls for data to the various code modules described in section 2).</p> <h3>4) Sub-system Interface.xs	(PERLXS)</h3>
<p>This file asks for the data about the interfaces with a generic call to &quot;getifaddrs&quot;. The data returned resides in memory allocated by the OS and must be freed or a memory leak will result as it is not tracked by Perl's garbage collector. &quot;Interface.xs&quot; moves the interface data from allocated memory to Perl managed memory where it can be reclaimed by the garbage collection mechanism if/when the user space program turns it loose. This eliminates the need for a &quot;close&quot; operation to free the OS's allocated memory.</p> <h3>5) User space Interface.pm	(Perl)</h3> <h2>DATA FLOW BLOCK DIAGRAM</h2>
<p>The pure perl portion of this module performs most of the presentation operations for the user that are published in the API for Net::Interface.</p>

<pre>        *\  \  \    |    /  /  /*
        *      user space       *
        *************************
                    ^                                Net::Interface
                    |                           Architecture Block Diagram
                    v
        *************************
        *      Interface.pm     *
        *************************
                    |
        *************************
        *      Interface.xs     *
        *************************
                    |
        *************************               *************************       
        *   system getifaddrs   *               *      ni_getifreqs     *
        *          via          *&lt;-if missing -&gt;*           via         *
        *   (ni_getifaddrer.c)  *               *    (ni_ifreq.c)       *
        *************************               *    (ni_lifreq.c)      *
                                                *    (ni_in6_ifreq.c)   *
                                                *    (ni_linuxproc.c)   *
                                                *************************
                                                            |
                                                *************************
                                                *  (ni_af_inetcommon.c) *
                                                *************************
</pre> <h2>DEVELOPER API</h2>
<p>Access to the pieces of code in the block diagram above are available through a developer API. These codes snippets from Interfaces.xs describe the access.</p>

<pre> void
 __developer(ref)
        SV *ref
    ALIAS:
        d_ni_ifreq      = NI_IFREQ
        d_ni_lifreq     = NI_LIFREQ
        d_ni_in6_ifreq  = NI_IN6_IFREQ
        d_ni_linuxproc  = NI_LINUXPROC
    PREINIT:
        char * process;
        int er = ni_developer(ix);
</pre>
<p><b>and.....</b></p>

<pre> void
 gifaddrs_base(ref)
        SV * ref
    ALIAS:
 #      base            = 0
        gifa_ifreq      = NI_IFREQ
        gifa_lifreq     = NI_LIFREQ
        gifa_in6_ifreq  = NI_IN6_IFREQ
        gifa_linuxproc  = NI_LINUXPROC
    PREINIT:
        struct ifaddrs * ifap;
        int rv;
    CODE:
        if ((rv = ni_getifaddrs(&amp;ifap,ix)) == -1) {
            printf(&quot;failed PUNT!\n&quot;);
            XSRETURN_EMPTY;
</pre>
<p>Both function sets result in a printed description to the terminal window to facilitate code creation and debug. Currently the <b>ref</b> is unused. It is expected that future development will modify or add to function access.</p>

<pre>  # test.pl for developer
  #
  use strict;
  use Net::Interface;
  # to call OS native getifaddrs if present
  print &quot;\nifreq\n&quot;;  gifaddrs_base Net::Interface();
  # to call ni_linuxproc fallback getifaddrs
  print &quot;\nlxp\n&quot;;    gifa_linuxproc Net::Interface();
  # to call ni_linuxproc ifreq emulation
  print &quot;\nglxp\n&quot;;   d_ni_linuxproc Net::Interface();
</pre>
<p>See: test.pl.developer</p> <h2>DEVELOPER API DESCRIPTION</h2>
<p>If you have gotten this far, it is time to read some of the code. AF_familes and IFREQ_families are accessed through constructor structs found at the bottom of each of the ni_af_xxx and ni_xx_ifreq source files. Their vectoring components are described in &quot;ni_func.h&quot; near the bottom and in &quot;ni_util.c&quot; in the section labeled <b>constructor registration</b> the essence of which is described here.</p>

<pre>  struct ni_ifconf_flavor * ni_ifcf_get(enum ni_FLAVOR type)
  struct ni_ifconf_flavor * ni_safe_ifcf_get(enum ni_FLAVOR type);
  nifp = ni_ifcf_get(NI_IFREQ);
</pre>
<p>Returns a pointer &quot;nifp&quot; to the structure for a particular flavor of <b>ifreq</b>. If a flavor is unsupported on a particular architecture a NULL is returned by the first invocation and NI_IFREQ by the second. Currently supported flavors are:</p>

<pre>  enum ni_FLAVOR {
        NI_NULL,        reserved for the getifaddrs base system call
        NI_IFREQ,
        NI_LIFREQ,
        NI_IN6_IFREQ,
        NI_LINUXPROC
  };
  struct ni_ifconf_flavor {
    enum ni_FLAVOR              ni_type;
    int                         (*gifaddrs)
    int                         siocgifindex;  
    int                         siocsifaddr;   
    int                         siocgifaddr;   
    int                         siocdifaddr;   
    int                         siocaifaddr;   
    int                         siocsifdstaddr;
    int                         siocgifdstaddr;
    int                         siocsifflags;
    int                         siocgifflags;
    int                         siocsifmtu;
    int                         siocgifmtu;
    int                         siocsifbrdaddr;
    int                         siocgifbrdaddr;
    int                         siocsifnetmask;
    int                         siocgifnetmask;
    int                         siocsifmetric;
    int                         siocgifmetric;
    int                         ifr_offset;
    void                        (*fifaddrs)      howto free ifaddrs
    int                         (*refreshifr)    howto refresh ifreq
    void *                      (*getifreqs)     howto get ifreq
    int                         (*developer)     developer access
    struct ni_ifconf_flavor *   ni_ifcf_next;
  };
</pre> <h2>MACROS</h2>
<dl> 
<dt>NI_PRINT_MAC(u_char * hex_mac_string);</dt> 
<dd> <pre>  printf statement for terminal output of the form
        XX:XX:XX:XX:XX:XX:XX:XX
    </pre> </dd> 
<dt>NI_MAC_NOT_ZERO(u_char * hex_mac_string)</dt> 
<dd> <pre>  if( NI_MAC_NOT_ZERO(macp))
        do something
    </pre> </dd> 
<dt>NI_PRINT_IPV6(struct sin6_addr);</dt> 
<dd> <pre>  Takes an argument of the form sockaddr_in6.sin6_addr and prints
        XXXX:XXXX:XXXX:XXXX:XXXX:XXXX:XXXX:XXXX
    </pre> </dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt>int ni_clos_reopn_dgrm(int fd, int af)</dt> 
<dd>Closes and then opens an &quot;ioctl&quot; socket of type SOCK_DGRAM and returns the socket value. If the socket value is NEGATIVE, no close is attempted an the call is equivalent to:  <pre>  socket(af,SOCK_DGRAM,0)
    </pre> </dd> 
<dt>void ni_gifa_free(struct ifaddrs * ifap, int flavor)</dt> 
<dd>Use the appropriate free memory function call depending on the flavor of the getifaddrs function that returned the ifaddrs structure list.</dd> 
<dt>int nifreq_gifaddrs(struct ifaddrs **ifap, struct ni_ifconf_flavor *nifp)</dt> 
<dd>Our semi-standard version of &quot;getifaddrs&quot; used by OS's that provide &quot;ifreq&quot; and &quot;in6_ifreq&quot;. <p>NOTE: all calls to &quot;getifaddrs&quot; return -1 on failure and and the FLAVOR as enumerated above on success.</p>  <pre>  i.e. NI_NULL for the native getifaddrs, NI_IFREQ, NI_LINUXPROC, etc...
    </pre> </dd> 
<dt>uint32_t ni_ipv6addr_gettype(struct in6_addr * in6p)</dt> 
<dd>Extracts information about the type of ipV6 address. The returned value may be passed to the NEXT function call to print.</dd> 
<dt>int ni_lx_map2scope(int lscope)</dt> 
<dd>This function maps <i>Linux</i> style scope bits to their RFC-2373 equivalent.  <pre>    scope flags rfc-2373
        0       reserved
        1    node-local (aka loopback, interface-local)
        2    link-local
        3       unassigned
        4       unassigned
        5    site-local
        6       unassigned
        7       unassigned
        8    organization-local
        9       unassigned
        A       unassigned
        B       unassigned
        C       unassigned
        D       unassigned
        E    global scope
        F       reserved
      Linux   rfc-2372                
     0x0000     0xe     GLOBAL
     0x0010u    0x1     NODELOCAL, LOOPBACK, INTERFACELOCAL
     0x0020u    0x2     LINKLOCAL
     0x0040u    0x5     SITELOCAL
    </pre> </dd> 
<dt>void ni_linux_scope2txt(uint32_t type)</dt> 
<dd>Print information about an ipV6 address for each bit present in &quot;type&quot;.  <pre>  const ni_iff_t ni_lx_type2txt[] = {
        { IPV6_ADDR_ANY,                &quot;unknown&quot; },
        { IPV6_ADDR_UNICAST,            &quot;unicast&quot; },
        { IPV6_ADDR_MULTICAST,          &quot;multicast&quot; },
        { IPV6_ADDR_ANYCAST,            &quot;anycast&quot; },
        { IPV6_ADDR_LOOPBACK,           &quot;loopback&quot; },
        { IPV6_ADDR_LINKLOCAL,          &quot;link-local&quot; },
        { IPV6_ADDR_SITELOCAL,          &quot;site-local&quot; },
        { IPV6_ADDR_COMPATv4,           &quot;compat-v4&quot; },
        { IPV6_ADDR_SCOPE_MASK,         &quot;scope-mask&quot; },
        { IPV6_ADDR_MAPPED,             &quot;mapped&quot; },
        { IPV6_ADDR_RESERVED,           &quot;reserved&quot; },
        { IPV6_ADDR_ULUA,               &quot;uniq-lcl-unicast&quot; },
        { IPV6_ADDR_6TO4,               &quot;6to4&quot; },
        { IPV6_ADDR_6BONE,              &quot;6bone&quot; },
        { IPV6_ADDR_AGU,                &quot;global-unicast&quot; },
        { IPV6_ADDR_UNSPECIFIED,        &quot;unspecified&quot; },
        { IPV6_ADDR_SOLICITED_NODE,     &quot;solicited-node&quot; },
        { IPV6_ADDR_ISATAP,             &quot;ISATAP&quot; },
        { IPV6_ADDR_PRODUCTIVE,         &quot;productive&quot; },
        { IPV6_ADDR_6TO4_MICROSOFT,     &quot;6to4-ms&quot; },
        { IPV6_ADDR_TEREDO,             &quot;teredo&quot; },
        { IPV6_ADDR_ORCHID,             &quot;orchid&quot; },
        { IPV6_ADDR_NON_ROUTE_DOC,      &quot;non-routeable-doc&quot; }
  };
    </pre> </dd> 
<dt>int <b>ni_sizeof_type2txt()</b></dt> 
<dd>Returns the size of the above table.</dd> 
<dt>u_int ni_get_scopeid(struct sockaddr_in6 * sin6)</dt> 
<dd>On systems using KAME, this function extracts and returns the scope from field 2 of the ipV6 address and sets fields 2,3 to zero. On all other systems it returns  <pre>        sin6-&gt;sin6_scopeid
   scope flags     rfc-2373
        0         reserved
        1       node-local
        2       link-local
        3         unassigned
        4         unassigned
        5       site-local
        6         unassigned
        7         unassigned
        8       organization-local
        9         unassigned
        A         unassigned
        B         unassigned
        C         unassigned
        D         unassigned
        E       global scope
        F         reserved
    </pre> </dd> 
<dt>void * ni_memdup(void *memp, int size)</dt> 
<dd>Allocate memory of for <b>size</b> and copy contents from <b>memp</b>. Returns NULL on error and sets <b>errno</b> to ENOMEM.</dd> 
<dt>void ni_plen2mask(void * in_addr, int plen, int sizeofaddr)</dt> 
<dd>Create a NETMASK string from a prefix length <p>For ipV4: ni_plen2mask(&amp;in_addr, cidr, sizeof(struct in_addr));</p> <p>For ipV6: ni_plen2mask(&amp;in6_addr, cidr, sizeof(struct in6_addr));</p> </dd> 
<dt>int ni_prefix(void * ap, int len, int size)</dt> 
<dd>Calculated the prefix length for a NETMASK where *ap points to the binary representation of the NETMASK and size is the number of bytes in the mask. <p>For ipV4: ni_prefix(&amp;in_addr,sizeof(struct in_addr));</p> <p>For ipV6: ni_prefix(&amp;in6_addr,sizeof(struct(in6_addr));</p> </dd> 
<dt>int ni_refresh_ifreq(int fd, struct ifconf *ifc, void **oifr, void **olifr, struct ni_ifconf_flavor * nifp)</dt> 
<dd>Some OS lose scope on the particular device/addr handle when certain ioctl's are performed. This function refreshs the ifconf chain and positions the pointers in the exact same spot with fresh scope. <p>See ni_in6_ifreq.c and ni_af_net6.c for usage. Search for the string <b>refreshifr</b>. Code snippit looks like:</p>  <pre>        nifp-&gt;refreshir
    </pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<pre>        Copyright 2008-2009 - Michael Robinton
</pre>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License in the file named &quot;Copying&quot; for more details.</p>
<p>You should also have received a copy of the GNU General Public License along with this program in the file named &quot;Copying&quot;. If not, write to the</p>

<pre>        Free Software Foundation, Inc.
        59 Temple Place, Suite 330
        Boston, MA  02111-1307, USA
</pre>
<p>or visit their web page on the internet at:</p>

<pre>        http://www.gnu.org/copyleft/gpl.html.
</pre>
