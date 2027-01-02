---
title: "XML::DOM::ValParser(3)"
name: "xml-dom-valparser"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dom-valparser/"
description: "XML::DOM::ValParser – an XML::DOM::Parser that validates at parse time"
---

<p>XML::DOM::ValParser – an XML::DOM::Parser that validates at parse time</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::DOM::ValParser;
 my %expat_options = (KeepCDATA =&gt; 1, 
                      Handlers =&gt; [ Unparsed =&gt; \&amp;my_Unparsed_handler ]);
 my $parser = new XML::DOM::ValParser (%expat_options);
 eval {
     local $XML::Checker::FAIL = \&amp;my_fail;
     my $doc = $parser-&gt;parsefile ("fail.xml");
     ... XML::DOM::Document was created successfully ...
 };
 if ($@) {
     # Either XML::Parser (expat) threw an exception or my_fail() died.
     ... your error handling code here ...
     # Note that the XML::DOM::Document is automatically disposed off and
     # will be garbage collected
 }
 # Throws an exception (with die) when an error is encountered, this
 # will stop the parsing process.
 # Don't die if a warning or info message is encountered, just print a message.
 sub my_fail {
     my $code = shift;
     die XML::Checker::error_string ($code, @_) if $code &lt; 200;
     XML::Checker::print_error ($code, @_);
 }</code></pre><h2>DESCRIPTION</h2>
<p>Use XML::DOM::ValParser wherever you would use XML::DOM::Parser and your XML will be checked using XML::Checker at parse time.</p>
<p>See XML::DOM for details on XML::DOM::Parser options. See XML::Checker for details on setting the fail handler (my_fail.)</p>
<p>The following handlers are currently supported, just like XML::DOM::Parser: Init, Final, Char, Start, End, Default, Doctype, CdataStart, CdataEnd, XMLDecl, Entity, Notation, Proc, Default, Comment, Attlist, Element, Unparsed.</p> <h2>XML::DOM::ValParser</h2>
<p>XML::DOM::ValParser extends from XML::Checker::Parser. It creates an XML::Checker object and routes all event handlers through the checker, before processing the events to create the XML::DOM::Document.</p>
<p>Just like XML::Checker::Parser, the checker object can be retrieved with the <b>getChecker()</b> method and can be reused later on (provided that the DOCTYPE section of the XML::DOM::Document did not change in the mean time.)</p>
<p>You can control which errors are fatal (and therefore should stop creation of the XML::DOM::Document) by filtering the appropriate error codes in the global $XML::Checker::FAIL handler (see &quot;ERROR_HANDLING&quot; in XML::Checker) and calling <i>die</i> or <i>croak</i> appropriately.</p>
<p>Just like XML::Checker::Parser, XML::DOM::ValParser supports the SkipExternalDTD and SkipInsignifWS options. See XML::Checker::Parser for details.</p> <h2>AUTHOR</h2>
<p>Enno Derksen is the original author.</p>
<p>Send bug reports, hints, tips, suggestions to T.J. Mather at &lt;<i>tjmather@tjmather.com</i>&gt;.</p> <h2>SEE ALSO</h2>
<p>XML::DOM, XML::Checker (&quot;SEE_ALSO&quot; in XML::Checker)</p>
