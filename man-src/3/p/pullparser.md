---
title: "pullparser(3)"
name: "pullparser"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pullparser/"
description: "tdom::pullparser – Create an XML pull parser command"
---

<p>tdom::pullparser – Create an XML pull parser command</p> <h2>SYNOPSIS</h2>
<pre><code>package require tdom
    tdom::pullparser cmdName  ? -ignorewhitecdata ? 
    
</code></pre><h2>DESCRIPTION</h2>
<p>This command creates XML pull parser commands with a simple API, along the lines of a simple StAX parser. After creation, you've to set an input source, to do anything useful with the pull parser. For this see the methods <i>input</i>, <i>inputchannel</i> and <i>inputfile</i>.</p>
<p>The parser has always a <i>state</i>. You start parsing the XML data until some next state, do what has to be done and skip again to the next state. XML well-formedness errors along the way will be reported as TCL_ERROR with additional info in the error message.</p>
<p>The pull parsers don't follow external entities and are XML 1.0 only, they know nothing about XML Namespaces. You get the tags and attribute names as in the source. You aren't noticed about comments, processing instructions and external entities; they are silently ignored for you. CDATA Sections are handled as if their content would have been provided without using a CDATA Section.</p>
<p>On the brighter side is that character entity and attribute default declarations in the internal subset are respected (because of using expat as underlying parser). It is probably somewhat faster than a comperable implementation with the SAX interface. It's a nice programming model. It's a slim interface.</p>
<p>If the option <i>-ignorewhitecdata</i> is given, the created XML pull parser command will ignore any white space only (' ', \t, \n and \r) text content between START_TAG and START_TAG / END_TAG. The parser won't stop at such input and will create TEXT state events only for not white space only text.</p>
<p>Not all methods are valid in every state. The parser will raise TCL_ERROR if a method is called in a state the method isn't valid for. Valid methods of the created commands are:</p>
<dl> 
<dt><b></b><b>state</b><b></b></dt> 
<dd>This method is valid in all parser states. The possible return values and their meanings are:</dd>
</dl> <ul> <li><i>READY</i> - The parser is created or reset, but no input is set.</li> <li><i>START_DOCUMENT</i> - Input is set, parser is ready to start parsing.</li> <li><i>START_TAG</i> - Parser has stopped parsing at a start tag.</li> <li><i>END_TAG</i> - Parser has stopped parsing at an end tag</li> <li><i>TEXT</i> - Parser has stopped parsing to report text between tags.</li> <li><i>END_DOKUMENT</i> - Parser has finished parsing without error.</li> <li><i>PARSE_ERROR</i> - Parser stopped parsing at XML error in input.</li>
</ul> <dl> 
<dt><b></b><b>input</b><b> </b><i>data</i><b></b></dt> 
<dd>This method is only valid in state <i>READY</i>. It prepares the parser to use <i>data</i> as XML input to parse and switches the parser into state START_DOCUMENT.</dd> 
<dt><b></b><b>inputchannel</b><b> </b><i>channel</i><b></b></dt> 
<dd>This method is only valid in state <i>READY</i>. It prepares the parser to read the XML input to parse out of <i>channel</i> and switches the parser into state START_DOCUMENT.</dd> 
<dt><b></b><b>inputfile</b><b> </b><i>filename</i><b></b></dt> 
<dd>This method is only valid in state <i>READY</i>. It open <i>filename</i> and prepares the parser to read the XML input to parse out of that file. The method returns TCL_ERROR, if the file could not be open in read mode. Otherwise it switches the parser into state START_DOCUMENT.</dd> 
<dt><b></b><b>next</b><b></b></dt> 
<dd>This method is valid in state <i>START_DOCUMENT</i>, <i>START_TAG</i>, <i>END_TAG</i> and <i>TEXT</i>. It continues parsing of the XML input until the next event, which it will return.</dd> 
<dt><b></b><b>tag</b><b></b></dt> 
<dd>This method is only valid in states <i>START_TAG</i> and <i>END_TAG</i>. It returns the tag name of the current start or end tag.</dd> 
<dt><b></b><b>attributes</b><b></b></dt> 
<dd>This method is only valid in state <i>START_TAG</i>. It returns all attributes of the element in a name value list.</dd> 
<dt><b></b><b>text</b><b></b></dt> 
<dd>This method is only valid in state <i>TEXT</i>. It returns the character data of the event. There will be always at most one TEXT event between START_TAG and the next START_TAG or END_TAG event.</dd> 
<dt><b></b><b>skip</b><b></b></dt> 
<dd>This method is only valid in state <i>START_TAG</i>. It skips to the corresponding end tag and ignores all events (but not XML parsing errors) on the way and returns the new state END_TAG.</dd> 
<dt><b></b><b>find-element</b><b> </b>?<b> tagname | -names tagnames </b>?<b></b></dt> 
<dd>This method is only valid in states <i>START_DOCUMENT</i>, <i>START_TAG</i> and <i>END_TAG</i>. It skips forward until the next element start tag with tag name <i>tagname</i> and returns the new state START_TAG. If a list of tagnames is provided with the <i>-names</i> option, any of the <i>tagnames</i> match. If there isn't such an element the parser stops at the end of the input and returns END_DOCUMENT.</dd> 
<dt><b></b><b>reset</b><b></b></dt> 
<dd>This method is valid in all parser states. It resets the parser into READY state and returns that.</dd> 
<dt><b></b><b>delete</b><b></b></dt> 
<dd>This method is valid in all parser states. It deletes the parser command.</dd>
</dl>
<p>Miscellaneous methods:</p>
<dl> 
<dt><b></b><b>line</b><b></b></dt> 
<dd>This method is valid in all parser states except READY and TEXT. It returns the line number of the parsing position. Line counting starts with 1.</dd> 
<dt><b></b><b>column</b><b></b></dt> 
<dd>This method is valid in all parser states except READY and TEXT. It returns the offset, from the beginning of the current line, of the parsing position. Column counting starts with 0.</dd>
</dl> <h2>KEYWORDS</h2>
<p>XML, pull, parsing</p>
