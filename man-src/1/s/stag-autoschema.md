---
title: "stag-autoschema(1)"
name: "stag-autoschema"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stag-autoschema/"
description: "stag-autoschema – writes the implicit stag-schema for a stag file"
---

<p>stag-autoschema – writes the implicit stag-schema for a stag file</p> <h2>SYNOPSIS</h2>
<pre><code>  stag-autoschema -w sxpr sample-data.xml
  stag-autoschema -dtd sample-data.xml</code></pre><h2>DESCRIPTION</h2>
<p>Takes a stag compatible file (xml, sxpr, itext), or a file in any format plus a parser, and writes out the implicit underlying stag-schema</p>
<p>stag-schema should look relatively self-explanatory.</p>
<p>Here is an example stag-schema, shown in sxpr syntax:</p>

<pre>  (db
   (person*
    (name &quot;s&quot;
    (address+
     (address_type &quot;s&quot;)
     (street &quot;s&quot;)
     (street2? &quot;s&quot;)
     (city &quot;s&quot;)
     (zip? &quot;s&quot;)))))
</pre>
<p>The database db contains zero or more persons, each person has a mandatory name and at least one address.</p>
<p>The cardinality mnemonics are as follows:</p>
<dl> 
<dt>+</dt> 
<dd>1 or more</dd> 
<dt>?</dt> 
<dd>0 or one</dd>
</dl>
<dl> 
<dt>*</dt> 
<dd>0 or more</dd>
</dl>
<p>The default cardinality is 1</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>-p|parser FORMAT</dt> 
<dd>FORMAT is one of xml, sxpr or itext, or the name of a perl module <p>xml assumed as default</p> </dd> 
<dt>-dtd</dt> 
<dd>exports schema as DTD</dd> 
<dt>-w|writer FORMAT</dt> 
<dd>FORMAT is one of xml, sxpr or itext, or the name of a perl module, OR DTD <p>The default is sxpr</p> <p>note that stag schemas exported as xml will be invalid xml, due to the use of symbols *, +, ? in the node names</p> </dd>
</dl> <h2>LIMITATIONS</h2>
<p>not event based - memory usage becomes exhorbitant on large files; prepare a small sample beforehand</p>
