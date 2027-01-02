---
title: "SWISS::CC(3)"
name: "swiss-cc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-cc/"
description: "SWISS::CC.pm"
---

<p>SWISS::CC.pm</p> <h2>Description</h2>
<p><b>SWISS::CC</b> represents a comment on a single topic within a SWISS-PROT or TrEMBL entry as specified in the user manual http://www.expasy.org/sprot/userman.html . Each comment is stored in a separate object, either of the type SWISS::CC or of another type, depending on its topic (see SWISS::CCs for more information).</p>
<p>Collectively, comments of all types are stored within a SWISS::CCs container object.</p> <h2>Inherits from</h2>
<p>SWISS::BaseClass.pm</p> <h2>Attributes</h2>
<dl> 
<dt>topic</dt> 
<dd>The topic of this comment.</dd> 
<dt>form</dt> 
<dd>The protein form concerned by this comment (undef/empty = canonical/displayed form OR unknown)</dd> 
<dt>comment</dt> 
<dd>The text of this comment.</dd>
</dl> <h2>Methods</h2> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toString</dt> 
<dd>Returns a string representation of this comment.</dd>
</dl>
