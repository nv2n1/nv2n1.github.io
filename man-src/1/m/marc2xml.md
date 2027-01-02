---
title: "marc2xml(1)"
name: "marc2xml"
section: "1"
letter: "m"
url: "/docs/linux/man/1-marc2xml/"
description: "marc2xml – convert a MARC file to XML"
---

<p>marc2xml – convert a MARC file to XML</p> <h2>SYNOPSIS</h2>
<pre><code>    # convert a file 
    % marc2xml marc.dat &gt; marc.xml
    # or use in a pipeline
    % cat marc.dat | marc2xml &gt; marc.xml</code></pre><h2>DESCRIPTION</h2>
<p>marc2xml is a command line utility for converting MARC21 bibliographic data to XML using the Library of Congress Slim Schema. Conversion is handled using the MARC::Record and MARC::File::XML packages.</p>
