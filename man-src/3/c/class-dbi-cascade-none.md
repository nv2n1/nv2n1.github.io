---
title: "Class::DBI::Cascade::None(3)"
name: "class-dbi-cascade-none"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-dbi-cascade-none/"
description: "Class::DBI::Cascade::None – Do nothing upon deletion"
---

<p>Class::DBI::Cascade::None – Do nothing upon deletion</p> <h2>DESCRIPTION</h2>
<p>This is a Cascading Delete strategy that will do nothing, leaving orphaned records behind.</p>
<p>It is the base class for most ofther Cascade strategies, and so provides several important methods:</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>        my $strategy = Cascade::Class-&gt;new($Relationship);
</pre>
<p>This must be instantiated with a Class::DBI::Relationship object.</p> <h2>METHODS</h2> <h3>foreign_for</h3>
<pre>        my $iterator = $strategy-&gt;foreign_for($obj);
</pre>
<p>This will return all the objects which are foreign to $obj across the relationship. It's a normal Class::DBI search you can get the results either as a list or as an iterator.</p> <h3>cascade</h3>
<pre>        $strategy-&gt;cascade($obj);
</pre>
<p>Cascade across the related objects to $obj.</p> <h2>WRITING NEW STRATEGIES</h2>
<p>Creating a Cascade strategy should be fairly simple. You usually just need to inherit from here, and then supply a <b>cascade()</b> method that does the required thing with the results from <b>foreign_for()</b>.</p>
<p>So, for example, Cascade::Delete is implemented simply as:</p>

<pre>        package Class::DBI::Cascade::Delete;
        use base 'Class::DBI::Cascade::None';
        sub cascade {
                my ($self, $obj) = @_;
                $self-&gt;foreign_for($obj)-&gt;delete_all;
        }
</pre>
