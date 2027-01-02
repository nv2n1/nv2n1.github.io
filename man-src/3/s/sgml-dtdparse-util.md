---
title: "SGML::DTDParse::Util(3)"
name: "sgml-dtdparse-util"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sgml-dtdparse-util/"
description: "SGML::DTDParse::Util – DTDParse utility routines."
---

<p>SGML::DTDParse::Util – DTDParse utility routines.</p> <h2>SYNOPSIS</h2>
<pre><code>  use SGML::DTDParse::Util;
  use SGML::DTDParse::Util qw(:ALL);</code></pre><h2>DESCRIPTION</h2>
<p><b>SGML::DTDParse::Util</b> provides utility routines for DTDParse modules and scripts.</p> <h2>ROUTINES</h2>
<p>By default, no routines are exported into the user's namespace. If importing is desired, individual routines can be specified in the &quot;use&quot; statement or the special tag &quot;:ALL&quot; can be specified to import all routines.</p>
<dl> 
<dt>entify</dt> 
<dd> <pre>  $xml_str = entify($str);
    </pre> <p>Replace special characters with entity references. The characters converted are &quot;&lt;&quot;, &quot;&gt;&quot;, &quot;&amp;&quot;, and &quot;&quot;&quot; (double-quote).</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>See SGML::DTDParse for an overview of the DTDParse package.</p> <h2>AVAILABILITY</h2>
<p>&lt;<i>http://dtdparse.sourceforge.net/</i>&gt;</p> <h2>AUTHORS</h2>
<p>Earl Hood, &lt;earl@earlhood.com&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See SGML::DTDParse for copyright and license information.</p>
