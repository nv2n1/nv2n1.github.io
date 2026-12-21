---
title: "networks(5)"
name: "networks"
section: "5"
letter: "n"
url: "/docs/linux/man/5-networks/"
description: "networks – network name information"
---

<p>networks – network name information</p> <h2>DESCRIPTION</h2>
<p>The file <i>/etc/networks</i> is a plain ASCII file that describes known DARPA networks and symbolic names for these networks. Each line represents a network and has the following structure:</p>

<p><i>name number aliases ...</i></p>
<p>where the fields are delimited by spaces or tabs. Empty lines are ignored. The hash character (<b>#</b>) indicates the start of a comment: this character, and the remaining characters up to the end of the current line, are ignored by library functions that process the file.</p>
<p>The field descriptions are:</p>
<dl> 
<dt><i>name</i></dt> 
<dd>The symbolic name for the network. Network names can contain any printable characters except white-space characters or the comment character.</dd> 
<dt><i>number</i></dt> 
<dd>The official number for this network in numbers-and-dots notation (see <b><a href="/docs/linux/man/3-inet/">inet</a></b>(3)). The trailing &quot;.0&quot; (for the host component of the network address) may be omitted.</dd> 
<dt><i>aliases</i></dt> 
<dd>Optional aliases for the network.</dd>
</dl>
<p>This file is read by the <b><a href="/docs/linux/man/8-route/">route</a></b>(8) and <b><a href="/docs/linux/man/8-netstat/">netstat</a></b>(8) utilities. Only Class A, B, or C networks are supported, partitioned networks (i.e., network/26 or network/28) are not supported by this file.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/networks</i></dt> 
<dd>The networks definition file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getnetbyaddr/">getnetbyaddr</a></b>(3), <b><a href="/docs/linux/man/3-getnetbyname/">getnetbyname</a></b>(3), <b><a href="/docs/linux/man/3-getnetent/">getnetent</a></b>(3), <b><a href="/docs/linux/man/8-netstat/">netstat</a></b>(8), <b><a href="/docs/linux/man/8-route/">route</a></b>(8)</p>
