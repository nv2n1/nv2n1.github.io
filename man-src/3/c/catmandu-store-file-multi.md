---
title: "Catmandu::Store::File::Multi(3)"
name: "catmandu-store-file-multi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store-file-multi/"
description: "Catmandu::Store::File::Multi – A store that adds files to multiple stores"
---

<p>Catmandu::Store::File::Multi – A store that adds files to multiple stores</p> <h2>SYNOPSIS</h2>
<pre><code>    # On the Command line
    # Configure the File::Multi store with a catmandu.yml file
    $ cat catmandu.yml
    ---
    store:
      files1:
       package: File::Simple
       options:
          root: /data1/files
      files1:
       package: File::Simple
       options:
          root: /data1/files_copy
      multi:
       package: File::Multi
       options:
           stores:
               - files1
               - files2
    ...
    # List all the folder in the multi store as YAML
    $ catmandu export multi to YAML
    # Add a file to the multi store with ID 7890 and stored name data.dat
    $ catmandu stream /tmp/data.dat to multi --bag 7890 --id data.dat
    # Download a file from the multi store
    $ catmandu stream multi --bag 7890 --id data.dat
    # In Perl
    use Catmandu;
    my $store = Catmandu-&gt;store('File::Multi' , stores [
        Catmandu-&gt;store('Simple', root =&gt; '/data1/files') ,
        Catmandu-&gt;store('Simple', root =&gt; '/data1/files_copy') ,
    ]);
    my $index = $store-&gt;index;
    $store-&gt;index-&gt;each(sub {
        my $item = shift;
        printf "%s\n" , $item-&gt;{_id};
    });
    # Add a folder to the multi store
    my $item = $store-&gt;add({ _id =&gt; '1234');
    # Retrieve the folder bag
    my $files = $store-&gt;files(1234);
    # Listing of all files
    $files-&gt;each(sub {
        my $file = shift;
        my $name         = $file-&gt;_id;
        my $size         = $file-&gt;size;
        my $content_type = $file-&gt;content_type;
        my $created      = $file-&gt;created;
        my $modified     = $file-&gt;modified;
        $file-&gt;stream(IO::File-&gt;new("&gt;/tmp/$name"), file);
    });
    # Add a new file
    $files-&gt;upload(IO::File-&gt;new("&lt;/tmp/data.dat"),"data.dat");
    # Retrieve a file
    my $file = $files-&gt;get('data.dat');
    # Stream the file to an IO::Handle
    $container-&gt;stream(IO::File-&gt;new("&gt;/tmp/data.dat"),$file);
    # This will delete the folder and files
    $index-&gt;delete('1234');</code></pre><h2>DESCRIPTION</h2>
<p>The Catmandu::Store::File::Multi is a combination of many Catmandu::FileStore-s as one access point. The Multi store inherits all the methods from Catmandu::FileStore.</p>
<p>By default, the Multi store tries to update records in all configured backend stores. Importing, exporting, delete and drop will be executed against all backend stores when possible.</p> <h2>METHODS</h2> <h3>new(stores =&gt; [...])</h3>
<p>Create a new Catmandu::Store::File::Multi. The &quot;stores&quot; configuration parameter contains an array of references to Catmandu::FileStore-s based on their name in a configuration file or instances.</p> <h2>INHERITED METHODS</h2>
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
<p>Catmandu::Store::File::Multi::Index, Catmandu::Store::File::Multi::Bag, Catmandu::Store::Multi , Catmandu::Plugin::SideCar</p>
