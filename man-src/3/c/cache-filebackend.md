---
title: "Cache::FileBackend(3)"
name: "cache-filebackend"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-filebackend/"
description: "Cache::FileBackend – a filesystem based persistence mechanism"
---

<p>Cache::FileBackend -- a filesystem based persistence mechanism</p> <h2>DESCRIPTION</h2>
<p>The FileBackend class is used to persist data to the filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>  my $backend = new Cache::FileBackend( '/tmp/FileCache', 3, 000 );
  See Cache::Backend for the usage synopsis.
  $backend-&gt;store( 'namespace', 'foo', 'bar' );
  my $bar = $backend-&gt;restore( 'namespace', 'foo' );
  my $size_of_bar = $backend-&gt;get_size( 'namespace', 'foo' );
  foreach my $key ( $backend-&gt;get_keys( 'namespace' ) )
  {
    $backend-&gt;delete_key( 'namespace', $key );
  }
  foreach my $namespace ( $backend-&gt;get_namespaces( ) )
  {
    $backend-&gt;delete_namespace( $namespace );
  }</code></pre><h2>METHODS</h2>
<p>See Cache::Backend for the API documentation.</p>
<dl> 
<dt><b>new( </b><b>$root</b><b>, </b><b>$depth</b><b>, </b><b>$directory_umask</b><b> )</b></dt> 
<dd>Construct a new FileBackend that writes data to the <i></i><i>$root</i><i></i> directory, automatically creates subdirectories <i></i><i>$depth</i><i></i> levels deep, and uses the umask of <i></i><i>$directory_umask</i><i></i> when creating directories.</dd>
</dl> <h2>PROPERTIES</h2>
<dl> 
<dt><b>(get|set)_root</b></dt> 
<dd>The location of the parent directory in which to store the files</dd> 
<dt><b>(get|set)_depth</b></dt> 
<dd>The branching factor of the subdirectories created to store the files</dd> 
<dt><b>(get|set)_directory_umask</b></dt> 
<dd>The umask to be used when creating directories</dd>
</dl> <h2>SEE ALSO</h2>
<p>Cache::Backend, Cache::MemoryBackend, Cache::SharedMemoryBackend</p> <h2>AUTHOR</h2>
<p>Original author: DeWitt Clinton &lt;dewitt@unto.net&gt;</p>
<p>Last author: $Author: dclinton $</p>
<p>Copyright (C) 2001-2003 DeWitt Clinton</p>
