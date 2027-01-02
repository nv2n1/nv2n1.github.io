---
title: "SGML::DTDParse(3)"
name: "sgml-dtdparse"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sgml-dtdparse/"
description: "SGML::DTDParse – Parse an SGML or XML DTD"
---

<p>SGML::DTDParse – Parse an SGML or XML DTD</p> <h2>SYNOPSIS</h2>
<pre><code>  use SGML::DTDParse;
  print "This is DTDParse v$SGML::DTDParse::VERSION\n";</code></pre><h2>DESCRIPTION</h2>
<p>The DTDParse collection is a set of Perl modules and scripts for manipulating SGML an XML Document Type Definitions (DTDs). DTDParse is designed primarily to aid in the understanding and documentation of DTDs.</p>
<p>Typical usage of this package is as follows:</p>
<dl> 
<dt>1.</dt> 
<dd>Parse the DTD with dtdparse. This produces an XML representation of the DTD. This representation exposes both the logical structure of the DTD (the actual meta-structure of its grove) and the organizational structure of the DTD (the declarations and parameter entities) that comprise its textual form.</dd> 
<dt>2.</dt> 
<dd>Manipulate the XML document produced by dtdparse to do whatever you want. DTDParse is shipped with several programs that demonstrate various capabilities, including <b>dtdformat</b> which can produce HTML or DocBook &lt;http://www.oasis-open.org/docbook/&gt; RefEntry pages for each element and parameter entity in the DTD.</dd>
</dl> <h2>DTDParse XML DTD</h2>
<p>The following is the XML DTD for XML documents created with dtdparse (the DTD is also provided in the file &quot;etc/dtd.dtd&quot; of the DTDParse distribution):</p>

<pre>  &lt;!-- This is the DTD for the documents produced by DTDParse.
       The public identifier for this DTD is:
        &quot;-//Norman Walsh//DTD DTDParse V2.0//EN&quot;
    --&gt;
  &lt;!ELEMENT dtd (notation|entity|element|attlist)+&gt;
  &lt;!ATTLIST dtd
          version               CDATA   #REQUIRED
          unexpanded    CDATA   #IMPLIED
          title         CDATA   #IMPLIED
          namecase-general      CDATA   #IMPLIED
          namecase-entity       CDATA   #IMPLIED
          xml           CDATA   #IMPLIED
          system-id     CDATA   #IMPLIED
          public-id     CDATA   #IMPLIED
          declaration   CDATA   #IMPLIED
          created-by    CDATA   #IMPLIED
          created-on    CDATA   #IMPLIED
  &gt;
  &lt;!ELEMENT notation EMPTY&gt;
  &lt;!ATTLIST notation
          name          CDATA   #REQUIRED
          public                CDATA   #IMPLIED
          system                CDATA   #IMPLIED
  &gt;
  &lt;!ELEMENT entity (text-expanded?, text?)&gt;
  &lt;!ATTLIST entity
          name          CDATA   #REQUIRED
          type          CDATA   #REQUIRED
          notation      CDATA   #IMPLIED
          public                CDATA   #IMPLIED
          system                CDATA   #IMPLIED
  &gt;
  &lt;!ELEMENT text        (#PCDATA)*&gt;
  &lt;!ELEMENT text-expanded       (#PCDATA)*&gt;
  &lt;!ELEMENT element (content-model-expanded, content-model?,
                     inclusions?, exclusions?)&gt;
  &lt;!ATTLIST element
          name          CDATA   #REQUIRED
          stagm         CDATA   #IMPLIED
          etagm         CDATA   #IMPLIED
          content-type  (element|mixed|cdata|empty|rcdata)      #IMPLIED
  &gt;
  &lt;!ENTITY % cm.mix &quot;sequence-group|or-group|and-group
                     |element-name|parament-name
                     |pcdata|cdata|rcdata|empty&quot;&gt;
  &lt;!ELEMENT content-model-expanded (%cm.mix;)&gt;
  &lt;!ELEMENT content-model (%cm.mix;)&gt;
  &lt;!ELEMENT inclusions (%cm.mix;)&gt;
  &lt;!ELEMENT exclusions (%cm.mix;)&gt;
  &lt;!ELEMENT sequence-group (%cm.mix;)*&gt;
  &lt;!ATTLIST sequence-group
          occurrence    CDATA   #IMPLIED
  &gt;
  &lt;!ELEMENT or-group (%cm.mix;)*&gt;
  &lt;!ATTLIST or-group
          occurrence    CDATA   #IMPLIED
  &gt;
  &lt;!ELEMENT and-group (%cm.mix;)*&gt;
  &lt;!ATTLIST and-group
          occurrence    CDATA   #IMPLIED
  &gt;
  &lt;!ELEMENT element-name EMPTY&gt;
  &lt;!ATTLIST element-name
          name          CDATA   #REQUIRED
          occurrence    CDATA   #IMPLIED
  &gt;
  &lt;!ELEMENT parament-name EMPTY&gt;
  &lt;!ATTLIST parament-name
          name          CDATA   #REQUIRED
  &gt;
  &lt;!ELEMENT empty EMPTY&gt;
  &lt;!ELEMENT pcdata EMPTY&gt;
  &lt;!ELEMENT cdata EMPTY&gt;
  &lt;!ELEMENT rcdata EMPTY&gt;
  &lt;!ELEMENT attlist (attdecl, attribute+)&gt;
  &lt;!ATTLIST attlist
          name  CDATA   #REQUIRED
  &gt;
  &lt;!ELEMENT attdecl (#PCDATA)&gt;
  &lt;!ELEMENT attribute EMPTY&gt;
  &lt;!ATTLIST attribute
          name          CDATA   #REQUIRED
          type          CDATA   #REQUIRED
          enumeration   (yes|no|notation)       #IMPLIED
          value         CDATA   #REQUIRED
          default               CDATA   #REQUIRED
  &gt;
</pre> <h2>SEE ALSO</h2>
<p>dtdparse, dtdformat, dtddiff, dtdflatten, SGML::DTDParse::DTD</p> <h2>PREREQUISITES</h2>
<p>The prerequisites listed are for all modules and scripts:</p>
<p><b>Getopt::Long</b>, <b>Text::DelimMatch</b>, <b>XML::Parser</b>, <b>XML::DOM</b></p>
<p>For prerequisites that apply for a specific script or module, see the individual scripts' and modules' reference pages.</p> <h2>AVAILABILITY</h2>
<p>&lt;<i>http://dtdparse.sourceforge.net/</i>&gt;</p> <h2>AUTHORS</h2>
<p>DTDParse package originally developed by Norman Walsh, &lt;ndw@nwalsh.com&gt;.</p>
<p>Earl Hood, &lt;earl@earlhood.com&gt;, picked up support and maintenance.</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright (C) 1999-2001, 2003 Norman Walsh
  Copyright (C) 2005, Earl Hood
</pre>
<p>DTDParse may be copied only under the terms of either the Artistic License or the GNU General Public License, which may be found in the DTDParse distribution.</p>
