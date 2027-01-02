---
title: "Badger::Filesystem::Base(3)"
name: "badger-filesystem-base"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-filesystem-base/"
description: "Badger::Filesystem::Base – common functionality for Badger::Filesystem modules"
---

<p>Badger::Filesystem::Base – common functionality for Badger::Filesystem modules</p> <h2>SYNOPSIS</h2>
<pre><code>    package Badger::Filesystem::SomeOtherModule;
    use base 'Badger::Filesystem::Base'
    # now this module inherits the base class functionality</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Badger::Filesystem::Base&quot; is a base class module that defines some common functionality shared by Badger::Filesystem and Badger::Filesystem::Path (which itself is the base class for Badger::Filesystem::Directory and Badger::Filesystem::File.</p> <h2>METHODS</h2> <h3>init_path(\%config)</h3>
<p>Initialisation method which examines the filesystem path specified as a parameter and splits it into volume, directory and name.</p> <h3>init_options(\%config)</h3>
<p>Initialisation method which handles the &quot;encoding&quot; and &quot;codec&quot; options.</p> <h3>encoding($enc)</h3>
<p>This method can be used to get or set the default encoding for a file.</p>

<pre>    $file-&gt;encoding(':utf8');
</pre>
<p>The encoding will affect all operations that read data from, or write data to the file.</p>
<p>The method can also be used to get or set the default encoding for a directory or filesystem. In this case the option specifies the default encoding for file contained therein.</p>

<pre>    $directory-&gt;encoding(':utf8');
    $file = $directory-&gt;file('foo.txt');        # has :utf8 encoding set
</pre> <h3><b>codec()</b></h3>
<p>This method can be used to get or set the codec used to serialise data to and from a file via the <b>data()</b> method. The codec should be specified by name, using any of the names that Badger::Codecs recognises or can load.</p>

<pre>    $file-&gt;codec('storable');
    
    # first save the data to file
    $file-&gt;data($some_data_to_save);
    
    # later... load the data back out
    my $data = $file-&gt;data;
</pre>
<p>You can use chained codec specifications if you want to pass the data through more than one codec.</p>

<pre>    $file-&gt;code('storable+base64');
</pre>
<p>See Badger::Codecs for further information on codecs.</p>
<p>As with <b>encoding()</b>, this method can also be used to get or set the default codec for a directory or filesystem.</p>

<pre>    $directory-&gt;codec('json');
    $file = $directory-&gt;file('foo.json');       # has json codec set
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009 Andy Wardley. All rights reserved.</p> <h2>SEE ALSO</h2>
<p>Badger::Filesystem, Badger::Filesystem::Path, Badger::Filesystem::Directory, Badger::Filesystem::File.</p>
