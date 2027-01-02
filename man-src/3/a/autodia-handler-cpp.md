---
title: "Autodia::Handler::Cpp(3)"
name: "autodia-handler-cpp"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autodia-handler-cpp/"
description: "Autodia::Handler::Cpp – AutoDia handler for C++"
---

<p>Autodia::Handler::Cpp – AutoDia handler for C++</p> <h2>INTRODUCTION</h2>
<p>This module parses files into a Diagram Object, which all handlers use. The role of the handler is to parse through the file extracting information such as Class names, attributes, methods and properties.</p>
<p>HandlerPerl parses files using simple perl rules. A possible alternative would be to write HandlerCPerl to handle C style perl or HandleHairyPerl to handle hairy perl.</p>
<p>HandlerPerl is registered in the Autodia.pm module, which contains a hash of language names and the name of their respective language - in this case:</p>
<p>%language_handlers = { .. , cpp =&gt; &quot;Autodia::Handler::Cpp&quot;, .. };</p> <h2>CONSTRUCTION METHOD</h2>
<p>use Autodia::Handler::Cpp;</p>
<p>my $handler = Autodia::Handler::Cpp-&gt;New(\%Config);</p>
<p>This creates a new handler using the Configuration hash to provide rules selected at the command line.</p> <h2>ACCESS METHODS</h2>
<p>This parses the named file and returns 1 if successful or 0 if the file could not be opened.</p>
<p>$handler-&gt;<b>output_xml()</b>; # interpolates values into an xml or html template</p>
<p>$handler-&gt;<b>output_graphviz()</b>; # generates a gif file via graphviz</p>
