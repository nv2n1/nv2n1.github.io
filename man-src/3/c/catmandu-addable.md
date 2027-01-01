---
title: "Catmandu::Addable(3)"
name: "catmandu-addable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-addable/"
description: "Catmandu::Addable – Base class for all Catmandu modules need to implement add"
---

<p>Catmandu::Addable – Base class for all Catmandu modules need to implement add</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Adder;
    use Moo;
    use Data::Dumper;
  
    with 'Catmandu::Addable';
    sub add {
        my ($self,$object) = @_;
        print "So you want to add:\n";
        print Dumper($object);
        1;
    }
    sub commit {
        my $self = shift;
        print "And now you are done?\n";
    }
    package main;
    my $adder = My::Adder-&gt;new(fix =&gt; ['upcase(foo)']);
    # prints foo =&gt; BAR
    $adder-&gt;add({ foo =&gt; 'bar' });
    
    # prints:
    #  foo =&gt; BAR
    #  foo =&gt; BAR
    $adder-&gt;add_many([ { foo =&gt; 'bar' } , { foo =&gt; 'bar' }]);
    # prints a commit statement
    $adder-&gt;commit;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>autocommit</dt> 
<dd>Autocommit when the exporter gets out of scope. Default 0.</dd>
</dl> <h2>METHODS</h2> <h3>add($hash)</h3>
<p>Receives a Perl hash and should return true or false.</p> <h3>commit</h3>
<p>This method is usually called at the end of many add or add_many operations.</p> <h2>INHERIT</h2>
<p>If you provide an 'add' method, then automatically your package gets a add_many method, plus a fix attribute which transforms all Perl hashes provided to the add method.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fixable, Catmandu::Exporter , Catmandu::Store</p>
