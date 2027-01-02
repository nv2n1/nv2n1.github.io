---
title: "Catmandu::Store::File::FedoraCommons::Bag(3)"
name: "catmandu-store-file-fedoracommons-bag"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store-file-fedoracommons-bag/"
description: "Catmandu::Store::File::FedoraCommons::Bag – Index of all \"files\" in a Catmandu::Store::File::FedoraCommons \"folder\""
---

<p>Catmandu::Store::File::FedoraCommons::Bag – Index of all &quot;files&quot; in a Catmandu::Store::File::FedoraCommons &quot;folder&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu;
    my $store = Catmandu-&gt;store('File::FedoraCommons'
                        , baseurl   =&gt; 'http://localhost:8080/fedora'
                        , username  =&gt; 'fedoraAdmin'
                        , password  =&gt; 'fedoraAdmin'
                        , namespace =&gt; 'demo'
                        , purge     =&gt; 1);
    my $index = $store-&gt;index;
    # List all containers
    $index-&gt;each(sub {
        my $container = shift;
        print "%s\n" , $container-&gt;{_id};
    });
    # Add a new folder
    $index-&gt;add({_id =&gt; '1234'});
    # Delete a folder
    $index-&gt;delete(1234);
    # Get a folder
    my $folder = $index-&gt;get(1234);
    # Get the files in an folder
    my $files = $index-&gt;files(1234);
    $files-&gt;each(sub {
        my $file = shift;
        my $name         = $file-&gt;_id;
        my $size         = $file-&gt;size;
        my $content_type = $file-&gt;content_type;
        my $created      = $file-&gt;created;
        my $modified     = $file-&gt;modified;
        $file-&gt;stream(IO::File-&gt;new("&gt;/tmp/$name"), file);
    });
    # Add a file
    $files-&gt;upload(IO::File-&gt;new("&lt;data.dat"),"data.dat");
    # or (faster)
    $files-&gt;upload(IO::File::WithFilename-&gt;new("&lt;data.dat"),"data.dat");
    # Retrieve a file
    my $file = $files-&gt;get("data.dat");
    # Stream a file to an IO::Handle
    $files-&gt;stream(IO::File-&gt;new("&gt;data.dat"),$file);
    # Delete a file
    $files-&gt;delete("data.dat");
    # Delete a folders
    $index-&gt;delete("1234");</code></pre><h2>INHERITED METHODS</h2>
<p>This Catmandu::Bag implements:</p>
<dl> 
<dt>Catmandu::Bag</dt> 
 
<dt>Catmandu::FileBag</dt> 
 
<dt>Catmandu::Droppable</dt> 

</dl>
