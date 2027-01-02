---
title: "Autodia::Handler::DBI_SQLT(3)"
name: "autodia-handler-dbi_sqlt"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autodia-handler-dbi_sqlt/"
description: "Autodia::Handler::DBI.pm – AutoDia handler for DBI connections"
---

<p>Autodia::Handler::DBI.pm – AutoDia handler for DBI connections</p> <h2>INTRODUCTION</h2>
<p>This module parses the contents of a database through a dbi connection and builds a diagram</p>
<p>%language_handlers = { .. , dbi =&gt; &quot;Autodia::Handler::DBI&quot;, .. };</p> <h2>CONSTRUCTION METHOD</h2>
<p>use Autodia::Handler::DBI;</p>
<p>my $handler = Autodia::Handler::DBI-&gt;New(\%Config); This creates a new handler using the Configuration hash to provide rules selected at the command line.</p> <h2>ACCESS METHODS</h2>
<p>$handler-&gt;Parse($connection); # where connection includes full or dbi connection string</p>
<p>$handler-&gt;<b>output()</b>; # any arguments are ignored.</p>
