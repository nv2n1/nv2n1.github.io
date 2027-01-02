---
title: "Catmandu::Store::File::Simple::Bag(3)"
name: "catmandu-store-file-simple-bag"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store-file-simple-bag/"
description: "Catmandu::Store::File::Simple::Bag – Index of all \"files\" in a Catmandu::Store::File::Simple \"folder\""
---

<p>Catmandu::Store::File::Simple::Bag – Index of all &quot;files&quot; in a Catmandu::Store::File::Simple &quot;folder&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu;
    my $store = Catmandu-&gt;store('File::Simple' , root =&gt; 't/data');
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
        my $name         = $file-&gt;{_id};
        my $size         = $file-&gt;{size};
        my $content_type = $file-&gt;{content_type};
        my $created      = $file-&gt;{created};
        my $modified     = $file-&gt;{modified};
        $file-&gt;stream(IO::File-&gt;new("&gt;/tmp/$name"), file);
    });
    # Add a file
    $files-&gt;upload(IO::File-&gt;new("&lt;data.dat"),"data.dat");
    # Retrieve a file
    my $file = $files-&gt;get("data.dat");
    # Stream a file to an IO::Handle
    $files-&gt;stream(IO::File-&gt;new("&gt;data.dat"),$file);
    # Delete a file
    $files-&gt;delete("data.dat");
    # Delete a folders
    $index-&gt;delete("1234");</code></pre><h2>DESCRIPTION</h2>
<p>A Catmandu::Store::File::Simple::Bag contains all &quot;files&quot; available in a Catmandu::Store::File::Simple FileStore &quot;folder&quot;. All methods of Catmandu::Bag, Catmandu::FileBag::Index and Catmandu::Droppable are implemented.</p>
<p>Every Catmandu::Bag is also an Catmandu::Iterable.</p> <h2>FOLDERS</h2>
<p>All files in a Catmandu::Store::File::Simple are organized in &quot;folders&quot;. To add a &quot;folder&quot; a new record needs to be added to the Catmandu::Store::File::Simple::Index :</p>

<pre>    $index-&gt;add({_id =&gt; '1234'});
</pre>
<p>The &quot;_id&quot; field is the only metadata available in Simple stores. To add more metadata fields to a Simple store a Catmandu::Plugin::SideCar is required.</p> <h2>FILES</h2>
<p>Files can be accessed via the &quot;folder&quot; identifier:</p>

<pre>    my $files = $index-&gt;files('1234');
</pre>
<p>Use the &quot;upload&quot; method to add new files to a &quot;folder&quot;. Use the &quot;download&quot; method to retrieve files from a &quot;folder&quot;.</p>

<pre>    $files-&gt;upload(IO::File-&gt;new(&quot;&lt;/tmp/data.txt&quot;),'data.txt');
    my $file = $files-&gt;get('data.txt');
    $files-&gt;download(IO::File-&gt;new(&quot;&gt;/tmp/data.txt&quot;),$file);
</pre> <h2>INHERITED METHODS</h2>
<p>This Catmandu::Bag implements:</p>
<dl> 
<dt>Catmandu::Bag</dt> 
 
<dt>Catmandu::FileBag</dt> 
 
<dt>Catmandu::Droppable</dt> 

</dl>
