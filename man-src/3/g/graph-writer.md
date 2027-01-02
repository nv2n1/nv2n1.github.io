---
title: "Graph::Writer(3)"
name: "graph-writer"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-writer/"
description: "Graph::Writer – base class for Graph file format writers"
---

<p>Graph::Writer – base class for Graph file format writers</p> <h2>SYNOPSIS</h2>
<pre><code>  package Graph::Writer::MyFormat;
  use Graph::Writer;
  use vars qw(@ISA);
  @ISA = qw(Graph::Writer);
  sub _write_graph
  {
    my ($self, $graph, $FILE) = @_;
    # write $graph to $FILE
  }</code></pre><h2>DESCRIPTION</h2>
<p><b>Graph::Writer</b> is a base class for Graph file format writers. A particular subclass of Graph::Writer will handle a specific file format, and generate a Graph, represented using Jarkko Hietaniemi's Graph class.</p>
<p>You should never create an instance of this class yourself, it is only meant for subclassing. If you try to create an instance of Graph::Writer, the constructor will throw an exception.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Constructor - generate a new writer instance. This is a virtual method, or whatever the correct lingo is. You're not meant to call this on the base class, it is inherited by the subclasses. Ie if you do something like:</p>

<pre>  $writer = Graph::Writer-&gt;new();
</pre>
<p>It will throw an exception.</p> <h3><b>write_graph()</b></h3>
<p>Read a graph from the specified file:</p>

<pre>  $graph = $writer-&gt;write_graph($file);
</pre>
<p>The $file argument can either be a filename, or a filehandle for a previously opened file.</p> <h2>SUBCLASSING</h2>
<p>To create your own graph format writer, create a module which subclasses <b>Graph::Writer</b>. For example, suppose DGF is a directed graph format - create a <b>Graph::Writer::DGF</b> module, with the following structure:</p>

<pre>  package Graph::Writer::DGF;
  use Graph::Writer;
  use vars qw(@ISA);
  @ISA = qw(Graph::Writer);
  sub _write_graph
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
<p>Note the leading underscore on the <b></b><b>_write_graph()</b><b></b> method. The base class provides the public method, and invokes the private method which you're expected to provide, as above.</p>
<p>If you want to perform additional initialisation at construction time, you can provide an <b></b><b>_init()</b><b></b> method, which will be invoked by the base class's constructor. You should invoke the superclass's initialiser as well, as follows:</p>

<pre>  sub _init
  {
    my $self = shift;
    $self-&gt;SUPER::_init();
    # your initialisation here
  }
</pre>
<p>Someone can then use your class as follows:</p>

<pre>  use Graph::Writer::DGF;
  $writer = Graph::Writer::DGF-&gt;new();
  $writer-&gt;write_graph($graph, 'foo.dgf');
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>Graph</dt> 
<dd>Jarkko Hietaniemi's modules for representing directed graphs, available from CPAN under modules/by-module/Graph/</dd> 
<dt>Algorithms in Perl</dt> 
<dd>The O'Reilly book has a chapter on directed graphs, which is based around Jarkko's modules.</dd> 
<dt>Graph::Writer::Dot</dt> 
<dd>A simple subclass of this class for writing graphs in the file format used by dot, which is part of the graphviz package from AT&amp;T.</dd> 
<dt>Graph::Writer::VCG</dt> 
<dd>A simple subclass of this class for writing graphs in the file format used by VCG, a tool for visualising directed graphs, initially developed for visualising compiler graphs.</dd> 
<dt>Graph::Writer::XML</dt> 
<dd>A simple subclass of this class for writing graphs as XML, using a simple graph markup.</dd> 
<dt>Graph::Reader</dt> 
<dd>A baseclass for Graph file format readers.</dd>
</dl> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Graph-ReadWrite&gt;</p> <h2>AUTHOR</h2>
<p>Neil Bowers &lt;neil@bowers.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2012, Neil Bowers. All rights reserved. Copyright (c) 2001, Canon Research Centre Europe. All rights reserved.</p>
<p>This script is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
