---
title: "CQL::Visitor(3)"
name: "cql-visitor"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cql-visitor/"
description: "CQL::Visitor – visit nodes in a CQL parse tree"
---

<p>CQL::Visitor – visit nodes in a CQL parse tree</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyVisitor;
    use base qw( CQL::Visitor );
    sub term {
        my ($self,$node) = @_;
        # do something to the node
    }
    # later on
   
    my $parser = CQL::Parser-&gt;new();
    my $root = $parser-&gt;parse($cql);
    my $visitor = MyVisitor-&gt;new();
    $vistor-&gt;visit($root);</code></pre><h2>DESCRIPTION</h2>
<p>CQL::Visitor provides a simple interface for visiting nodes in your parse tree. It could be useful if you want to do something like change a query like this:</p>

<pre>    dc.title=foo and dc.creator=bar 
    into
    title=foo and creator=bar
</pre>
<p>Or some similar procedure. You simply create a new subclass of CQL::Visitor and override the appropriate method, such as <b>term()</b>. Every term that is encountered during the traversal will be handed off to your <b>term()</b> method.</p>
<p>Note: at the moment only <b>term()</b> is supported because that's what was needed, but if you need other ones feel free to add them, or ask for them.</p> <h2>METHODS</h2> <h3><b>new()</b></h3> <h3><b>visit()</b></h3>
<p>Call this to traverse your parse tree, starting at the root.</p> <h3><b>term()</b></h3>
<p>Your subclass should override this, and do something meaningful with the CQL::TermNode object.</p>
