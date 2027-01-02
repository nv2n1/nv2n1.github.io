---
title: "existDB(1)"
name: "existdb"
section: "1"
letter: "e"
url: "/docs/linux/man/1-existdb/"
description: "existDB – management of existDB files"
---

<p>existDB – management of existDB files</p> <h2>SYNOPSIS</h2>
<p>existDB [-mersize mersize] -build some.fasta prefix</p><p>existDB -describe prefix</p><p>existDB -testfiles some.fasta prefix</p><p>existDB -testexistence some.fasta</p><p>existDB -testexhaustive some.fasta some.meryl</p><h2>DESCRIPTION</h2>
<p>This program is part of libkmer.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-mersize</b><i> mersize</i></dt> 
<dd>Use the specified <i>mersize</i> when building <b>existDB</b> tables.</dd> 
<dt><b>-build</b> <i>some.fasta</i> <i>prefix</i></dt> 
<dd>Build an <b>existDB</b> on all mers in <i>some.fasta</i> and save the tables into <i>prefix</i>.</dd> 
<dt><b>-describe</b><i> prefix</i></dt> 
<dd>Reports the state of some <b>existDB</b> file.</dd> 
<dt><b>-testfiles</b> <i>some.fasta</i> <i>prefix</i></dt> 
<dd>Build an <b>existDB</b> table from <i>some.fasta</i>. Write that table to disk. Load the table back. Compare that each mer in <i>some.fasta</i> is present in all three <b>existDB</b> tables created earlier.</dd> 
<dt><b>-testexistence</b><i> some.fasta</i></dt> 
<dd>Build an <b>existDB</b> table from <i>some.fasta</i>, check that every mer in <i>some.fasta</i> can be found in the table. Does not guarantee that every mer in the table is found in the file.</dd> 
<dt><b>-testexhaustive</b> <i>some.fasta</i> <i>some.meryl</i></dt> 
<dd>Build an <b>existDB</b> table from <i>some.fasta</i>, check _EVERY_ mer for existence. Complain if a mer exists in the table but not in the <b>meryl</b>(1) database. Assumes <i>some.meryl</i> is the mercount of <i>some.fasta</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>meryl</b>(1), <b>positionDB</b>(1)</p>
