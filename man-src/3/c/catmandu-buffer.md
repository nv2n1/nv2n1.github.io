---
title: "Catmandu::Buffer(3)"
name: "catmandu-buffer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-buffer/"
description: "Catmandu::Buffer – A base class for modules that need an array buffer"
---

<p>Catmandu::Buffer – A base class for modules that need an array buffer</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyPackage;
    use Moo;
    with 'Catmandu::Buffer';
    # Print only when the buffer is full...
    sub print {
        my ($self,$str) = @_;
        if ($self-&gt;buffer_is_full) {
           print join "\n" , @{ $self-&gt;buffer };
           $self-&gt;clear_buffer; 
        } 
        $self-&gt;buffer_add($str);
    }
    package main;
    my $x = MyPackage-&gt;new;
    for (my $i = 0 ; $i &lt; 1000 ; $i++) {
        $x-&gt;print($x);
    }</code></pre><h2>ATTRIBUTES</h2> <h3>buffer</h3>
<p>A ARRAY reference to the content of the buffer.</p> <h3>buffer_size(MAX)</h3>
<p>The maximum size of a buffer.</p> <h2>METHODS</h2> <h3><b>clear_buffer()</b></h3>
<p>Empty the buffer.</p> <h3><b>buffer_used()</b></h3>
<p>Returns a true value when there is content in the buffer.</p> <h3><b>buffer_is_full()</b></h3>
<p>Returns a true value when the buffer has reached its maximum capacity.</p> <h3>buffer_add($x)</h3>
<p>Adds $x to the buffer.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Solr::Bag</p>
