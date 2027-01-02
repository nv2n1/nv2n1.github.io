---
title: "Bread::Board::Manual(3)"
name: "bread-board-manual"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-manual/"
description: "Bread::Board::Manual – A manual for Bread::Board"
---

<p>Bread::Board::Manual – A manual for Bread::Board</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>INTRODUCTION</h2>
<p>As we have said, Bread::Board is an inversion of control framework with a focus on dependency injection and lifecycle management. The goal that Bread::Board strives towards is to promote more decoupled designs. It does this by removing the need for your objects to be concerned with resolving and/or creating their dependencies as well as knowing (or caring) what their lifecycle is.</p> <h3>Why should I use Bread::Board</h3>
<p>First, it should be noted that Bread::Board and IoC are not universally useful. Smaller applications and one-off scripts would be overburdened by the abstractions of Bread::Board. But the larger your application becomes, the more something like Bread::Board can help.</p>
<p>As applications grow so the management of resources and their dependencies becomes more of a burden. Making sure all your components are properly initialized, in the right order and at all times that you need them, can become a twisty maze. Bread::Board is intended to help you manage this twisty maze and remove the need for you to manage this manually.</p>
<p>Take your typical Catalyst application, the Catalyst framework itself contains its own mini IoC framework through the component subsystem. Catalyst will manage your models and views making sure that they will be available when you need them in the controllers. Catalyst makes all this easy to manage through its configuration system. This is great inside your Catalyst application, but what about outside of it? Any sufficiently complex web application will have a set of scripts and/or command-line applications to help support it. At this point you are left to your own devices and must manage these components and their dependency chains on your own.</p>
<p>By decoupling IoC into its own stand-alone subsystem it becomes possible to get that same ease-of-use you get inside something like a Catalyst application, outside of it.</p>
<p>This, in a nutshell, is what Bread::Board aims to provide.</p> <h2>SECTIONS</h2>
<dl> 
<dt>Bread::Board::Manual::Concepts</dt> 
<dd>This is perhaps the best place to start, it will introduce you to the basic concepts that make up Bread::Board.</dd> 
<dt>Bread::Board::Manual::Concepts::Typemap</dt> 
<dd>With Bread::Board you provide names for your service so that you can find them later. This document explores the new (read: experimental) typemap feature which allows you to map services to types as well.</dd> 
<dt>Bread::Board::Manual::Concepts::Advanced</dt> 
<dd>Bread::Board is an extensible and open system, this document will explore how you can extend Bread::Board and get greater re-use of your components.</dd> 
<dt>Bread::Board::Manual::Example</dt> 
<dd>This is a set of examples meant to show how Bread::Board can be used in real-world scenarios. It is recommended that you read the above documentation first as many of these examples use the concepts discussed in them.</dd>
</dl> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
