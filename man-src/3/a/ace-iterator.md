---
title: "Ace::Iterator(3)"
name: "ace-iterator"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-iterator/"
description: "Ace::Iterator – Iterate Across an ACEDB Query"
---

<p>Ace::Iterator – Iterate Across an ACEDB Query</p> <h2>SYNOPSIS</h2>
<pre><code>    use Ace;
    $db = Ace-&gt;connect(-host =&gt; 'beta.crbm.cnrs-mop.fr',
                       -port =&gt; 20000100);
    $i  = $db-&gt;fetch_many(Sequence=&gt;'*');  # fetch a cursor
    while ($obj = $i-&gt;next) {
       print $obj-&gt;asTable;
    }</code></pre><h2>DESCRIPTION</h2>
<p>The Ace::Iterator class implements a persistent query on an Ace database. You can create multiple simultaneous queries and retrieve objects from each one independently of the others. This is useful when a query is expected to return more objects than can easily fit into memory. The iterator is essentially a database &quot;cursor.&quot;</p> <h3><b>new()</b> Method</h3>
<pre>  $iterator = Ace::Iterator-&gt;new(-db        =&gt; $db,
                                 -query     =&gt; $query,
                                 -filled    =&gt; $filled,
                                 -chunksize =&gt; $chunksize);
</pre>
<p>An Ace::Iterator is returned by the Ace accessor's object's <b>fetch_many()</b> method. You usually will not have cause to call the <b>new()</b> method directly. If you do so, the parameters are as follows:</p>
<dl> 
<dt>-db</dt> 
<dd>The Ace database accessor object to use.</dd> 
<dt>-query</dt> 
<dd>A query, written in Ace query language, to pass to the database. This query should return a list of objects.</dd> 
<dt>-filled</dt> 
<dd>If true, then retrieve complete objects from the database, rather than empty object stubs. Retrieving filled objects uses more memory and network bandwidth than retrieving unfilled objects, but it's recommended if you know in advance that you will be accessing most or all of the objects' fields, for example, for the purposes of displaying the objects.</dd> 
<dt>-chunksize</dt> 
<dd>The iterator will fetch objects from the database in chunks controlled by this argument. The default is 40. You may want to tune the chunksize to optimize the retrieval for your application.</dd>
</dl> <h3><b>next()</b> method</h3>
<pre>  $object = $iterator-&gt;next;
</pre>
<p>This method retrieves the next object from the query, performing whatever database accesses it needs. After the last object has been fetched, the <b>next()</b> will return undef. Usually you will call <b>next()</b> inside a loop like this:</p>

<pre>  while (my $object = $iterator-&gt;next) {
     # do something with $object
  }
</pre>
<p>Because of the way that object caching works, <b>next()</b> will be most efficient if you are only looping over one iterator at a time. Although parallel access will work correctly, it will be less efficient than serial access. If possible, avoid this type of code:</p>

<pre>  my $iterator1 = $db-&gt;fetch_many(-query=&gt;$query1);
  my $iterator2 = $db-&gt;fetch_many(-query=&gt;$query2);
  do {
     my $object1 = $iterator1-&gt;next;
     my $object2 = $iterator2-&gt;next;
  } while $object1 &amp;&amp; $object2;
</pre> <h2>SEE ALSO</h2>
<p>Ace, Ace::Model, Ace::Object</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt; with extensive help from Jean Thierry-Mieg &lt;mieg@kaa.crbm.cnrs-mop.fr&gt;</p>
<p>Copyright (c) 1997-1998 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
