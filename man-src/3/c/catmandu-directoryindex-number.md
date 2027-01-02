---
title: "Catmandu::DirectoryIndex::Number(3)"
name: "catmandu-directoryindex-number"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-directoryindex-number/"
description: "Catmandu::DirectoryIndex::Number – A natural number based directory translator"
---

<p>Catmandu::DirectoryIndex::Number – A natural number based directory translator</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::DirectoryIndex::Number;
    my $p = Catmandu::DirectoryIndex::Number-&gt;new(
        base_dir =&gt; "/data",
        keysize =&gt; 9
    );
    # get mapping for id: { _id =&gt; 1234, _path =&gt; "/data/000/001/234" }
    # can be undef
    my $mapping = $p-&gt;get(1234);
    # create mapping for id. Path created if necessary
    my $mapping = $p-&gt;add(1234);
    # Catmandu::DirectoryIndex::Number is a Catmandu::Iterable
    # Returns list of records: [{ _id =&gt; "000001234", _path =&gt; "/data/000/001/234" }]
    my $mappings = $p-&gt;to_array();</code></pre><h2>METHODS</h2> <h3>new( base_dir =&gt; $base_dir , keysize =&gt; NUM )</h3>
<p>Create a new Catmandu::DirectoryIndex::Number with the following configuration parameters:</p>
<dl> 
<dt>base_dir</dt> 
<dd>See Catmandu::DirectoryIndex</dd> 
<dt>keysize</dt> 
<dd>By default the directory structure is 3 levels deep. With the keysize option a deeper nesting can be created. The keysize needs to be a multiple of 3.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>The keys in this directory can only be natural numbers 0,1,2 ...</p> <h2>INHERITED METHODS</h2>
<p>This Catmandu::DirectoryIndex::Number implements:</p>
<dl> 
<dt>Catmandu::DirectoryIndex</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Catmandu::DirectoryIndex</p>
