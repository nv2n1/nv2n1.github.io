---
title: "Autodia::Handler::ASP(3)"
name: "autodia-handler-asp"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autodia-handler-asp/"
description: "Autodia::Handler::ASP – AutoDia handler for ASP"
---

<p>Autodia::Handler::ASP – AutoDia handler for ASP</p> <h2>INTRODUCTION</h2>
<p>Autodia::Handler::ASP is registered in the Autodia.pm module, which contains a hash of language names and the name of their respective language - in this case:</p>
<p>%language_handlers = ( .. , 		 asp =&gt; &quot;Autodia::Handler::ASP&quot;, 		 .. );</p>
<p>%patterns = ( .. , 	 asp =&gt; \%asp, <br/> .. );</p>
<p>my %asp = ( regex =&gt; '\w+.asp', 		 wildcards =&gt; ['asp'], 		);</p> <h2>CONSTRUCTION METHOD</h2>
<p>use Autodia::Handler::ASP;</p>
<p>my $handler = Autodia::Handler::ASP-&gt;New(\%Config);</p>
<p>This creates a new handler using the Configuration hash to provide rules selected at the command line.</p> <h2>ACCESS METHODS</h2>
<p>$handler-&gt;Parse(filename); # where filename includes full or relative path.</p>
<p>This parses the named file and returns 1 if successful or 0 if the file could not be opened.</p>
<p>$handler-&gt;<b>output()</b>; # any arguments are ignored.</p>
<p>This outputs the output file according to the rules in the %Config hash passed at initialisation of the object and the template.</p>
