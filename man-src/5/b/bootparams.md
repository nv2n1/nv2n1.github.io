---
title: "bootparams(5)"
name: "bootparams"
section: "5"
letter: "b"
url: "/docs/linux/man/5-bootparams/"
description: "bootparams – boot parameter database"
---

<p><code>bootparams</code> – boot parameter database</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>/etc/bootparams</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>bootparams</code> file specifies the boot parameters that diskless clients may request when booting over the network. Each client supported by this server must have an entry in the <code>bootparams</code> file containing the pathnames for its <code>root</code> and (optionally) <code>swap</code> areas.</p>
<p>Each line in the file (other than comment lines that begin with a #) specifies the client name followed by the pathnames that the client may request by their logical names. The components of the line are delimited with blank or tab, and may be continued onto multiple lines with a backslash.</p>
<p>For example:</p> <pre>dummy	root=host:/export/dummy/root \
	swap=host:/export/dummy/swap \
	dump=host:/export/dummy/swap</pre> <p>When the client named &quot;dummy&quot; requests the pathname for its logical &quot;root&quot; it will be given the pathname “host:/export/dummy/root” as the response to its RPC request. The &quot;host:&quot; component must be supplied.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/bootparams</dt> 
<dd>default configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-bootparamd/">bootparamd</a>(8)</p>
