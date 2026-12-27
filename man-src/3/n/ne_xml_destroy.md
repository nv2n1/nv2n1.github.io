---
title: "ne_xml_destroy(3)"
name: "ne_xml_destroy"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_xml_destroy/"
description: "ne_xml_create, ne_xml_destroy – create and destroy an XML parser"
---

<p>ne_xml_create, ne_xml_destroy – create and destroy an XML parser</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_xml.h&gt;
ne_xml_parser *ne_xml_create(void);
void ne_xml_destroy(ne_xml_parser *parser);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_xml_create</b> function creates an XML parser object, which can be used for parsing XML documents using stacked SAX handlers.</p> <h2>RETURN VALUE</h2>
<p><b>ne_xml_create</b> returns a pointer to an XML parser object, and never NULL</p> <h2>SEE ALSO</h2>
<p><b>ne_xml_parse_response</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
