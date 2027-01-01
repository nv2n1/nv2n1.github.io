---
title: "Catmandu::Store(3)"
name: "catmandu-store"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store/"
description: "Catmandu::Store – Namespace for packages that can make data persistent"
---

<p>Catmandu::Store – Namespace for packages that can make data persistent</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    $ catmandu import JSON into MongoDB --database_name 'bibliography' &lt; data.json
    $ catmandu export MongoDB --database_name 'bibliography' to YAML
    $ catmandu export MongoDB --database_name 'bibliography' --query '{"PublicationYear": "1937"}'
    $ catmandu count  MongoDB --database_name 'bibliography' --query '{"PublicationYear": "1937"}'
    # From Perl
    use Catmandu;
    my $store = Catmandu-&gt;store('MongoDB',database_name =&gt; 'bibliography');
    my $obj1 = $store-&gt;bag-&gt;add({ name =&gt; 'Patrick' });
    printf "obj1 stored as %s\n" , $obj1-&gt;{_id};
    # Force an id in the store
    my $obj2 = $store-&gt;bag-&gt;add({ _id =&gt; 'test123' , name =&gt; 'Nicolas' });
    my $obj3 = $store-&gt;bag-&gt;get('test123');
    $store-&gt;bag-&gt;delete('test123');
    $store-&gt;bag-&gt;delete_all;
    # Some stores can be searched
    my $hits = $store-&gt;bag-&gt;search(query =&gt; 'name:Patrick');</code></pre><h2>DESCRIPTION</h2>
<p>A Catmandu::Store is a stub for Perl packages that can store data into databases or search engines. The database as a whole is called a 'store'. Databases also have compartments (e.g. tables) called Catmandu::Bag-s. Some stores can be searched using Catmandu::Searchable methods.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>default_plugins</dt> 
<dd>Specify plugins that will be applied to every bag in the store.  <pre>    my $store = Catmandu::Store::MyDB-&gt;new(default_plugins =&gt; ['Datestamps']);
    </pre> </dd> 
<dt>default_bag</dt> 
<dd>The name of the bag to use if no explicit bag is given. Default is 'data'.  <pre>    my $store = Catmandu::Store::MyDB-&gt;new(default_bag =&gt; 'stuff');
    # this will return the stuff bag
    my $bag = $store-&gt;bag;
    </pre> </dd> 
<dt>bags</dt> 
<dd>Specify configuration for individual bags.  <pre>    my $store = Catmandu::Store::Hash-&gt;new(
        bags =&gt; {stuff =&gt; {plugins =&gt; ['Datestamps']}});
    # this bag will use the L&lt;Catmandu::Plugin::Datestamps&gt; role
    $store-&gt;bag('stuff')
    # this bag won't
    $store-&gt;bag('otherbag')
    </pre> </dd> 
<dt>bag_class</dt> 
<dd>An optional custom class to use for bags. Default is &quot;Bag&quot; in the store's namespace. This class should consume the Catmandu::Bag role.  <pre>    # this will use the Catmandu::Store::MyDB::Bag class for bags
    Catmandu::Store::MyDB-&gt;new()
    # this will use MyBag
    Catmandu::Store::MyDB-&gt;new(bag_class =&gt; 'MyBag')
    </pre> </dd> 
<dt>key_prefix</dt> 
<dd>Use a custom prefix to mark the reserved or special keys that the store uses. By default an underscore gets prependend. The only special key in a normal store is '_id'. Catmandu::Plugin::Versioning will also use '_version'. Other plugins or stores may add their own special keys.  <pre>    # this store will use the my_id key to hold id's
    Catmandu::Store::MyDB-&gt;new(key_prefix =&gt; 'my_')
    </pre> </dd> 
<dt>id_key</dt> 
<dd>Define a custom key to hold id's for all bags of this store. See &quot;key_prefix&quot; for the default value. Also aliased as &quot;id_field&quot;. Note that this can also be overriden on a per bag basis.</dd>
</dl> <h2>METHODS</h2> <h3>bag($name)</h3>
<p>Create or retieve a bag with name $name. Returns a Catmandu::Bag.</p> <h3>key_for($key)</h3>
<p>Helper method that applies &quot;key_prefix&quot; to the $key given.</p> <h3>log</h3>
<p>Return the current logger. Can be used when creating your own Stores.</p>
<p>E.g.</p>

<pre>    package Catmandu::Store::Hash;
    ...
    sub generator {
        my ($self) = @_;
        $self-&gt;log-&gt;debug(&quot;generating record&quot;);
        ...
    }
</pre>
<p>See also: Catmandu for activating the logger in your main code.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Bag, Catmandu::Searchable</p>
