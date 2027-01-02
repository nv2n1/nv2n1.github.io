---
title: "SGML::DTDParse::DTD(3)"
name: "sgml-dtdparse-dtd"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sgml-dtdparse-dtd/"
description: "SGML::DTDParse::DTD – Parse an SGML or XML DTD."
---

<p>SGML::DTDParse::DTD – Parse an SGML or XML DTD.</p> <h2>SYNOPSIS</h2>
<pre><code>  use SGML::DTDParse::DTD;
  $dtd = SGML::DTDParse::DTD-&gt;new( %options );
  $dtd-&gt;parse($dtd_file);
  $dtd-&gt;xml($file_handle);</code></pre><h2>DESCRIPTION</h2>
<p><b>SGML::DTDParse::DTD</b> is the main module for parsing a DTD. Normally, this module is not used directly with the program dtdparse being the prefered usage model for parsing a DTD.</p> <h2>CONSTRUCTOR METHODS</h2>
<p>TODO.</p> <h2>METHODS</h2>
<p>TODO.</p> <h2>SEE ALSO</h2>
<p>dtdparse</p>
<p>See SGML::DTDParse for an overview of the DTDParse package.</p> <h2>PREREQUISITES</h2>
<p><b>Text::DelimMatch</b></p> <h2>AVAILABILITY</h2>
<p>&lt;<i>http://dtdparse.sourceforge.net/</i>&gt;</p> <h2>AUTHORS</h2>
<p>Originally developed by Norman Walsh, &lt;ndw@nwalsh.com&gt;.</p>
<p>Earl Hood &lt;earl@earlhood.com&gt; picked up support and maintenance.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See SGML::DTDParse for copyright and license information.</p>
