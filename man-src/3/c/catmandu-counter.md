---
title: "Catmandu::Counter(3)"
name: "catmandu-counter"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-counter/"
description: "Catmandu::Counter – A Base class for modules who need to count things"
---

<p>Catmandu::Counter – A Base class for modules who need to count things</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyPackage;
    use Moo;
    with 'Catmandu::Counter';
    sub calculate {
        my ($self) = @_;
        $self-&gt;inc_count;
        #...do stuff
    }
    package main;
    my $x = MyPackage-&gt;new;
    $x-&gt;calculate;
    $x-&gt;calculate;
    $x-&gt;calculate;
    print "Executed calculate %d times\n" , $x-&gt;count;</code></pre><h2>ATTRIBUTES</h2> <h3>count</h3>
<p>The current value of the counter.</p> <h2>METHODS</h2> <h3><b>inc_count()</b></h3> <h3>inc_count(NUMBER)</h3>
<p>Increment the counter.</p> <h3><b>dec_count()</b></h3> <h3>dec_count(NUMBER)</h3>
<p>Decrement the counter.</p> <h3><b>reset_count()</b></h3>
<p>Reset the counter to zero.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Exporter</p>
