---
title: "XML::DTDParser(3)"
name: "xml-dtdparser"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dtdparser/"
description: "XML::DTDParser – quick and dirty DTD parser"
---

<p>XML::DTDParser – quick and dirty DTD parser</p>
<p>Version 2.01</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::DTDParser qw(ParseDTD ParseDTDFile);
  $DTD = ParseDTD $DTDtext;
 #or
  $DTD = ParseDTDFile( $dtdfile)</code></pre><h2>DESCRIPTION</h2>
<p>This module parses a DTD file and creates a data structure containing info about all tags, their allowed parameters, children, parents, optionality etc. etc. etc.</p>
<p>Since I'm too lazy to document the structure, parse a DTD you need and print the result to a file using Data::Dumper. The datastructure should be selfevident.</p>
<p>Note: The module should be able to parse just about anything, but it intentionaly looses some information. Eg. if the DTD specifies that a tag should contain either CHILD1 or CHILD2 you only get that CHILD1 and CHILD2 are optional. That is is the DTD contains 	&lt;!ELEMENT FOO (BAR|BAZ)&gt; the result will be the same is if it contained 	&lt;!ELEMENT FOO (BAR?,BAZ?)&gt;</p>
<p>You get the original unparsed parameter list as well so if you need this information you may parse it yourself.</p>
<p>Since version 1.6 this module supports my &quot;extensions&quot; to DTDs. If the DTD contains a comment in form</p>

<pre>        &lt;!--#info element=XXX foo=bar greeting=&quot;Hello World!&quot; person='d''Artagnan'--&gt;
</pre>
<p>and there is an element XXX in the DTD, the resulting hash for the XXX will contain</p>

<pre>        'foo' =&gt; 'bar',
        'person' =&gt; 'd\'Artagnan',
        'greeting =&gt; 'Hello World!'
</pre>
<p>If the DTD contains</p>

<pre>        &lt;!--#info element=XXX attribute=YYY break=no--&gt;
</pre>
<p>the</p>

<pre>        $DTD-&gt;{XXX}-&gt;{attributes}-&gt;{YYY}-&gt;[4]
</pre>
<p>will be set to</p>

<pre>        { break =&gt; 'no' }
</pre>
<p>I use this parser to import the DTD into the database so that I could map some fields to certain tags for output and I want to be able to specify the mapping inside the file:</p>

<pre>        &lt;!--#info element=TagName map_to=&quot;FieldName&quot;--&gt;
</pre> <h3>EXPORT</h3>
<p>By default the module exports all (both) it's functions. If you only want one, or none use</p>

<pre>        use XML::DTDParser qw(ParseDTD);
        or
        use XML::DTDParser qw();
</pre>
<dl> 
<dt>ParseDTD</dt> 
<dd> <pre>        $DTD = ParseDTD $DTDtext;
    </pre> <p>Parses the $DTDtext and creates a data structure. If the $DTDtext contains some &lt;!ENTITY ... SYSTEM &quot;...&quot;&gt; declarations those are read and parsed as needed. The paths are relative to current directory.</p> <p>The module currently doesn't support URLs here yet.</p> </dd> 
<dt>ParseDTDFile</dt> 
<dd> <pre>        $DTD = ParseDTDFile $DTDfile;
    </pre> <p>Parses the contents of $DTDfile and creates a data structure. If the $DTDfile contains some &lt;!ENTITY ... SYSTEM &quot;...&quot;&gt; declarations those are read and parsed as needed. The paths are relative to the $DTDfile.</p> <p>The module currently doesn't support URLs here yet.</p> </dd> 
<dt>FindDTDRoot</dt> 
<dd> <pre>        $DTD = ParseDTD $DTDtext;
        @roots = FindDTDRoot $DTD;
    </pre> <p>Returns all tags that have no parent. There could be several such tags defined by the DTD. Especialy if it used some common includes.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Jenda@Krynicky.cz http://Jenda.Krynicky.cz</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002 Jan Krynicky &lt;Jenda@Krynicky.cz&gt;. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
