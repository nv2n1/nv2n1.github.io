---
title: "SWISS::CCcopyright(3)"
name: "swiss-cccopyright"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-cccopyright/"
description: "SWISS::CCcopyright"
---

<p>SWISS::CCcopyright</p> <h2>Description</h2>
<p><b>SWISS::CCcopyright</b> represents the copyright statment within the comments block of a SWISS-PROT entry as specified in the user manual <br/> http://www.expasy.org/sprot/userman.html . Collectively, comments of all types <br/> are stored within a SWISS::CCs container object.</p> <h2>Inherits from</h2>
<p>SWISS::BaseClass.pm</p> <h2>Attributes</h2>
<dl> 
<dt>topic</dt> 
<dd> <pre>    The topic of this comment ('Copyright').
    </pre> </dd>
</dl> <h2>Methods</h2> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toText</dt> 

</dl> <h3>Reading/Writing methods</h3>
<dl> 
<dt>toString</dt> 
<dd> <pre>    Returns a string representation of this comment.
    </pre> </dd>
</dl>
