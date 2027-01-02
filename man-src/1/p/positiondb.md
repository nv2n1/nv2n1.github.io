---
title: "positionDB(1)"
name: "positiondb"
section: "1"
letter: "p"
url: "/docs/linux/man/1-positiondb/"
description: "positionDB – management of posDB files"
---

<p>positionDB – management of posDB files</p> <h2>SYNOPSIS</h2>
<p>positionDB [-mersize k] [-merskip k] [-use a-b,c] [-merbegin b] [-merend e] -sequence s.fasta -output p.posDB</p><p>positionDB -dump datafile</p><p>positionDB -test1 sequence.fasta</p><p>positionDB -test2 db.fasta sequence.fasta</p><h2>OPTIONS</h2> <h3>Building an image</h3>
<dl> 
<dt><b>-mersize</b> <i>k</i></dt> 
<dd>The size of the mers, default=20.</dd> 
<dt><b>-merskip</b> <i>k</i></dt> 
<dd>The skip between mers, default=0</dd> 
<dt><b>-use</b> <i>a</i>-<i>b</i>,<i>c</i></dt> 
<dd>Specify which sequences to use, default=all</dd> 
<dt><b>-merbegin</b> <i>b</i></dt> 
<dd>Build on a subset of the mers, starting at mer #b, default=all mers</dd> 
<dt><b>-merend</b> <i>e</i></dt> 
<dd>Build on a subset of the mers, ending at mer #e, default=all mers</dd> 
<dt><b>-sequence</b> <i>s.fasta</i></dt> 
<dd>Input sequences.</dd> 
<dt><b>-output</b> <i>p.posDB</i></dt> 
<dd>Output filename.</dd>
</dl> <h3>Dumping information about an image</h3>
<p><b>-dump</b> <i>datafile.posDB</i></p> <h3>Running sanity tests</h3>
<dl> 
<dt><b>-test1</b> <i>sequence.fasta</i></dt> 
<dd>Tests if each and every mer is found in the <b>positionDB</b>. Reports if it doesn't find a mer at the correct position. Doesn't report if table has too much stuff.</dd> 
<dt><b>-test2</b> <i>db.fasta</i> <i>sequence.fasta</i></dt> 
<dd>Builds a <b>positionDB</b> from <i>db.fasta</i>, then searches the table for each mer in <i>sequence.fasta</i>. Reports all mers it finds.</dd>
<dd>This is a silly test and you shouldn't do it.</dd></dl> <h2>SEE ALSO</h2>
<p><b>existDB</b>(1), <b>meryl</b>(1)</p>
