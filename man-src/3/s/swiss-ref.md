---
title: "SWISS::Ref(3)"
name: "swiss-ref"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-ref/"
description: "SWISS::Ref.pm"
---

<p>SWISS::Ref.pm</p> <h2>Description</h2>
<p><b>SWISS::Ref</b> represents a single reference of a SWISS-PROT + TREMBL entry as specified in the user manual http://www.expasy.org/sprot/userman.html .</p> <h2>Inherits from</h2>
<p>SWISS::BaseClass.pm</p> <h2>Attributes</h2>
<dl> 
<dt>&quot;RN&quot;</dt> 
<dd>The reference number.</dd> 
<dt>&quot;RP&quot;</dt> 
<dd>The RP line(s), unwrapped as a string.</dd> 
<dt>&quot;RC&quot;</dt> 
<dd>Zero or more RC lines. <p>Data structure: {Token}[qualifier1, qualifierN].</p> <p>A hash of arrays. Hash keys are the RC tokens, array elements are the qualifiers for that token.</p> </dd> 
<dt>&quot;RX&quot;</dt> 
<dd>References to bibliographic databases. <p>Data structure: {Database}[identifier1, identifierN].</p> <p>A hash of arrays. Hash keys are the names of bibliographic databases, array elements are the identifiers of the reference for that database.</p> </dd> 
<dt>&quot;RG&quot;</dt> 
<dd>The RG line(s), unwrapped as a string.</dd> 
<dt>&quot;RA&quot;</dt> 
<dd>The list of Authors. <p>An object of type SWISS::ListBase.</p> </dd> 
<dt>&quot;RT&quot;</dt> 
<dd>The publication title, unwrapped as a string.</dd> 
<dt>&quot;RL&quot;</dt> 
<dd>The RL line. <p>Data structure: String.</p> </dd>
</dl> <h2>Methods</h2> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toText</dt> 

</dl> <h3>Writing methods</h3>
<dl> 
<dt>add_MedlineID</dt> 
<dd>Add a RX line 'MEDLINE; nnnnnnnn.' to the reference.</dd> 
<dt>add_Author</dt> 
<dd>Add an author to the RA line of the reference.</dd> 
<dt>rc_sort</dt> 
<dd>Sort elements of the RC line alphabetically.</dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 542:</dt> 
<dd>=over without closing =back</dd>
</dl>
