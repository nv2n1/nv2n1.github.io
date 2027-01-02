---
title: "Catmandu::FileBag(3)"
name: "catmandu-filebag"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-filebag/"
description: "Catmandu::FileBag – A Catmandu::FileStore compartment to persist binary data"
---

<p>Catmandu::FileBag – A Catmandu::FileStore compartment to persist binary data</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu;
    my $store = Catmandu-&gt;store('Simple' , root =&gt; 't/data');
    # List all containers
    $store-&gt;bag-&gt;each(sub {
        my $container = shift;
        print "%s\n" , $container-&gt;{_id};
    });
    # Add a new folder
    $store-&gt;bag-&gt;add({ _id =&gt; '1234' });
    # Get the files
    my $files = $store-&gt;bag-&gt;files('1234');
    # Add a file to the files
    $files-&gt;upload(IO::File-&gt;new('&lt;foobar.txt'), 'foobar.txt');
    # Stream the contents of a file
    my $file = $files-&gt;get('foobar.txt');
    $files-&gt;stream(IO::File-&gt;new('&gt;foobar.txt'), $file);
    # Delete a file
    $files-&gt;delete('foobar.txt');
    # Delete a folder
    $store-&gt;index-&gt;delete('1234');</code></pre><h2>DESCRIPTION</h2>
<p>Each Catmandu::FileBag is a Catmandu::Bag and inherits all its methods.</p> <h2>METHODS</h2> <h3>upload($io, $file_name)</h3>
<p>An helper application to add an IO::Handle $io to the Catmandu::FileBag. Returns the number of bytes written.</p> <h3>stream($io, $file)</h3>
<p>A helper application to stream the contents of a Catmandu::FileBag item to an IO::Handle. Returns the number of bytes written.</p> <h3>as_string($file)</h3>
<p>Return the contents of the Catmandu::FileBag item as a string.</p> <h3>as_string_utf8($file)</h3>
<p>Return the contents of the Catmandu::FileBag item as an UTF-8 string.</p> <h2>SEE ALSO</h2>
<p>Catmandu::FileStore , Catmandu::FileBag::Index</p>
