---
title: "YAML::Node(3)"
name: "yaml-node"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-node/"
description: "YAML::Node – A generic data node that encapsulates YAML information"
---

<p>YAML::Node – A generic data node that encapsulates YAML information</p> <h2>SYNOPSIS</h2>
<pre><code>    use YAML;
    use YAML::Node;
    my $ynode = YAML::Node-&gt;new({}, 'ingerson.com/fruit');
    %$ynode = qw(orange orange apple red grape green);
    print Dump $ynode;</code></pre><p>yields:</p><pre><code>    --- !ingerson.com/fruit
    orange: orange
    apple: red
    grape: green</code></pre><h2>DESCRIPTION</h2>
<p>A generic node in YAML is similar to a plain hash, array, or scalar node in Perl except that it must also keep track of its type. The type is a URI called the YAML type tag.</p>
<p>YAML::Node is a class for generating and manipulating these containers. A YAML node (or ynode) is a tied hash, array or scalar. In most ways it behaves just like the plain thing. But you can assign and retrieve and YAML type tag URI to it. For the hash flavor, you can also assign the order that the keys will be retrieved in. By default a ynode will offer its keys in the same order that they were assigned.</p>
<p>YAML::Node has a class method call <b>new()</b> that will return a ynode. You pass it a regular node and an optional type tag. After that you can use it like a normal Perl node, but when you YAML::Dump it, the magical properties will be honored.</p>
<p>This is how you can control the sort order of hash keys during a YAML serialization. By default, YAML sorts keys alphabetically. But notice in the above example that the keys were Dumped in the same order they were assigned.</p>
<p>YAML::Node exports a function called <b>ynode()</b>. This function returns the tied object so that you can call special methods on it like -&gt;<b>keys()</b>.</p>
<p><b>keys()</b> works like this:</p>

<pre>    use YAML;
    use YAML::Node;
    %$node = qw(orange orange apple red grape green);
    $ynode = YAML::Node-&gt;new($node);
    ynode($ynode)-&gt;keys(['grape', 'apple']);
    print Dump $ynode;
</pre>
<p>produces:</p>

<pre>    ---
    grape: green
    apple: red
</pre>
<p>It tells the ynode which keys and what order to use.</p>
<p>ynodes will play a very important role in how programs use YAML. They are the foundation of how a Perl class can marshall the Loading and Dumping of its objects.</p>
<p>The upcoming versions of YAML.pm will have much more information on this.</p> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2014. Ingy döt Net</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
