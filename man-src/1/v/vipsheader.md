---
title: "vipsheader(1)"
name: "vipsheader"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vipsheader/"
description: "vipsheader – prints information about an image file"
---

<p>vipsheader – prints information about an image file</p> <h2>SYNOPSIS</h2>
<pre><code>vipsheader [OPTIONS ...] files ...</code></pre><h2>DESCRIPTION</h2>
<p><b>vipsheader(1)</b> prints image header fields to stdout.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a, --all</b></dt> 
<dd>Show all fields. Fields are displayed to be convenient for humans to read, so binary data, for example, is summarized rather than simply printed.  </dd> 
<dt><b>-f FIELD, --field=FIELD</b></dt> 
<dd>Print the value of <b>FIELD</b> from the image header. Fields are printed in a way suitable for programs to understand, so, for example, binary data is base64-encoded and printed as a stream of characters. <p>The special field name <b>getext</b> prints the VIPS extension block: the XML defining the image metadata. You can alter this, then reattach with <b>vipsedit(1).</b></p> <p>You can use multiple &quot;-f&quot; arguments to print the values of many fields.</p>  </dd>
</dl> <h2>EXAMPLES</h2><p> $ vipsheader -f width ~/pics/*.v <br/> 1024 <br/> 1279 <br/> 22865 <br/> 1 <br/> 256</p>
 <h2>SEE ALSO</h2>
<p>vipsedit(1)</p> <h2>COPYRIGHT</h2>
<p>N. Dessipris</p> <h2>AUTHOR</h2>
<p>N. Dessipris - 12/07/1990</p>
