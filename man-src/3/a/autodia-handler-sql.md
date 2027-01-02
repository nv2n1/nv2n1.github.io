---
title: "Autodia::Handler::SQL(3)"
name: "autodia-handler-sql"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autodia-handler-sql/"
description: "Autodia::Handler::SQL.pm – AutoDia handler for SQL"
---

<p>Autodia::Handler::SQL.pm – AutoDia handler for SQL</p> <h2>INTRODUCTION</h2>
<p>Autodia::Handler::SQL parses files into a Diagram Object, which all handlers use. The role of the handler is to parse through the file extracting information such as table names, field names, relationships and keys.</p>
<p>SQL is registered in the Autodia.pm module, which contains a hash of language names and the name of their respective language - in this case:</p>
<p>%language_handlers = { .. , sql =&gt; &quot;Autodia::Handler::SQL&quot;, .. };</p> <h2>CONSTRUCTION METHOD</h2>
<p>use Autodia::Handler::SQL;</p>
<p>my $handler = Autodia::Handler::SQL-&gt;New(\%Config); This creates a new handler using the Configuration hash to provide rules selected at the command line.</p> <h2>ACCESS METHODS</h2>
<p>$handler-&gt;Parse(filename); # where filename includes full or relative path.</p>
<p>This parses the named file and returns 1 if successful or 0 if the file could not be opened.</p>
<p>$handler-&gt;<b>output()</b>;</p>
<p>This outputs the Dia XML file according to the rules in the %Config hash passed at initialisation of the object. It also allows you to output VCG, Dot or images rendered through GraphViz and VCG.</p>
