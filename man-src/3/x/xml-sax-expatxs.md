---
title: "XML::SAX::ExpatXS(3)"
name: "xml-sax-expatxs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-sax-expatxs/"
description: "XML::SAX::ExpatXS – Perl SAX 2 XS extension to Expat parser"
---

<p>XML::SAX::ExpatXS – Perl SAX 2 XS extension to Expat parser</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::SAX::ExpatXS;
 $handler = MyHandler-&gt;new();
 $parser = XML::SAX::ExpatXS-&gt;new( Handler =&gt; $handler );
 $parser-&gt;parse_uri($uri);
  #or
 $parser-&gt;parse_string($xml);</code></pre><h2>DESCRIPTION</h2>
<p>XML::SAX::ExpatXS is a direct XS extension to Expat XML parser. It implements Perl SAX 2.1 interface. See http://perl-xml.sourceforge.net/perl-sax/ for Perl SAX API description. Any deviations from the Perl SAX 2.1 specification are considered as bugs.</p> <h3>Features</h3>
<p>The parser behavior can be changed by setting features.</p>

<pre> $parser-&gt;set_feature(FEATURE, VALUE);
</pre>
<p>XML::SAX::ExpatXS provides these adjustable features:</p>
<dl> 
<dt>&quot;http://xmlns.perl.org/sax/join-character-data&quot;</dt> 
<dd>Consequent character data are joined (1, default) or not (0).</dd> 
<dt>&quot;http://xmlns.perl.org/sax/ns-attributes&quot;</dt> 
<dd>Namespace attributes are reported as common attributes (1, default) or not (0).</dd> 
<dt>&quot;http://xmlns.perl.org/sax/xmlns-uris&quot;</dt> 
<dd>When set on, xmlns and xmlns:* attributes are put into namespaces in a Perl SAX traditional way; xmlns attributes are in no namespace while xmlns:* attributes are in the &quot;http://www.w3.org/2000/xmlns/&quot; namespace. This feature is set to 1 by default.</dd> 
<dt>&quot;http://xml.org/sax/features/xmlns-uris&quot;</dt> 
<dd>This feature applies if and only if the &quot;http://xmlns.perl.org/sax/xmlns-uris&quot; feature is off. Then, xmlns and xmlns:* attributes are both put into no namespace (0, default) or into &quot;http://www.w3.org/2000/xmlns/&quot; namespace (1).</dd> 
<dt>&quot;http://xmlns.perl.org/sax/locator&quot;</dt> 
<dd>The document locator is updated (1, default) for ContentHadler events or not (0).</dd> 
<dt>&quot;http://xmlns.perl.org/sax/recstring&quot;</dt> 
<dd>A recognized string (the text string currently processed by this XML parser) is either maintained as $parser-&gt;{ParseOptions}{RecognizedString} (1) or not (0, default).</dd> 
<dt>&quot;http://xml.org/sax/features/external-general-entities&quot;</dt> 
<dd>Controls whether this parser processes external general entities (1, default) or not (0).</dd> 
<dt>&quot;http://xml.org/sax/features/external-parameter-entities&quot;</dt> 
<dd>Controls whether this parser processes external parameter entities including an external DTD subset (1) or not (0, default).</dd>
</dl> <h3>Constructor Options</h3>
<p>Apart from features, the behavior of this parser can also be changed with options to the constructor.</p>
<dl> 
<dt>ParseParamEnt</dt> 
<dd> <pre> ParseParamEnt =&gt; 1
    </pre> <p>This option meaning is exactly the same as the &quot;http://xml.org/sax/features/external-parameter-entities&quot; feature. The option is supported only because of the compatibility with older versions of this module. Turned off by default.</p> </dd> 
<dt>NoExpand</dt> 
<dd> <pre> NoExpand =&gt; 1
    </pre> <p>No internal entities are expanded if this option is turned on. Turned off by default.</p> </dd>
</dl> <h3>Read-only Properties</h3>
<dl> 
<dt>ExpatVersion</dt> 
<dd>This property returns a version of linked Expat library, for example expat_1.95.7.</dd>
</dl> <h2>AUTHORS</h2>
<pre> Petr Cimprich &lt;pcimprich AT gmail DOT com&gt; (maintainer)
 Matt Sergeant &lt;matt AT sergeant DOT org&gt;
</pre> <h2>COPYRIGHT</h2>
<p>2002-2004 Matt Sergeant, 2004-2011 Petr Cimprich. All rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
