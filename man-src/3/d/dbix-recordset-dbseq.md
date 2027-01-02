---
title: "DBIx::Recordset::DBSeq(3)"
name: "dbix-recordset-dbseq"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-recordset-dbseq/"
description: "DBIx::Recordset::DBSeq – Sequence generator in DBI database"
---

<p>DBIx::Recordset::DBSeq – Sequence generator in DBI database</p> <h2>SYNOPSIS</h2>
<pre><code> use DBIx::Recordset::DBSeq ;
 $self = DBIx::Recordset::DBSeq ($dbh, 'sequences', $min, $max) ;
 
 $val1 = $self -&gt; NextVal ('foo') ;
 $val2 = $self -&gt; NextVal ('foo') ;
 $val3 = $self -&gt; NextVal ('bar') ;</code></pre><h2>DESCRIPTION</h2>
<p>DBIx::Recordset::FileSeq generates unique numbers. State is kept in the one table of a database accessible via DBI. With the new constructor you give an open database handle and specify the the table where state should be kept. Optionaly you can give a min and a max values, which will be used for new sequences.</p>
<p>With <b>NextVal</b> you can get the next value for the sequence of the given name.</p>
<p>The table must created in the following form:</p>
<p>create table <br/> ( <br/> name varchar (32), <br/> cnt integer, <br/> maxcnt integer, <br/> primary key name <br/> ) ;</p>
<p>If the sequence value reaches the maxcnt value, NextVal will die with an error message. If maxcnt contains &quot;null&quot; there is no limit.</p> <h2>AUTHOR</h2>
<p>G.Richter (richter@dev.ecos.de)</p> <h2>SEE ALSO</h2>
<dl> 
<dt>DBIx::Recordset</dt> 

</dl>
