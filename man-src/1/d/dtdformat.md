---
title: "dtdformat(1)"
name: "dtdformat"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dtdformat/"
description: "dtdformat – Read a DTDParse XML file and produce formatted documentation"
---

<p>dtdformat – Read a DTDParse XML file and produce formatted documentation</p> <h2>SYNOPSIS</h2>
<pre><code> dtdformat [options] xmlfile</code></pre><h2>DESCRIPTION</h2>
<p><b>dtdformat</b> generated formatted documentation based upon a DTDParse XML file created by dtdparse. The following documentation formats are supported:</p>
<dl> 
<dt>HTML</dt> 
<dd>Designated by the &quot;--html&quot; option.</dd> 
<dt>DocBook Refentry</dt> 
<dd>Designated by the &quot;--refenty&quot; option.</dd>
</dl>
<p>One of the above formats must be specified, or dtdformat will abort with an error.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--appears-in</dt> 
 
<dt>--noappears-in</dt> 
<dd>Include what an entity and/or element appears in. The default is to include.</dd> 
<dt>--attributes</dt> 
 
<dt>--noattributes</dt> 
<dd>Include, or not include, element attributes in documentation. The default is to include.</dd> 
<dt>--base-dir</dt> 
<dd>Root directory to place documentation.</dd> 
<dt>--base-id <i>name</i></dt> 
<dd>Entity name prefix for entities defined in DocBook RefEntry, &quot;--refentry&quot;, output. If not specific, &quot;dtdparse&quot; is used.</dd> 
<dt>--chilren</dt> 
 
<dt>--nochilren</dt> 
<dd>Include, or not include, list of children for elements. The default is to include.</dd> 
<dt>--content-model</dt> 
<dd>Include, or not include, element content models in documentation.</dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.</dd> 
<dt>--description</dt> 
<dd>Include, or not include, Description sections in documentation. The default is to include.</dd> 
<dt>--examples</dt> 
 
<dt>--noexamples</dt> 
<dd>Include, or not include, Example sections in documentation. The default is to include.</dd> 
<dt>--exclusions</dt> 
 
<dt>--noexclusions</dt> 
<dd>Include, or not include, element exclusions in documentation. The default is to include.</dd> 
<dt>--html</dt> 
<dd>Generate HTML documentation.</dd> 
<dt>--inclusions</dt> 
 
<dt>--noinclusions</dt> 
<dd>Include, or not include, element inclusions in documentation. The default is to include.</dd> 
<dt>--parents</dt> 
 
<dt>--noparents</dt> 
<dd>Include, or not include, possible element parents in documentation. The default is to include.</dd> 
<dt>--refentry</dt> 
<dd>Generate DocBook Refentry (manpage) documentation.</dd> 
<dt>--synopsis</dt> 
 
<dt>--nosynopsis</dt> 
<dd>Include, or not include, element synopses in documentation. The default is to include.</dd> 
<dt>--tag-minimization</dt> 
 
<dt>--notag-minimization</dt> 
<dd>Include, or not include, element tag minization settings in documentation. The default is to include.</dd> 
<dt>--unexpanded</dt> 
 
<dt>--nounexpanded</dt> 
<dd>Included, or not include, unexpanded content models in element documentation. The default is to include.</dd> 
<dt>--verbose</dt> 
 
<dt>--noverbose</dt> 
<dd>Output progress (the default).</dd> 
<dt>--version</dt> 
<dd>Print program version and synopsis.</dd> 
<dt>--help</dt> 
<dd>Print program synopsis and options available.</dd> 
<dt>--man</dt> 
<dd>Print program manual page.</dd>
</dl> <h2>SEE ALSO</h2>
<p>dtdparse</p>
<p>See SGML::DTDParse for an overview of the DTDParse package.</p> <h2>PREREQUISITES</h2>
<p><b>Getopt::Long</b>, <b>XML::DOM</b></p> <h2>AVAILABILITY</h2>
<p>&lt;<i>http://dtdparse.sourceforge.net/</i>&gt;</p> <h2>AUTHORS</h2>
<p>Originally developed by Norman Walsh, &lt;ndw@nwalsh.com&gt;.</p>
<p>Earl Hood &lt;earl@earlhood.com&gt; picked up support and maintenance.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See SGML::DTDParse for copyright and license information.</p>
