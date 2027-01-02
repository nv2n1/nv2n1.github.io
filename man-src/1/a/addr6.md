---
title: "addr6(1)"
name: "addr6"
section: "1"
letter: "a"
url: "/docs/linux/man/1-addr6/"
description: "addr6 – An IPv6 address analysis and manipulation tool"
---

<p>addr6 – An IPv6 address analysis and manipulation tool</p> <h2>SYNOPSIS</h2>
<pre><code>addr6 [-a IPV6_ADDR -i] [-d] [-d] [-q] [-s] [-j PREFIX] [-b TYPE] [-k SCOPE] [-w UNICAST_TYPE] [-g IID_TYPE] [-J PREFIX] [-B TYPE] [-K SCOPE] [-W UNICAST_TYPE] [-G IID_TYPE] [-v] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>addr6</b> is an IPv6 address analysis tool tool. It can employed identify the address type/scope, and infer the type of Interface ID employed by an IPv6 address. Additionally, <b>addr6</b> can also produce statistics about a set of IPv6 addresses.</p>
<p><b>addr6</b> can filter lists of IPv6 addresses based on a number of criteria (address type, address scope, prefixes, duplicate addresses, etc.). There are two types of filters: &quot;block filters&quot; and &quot;accept filters&quot;. If any &quot;block filter&quot; is specified, and IPv6 addresses matching any of those filters will be discarded. If any &quot;accept filter&quot; is specified, any IPv6 address matching that filter will be accepted (and printed on stdout).</p>
 <h2>OPTIONS</h2>
<p><b>addr6</b> takes its parameters as command-line options. Each of the options can be specified with a short name (one character preceded with the hyphen character, as e.g. &quot;-i&quot;) or with a long name (a string preceded with two hyphen characters, as e.g. &quot;--stdin&quot;).</p>

