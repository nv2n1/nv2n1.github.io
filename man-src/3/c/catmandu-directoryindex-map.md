---
title: "Catmandu::DirectoryIndex::Map(3)"
name: "catmandu-directoryindex-map"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-directoryindex-map/"
description: "Catmandu::DirectoryIndex::Map – translates between id and path using a Catmandu::Bag as lookup"
---

<p>Catmandu::DirectoryIndex::Map – translates between id and path using a Catmandu::Bag as lookup</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::DirectoryIndex::Map;
    use Catmandu::Store::DBI;
    # Bag to store/retrieve all path -&gt; directory mapping
    my $bag = Catmandu::Store::DBI-&gt;new(
        data_source =&gt; "dbi:sqlite:dbname=/data/index.db"
    )-&gt;bag("paths");
    my $p = Catmandu::DirectoryIndex::Map-&gt;new(
        base_dir =&gt; "/data",
        bag =&gt; $bag
    );
    # Tries to find a mapping for id "a".
    # return: mapping or undef
    my $mapping = $p-&gt;get("a");
    # Returns a mapping like { _id =&gt; "a", _path =&gt; "/data/2018/01/01/16/00/00/0cc175b9c0f1b6a831c399e269772661" }
    my $mapping = $p-&gt;add("a");
    # Catmandu::DirectoryIndex::Map is a Catmandu::Iterable
    # Returns list of records: [{ _id =&gt; "a", _path =&gt; "/data/2018/01/01/16/00/00/0cc175b9c0f1b6a831c399e269772661" }]
    my $mappings = $p-&gt;to_array();</code></pre><h2>DESCRIPTION</h2>
<pre>    This package uses a Catmandu::Bag backend to translate between ids and paths.
    Each record looks like this:
        { _id =&gt; &quot;a&quot;, _path =&gt; &quot;/data/2018/01/01/16/00/00/0cc175b9c0f1b6a831c399e269772661&quot; }
    If the mapping for the id does not exist yet, this package calculates it by concatenating
    into a path:
    * $base_dir which is configurable
    * YYYY: current year
    * MM: current month
    * DD: current day of month
    * HH: current hour
    * MM: current minute
    * SS: current second
    * TEXT: the md5 of the _id
    Every call to C&lt;add&gt; will generate a directory entry in the backend database,
    if it didn't already exist.
</pre> <h2>METHODS</h2> <h3>new( OPTIONS )</h3>
<p>Create a new Catmandu::DirectoryIndex::Map with the following configuration parameters:</p>
<dl> 
<dt>base_dir</dt> 
<dd>See Catmandu::DirectoryIndex</dd> 
<dt>store_name</dt> 
<dd>Name of the store in the Catmandu configuration. <p>Ignored when bag instance is given.</p> </dd> 
<dt>bag_name</dt> 
<dd>Name of the bag in the Catmandu configuration. <p>Ignored when bag instance is given</p> </dd> 
<dt>bag</dt> 
<dd>Instance of Catmandu::Bag where all mappings between _id and _path are stored.</dd>
</dl> <h2>INHERITED METHODS</h2>
<p>This Catmandu::DirectoryIndex::Map implements:</p>
<dl> 
<dt>Catmandu::DirectoryIndex</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Catmandu::DirectoryIndex</p>
