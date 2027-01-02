---
title: "X12::Parser::Tree(3)"
name: "x12-parser-tree"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x12-parser-tree/"
description: "X12::Parser::Tree – Object structure representing the X12 cf file."
---

<p>X12::Parser::Tree – Object structure representing the X12 cf file.</p> <h2>SYNOPSIS</h2>
<pre><code>    use X12::Parser::Tree;
    #create a new Tree object
    my $node = X12::Parser::Tree-&gt;new();
    #set the name of the node/loop
    $node-&gt;set_name('1000A');
    #set the name of the parameters used to determine start of a loop
    $node-&gt;set_loop_start_parm('NM1', '41', 1);
    #create a new Tree object and set it as the child
    my $child_node = X12::Parser::Tree-&gt;new();
    $node-&gt;add_child($child_node);</code></pre><h2>DESCRIPTION</h2>
<p>This module represents the cf file as a object structure. This class is used by the X12::Parser and X12::Parser::Cf. Unless you plan to modify the parser or such you would not need to access this class directly.</p> <h2>AUTHOR</h2>
<p>Prasad Poruporuthan, <i>prasad@cpan.org</i></p> <h2>SEE ALSO</h2>
<p>X12::Parser, X12::Parser::Cf, X12::Parser::Readme</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009 by Prasad Balan</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