<dl> 
<dt><b>-a </b><i>IPV6_ADDRESS</i><b>, --address </b><i>IPV6_ADDRESS</i></dt> 
<dd> <p>This option ca be employed to specify a single IPv6 address that is meant to be processed by the tool. This option is typically employed in conjunction with the '-d' tool, to decode the IPv6 address in question.</p>  </dd> 
<dt><b>-i</b>, <b>--stdin</b></dt> 
<dd> <p>This option request the tool to read IPv6 addresses from standard input (stdin), until an EOF (End-Of-File) condition is found.</p>    </dd> 
<dt><b>-j </b><i>PREFIX</i><b>, --accept </b><i>PREFIX</i></dt> 
<dd> <p>Accept IPv6 addresses belonging to the specified IPv6 prefix (PREFIX/LEN).</p>   </dd> 
<dt><b>-b </b><i>TYPE</i><b>, --accept-type </b><i>TYPE</i></dt> 
<dd> <p>Accept IPv6 addresses belonging to the specified address type. Valid address types are:</p> <p> <br/> * unicast <br/> * unspec <br/> * multicast</p>   </dd> 
<dt><b>-k </b><i>SCOPE</i><b>, --accept-scope </b><i>SCOPE</i></dt> 
<dd> <p>Accept IPv6 addresses belonging to the specified address scope. Valid address scopes are:</p> <p> <br/> * reserved <br/> * interface (or &quot;interface-local) <br/> * link (or &quot;link-local&quot;) <br/> * admin (or &quot;admin-local&quot;) <br/> * site (or &quot;site-local&quot;) <br/> * admin (or &quot;admin-local&quot;) <br/> * organization (or &quot;organization-local&quot;) <br/> * global <br/> * unassigned <br/> * unspecified</p>  </dd> 
<dt><b>-w </b><i>UNICAST_TYPE</i><b>, --accept-utype </b><i>UNICAST_TYPE</i></dt> 
<dd> <p>Accept IPv6 addresses belonging to the specified unicast type. Valid unicast address types are:</p> <p> <br/> * loopback <br/> * ipv4-compat <br/> * ipv4-mapped <br/> * link-local <br/> * site-local <br/> * unique-local <br/> * 6to4 <br/> * teredo <br/> * global</p>   </dd> 
<dt><b>-g </b><i>IID_TYPE</i><b>, --accept-iid </b><i>IID_TYPE</i></dt> 
<dd> <p>Accept unicast IPv6 addresses with an Interface ID of the specified type. Valid Interface ID types are:</p> <p> <br/> * ieee <br/> * isatap <br/> * ipv4-32 <br/> * ipv4-64 <br/> * ipv4-all <br/> * embed-port <br/> * embed-port-rev <br/> * embed-port-all <br/> * low-byte <br/> * byte-pattern <br/> * random</p>   </dd> 
<dt><b>-J </b><i>PREFIX</i><b>, --block </b><i>PREFIX</i></dt> 
<dd> <p>Block IPv6 addresses belonging to the specified IPv6 prefix (PREFIX/LEN).</p>   </dd> 
<dt><b>-B </b><i>TYPE</i><b>, --block-type </b><i>TYPE</i></dt> 
<dd> <p>Block IPv6 addresses belonging to the specified address type. Valid address types are:</p> <p> <br/> * unicast <br/> * unspec <br/> * multicast</p>   </dd> 
<dt><b>-K </b><i>SCOPE</i><b>, --block-scope </b><i>SCOPE</i></dt> 
<dd> <p>Block IPv6 addresses belonging to the specified address scope. Valid address scopes are:</p> <p> <br/> * reserved <br/> * interface (or &quot;interface-local) <br/> * link (or &quot;link-local&quot;) <br/> * admin (or &quot;admin-local&quot;) <br/> * site (or &quot;site-local&quot;) <br/> * admin (or &quot;admin-local&quot;) <br/> * organization (or &quot;organization-local&quot;) <br/> * global <br/> * unassigned <br/> * unspecified</p>   </dd> 
<dt><b>-W </b><i>UNICAST_TYPE</i><b>, --block-utype </b><i>UNICAST_TYPE</i></dt> 
<dd> <p>Block IPv6 addresses belonging to the specified unicast type. Valid unicast address types are:</p> <p> <br/> * loopback <br/> * ipv4-compat <br/> * ipv4-mapped <br/> * link-local <br/> * site-local <br/> * unique-local <br/> * 6to4 <br/> * teredo <br/> * global</p>   </dd> 
<dt><b>-G </b><i>IPV6_ADDRESS</i><b>, --block-iid </b><i>IID_TYPE</i></dt> 
<dd> <p>Block unicast IPv6 addresses with an Interface ID of the specified type. Valid Interface ID types are:</p> <p> <br/> * ieee <br/> * isatap <br/> * ipv4-32 <br/> * ipv4-64 <br/> * ipv4-all <br/> * embed-port <br/> * embed-port-rev <br/> * embed-port-all <br/> * low-byte <br/> * byte-pattern <br/> * random</p>   </dd> 
<dt><b>-q</b>, <b>--print-unique</b></dt> 
<dd> <p>This option causes the tool to eliminate duplicate addresses from the list of IPv6 addresses read from standard input (stdin). That is, when reading a list of addresses from stdin, only the first &quot;copy&quot; of each address will be processed by the tool (with later ones being simply ignored).</p>  </dd> 
<dt><b>-c</b>, <b>--print-canonic</b></dt> 
<dd> <p>This option request the tool to print the IPv6 address specfied with the '-a' option (or a list of addresses read froom stdin if the '-i' option was set) in its canonic form. This is useful to before comparing textual representations of IPv6 addresses, since the same address can usually be written in multiple different ways.</p>  </dd> 
<dt><b>-d</b>, <b>--print-decode</b></dt> 
<dd> <p>This option request the tool to decode the IPv6 address specfied with the '-a' option (or a list of addresses read froom stdin if the '-i' option was set). The current version of the tool supports only decode type, in which information is printed for each address with the following syntax:</p> <p> <br/> AddressType=AddressSubtype=Scope=IIDType=IIDSubtype</p> <p>This simple syntax is meant to be easy for scripting purposes. Future versions of the tool will incorporate a human-friendly mode.</p>  </dd> 
<dt><b>-s</b>, <b>--print-stats</b></dt> 
<dd> <p>This option requests the tool to produce address statistics from the list of IPv6 addresses read from standard input. This option should be used in conjunction with the '-i' option, such that multiple addresses can be given as input to addr6.</p> <p>addr6 will always print the total number of IPv6 addresses that have been examined, and the percentage of unicast, multicast, and unspecified (::) addresses. If at least one unicast address is identified, unicast-specific statistics will be printed. In the same way, if at least one multicast address is identified, then multicast-specific statistics will be printed.</p> <p>Unicast-specific statistics include:</p> <p> <br/> 1) Number and percentage of each unicast address type (global <br/> unicast, link-local unicast, 6to4, Teredo, etc.).</p> <p> <br/> 2) Number and percentage of each of the different Interface <br/> ID types (IEEE-based, low-byte, etc.).</p> <p>Only those unicast address types for which there are multiple possible types of Interface-IDs will be considered for the Interface-ID assessment. Namely,</p> <p> <br/> * 6to4 <br/> * Global Unicast <br/> * Link-local Unicast <br/> * Site-local unicast addresses (deprecated) <br/> * Unique local unicast addresses</p> <p>Unicast address types such as 'Teredo' are not considered by this analysis, since they have a single type of Interface-ID, as specified by the corresponding specifications.</p> <p>Multicast-specific statistics include:</p> <p> <br/> 1) Number of addresses and percentage of each multicast <br/> address type (Permanent, Embedded-RP, etc).</p> <p> <br/> 2) Number addresses and percentage of each of the multicast <br/> address scope different Interface ID types (Link, Interfa- <br/> ce, Global, etc.)</p>  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd> <p>This option selects the &quot;verbosity&quot; of the tool. If this option is left unspecified, only minimum information is printed.</p>  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd> <p>Print help information for the <b>addr6</b> tool.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following sections illustrate typical use cases of the <b>addr6</b> tool.</p>
<p><b>Example #1</b></p>
<p>$ cat addresslist.txt | addr6 -i -q</p>
<p>addr6 will read IPv6 addresses from stdin ('-i' option), and will only print the first instance of each address ('-q' option), thus effectively removing any duplicates from the list.</p>
<p> <br/> Note: In this particular scenario, the address list results <br/> from the command 'cat addresslist.txt', that has its output <br/> redirected to the standard input of the addr6 tool.</p>

