---
title: "ipset-translate(8)"
name: "ipset-translate"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipset-translate/"
description: "ipset-translate – translation tool to migrate from ipset to nftables"
---

<p>ipset-translate – translation tool to migrate from ipset to nftables</p> <h2>DESCRIPTION</h2>
<p>This tool allows system administrators to translate a given IP sets file to <b><a href="/docs/linux/man/8-nftables/">nftables</a>(8)</b>.</p>
<p>The only available command is:</p>

<dl> 
<dt>•</dt> 
<dd>ipset-translate restore &lt; file.ipt  </dd>
</dl> <h2>USAGE</h2>
<p>The <b>ipset-translate</b> tool reads an IP sets file in the syntax produced by <b><a href="/docs/linux/man/8-ipset/">ipset</a>(8)</b> save. No set modifications occur, this tool is a text converter.</p>
 <h2>EXAMPLES</h2>
<p>Basic operation examples.</p>
<p>Single command translation, assuming the original file:</p>

<pre>create test1 hash:ip,port family inet counters timeout 300 hashsize 1024 maxelem 65536 bucketsize 12 initval 0xb5c4be5d
add test1 1.1.1.1,udp:20
add test1 1.1.1.1,21
create test2 hash:ip,port family inet hashsize 1024 maxelem 65536 bucketsize 12 initval 0xb5c4be5d</pre>
<p>which results in the following translation:</p>

<pre>root@machine:~# ipset-translate restore &lt; file.ipt
add set inet global test1 { type ipv4_addr . inet_proto . inet_service; counter; timeout 300s; size 65536; }
add element inet global test1 { 1.1.1.1 . udp . 20 }
add element inet global test1 { 1.1.1.1 . tcp . 21 }
add set inet global test2 { type ipv4_addr . inet_proto . inet_service; size 65536; }</pre>
 <h2>LIMITATIONS</h2>
<p>A few IP sets options may be not supported because they are not yet implemented in <b><a href="/docs/linux/man/8-nftables/">nftables</a>(8)</b>.</p>
<p>Contrary to <b><a href="/docs/linux/man/8-nftables/">nftables</a>(8)</b>, IP sets are not attached to a specific table. The translation utility assumes that sets are created in a table whose name is <b>global</b> and family is <b>inet</b>. You might want to update the resulting translation to use a different table name and family for your sets.</p>
<p>To get up-to-date information about this, please head to <b>https://wiki.nftables.org/</b>.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nft/">nft</a>(8)</b>, <b><a href="/docs/linux/man/8-ipset/">ipset</a>(8)</b></p>
 <h2>AUTHORS</h2>
<p>The nftables framework has been written by the Netfilter Project (https://www.netfilter.org).</p>
<p>This manual page was written by Pablo Neira Ayuso &lt;pablo@netfilter.org&gt;.</p>
<p>This documentation is free/libre under the terms of the GPLv2+.</p>
<p>This tool was funded through the NGI0 PET Fund, a fund established by NLnet with financial support from the European Commission's Next Generation Internet programme, under the aegis of DG Communications Networks, Content and Technology under grant agreement No 825310.</p>
