---
title: "Autodia::Handler::PHP(3)"
name: "autodia-handler-php"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autodia-handler-php/"
description: "Autodia::Handler::PHP – AutoDia handler for PHP"
---

<p>Autodia::Handler::PHP – AutoDia handler for PHP</p> <h2>INTRODUCTION</h2>
<p>Autodia::Handler::PHP is registered in the Autodia.pm module, which contains a hash of language names and the name of their respective language - in this case:</p>
<p>%language_handlers = ( .. , 		 php =&gt; &quot;Autodia::Handler::PHP&quot;, 		 .. );</p>
<p>%patterns = ( .. , 	 php =&gt; \%php, <br/> .. );</p>
<p>my %php = ( <br/> regex =&gt; '\w+\.php$', <br/> wildcards =&gt; [ <br/> &quot;php&quot;,&quot;php3&quot;,&quot;php4&quot; <br/> ], <br/> );</p> <h2>CONSTRUCTION METHOD</h2>
<p>use Autodia::Handler::PHP;</p>
<p>my $handler = Autodia::Handler::PHP-&gt;New(\%Config);</p>
<p>This creates a new handler using the Configuration hash to provide rules selected at the command line.</p> <h2>ACCESS METHODS</h2>
<p>$handler-&gt;Parse(filename); # where filename includes full or relative path.</p>
<p>This parses the named file and returns 1 if successful or 0 if the file could not be opened.</p>
<p>$handler-&gt;<b>output()</b>; # any arguments are ignored.</p>
<p>This outputs the output file according to the rules in the %Config hash passed at initialisation of the object and the template.</p>
