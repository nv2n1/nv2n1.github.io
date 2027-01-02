---
title: "Graph::Reader(3)"
name: "graph-reader"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-reader/"
description: "Graph::Reader – base class for Graph file format readers"
---

<p>Graph::Reader – base class for Graph file format readers</p> <h2>SYNOPSIS</h2>
<pre><code>  package Graph::Reader::MyFormat;
  use Graph::Reader;
  use vars qw(@ISA);
  @ISA = qw(Graph::Reader);
  sub _read_graph
  {
    my ($self, $graph, $FILE) = @_;
    # read $FILE and populate $graph
  }</code></pre><h2>DESCRIPTION</h2>
<p><b>Graph::Reader</b> is a base class for Graph file format readers. A particular subclass of Graph::Reader will handle a specific file format, and generate a Graph, represented using Jarkko Hietaniemi's Graph class.</p>
<p>You should never create an instance of this class yourself, it is only meant for subclassing. If you try to create an instance of Graph::Reader, the constructor will throw an exception.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Constructor - generate a new reader instance. This is a virtual method, or whatever the correct lingo is. You're not meant to call this on the base class, it is inherited by the subclasses. Ie if you do something like:</p>

<pre>  $reader = Graph::Reader-&gt;new();
</pre>
<p>It will throw an exception.</p> <h3><b>read_graph()</b></h3>
<p>Read a graph from the specified file:</p>

<pre>  $graph = $reader-&gt;read_graph($file);
</pre>
<p>The $file argument can either be a filename, or a filehandle for a previously opened file.</p> <h2>SUBCLASSING</h2>
<p>To create your own graph format reader, create a module which subclasses <b>Graph::Reader</b>. For example, suppose DGF is a directed graph format - create a <b>Graph::Reader::DGF</b> module, with the following structure:</p>

<pre>  package Graph::Reader::DGF;
  use Graph::Reader;
  use vars qw(@ISA);
  @ISA = qw(Graph::Reader);
  sub _read_graph
  {
    my $self  = shift;
    my $graph = shift;
    my $FILE  = shift;
    while (&lt;$FILE&gt;)
    {
    }
    return 1;
  }
  1;
</pre>
<p>Note the leading underscore on the <b></b><b>_read_graph()</b><b></b> method. The base class provides the public method, and invokes the private method which you're expected to provide, as above.</p>
<p>If you want to perform additional initialisation at construction time, you can provide an <b></b><b>_init()</b><b></b> method, which will be invoked by the base class's constructor. You should invoke the superclass's initialiser as well, as follows:</p>

<pre>  sub _init
  {
    my $self = shift;
    $self-&gt;SUPER::_init();
    # your initialisation here
  }
</pre>
<p>Someone can then use your class as follows:</p>

<pre>  use Graph::Reader::DGF;
  $reader = Graph::Reader::DGF-&gt;new();
  $graph = $reader-&gt;read_graph('foo.dgf');
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>Graph</dt> 
<dd>Jarkko Hietaniemi's modules for representing directed graphs, available from CPAN under modules/by-module/Graph/</dd> 
<dt>Algorithms in Perl</dt> 
<dd>This O'Reilly book has a chapter on directed graphs, which is based around Jarkko's modules.</dd> 
<dt>Graph::Reader::XML</dt> 
<dd>A simple subclass of this class for reading a simple XML format for directed graphs.</dd> 
<dt>Graph::Writer</dt> 
<dd>A baseclass for Graph file format writers.</dd>
</dl> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Graph-ReadWrite&gt;</p> <h2>AUTHOR</h2>
<p>Neil Bowers &lt;neil@bowers.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2012, Neil Bowers. All rights reserved. Copyright (c) 2001, Canon Research Centre Europe. All rights reserved.</p>
<p>This script is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
