---
title: "STAR::Dictionary(3)"
name: "star-dictionary"
section: "3"
letter: "s"
url: "/docs/linux/man/3-star-dictionary/"
description: "STAR::Dictionary – Perl extension for handling dictionaries that were parsed from STAR compliant files."
---

<p>STAR::Dictionary – Perl extension for handling dictionaries that were parsed from STAR compliant files.</p> <h3>Version</h3>
<p>This documentation refers to version 0.56 of this module.</p> <h2>SYNOPSIS</h2>
<pre><code>  use STAR::Dictionary;
  $dict_obj = STAR::Dictionary-&gt;new(-file=&gt;$file);
  @items_in_dict = $dict_obj-&gt;get_save_blocks;</code></pre><h2>DESCRIPTION</h2>
<p>This package contains class and object methods for Dictionary objects created by STAR::Parser. This class is a sub class of STAR::DataBlock. It supports all methods from STAR::DataBlock (see related documentation), as well as the additional method get_save_blocks.</p> <h2>OBJECT METHODS</h2> <h3>get_save_blocks</h3>
<pre>  Usage:   @save_blocks = $dict_obj-&gt;get_save_blocks;
</pre>
<p>This methods returns an array with all save_ blocks found in the Dictionary object. Each item defined in the dictionary is described within a save block. In addition, items pertaining to the dictionary itself (such as _dictionary.version) are found outside of save blocks in the dictionary file. In the data structure of a Dictionary object, these items are gathered in a &quot;$s='-'&quot; save block.</p> <h2>AUTHOR</h2>
<p>Wolfgang Bluhm, mail@wbluhm.com</p> <h3>Acknowledgments</h3>
<p>Thanks to Phil Bourne, Helge Weissig, Anne Kuller, Doug Greer, Michele Bluhm, and others for support, help, and comments.</p> <h2>COPYRIGHT</h2>
<p>A full copyright statement is provided with the distribution Copyright (c) 2000 University of California, San Diego</p> <h2>SEE ALSO</h2>
<p>STAR::Parser, STAR::DataBlock.</p>
