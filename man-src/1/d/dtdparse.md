---
title: "dtdparse(1)"
name: "dtdparse"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dtdparse/"
description: "dtdparse – Generate an XML representation of an SGML or XML DTD."
---

<p>dtdparse – Generate an XML representation of an SGML or XML DTD.</p> <h2>SYNOPSIS</h2>
<pre><code> dtdparse [options] [dtdfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>dtdparse</b> parses an XML or SGML DTD and prints an XML representation of it. The XML version can be further processed by other tools to aid in the analysis and documentation of the DTD.</p>
<p>The first non-option-related argument provided on the command-line specifies the file to parse. If no filename is given, then the DTD is read from standard input.</p>
<p>The generated XML document is printed to standard output unless the &quot;--output&quot; option is specified.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--catalog &lt;catalog&gt;</dt> 
<dd>Specify catalog files to parse for resolving external entity references. This option can be specified multiple times. <p><b>NOTE:</b> Currently, only SGML Open Catalog format is supported. XML Catalog support is not implemented (yet).</p> </dd> 
<dt>--debug</dt> 
<dd>Extra debugging output. This option can be specified multiple times to increase the amount of output. <p>Debugging output is sent to standard error.</p> </dd> 
<dt>--declaration &lt;file&gt;</dt> 
<dd>Specify the SGML declaration. The SGML declaration is parsed to determine the type of DTD being parsed, XML or SGML. The key parts of the SGML declaration examined are the NAMECASE and CHARSET directives to determine the DTD type. <p>If no SGML declaration is available, the &quot;--xml&quot;, &quot;--namecase-general&quot;, and &quot;--namecase-entity&quot; options can be used.</p> </dd> 
<dt>--namecase-general</dt> 
 
<dt>--nonamecase-general</dt> 
<dd>In the absence of an SGML declaration, these options specifiy if &quot;NAMECASE GENERAL&quot; is YES or NO. The default is YES unless &quot;--xml&quot; is specified.</dd> 
<dt>--namecase-entity</dt> 
 
<dt>--nonamecase-entity</dt> 
<dd>In the absence of an SGML declaration, these options specifiy if &quot;NAMECASE ENTITY&quot; is YES or NO. The default is NO.</dd> 
<dt>--output &lt;file&gt;</dt> 
<dd>Specifies the filename to send XML output.</dd> 
<dt>--public-id &lt;pubid&gt;</dt> 
<dd>The DTD's public ID.</dd> 
<dt>--system-id &lt;sysid&gt;</dt> 
<dd>The DTD's system ID.</dd> 
<dt>--title &lt;title&gt;</dt> 
<dd>Set the title of the DTD.</dd> 
<dt>--unexpanded</dt> 
 
<dt>--nounexpanded</dt> 
<dd>Include, or do not include, unexpanded content models in generated XML. By default, unexpanded content models are included. <p>It is common for DTD authors and maintainers to use parameter entities within content models. When this option is enabled, dtdparse will include a version of content models with parameter entities not expanded.</p> </dd> 
<dt>--verbose</dt> 
 
<dt>--noverbose</dt> 
<dd>Print parsing progress. By default, this option is enabled. Verbose output is sent to standard error. <p>If &quot;--debug&quot; is specified, then this option is automatically enabled.</p> </dd> 
<dt>--xml</dt> 
 
<dt>--noxml</dt> 
<dd>In the absence of an SGML declaration, this option specifies if the DTD is an XML DTD or an SGML DTD (the default is --noxml).</dd> 
<dt>--version</dt> 
<dd>Print version and synopsis.</dd> 
<dt>--help</dt> 
<dd>Print synopsis and options available.</dd> 
<dt>--man</dt> 
<dd>Print manual page.</dd>
</dl> <h2>SEE ALSO</h2>
<p>dtdformat, dtddiff, dtdflatten</p>
<p>See SGML::DTDParse for an overview of the DTDParse package.</p> <h2>PREREQUISITES</h2>
<p><b>Getopt::Long</b>, <b>Text::DelimMatch</b></p> <h2>AVAILABILITY</h2>
<p>&lt;<i>http://dtdparse.sourceforge.net/</i>&gt;</p> <h2>AUTHORS</h2>
<p>Originally developed by Norman Walsh, &lt;ndw@nwalsh.com&gt;.</p>
<p>Earl Hood &lt;earl@earlhood.com&gt; picked up support and maintenance.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See SGML::DTDParse for copyright and license information.</p>
