---
title: "Catmandu::Store::File::Simple(3)"
name: "catmandu-store-file-simple"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store-file-simple/"
description: "Catmandu::Store::File::Simple – A Catmandu::FileStore to store files on disk"
---

<p>Catmandu::Store::File::Simple – A Catmandu::FileStore to store files on disk</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    # Export a list of all file containers
    $ catmandu export File::Simple --root t/data to YAML
    # Export a list of all files in container '1234'
    $ catmandu export File::Simple --root t/data --bag 1234 to YAML
    # Add a file to the container '1234'
    $ catmandu stream /tmp/myfile.txt to File::Simple --root t/data --bag 1234 --id myfile.txt
    # Download the file 'myfile.txt' from the container '1234'
    $ catmandu stream File::Simple --root t/data --bag 1234 --id myfile.txt to /tmp/output.txt
    # Delete the file 'myfile.txt' from the container '1234'
    $ catmandu delete File::Simple --root t/data --bag 1234 --id myfile.txt
    # Define a configuration file
    $ cat catmandu.yml
    ---
    store:
       mypaths:
         package: DBI
         options:
           data_source: dbi:sqlite:dbname=data/index.db
       myfiles:
         package: File::Simple
         options:
           root: data/files
           directory_index_package: Map
           directory_index_options:
                store_name: mypaths
                bag_name: data
    ...
    # Use the default 'catmandu.yml' configuraion file to add data to the FileStore
    $ catmandu stream /tmp/myfile.txt to myfiles --bag 1234 --id myfile.txt
    $ catmandu stream myfiles --bag 1234 --id myfile.txt to /tmp/myfile.txt
    # From Perl
    use Catmandu;
    my $store = Catmandu-&gt;store('File::Simple' , root =&gt; 't/data');
    my $index = $store-&gt;index;
    # List all folder
    $index-&gt;bag-&gt;each(sub {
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
    # Delete a folder
    $index-&gt;delete('1234');</code></pre><h2>DESCRIPTION</h2>
<p>Catmandu::Store::File::Simple is a Catmandu::FileStore implementation to store files in a directory structure. Each Catmandu::FileBag is a deeply nested directory based on the numeric identifier of the bag. E.g.</p>

<pre>    $store-&gt;bag(1234)
</pre>
<p>is stored as</p>

<pre>    ${ROOT}/000/001/234
</pre>
<p>In this directory all the Catmandu::FileBag items are stored as flat files.</p> <h2>METHODS</h2> <h3>new(root =&gt; $path , [ keysize =&gt; NUM , uuid =&gt; 1])</h3>
<p>Create a new Catmandu::Store::File::Simple with the following configuration parameters:</p>
<dl> 
<dt>root</dt> 
<dd>The root directory where to store all the files. Required.</dd> 
<dt>keysize</dt> 
<dd>DEPRECATED: use directory_index_package and directory_index_options <p>By default the directory structure is 3 levels deep. With the keysize option a deeper nesting can be created. The keysize needs to be a multiple of 3. All the container keys of a Catmandu::Store::File::Simple must be integers.</p> </dd> 
<dt>uuid</dt> 
<dd>DEPRECATED: use directory_index_package and directory_index_options <p>If the to a true value, then the Simple store will require UUID-s as keys</p> </dd> 
<dt>directory_index_package</dt> 
<dd>package name that translates between id and a directory. <p>prefix &quot;Catmandu::DirectoryIndex::&quot; can be omitted.</p> <p>Default: Catmandu::DirectoryIndex::Number</p> </dd> 
<dt>directory_index_options</dt> 
<dd>Constructor arguments for the directory_index_package (see above)</dd> 
<dt>directory_index</dt> 
<dd>instance of Catmandu::DirectoryIndex. <p>When supplied, directory_index_package and directory_index_options are ignored.</p> <p>When not, this object is constructed from directory_index_package and directory_index_options.</p> </dd>
</dl> <h2>INHERITED METHODS</h2>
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
<p>Catmandu::Store::File::Simple::Index, Catmandu::Store::File::Simple::Bag, Catmandu::Plugin::SideCar, Catmandu::FileStore</p>
