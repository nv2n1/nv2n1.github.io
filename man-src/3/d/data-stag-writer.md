---
title: "Data::Stag::Writer(3)"
name: "data-stag-writer"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-stag-writer/"
description: "Data::Stag::Writer – base mixin class for all writers"
---

<pre>  Data::Stag::Writer - base class for all Writers
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # Abstract class - do not use directly
  package MyOutputter;
  use base qw(Data::Stag::Writer);
  sub e_foo {
    my ($self, $foo) = @_;
    $self-&gt;writef("data1: %s\n", $foo-&gt;get_data1);
    return;
  }</code></pre><h2>DESCRIPTION</h2>
<p>base mixin class for all writers</p> <h2>INHERITANCE</h2>
<pre>    This inherits from L&lt;Data::Stag::BaseHandler&gt;
</pre> <h2>PUBLIC METHODS -</h2>
<p><i>new</i></p>

<pre>       Title: new
        Args: [fn str], [fh FILEHANDLE]
      Return: L&lt;Data::Stag::BaseHandler&gt;
     Example: $w = MyWriter-&gt;new(-fh=&gt;$fh);
</pre>
<p>returns the tree that was built from all uncaught events</p>
<p><i>file</i></p>

<pre>       Title: file
        Args: filename str
     Returns: filename str
     Example: $handler-&gt;file(&quot;my_output_file.txt&quot;);
</pre>
<p>Setting this will cause all output to be diverted to this file; the file will be overwritten by default. The filehandle will not be opened unless any events are thrown</p>
<p>For more fine-grained control, use $handler-&gt;<b>fh()</b></p>
<p><i>fh</i></p>

<pre>       Title: fh
        Args: filehandle FH
     Returns: filehandle FH
     Example: $handler-&gt;fh(\*STDOUT);
</pre>
<p>Gets/Sets the output filehandle for the writer</p>
<p><i>safe_fh</i></p>

<pre>       Title: safe_fh
        Type: PROTECTED
        Args: filehandle FH
     Returns: filehandle FH
     Example: $handler-&gt;fh(\*STDOUT);
</pre>
<p>As <b>fh()</b>, but makes sure that the filehandle is initialized</p>
<p>You should use this if you are overriding this class</p>
<p><i>write</i></p>

<pre>       Title: write
        Type: PROTECTED
        Args: message str
     Returns: 
     Example: $self-&gt;write($stag-&gt;get_blah);
</pre>
<p>writes output</p>
<p>to be used by classes that subclass this one</p>
<p><i>writef</i></p>

<pre>       Title: writef
</pre>
<p>As write, analogous to printf</p> <h3>use_color</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre>
