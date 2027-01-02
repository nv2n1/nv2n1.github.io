---
title: "xml2marc(1)"
name: "xml2marc"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xml2marc/"
description: "xml2marc – convert LC SlimSchema XML to MARC21"
---

<p>xml2marc – convert LC SlimSchema XML to MARC21</p> <h2>SYNOPSIS</h2>
<pre><code>    # convert a file 
    % xml2marc marc.xml &gt; marc.dat.
    # or use in a pipeline
    % cat marc.xml | xml2marc &gt; marc.dat</code></pre><h2>DESCRIPTION</h2>
<p>xml2marc is a command line utility for converting XML that uses the Library of Congress Slim Schema to MARC21 bibliographic data. Conversion is handled using the MARC::Record and MARC::File::XML packages.</p>
