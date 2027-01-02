---
title: "ExtUtils::Builder(3)"
name: "extutils-builder"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-builder/"
description: "ExtUtils::Builder – An abstract representation of build processes"
---

<p>ExtUtils::Builder – An abstract representation of build processes</p> <h2>VERSION</h2>
<p>version 0.020</p> <h2>DESCRIPTION</h2>
<p>Writing extensions for various build tools can be a daunting task. This module tries to abstract steps of build processes into reusable building blocks for creating platform and build system agnostic executable descriptions of work. This allows producing and consuming sides to be completely independent from each other.</p>
<p>These build steps can be used directly (e.g. Dist::Build) or be converted into Makefile.</p> <h2>OVERVIEW</h2> <h3>Action basics</h3>
<p>Actions are the cornerstone of the ExtUtils::Builder framework. It is a flexible abstraction around steps of a process, it can be a piece of perl code or an external command.</p>
<p><i>Nodes</i></p>
<p>Nodes describe how a target should be created. Every node has an unordered set of zero or more dependencies that must be build (and must be up-to-date) before the target is build. It also has a list of actions to perform (in order) to create (or recreate) the target file. Essentially, a Node is equivalent to entry in a Makefile.</p> <h3>Plans</h3>
<p>Plans are the equivalent of a (piece of a) Makefile. They are a bunch of nodes that should interconnect.</p>
<p>The &quot;run&quot; method will create the given target and all its dependencies in a topological order much like &quot;make&quot;. It will check which steps are necessary and skip the ones which are not. Alternatively it can be serialized to a JSON-compatible datastructure (and later deserialized) using ExtUtils::Builder::Serializer, or even integrated into ExtUtils::MakeMaker using ExtUtils::Builder::MakeMaker.</p> <h3>Planners</h3>
<p>A Planner is an object used to create Plans. At the base level it allows you to add nodes or pattern matches/substitutions, but usually one would load extensions that add higher level methods to the planner (e.g. &quot;compile&quot;). Planners support scopes: child planners that share the build plan but contain extra helper methods. It also supports DSL scripts: these are perl scripts that support calling the planner's methods as functions for easy customization of build plans.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
