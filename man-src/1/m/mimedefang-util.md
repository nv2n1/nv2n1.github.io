---

title: "mimedefang-util(1)"
name: "mimedefang-util"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mimedefang-util/"
description: "mimedefang-util – Utility script for message structure debugging"
---

<p>mimedefang-util -- Utility script for message structure debugging</p> <h2>SYNOPSIS</h2>
<pre><code>    # Print a "pretty" version of an input message
    mimedefang-util --prettyprint &lt; input.msg
    # Print the message structure
    mimedefang-util --structure &lt; input.msg
    # Parse and re-MIME the message
    mimedefang-util --dump &lt; input.msg</code></pre><h2>DESCRIPTION</h2>
<p>This script provides some debug tools formerly provided as part of mimedefang.pl</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--prettyprint</b></dt> 
<dd>Parses a mail message from standard input and reformats it in a &quot;pretty&quot; format on standard output. All text/* parts are printed directly, and non-text parts are described without printing their content.</dd> 
<dt><b>--structure</b></dt> 
<dd>Parses a mail message from standard input, and outputs a description of the MIME tree to standard output.</dd> 
<dt><b>--dump</b></dt> 
<dd>Parses a mail message from standard input, and dumps the parsed message back out again to standard output.</dd> 
<dt><b>--data-dump</b></dt> 
<dd>Parses a mail message from standard input, and dumps the parsed message back out again to standard output using Data::Dumper</dd> 
<dt><b>--help</b></dt> 
<dd>This help</dd> 
<dt><b>--man</b></dt> 
<dd>Full manpage</dd>
</dl> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2010 Roaring Penguin Software Inc.</p>
<p>This program may be distributed under the terms of the GNU General Public License, Version 2.</p>
