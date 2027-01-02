---
title: "DBIx::Recordset::FileSeq(3)"
name: "dbix-recordset-fileseq"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-recordset-fileseq/"
description: "DBIx::Recordset::FileSeq – Sequence generator in Filesystem"
---

<p>DBIx::Recordset::FileSeq – Sequence generator in Filesystem</p> <h2>SYNOPSIS</h2>
<pre><code> use DBIx::Recordset::FileSeq ;
 $self = DBIx::Recordset::FileSeq (undef, '/tmp/seq', $min, $max) ;
 
 $val1 = $self -&gt; NextVal ('foo') ;
 $val2 = $self -&gt; NextVal ('foo') ;
 $val3 = $self -&gt; NextVal ('bar') ;</code></pre><h2>DESCRIPTION</h2>
<p>DBIx::Recordset::FileSeq generates unique numbers. State is kept in the filesystem. With the new constructor you specify the directory where the state is kept. (First parameter is a dummy values, that will receive the database handle from DBIx::Recordset, but you don't need it when you use it without DBIx::Recordset). Optionaly you can give a min and a max values, which will be used for new sequences.</p>
<p>With <b>NextVal</b> you can get the next value for the sequence of the given name.</p>
<p>The state if kept by haveing a file with the name</p>
<p>seq.&lt;seqencename&gt;.&lt;max&gt;.&lt;count&gt;</p>
<p>Each time the sequnce value increments the file is renamed. If the &lt;max&gt; if a numeric value the new value is checked against &lt;max&gt; and NextVal dies if the sequnce value increment above max.</p> <h2>AUTHOR</h2>
<p>G.Richter (richter@dev.ecos.de)</p> <h2>SEE ALSO</h2>
<dl> 
<dt>DBIx::Recordset</dt> 

</dl>
