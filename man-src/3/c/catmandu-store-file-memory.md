---
title: "Catmandu::Store::File::Memory(3)"
name: "catmandu-store-file-memory"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store-file-memory/"
description: "Catmandu::Store::File::Memory – A Catmandu::FileStore to keep files in memory"
---

<p>Catmandu::Store::File::Memory – A Catmandu::FileStore to keep files in memory</p> <h2>SYNOPSIS</h2>
<pre><code>    # From Perl
    use Catmandu;
    my $store = Catmandu-&gt;store('File::Mempory');
    my $index = $store-&gt;index;
    # List all folders
    $index-&gt;each(sub {
        my $container = shift;
        print "%s\n" , $container-&gt;{_id};
    });
    # Add a new folder
    $index-&gt;add({ _id =&gt; '1234' });
    # Get the folder
    my $files = $index-&gt;files('1234');
    # Add a file to the folder
    $files-&gt;upload(IO::File-&gt;new('&lt;foobar.txt'), 'foobar.txt');
    # Retrieve a file
    my $file = $files-&gt;get('foobar.txt');
    # Stream the contents of a file
    $files-&gt;stream(IO::File-&gt;new('&gt;foobar.txt'), $file);
    # Delete a file
    $files-&gt;delete('foobar.txt');
    # Delete a container
    $index-&gt;delete('1234');</code></pre><h2>INHERITED METHODS</h2>
<p>This Catmandu::FileStore implements:</p>
<dl> 
<dt>Catmandu::FileStore</dt> 
 
<dt>Catmandu::Droppable</dt> 

</dl>
<p>The index Catmandu::Bag in this Catmandu::Store implements:</p>
<dl> 
<dt>Catmandu::Bag</dt> 
 
<dt>Catmandu::FileBag::Index</dt> 
 
<dt>Catmandu::Droppable</dt> 

</dl>
<p>The file Catmandu::Bag in this Catmandu::Store implements:</p>
<dl> 
<dt>Catmandu::Bag</dt> 
 
<dt>Catmandu::FileBag</dt> 
 
<dt>Catmandu::Droppable</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Store::File::Memory::Index, Catmandu::Store::File::Memory::Bag, Catmandu::Plugin::SideCar, Catmandu::FileStore</p>
