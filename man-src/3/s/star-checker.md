---
title: "STAR::Checker(3)"
name: "star-checker"
section: "3"
letter: "s"
url: "/docs/linux/man/3-star-checker/"
description: "STAR::Checker – Perl extension for checking DataBlock objects"
---

<p>STAR::Checker – Perl extension for checking DataBlock objects</p> <h3>Version</h3>
<p>This documentation refers to version 0.02 of this module.</p> <h2>SYNOPSIS</h2>
<pre><code>  use STAR::Checker;
 
  $check = STAR::Checker-&gt;check( -datablock=&gt;$ARGV[0],
                                 -dictionary=&gt;$ARGV[1] );</code></pre><h2>DESCRIPTION</h2>
<p>Contains the checker object, with methods for checking DataBlock object against STAR rules and against a specified dictionary. DataBlock objects are created by Parser and modified by DataBlock.</p> <h2>CLASS METHODS</h2> <h3>check</h3>
<pre>  Usage:   $check = STAR::Checker-&gt;check(-datablock=&gt;$data, 
                                         -dictionary=&gt;$dict [,
                                         -options=&gt;$options ] );
</pre>
<p>Checks the DataBlock object $data against the dictionary object $dict (see STAR::Parser and STAR::DataBlock). Checks 1) whether all items in the DataBlock are defined in the dictionary, 2) whether mandatory items are present in the file, 3) whether dependent items are present in the file (e.g. cartn_x makes cartn_y and cartn_z dependent), 4) whether parent items are present, and 5) whether the item values in the DataBlock conform to the item type definitions in the dictionary.</p>
<p>Returns 1 if the check was successful (no problems were found), and 0 if the check was unsuccessful (problems were found). A list of the specific problems is written to STDERR when &quot;-options=&gt;'l'&quot; is specified.</p> <h2>AUTHOR</h2>
<p>Wolfgang Bluhm, mail@wbluhm.com</p> <h3>Acknowledgments</h3>
<p>Thanks to Phil Bourne, Helge Weissig, Anne Kuller, Doug Greer, Michele Bluhm, and others for support, help, and comments.</p> <h2>COPYRIGHT</h2>
<p>A full copyright statement is provided with the distribution Copyright (c) 2000 University of California, San Diego</p> <h2>SEE ALSO</h2>
<p>STAR::Parser, STAR::DataBlock, STAR::Dictionary.</p>
