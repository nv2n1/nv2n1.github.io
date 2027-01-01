---
title: "Data::Stag::HashDB(3)"
name: "data-stag-hashdb"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-stag-hashdb/"
description: "Data::Stag::HashDB – Used for building indexes over Stag files or objects"
---

<pre>  Data::Stag::HashDB - build indexes over Stag files or objects
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # parsing a file into a hash
  my $hdb = Data::Stag::HashDB-&gt;new;
  $hdb-&gt;unique_key("ss_details/social_security_no");
  $hdb-&gt;record_type("person");
  my $obj = {};
  $hdb-&gt;index_hash($obj);
  Data::Stag-&gt;parse(-file=&gt;$fn, -handler=&gt;$hdb);
  my $person = $obj-&gt;{'999-9999-9999'};
  print $person-&gt;xml;
  # indexing an existing stag tree into a hash
  my $personset = Data::Stag-&gt;parse($fn);
  my $hdb = Data::Stag::HashDB-&gt;new;
  $hdb-&gt;unique_key("ss_details/social_security_no");
  $hdb-&gt;record_type("person");
  my $obj = {};
  $hdb-&gt;index_hash($obj);
  $personset-&gt;sax($hdb);
  my $person = $obj-&gt;{'999-9999-9999'};
  print $person-&gt;xml;</code></pre><h2>DESCRIPTION</h2>
<p>Used for building indexes over Stag files or objects</p>
<p>You need to provide a <b>record_type</b> - this is the type of element that will be indexed</p>
<p>You need to provide a <b>unique_key</b> - this is a single value used to index the <b>record_type</b>s</p>
<p>For example, if we have data in the stag structure below, and if ss_no is unique (we assume it is) then we can index all the people in the database using the code above</p>

<pre>  publicinfo:
    persondata:
      person:
        ss_details:
          social_security_no:
        name:
        address:
</pre>
<p>There is a subclass of this method callsed Data::Stag::StagDB, which makes the hash persistent</p> <h2>PUBLIC METHODS -</h2> <h3>record_type</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre> <h3>unique_key</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre> <h3>index_hash</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre>
