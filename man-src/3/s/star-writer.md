---
title: "STAR::Writer(3)"
name: "star-writer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-star-writer/"
description: "STAR::Writer – Perl extension for writing STAR::DataBlock objects as files."
---

<p>STAR::Writer – Perl extension for writing STAR::DataBlock objects as files.</p> <h3>Version</h3>
<p>This documentation refers to version 0.01 of this module.</p> <h2>SYNOPSIS</h2>
<pre><code>  use STAR::Writer;
  
  STAR::Writer-&gt;write_cif( -dataref=&gt;$data, -file=&gt;$file );</code></pre><h2>DESCRIPTION</h2>
<p>This module will provide several methods for writing STAR::DataBlocks as files in different format. Currently, there is a write_cif method, which writes a STAR::DataBlock or STAR::Dictionary object as a file in CIF (STAR) format.</p> <h2>CLASS METHODS</h2> <h3>write_cif</h3>
<pre>  Usage:  STAR::Writer-&gt;write_cif( -dataref=&gt;$data,
                                   -file=&gt;$file [,
                                   -options=&gt;$options ] );
</pre>
<p>Write the STAR::DataBlock object referenced by $data to the file specified by $file. $options are 'l' for logging activity (to STDERR) and 'd' for debugging.</p> <h2>COMMENTS</h2>
<p>Categories and items are currently written out in alphabetical order. Obviously, this is of no importance to automated parsing. However, it may not be desirable for visual inspection of files.</p> <h2>AUTHOR</h2>
<p>Wolfgang Bluhm, mail@wbluhm.com</p> <h3>Acknowledgments</h3>
<p>Thanks to Phil Bourne, Helge Weissig, Anne Kuller, Doug Greer, Michele Bluhm, and others for support, help, and comments.</p> <h2>COPYRIGHT</h2>
<p>A full copyright statement is provided with the distribution Copyright (c) 2000 University of California, San Diego</p> <h2>SEE ALSO</h2>
<p>STAR::Parser, STAR::Dictionary.</p>
