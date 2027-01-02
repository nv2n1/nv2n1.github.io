---
title: "Catmandu::Store::AlephX(3)"
name: "catmandu-store-alephx"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store-alephx/"
description: "Catmandu::Store::AlephX – A Catmandu AlephX service implemented as Catmandu::Store"
---

<p>Catmandu::Store::AlephX – A Catmandu AlephX service implemented as Catmandu::Store</p> <h2>SYNOPSIS</h2>
<pre><code> use Catmandu::Store::AlephX;
 my $store = Catmandu::Store::AlephX-&gt;new(url =&gt; 'http://aleph.ugent.be/X' , username =&gt; 'XXX' , password =&gt; 'XXX');
 $store-&gt;bag('usm01')-&gt;each(sub {
 });</code></pre><h2>METHODS</h2> <h3>get($id)</h3>
<p>Retrieves a record from the Aleph database. Requires a record identifier. Returns a Catmandu MARC record when found and undef on failure.</p> <h3>add($catmandu_marc)</h3>
<p>Adds or updates a record to the Aleph database. Requires a Catmandu type MARC record and a _id field containing the Aleph record number. This method with throw an error when an add cant be executed.</p>
<p><i>example</i></p>

<pre>  #add new record. WARNING: Aleph will ignore the 001 field,
  my $new_record = eval {
    $bag-&gt;add({
    record =&gt;  [
      [
        'FMT',
        '',
        '',
        '_',
        'SE'
      ],
      [
        'LDR',
        '',
        '',
        '_',
        '00000cas^^2200385^a^4500'
      ],
      [
        '001',
        '',
        '',
        '_',
        '000000444'
      ],
      [
        '005',
        '',
        '',
        '_',
        '20140212095615.0'
      ]
      ..
    ]
  });
  };
  if ($@) {
    die &quot;add failed $@&quot;;
  }
  say &quot;new record:&quot;.$record-&gt;{_id};
</pre> <h3>delete($id)</h3>
<p>Deletes a record from the Aleph database. Requires a record identifier. Returns a true value when the record is deleted.</p> <h3>each(callback)</h3>
<p>Loops over all records in the Aleph database executing callback for every record.</p> <h3>search(query =&gt; $query, start =&gt; 0 , limit =&gt; 20);</h3> <h3><b>searcher()</b></h3>
<p>Not implemented</p> <h3><b>delete_all()</b></h3>
<p>Not implemented</p> <h3><b>delete_by_query()</b></h3>
<p>Not implemented</p> <h2>SEE ALSO</h2>
<p>Catmandu::Store</p>
