---
title: "Catmandu::Bag(3)"
name: "catmandu-bag"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-bag/"
description: "Catmandu::Bag – A Catmandu::Store compartment to persist data"
---

<p>Catmandu::Bag – A Catmandu::Store compartment to persist data</p> <h2>SYNOPSIS</h2>
<pre><code>    my $store = Catmandu::Store::DBI-&gt;new(data_source =&gt; 'DBI:mysql:database=test');
    my $store = Catmandu::Store::DBI-&gt;new(
            data_source =&gt; 'DBI:mysql:database=test',
            bags =&gt; { journals =&gt; {
                            fix =&gt; [ ... ] ,
                            autocommit =&gt; 1 ,
                            plugins =&gt; [ ... ] ,
                            id_generator =&gt; Catmandu::IdGenerator::UUID-&gt;new ,
                      }
                    },
            bag_class =&gt; Catmandu::Bag-&gt;with_plugins('Datestamps')
            );
    # Use the default bag...
    my $bag = $store-&gt;bag;
    # Or a named bag...
    my $bag = $store-&gt;bag('journals');
    # Every bag is an iterator...
    $bag-&gt;each(sub { ... });
    $bag-&gt;take(10)-&gt;each(sub { ... });
    $bag-&gt;add($hash);
    $bag-&gt;add_many($iterator);
    $bag-&gt;add_many([ $hash, $hash , ...]);
    # Commit changes...
    $bag-&gt;commit;
    if ($bag-&gt;exists($id)) {
        # ...
    }
    my $obj = $bag-&gt;get($id);
    $bag-&gt;delete($id);
    $bag-&gt;delete_all;</code></pre><h2>CONFIGURATION</h2>
<dl> 
<dt>fix</dt> 
<dd>Contains an array of fixes (or Fix files) to be applied before importing data into the bag.</dd> 
<dt>plugins</dt> 
<dd>An array of Catmandu::Pluggable to apply to the bag items.</dd> 
<dt>autocommit</dt> 
<dd>When set to a true value an commit automatically gets executed when the bag goes out of scope.</dd> 
<dt>id_generator</dt> 
<dd>A Catmandu::IdGenerator or name of an IdGenerator class. By default Catmandu::IdGenerator::UUID is used.</dd> 
<dt>id_key</dt> 
<dd>Use a custom key to hold id's in this bag. See Catmandu::Store for the default or store wide value. Also aliased as &quot;id_field&quot;.</dd>
</dl> <h2>METHODS</h2> <h3>add($hash)</h3>
<p>Add a hash to the bag or updates an existing hash by using its '_id' key. Returns the stored hash on success or undef on failure.</p> <h3>add_many($array)</h3> <h3>add_many($iterator)</h3>
<p>Add or update one or more items to the bag.</p> <h3>get($id)</h3>
<p>Retrieves the item with identifier $id from the bag.</p> <h3>exists($id)</h3>
<p>Returns 1 if the item with identifier $id exists in the bag.</p> <h3>get_or_add($id, $hash)</h3>
<p>Retrieves the item with identifier $id from the store or adds $hash with _id $id if it's not found.</p> <h3>delete($id)</h3>
<p>Deletes the item with $id from the bag.</p> <h3>delete_all</h3>
<p>Clear the bag.</p> <h3>touch($key, $format)</h3>
<p>Add the current datetime to each record.</p>

<pre>    $bag-&gt;touch('date_updated', 'iso_date_time');
</pre>
<p>See Catmandu::Util::now for possible format values.</p> <h3>commit</h3>
<p>Commit changes.</p> <h3>log</h3>
<p>Return the current logger.</p> <h2>CLASS METHODS</h2> <h3>with_plugins($plugin)</h3> <h3>with_plugins(\@plugins)</h3>
<p>Plugins are a kind of fixes that should be available for each bag. E.g. the Datestamps plugin will automatically store into each bag item the fields 'date_updated' and 'date_created'. The with_plugins accept one or an array of plugin classnames and returns a subclass of the Bag with the plugin methods implemented.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Iterable, Catmandu::Searchable, Catmandu::Fix, Catmandu::Pluggable</p>
