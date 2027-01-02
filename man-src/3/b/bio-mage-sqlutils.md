---
title: "Bio::MAGE::SQLUtils(3)"
name: "bio-mage-sqlutils"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-mage-sqlutils/"
description: "Bio::MAGE::SQLWriter – a module for exporting MAGE-OM objects to a database"
---

<p>Bio::MAGE::SQLWriter – a module for exporting MAGE-OM objects to a database</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::MAGE::SQLWriter;
  my $writer = Bio::MAGE::SQLWriter-&gt;new(@args);
  use dbhandle;
  my $dbhandle = dbhandle-&gt;new();
  $writer-&gt;obj2database($dbhandle,@object_list);</code></pre><h2>DESCRIPTION</h2>
<p>Methods for transforming information from a MAGE-OM objects into tuples in a MAGE database.</p> <h2>METHODS</h2>
<dl> 
<dt>write($MAGE_object);</dt> 
<dd>&quot;write()&quot; prints the objects contained in $MAGE_object as MAGE-ML to the file handle used by the writer.</dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 249:</dt> 
<dd>'=item' outside of any '=over' <p>=over without closing =back</p> </dd>
</dl>
