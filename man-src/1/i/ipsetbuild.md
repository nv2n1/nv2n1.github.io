---
title: "ipsetbuild(1)"
name: "ipsetbuild"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipsetbuild/"
description: "ipsetbuild – utility of libcorkipset library"
---

<p>ipsetbuild – utility of libcorkipset library</p> <h2>SYNOPSIS</h2>
<pre><code>ipsetbuild [options] &lt;input file&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>Constructs a binary IP set file from a list of IP addresses and networks.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd>&lt;input file&gt;...</dd> 
 
<dd>A list of text files that contain the IP addresses and networks to add to the set. To read from stdin, use &quot;-&quot; as the filename.</dd>
</dl>
<p><b>--output=</b>&lt;filename&gt;, <b>-o</b> &lt;filename&gt;</p>
<dl> 
<dt>Writes the binary IP set file to &lt;filename&gt;.</dt> 
<dd>If this option isn't</dd>
<dd>given, then the binary set will be written to standard output.</dd></dl>
<p><b>--loose-cidr</b>, <b>-l</b></p>
<dl> 
 
<dd>Be more lenient about the address portion of any CIDR network blocks found in the input file.</dd>
</dl>
<p><b>--verbose</b>, <b>-v</b></p>
<dl> 
 
<dd>Show summary information about the IP set that's built, as well as progress information about the files being read and written. If this option is not given, the only output will be any error, alert, or warning messages that occur.</dd>
</dl>
<p><b>--quiet</b>, <b>-q</b></p>
<dl> 
 
<dd>Show only error message for malformed input. All warnings, alerts, and summary information about the IP set is suppressed.</dd>
</dl>
<p><b>--help</b></p>
<dl> 
 
<dd>Display this help and exit.</dd>
</dl> <h3>Input format:</h3>
<dl> 
<dt>Each input file must contain one IP address or network per line.</dt> 
<dd>Lines</dd> 
<dt>beginning with a &quot;#&quot; are considered comments and are ignored.</dt> 
<dd>Each</dd>
<dd>IP address must have one of the following formats:</dd> 
 
<dd>x.x.x.x x.x.x.x/cidr xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx/cidr</dd> 
 
<dd>The first two are for IPv4 addresses and networks; the second two for IPv6 addresses and networks. For IPv6 addresses, you can use the &quot;::&quot; shorthand notation to collapse consecutive &quot;0&quot; portions.</dd> 
 
<dd>If an address contains a &quot;/cidr&quot; suffix, then the entire CIDR network of addresses will be added to the set. You must ensure that the loworder bits of the address are set to 0; if not, we'll raise an error. (If you pass in the &quot;--loose-cidr&quot; option, we won't perform this sanity check.)</dd> 
 
<dd>You can also prefix any input line with an exclamation point (&quot;!&quot;). This causes the given address or network to be REMOVED from the output set. This notation can be useful to define a set that contains most of the addresses in a large CIDR block, except for addresses at certain &quot;holes&quot;.</dd> 
 
<dd>The order of the addresses and networks given to ipsetbuild does not matter. If a particular address is added to the set more than once, or removed from the set more than once, whether on its own or via a CIDR network, then you will get a warning message. (You can silence these warnings with the <b>--quiet</b> option.) If an address is both added to and removed from the set, then the removal takes precedence, regardless of where the relevant lines appear in the input file.</dd></dl>
