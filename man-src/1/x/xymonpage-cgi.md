---
title: "xymonpage.cgi(1)"
name: "xymonpage-cgi"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xymonpage-cgi/"
description: "xymonpage – Utility to show a webpage using header and footer"
---

<p>xymonpage – Utility to show a webpage using header and footer</p> <h2>SYNOPSIS</h2>
<pre><code>xymonpage [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>xymonpage</b> is a tool to generate a webpage in the Xymon style, with a standard header- and footer as well as a Xymon background. The data to present on the webpage, apart from the header and footer, are passed to xymonpage in stdin. The generated webpage is printed to stdout.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--env=FILENAME</dt> 
<dd>Loads the environment defined in FILENAME before executing the CGI script.  </dd> 
<dt>--hffile=PREFIX</dt> 
<dd>Use the header- and footer-files in $XYMONHOME/web/PREFIX_header and PREFIX_footer. If not specified, stdnormal_header and stdnormal_footer are used.  </dd> 
<dt>--color=COLOR</dt> 
<dd>Set the background color of the generated webpage to COLOR. Default: Blue  </dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>xymon(7)</p>
