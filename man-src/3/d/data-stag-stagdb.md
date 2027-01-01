---
title: "Data::Stag::StagDB(3)"
name: "data-stag-stagdb"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-stag-stagdb/"
description: "Data::Stag::StagDB – This module is an extension of Data::Stag::HashDB - you can use it in the same way."
---

<pre>  Data::Stag::StagDB - persistent storage and retrieval of stag nodes
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # parsing a file into a file based index
  my $sdb = Data::Stag::StagDB-&gt;new;
  $sdb-&gt;unique_key("ss_details/social_security_no");
  $sdb-&gt;record_type("person");
  $sdb-&gt;indexfile("./person_by_ss-idx");
  Data::Stag-&gt;parse(-file=&gt;$fn, -handler=&gt;$sdb);
  my $obj = $sdb-&gt;index_hash;
  my $person = $obj-&gt;{'999-9999-9999'};
  print $person-&gt;xml;
  # indexing an existing stag tree into a file based index
  my $personset = Data::Stag-&gt;parse($fn);
  my $sdb = Data::Stag::StagDB-&gt;new;
  $sdb-&gt;unique_key("ss_details/social_security_no");
  $sdb-&gt;record_type("person");
  $sdb-&gt;indexfile("./person_by_ss-idx");
  $personset-&gt;sax($sdb);
  my $obj = $sdb-&gt;index_hash;
  my $person = $obj-&gt;{'999-9999-9999'};
  print $person-&gt;xml;</code></pre><h2>DESCRIPTION</h2>
<p>This module is an extension of Data::Stag::HashDB - you can use it in the same way.</p>
<p>It creates a simple file based database of stag nodes</p>
<p>This is useful if you want your data to persist; or if you want to use Data::Stag::HashDB but your data will not fit into memory</p> <h2>PUBLIC METHODS -</h2> <h3>indexfile</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre>
