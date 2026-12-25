---
title: "arptables-nft-save(8)"
name: "arptables-nft-save"
section: "8"
letter: "a"
url: "/docs/linux/man/8-arptables-nft-save/"
description: "arptables-save – dump arptables rules to stdout (nft-based)"
---

<p>arptables-save – dump arptables rules to stdout (nft-based)</p> <h2>SYNOPSIS</h2>
<p>arptables-save [-M modprobe] [-c]</p><p>arptables-save [-V]</p><h2>DESCRIPTION</h2>
<p><b>arptables-save</b> is used to dump the contents of an ARP Table in easily parseable format to STDOUT. Use I/O-redirection provided by your shell to write to a file.</p>
<dl> 
<dt><b>-M</b>, <b>--modprobe</b> <i>modprobe_program</i></dt> 
<dd>Specify the path to the modprobe program. By default, arptables-save will inspect /proc/sys/kernel/modprobe to determine the executable's path.</dd> 
<dt><b>-c</b>, <b>--counters</b></dt> 
<dd>Include the current values of all packet and byte counters in the output.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jesper Dangaard Brouer &lt;brouer@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-arptables-restore/">arptables-restore</a></b>(8), <b><a href="/docs/linux/man/8-arptables/">arptables</a></b>(8)</p>
