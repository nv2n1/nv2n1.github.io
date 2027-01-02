---
title: "SWISS::SQs(3)"
name: "swiss-sqs"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-sqs/"
description: "SWISS::SQs.pm"
---

<p>SWISS::SQs.pm</p> <h2>DESCRIPTION</h2>
<p><b>SWISS::SQs</b> represents the SQ lines within an SWISS-PROT + TrEMBL entry as specified in the user manual http://www.expasy.org/sprot/userman.html .</p> <h2>Inherits from</h2>
<p>SWISS::BaseClass.pm</p> <h2>Attributes</h2>
<dl> 
<dt>&quot;seq&quot;</dt> 
<dd>The amino acid sequence in string representation.</dd> 
<dt>&quot;length&quot;</dt> 
<dd>The sequence length.</dd> 
<dt>&quot;molWeight&quot;</dt> 
<dd>The molecular weight.</dd> 
<dt>&quot;crc&quot;</dt> 
<dd>The CRC checksum of the sequence. This is recalculated using the &quot;SWISS::CRC64&quot; module.</dd>
</dl> <h2>Methods</h2> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toText</dt> 
 
<dt>update</dt> 
<dd>Should be called if the sequence has been modified.</dd>
</dl> <h3>Specific methods</h3>
<dl> 
<dt>calcMolWeight string</dt> 
<dd>Calculate the molecular weight for <b>string</b>.</dd>
</dl>
