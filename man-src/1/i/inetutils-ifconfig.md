---

title: "inetutils-ifconfig(1)"
name: "inetutils-ifconfig"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inetutils-ifconfig/"
description: "ifconfig – configure network interfaces"
---

<p><code>ifconfig</code> – configure network interfaces</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ifconfig</code></td> <td>[<var>option ...</var>] <var>name</var> [<var>addr</var>] [<code>broadcast</code> <var>brdaddr</var>] [<code>{ pointopoint</code> | <code>dstaddr }</code> <var>dstaddr</var>] [<code>netmask</code> <var>mask</var>] [<code>{ ether</code> | <code>hwaddr</code> | <code>lladdr }</code> <var>macaddr</var>] [<code>metric</code> <var>n</var>] [<code>mtu</code> <var>n</var>] [<code>txqueuelen</code> <var>n</var>] [<code>up</code> | <code>down</code>] [<var>flags</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Configure network interfaces.</p>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p>
<p>Known flags are: <code>allmulti</code>, <code>arp</code>, <code>automedia</code>, <code>broadcast</code>, <code>debug</code>, <code>dynamic</code>, <code>master</code>, <code>multicast</code>, <code>pointopoint</code>, <code>portsel</code>, <code>promisc</code>, <code>slave</code>, <code>trailers</code>, <code>up</code>. Prepending <code>no</code> to any of these flags will negate their effect.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-a</code>, <code>--all</code></dt> 
<dd>Display all available interfaces.</dd> 
<dt><code>-A</code>, <code>--address</code> <var>addr</var></dt> 
<dd>Set the interface address to <var>addr</var>.</dd> 
<dt><code>-B</code>, <code>--broadcast</code> <var>addr</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>-b</code>, <code>--brdaddr</code> <var>addr</var></dt> 
<dd>Set the broadcast address to <var>addr</var>.</dd> 
<dt><code>-d</code>, <code>--dstaddr</code> <var>addr</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>-p</code>, <code>--peer</code> <var>addr</var></dt> 
<dd>Set the destination (peer) address to <var>addr</var>.</dd> 
<dt><code>--up</code></dt> 
<dd>Activate the interface (default if address is given).</dd> 
<dt><code>--down</code></dt> 
<dd>Shut the interface down.</dd> 
<dt><code>-F</code>, <code>--flags</code> <var>flag</var>,[<var>flag ...</var>]</dt> 
<dd>Set the interface flags.</dd> 
<dt><code>-i</code>, <code>--interface</code> <var>name</var></dt> 
<dd>Configure the network interface <var>name</var>.</dd> 
<dt><code>-l</code>, <code>--list</code></dt> 
<dd>List the available or selected interfaces.</dd> 
<dt><code>-m</code>, <code>--netmask</code> <var>mask</var></dt> 
<dd>Set the netmask to <var>mask</var>.</dd> 
<dt><code>--metric</code> <var>n</var></dt> 
<dd>Set the interface metric to <var>n</var>.</dd> 
<dt><code>-M</code>, <code>--mtu</code> <var>n</var></dt> 
<dd>Set the interface MTU to <var>n</var>.</dd> 
<dt><code>--format</code> <var>format</var></dt> 
<dd>Select the output format; set to <code>help</code> for information.</dd> 
<dt><code>-s</code>, <code>--short</code></dt> 
<dd>Short output format.</dd> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Output information when configuring the interface.</dd> 
<dt><code>-</code>?, <code>--help</code></dt> 
<dd>Give this help list.</dd> 
<dt><code>--usage</code></dt> 
<dd>Give a short usage message.</dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Print program version.</dd>
</dl>
<p>Linux-specific options:</p>
<dl> 
<dt><code>-T</code>, <code>--txqlen</code> <var>n</var></dt> 
<dd>Set the transmit queue length to <var>n</var>.</dd>
</dl>
