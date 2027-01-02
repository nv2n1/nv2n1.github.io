---
title: "Catmandu::FileBag::Index(3)"
name: "catmandu-filebag-index"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-filebag-index/"
description: "Catmandu::FileBag::Index – Flag a Bag as a FileStore Index"
---

<p>Catmandu::FileBag::Index – Flag a Bag as a FileStore Index</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu;
    my $store = Catmandu-&gt;store('Simple' , root =&gt; 't/data');
    # List all containers
    $store-&gt;bag-&gt;each(sub {
        my $container = shift;
        print "%s\n" , $container-&gt;{_id};
    });
    # Add a new folder
    $store-&gt;bag-&gt;add({ _id =&gt; '1234' });
    # Get the v
    my $files = $store-&gt;bag-&gt;files('1234');
    # Add a file to the files
    $files-&gt;upload(IO::File-&gt;new('&lt;foobar.txt'), 'foobar.txt');
    # Stream the contents of a file
    $files-&gt;stream(IO::File-&gt;new('&gt;foobar.txt'), 'foobar.txt');
    # Delete a file
    $files-&gt;delete('foobar.txt');
    # Delete a folder
    $store-&gt;bag-&gt;delete('1234');</code></pre><h2>DESCRIPTION</h2>
<p>Each Catmandu::FileBag is a Catmandu::Bag and inherits all its methods.</p> <h2>METHODS</h2> <h3>files($id)</h3>
<p>Return the Catmandu::FileBag for this Catmandu::FileStore containing all the files</p> <h2>SEE ALSO</h2>
<p>Catmandu::FileStore , Catmandu::FileBag</p>
