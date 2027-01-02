---
title: "ipsetcat(1)"
name: "ipsetcat"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipsetcat/"
description: "ipsetcat – utility of libcorkipset library"
---

<p>ipsetcat – utility of libcorkipset library</p> <h2>SYNOPSIS</h2>
<pre><code>ipsetcat [options] &lt;input filename&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Prints out the (non-sorted) contents of a binary IP set file.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd>&lt;input filename&gt;</dd>
</dl>
<dl> 
<dt>The binary set file to read.</dt> 
<dd>To read from stdin, use &quot;-&quot; as the</dd>
<dd>filename.</dd></dl>
<p><b>--output=</b>&lt;filename&gt;, <b>-o</b> &lt;filename&gt;</p>
<dl> 
<dt>Writes the contents of the binary IP set file to &lt;filename&gt;.</dt> 
<dd>If this</dd>
<dd>option isn't given, then the contents will be written to standard output.</dd></dl>
<p><b>--networks</b>, <b>-n</b></p>
<dl> 
 
<dd>Where possible, we group the IP addresses in the set into CIDR network blocks. For dense sets, this can greatly reduce the amount of output that's generated.</dd>
</dl>
<p><b>--verbose</b>, <b>-v</b></p>
<dl> 
<dt>Show progress information about the files being read and written.</dt> 
<dd>If</dd>
<dd>this option is not given, the only output will be any error messages that occur.</dd></dl>
<p><b>--help</b></p>
<dl> 
 
<dd>Display this help and exit.</dd>
</dl> <h3>Output format:</h3>
<dl> 
<dt>The output will contain one IP address or network per line.</dt> 
<dd>If you give</dd>
<dd>the &quot;--networks&quot; option, then we will collapse addresses into CIDR networks where possible. CIDR network blocks will have one of the following formats:</dd> 
 
<dd>x.x.x.x/cidr xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx/cidr</dd> 
 
<dd>Individual IP addresses will have one of the following formats:</dd> 
 
<dd>x.x.x.x xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx</dd> 
 
<dd>Note that we never include a <i>/32</i> or <i>/128</i> suffix for individual addresses, even if you've requested CIDR networks via the &quot;--networks&quot; option.</dd></dl>
<dl> 
<dt>Please note that the output is UNSORTED.</dt> 
<dd>There are no guarantees made</dd>
<dd>about the order of the IP addresses and networks in the output.</dd></dl>