<p><b>Example #2</b></p>
<p>$ addr6 -a fc00::1</p>
<p>Decode the IPv6 address specified with the '-a' option. Note that while the '-d' option was not set, this is the default behavior of the tool (unless overridden y another option).</p>

<p><b>Example #3</b></p>
<p>$ cat addresslist.txt | addr6 -i -q -s</p>
<p>addr6 will read IPv6 addresses from stdin ('-i' option), will ignore duplicate addresses ('-q' option), and will print statistics about the processed IPv6 addresses.</p>
<p> <br/> Note: In this particular scenario, the address list results <br/> from the command 'cat addresslist.txt', that has its output <br/> redirected to the standard input of the addr6 tool.</p>

<p><b>Example #4</b></p>
<p>$ cat addresslist.txt | addr6 -i -q -d</p>
<p>addr6 will read IPv6 addresses from stdin ('-i' option), will ignore duplicate addresses ('-q' option), and will decode each of the remaining addresses.</p>
<p> <br/> Note: In this particular scenario, the address list results <br/> from the command 'cat addresslist.txt', that has its output <br/> redirected to the standard input of the addr6 tool.</p>

<p><b>Example #5</b></p>
<p>$ cat addresslist.txt | addr6 -i -j 2001:db8::/16</p>
<p>addr6 will read IPv6 addresses from stdin ('-i' option), will discard any addresses that do not belong to the prefix 2001:db8::/16 (i.e., it will &quot;accept&quot; addresses belonging to such prefix).</p>
<p> <br/> Note: In this particular scenario, the address list results <br/> from the command 'cat addresslist.txt', that has its output <br/> redirected to the standard input of the addr6 tool.</p>

 <h2>SEE ALSO</h2>
<p><b>ipv6toolkit.conf</b>(5)</p>
<p>draft-ietf-opsec-ipv6-host-scanning (available at: <i>&lt;http://tools.ietf.org/html/draft-ietf-opsec-ipv6-host-scanning&gt;</i>) for a discussion of different IPv6 address patterns.</p>
 <h2>AUTHOR</h2>
<p>The <b>addr6</b> tool and the corresponding manual pages were produced by Fernando Gont <i>&lt;fgont@si6networks.com&gt;</i> for SI6 Networks <i>&lt;http://www.si6networks.com&gt;</i>.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2013 Fernando Gont.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts. A copy of the license is available at <i>&lt;http://www.gnu.org/licenses/fdl.html&gt;</i>.</p>
