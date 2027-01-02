---
title: "Bio::MAGE::XML::Handler::ObjectHandlerI(3)"
name: "bio-mage-xml-handler-objecthandleri"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-mage-xml-handler-objecthandleri/"
description: "Bio::MAGE::XML::Handler::ObjectHandlerI – Abstract class for processing Bio::MAGE objects."
---

<p>Bio::MAGE::XML::Handler::ObjectHandlerI – Abstract class for processing Bio::MAGE objects.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $objhandler;    #get an Bio::MAGE::XML::ObjectHandlerI somehow
  my $handler;       #get an Bio::MAGE::XML::Handler somehow
  my $reader;        #get a  Bio::MAGE::XML::Reader somehow
  $handler-&gt;objecthandler($objhandler);
  $reader-&gt;handler($handler)</code></pre> <h2>METHODS</h2> <h3>CONSTRUCTORS AND FRIENDS</h3> <h3>METHODS</h3> <h2>AUTHORS</h2>
<pre> Copyright (c) 2002
 Allen Day, &lt;allenday@ucla.edu&gt;
</pre>
