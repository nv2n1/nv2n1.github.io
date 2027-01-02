---
title: "Catmandu::DirectoryIndex::UUID(3)"
name: "catmandu-directoryindex-uuid"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-directoryindex-uuid/"
description: "Catmandu::DirectoryIndex::UUID – A uuid based path translator"
---

<p>Catmandu::DirectoryIndex::UUID – A uuid based path translator</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::DirectoryIndex::UUID;
    my $p = Catmandu::DirectoryIndex::UUID-&gt;new(
        base_dir =&gt; "/data"
    );
    # Returns mapping like { _id  =&gt; "9A581C80-1189-11E8-AB6D-46BC153F89DB", "/data/9A5/81C/80-/118/9-1/1E8/-AB/6D-/46B/C15/3F8/9DB" }
    # Can be undef
    my $mapping = $p-&gt;get("9A581C80-1189-11E8-AB6D-46BC153F89DB");
    # Create path and return mapping
    my $mapping = $p-&gt;add("9A581C80-1189-11E8-AB6D-46BC153F89DB");
    # Catmandu::DirectoryIndex::Number is a Catmandu::Iterable
    # Returns list of records: [{ _id =&gt; 1234, _path =&gt; "/data/000/001/234" }]
    my $mappings = $p-&gt;to_array();</code></pre><h2>METHODS</h2> <h3>new( base_dir =&gt; $base_dir )</h3>
<p>Create a new Catmandu::DirectoryIndex::UUID with the following configuration parameters:</p>
<dl> 
<dt>base_dir</dt> 
<dd>See Catmandu::DirectoryIndex</dd>
</dl> <h2>LIMITATIONS</h2>
<p>The keys in this directory can only be UUID identifiers.</p> <h2>INHERITED METHODS</h2>
<p>This Catmandu::DirectoryIndex::Number implements:</p>
<dl> 
<dt>Catmandu::DirectoryIndex</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Catmandu::DirectoryIndex</p>
