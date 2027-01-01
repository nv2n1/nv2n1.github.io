---
title: "tdomcmd(3)"
name: "tdomcmd"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tdomcmd/"
description: "tdom – tdom is an expat parser object extension to create an in-memory DOM tree from the input while parsing."
---

<p>tdom – tdom is an expat parser object extension to create an in-memory DOM tree from the input while parsing.</p> <h2>SYNOPSIS</h2>
<pre><code>package require tdom
set parser [expat]
tdom $parser enable
</code></pre><h2>DESCRIPTION</h2>
<p><i>tdom</i> adds the C handler set &quot;tdom&quot; to an tcl expat parser obj. This handler set builds an in-memory DOM tree out of the input, parsed by the parser. A DOM tree created this way behave exactly like a DOM tree created by the &quot;dom&quot; command (see there). In fact, tdom is only another interface to the same functionality; it uses the code behind the <b>dom</b> code for building the DOM tree.</p>
<dl> 
<dt><b></b><b>tdom</b><b> </b><i>parserObj</i><b> </b><b>enable</b><b></b></dt> 

</dl> <p>Adds the tdom C handler set to a Tcl expat parser object. Next time, the parser parses input, the tdom C handler functions create an in-memory DOM tree.</p> <dl> 
<dt><b></b><b>tdom</b><b> </b><i>parserObj</i><b> </b><b>getdoc</b><b></b></dt> 

</dl> <p>Returns the DOM tree as domDoc (see there) object.</p> <dl> 
<dt><b></b><b>tdom</b><b> </b><i>parserObj</i><b> </b><b>setStoreLineColumn</b><b> ?</b><i>boolean</i><b>?</b></dt> 

</dl> <p>See the method <b>setStoreLineColumn</b> of the <b>dom</b> command.</p> <dl> 
<dt><b></b><b>tdom</b><b> </b><i>parserObj</i><b> </b><b>remove</b><b></b></dt> 

</dl> <p>Removes the tdom C handler set from the parser object.</p> <dl> 
<dt><b></b><b>tdom</b><b> </b><i>parserObj</i><b> </b><b>keepEmpties</b><b></b></dt> 

</dl> <p>See the option <b>-keepEmpties</b> of the <b>dom</b> command.</p> <dl> 
<dt><b></b><b>tdom</b><b> </b><i>parserObj</i><b> </b><b>setExternalEntityResolver</b><b> </b><i>script</i><b></b></dt> 

</dl> <h2>SEE ALSO</h2>
<p>dom, expat</p> <h2>KEYWORDS</h2>
<p>DOM, SAX, C handler set</p>
