---
title: "Autodia::Handler(3)"
name: "autodia-handler"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autodia-handler/"
description: "Handler.pm – generic language handler superclass"
---

<h3>process</h3>
<p>parse file(s), takes hashref of configuration, returns no of files processed</p> <h2>NAME</h2>
<p>Handler.pm - generic language handler superclass</p> <h2>CONSTRUCTION METHOD</h2>
<p>Not actually used but subclassed ie HandlerPerl or HandlerC as below:</p>
<p>my $handler = HandlerPerl-&gt;New(\%Config);</p>
