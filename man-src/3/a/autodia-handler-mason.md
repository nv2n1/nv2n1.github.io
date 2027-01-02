---
title: "Autodia::Handler::Mason(3)"
name: "autodia-handler-mason"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autodia-handler-mason/"
description: "Autodia::Handler::Mason – Allows Autodia to parse HTML::Mason files"
---

<p>Autodia::Handler::Mason – Allows Autodia to parse HTML::Mason files</p> <h2>SYNOPSIS</h2>
<p>See Autodia and HTML::Mason. Use -p to specify the comp_root and -i fetch one or more components, f.e. ./autodia -l Mason -p 'examples/mason' -i 'index.html login.html' If you need to allow globals, f.e. $c and $l, add -G '$c $l' to the command line</p><h2>DESCRIPTION</h2>
<p>Autodia::Handler using introspection provided by HTML::Mason to visualize all components used by a request.</p> <h2>API</h2> <h3>_initialise creates the HTML::Mason::Interp instance used for introspection.</h3> <h3>_parse_file walks through the request and initiates the recursion.</h3> <h3>_process_component adds a component to the diagram. This is done recursively for the parent and each called component.</h3> <h3>helper method to convert the declared_args of components to attributes</h3> <h3>helper method to convert the declared_args of methods and subcomponents to Params</h3> <h2>AUTHOR</h2>
<p>Peter Franke, 2011, autodia_mason@pfranke.de</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
