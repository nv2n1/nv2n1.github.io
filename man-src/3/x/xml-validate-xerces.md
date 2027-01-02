---
title: "XML::Validate::Xerces(3)"
name: "xml-validate-xerces"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-validate-xerces/"
description: "XML::Validate::Xerces – Interface to Xerces validator"
---

<p>XML::Validate::Xerces – Interface to Xerces validator</p> <h2>SYNOPSIS</h2>
<pre><code>        my $validator = new XML::Validate::Xerces(%options);
        if ($doc = $validator-&gt;validate($xml)) {
                ... Do stuff with $doc ...
        } else {
                print "Document is invalid\n";
        }</code></pre><h2>DESCRIPTION</h2>
<p>XML::Validate::Xerces is an interface to the Xerces parser which can be used with the XML::Validate module.</p> <h2>METHODS</h2>
<dl> 
<dt>new(%options)</dt> 
<dd>Returns a new XML::Validate::Xerces instance using the specified options. (See OPTIONS below.)</dd> 
<dt>validate($xml)</dt> 
<dd>Returns a true value if $xml could be successfully parsed, undef otherwise.</dd> 
<dt><b>last_dom()</b></dt> 
<dd>Returns the Xerces DOM object of the document last validated.</dd> 
<dt><b>last_error()</b></dt> 
<dd>Returns the error from the last validate call. This is a hash ref with the following fields:</dd>
</dl> <ul> <li>message</li> <li>line</li> <li>column</li>
</ul> <p>Note that the error gets cleared at the beginning of each &quot;validate&quot; call.</p> <dl> 
<dt><b>version()</b></dt> 
<dd>Returns the version of the XML::Xerces module that is installed</dd>
</dl> <h2>OPTIONS</h2>
<p>XML::Validate::Xerces takes the following options:</p>
<dl> 
<dt>strict_validation</dt> 
<dd>If this boolean value is true, the document will be validated during parsing. Otherwise it will only be checked for well-formedness. Defaults to true.</dd> 
<dt>base_uri</dt> 
<dd>Since the XML document is supplied as a string, the validator doesn't know the document's URI. If the document contains any components referenced using relative URI's, you'll need to set this option to the document's URI so that the validator can retrieve them correctly.</dd>
</dl> <h2>ERROR REPORTING</h2>
<p>When a call to validate fails to parse the document, the error may be retrieved using last_error.</p>
<p>On errors not related to the XML parsing, these methods will throw exceptions. Wrap calls with eval to catch them.</p> <h2>DEPENDENCIES</h2>
<p>XML::Xerces</p> <h2>BUGS</h2>
<p>XML::Xerces contains an INIT block that doesn't get run because we load the module in an eval. This causes a warning message to be printed. We then run the code in XML::Xerces ourselves, but this is fragile because XML::Xerces might change. We need to keep an eye on this.</p>
<p>XML::Xerces reacts badly to code which does &quot;use UNIVERSAL&quot; (see &lt;http://issues.apache.org/bugzilla/show_bug.cgi?id=25788&gt;). XML::Validate::Xerces inherits this bug. Modules that are known to cause problems include Time::Piece and versions of XML::Twig prior to April 2005).</p> <h2>VERSION</h2>
<p>$Revision: 1.21 $ on $Date: 2005/09/06 11:05:09 $ by $Author: johna $</p> <h2>AUTHOR</h2>
<p>Nathan Carr, Colin Robertson</p>
<p>&lt;cpan _at_ bbc _dot_ co _dot_ uk&gt;</p> <h2>COPYRIGHT</h2>
<p>(c) BBC 2005. This program is free software; you can redistribute it and/or modify it under the GNU GPL. See the file COPYING in this distribution, or http://www.gnu.org/licenses/gpl.txt</p>
