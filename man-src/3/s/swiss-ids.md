---
title: "SWISS::IDs(3)"
name: "swiss-ids"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-ids/"
description: "SWISS::IDs.pm"
---

<p>SWISS::IDs.pm</p> <h2>Description</h2>
<p><b>SWISS::IDs</b> represents the ID lines of a SWISS-PROT + TREMBL entry as specified in the user manual http://www.expasy.org/sprot/userman.html .</p> <h2>Inherits from</h2>
<p>SWISS::ListBase.pm</p> <h2>Attributes</h2>
<dl> 
<dt>&quot;list&quot;</dt> 
<dd>This is an array containing a list of all the IDs associated with this entry. The first member will be the primary ID, and any following are the secondary IDs which are not shown in the public section of the entry.</dd> 
<dt>dataClass</dt> 
<dd>The data class, either STANDARD or PRELIMINARY for data from releases prior to 9.0, or Reviewed or Unreviewed for data from later releases.</dd> 
<dt>moleculeType</dt> 
<dd>The molecule type, currently only PRT.</dd> 
<dt>length</dt> 
<dd>The protein length in amino acids.</dd>
</dl> <h2>Methods</h2> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toText</dt> 
 
<dt>sort</dt> 
<dd>IDs must never be sorted, so this method does nothing (but it overwrites the inherited method).</dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 184:</dt> 
<dd>=over without closing =back</dd>
</dl>
