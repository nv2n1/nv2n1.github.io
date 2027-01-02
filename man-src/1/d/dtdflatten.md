---
title: "dtdflatten(1)"
name: "dtdflatten"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dtdflatten/"
description: "dtdflatten – Flatten an SGML/XML DTD."
---

<p>dtdflatten – Flatten an SGML/XML DTD.</p> <h2>SYNOPSIS</h2>
<pre><code>  dtdflatten [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dtdflatten</b> parses a DTD and prints out a flatten/expanded version of it with all parameter entities expanded.</p>
<p>The first non-option-related argument provided on the command-line specifies the file to parse. If no filename is given, then the DTD is read from standard input.</p>
<p>The flatten DTD is printed to standard output unless the &quot;--output&quot; option is specified.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--catalog &lt;catalog&gt;</dt> 
<dd>Specify catalog files to parse for resolving external entity references. This option can be specified multiple times. <p><b>NOTE:</b> Currently, only SGML Open Catalog format is supported. XML Catalog support is not implemented (yet).</p> </dd> 
<dt>--debug</dt> 
<dd>Extra debugging output. This option can be specified multiple times to increase the amount of output. <p>Debugging output is sent to standard error.</p> </dd> 
<dt>--declaration &lt;file&gt;</dt> 
<dd>Specify the SGML declaration. The SGML declaration is parsed to determine the type of DTD being parsed, XML or SGML. The key parts of the SGML declaration examined are the NAMECASE and CHARSET directives to determine the DTD type. <p>If no SGML declaration is available, the &quot;--xml&quot;, &quot;--namecase-general&quot;, and &quot;--namecase-entity&quot; options can be used.</p> </dd> 
<dt>--output &lt;file&gt;</dt> 
<dd>Output file. If not specified, standard output is used.</dd> 
<dt>--preserve &lt;entity-name&gt;</dt> 
<dd>Preserve parameter entity declaration denoted by &lt;entity-name&gt;. This option can be specified multiple times. <p>Note, if &lt;entity-name&gt; matches any portion of a parameter entity, the parameter entity declaration will be preserved.</p> </dd> 
<dt>--verbose</dt> 
 
<dt>--noverbose</dt> 
<dd>Print parsing progress. By default, this option is enabled. Verbose output is sent to standard error. <p>If &quot;--debug&quot; is specified, then this option is automatically enabled.</p> </dd> 
<dt>--version</dt> 
<dd>Print version and synopsis.</dd> 
<dt>--help</dt> 
<dd>Print synopsis and options available.</dd> 
<dt>--man</dt> 
<dd>Print manual page.</dd>
</dl> <h2>SEE ALSO</h2>
<p>dtdparse</p>
<p>See SGML::DTDParse for an overview of the DTDParse package.</p> <h2>PREREQUISITES</h2>
<p><b>Getopt::Long</b>, <b>Text::DelimMatch</b>, <b>XML::Parser</b></p> <h2>AVAILABILITY</h2>
<p>&lt;<i>http://dtdparse.sourceforge.net/</i>&gt;</p> <h2>AUTHORS</h2>
<p>Originally developed by Norman Walsh, &lt;ndw@nwalsh.com&gt;.</p>
<p>Earl Hood &lt;earl@earlhood.com&gt; picked up support and maintenance.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See SGML::DTDParse for copyright and license information.</p>
