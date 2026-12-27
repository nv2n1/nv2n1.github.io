---
title: "ExtUtils::ParseXS::Node(3)"
name: "extutils-parsexs-node"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-parsexs-node/"
description: "ExtUtils::ParseXS::Node – Classes for nodes of an ExtUtils::ParseXS AST"
---

<p>ExtUtils::ParseXS::Node – Classes for nodes of an ExtUtils::ParseXS AST</p> <h2>SYNOPSIS</h2>
<pre><code>XXX TBC</code></pre><h2>DESCRIPTION</h2>
<p>XXX Sept 2024: this is Work In Progress. This API is currently private and subject to change. Most of ParseXS doesn't use an AST, and instead maintains just enough state to emit code as it parses. This module represents the start of an effort to make it use an AST instead.</p>
<p>An &quot;ExtUtils::ParseXS::Node&quot; class, and its various subclasses, hold the state for the nodes of an Abstract Syntax Tree (AST), which represents the parsed state of an XS file.</p>
<p>Each node is basically a hash of fields. Which field names are legal varies by the node type. The hash keys and values can be accessed directly: there are no getter/setter methods.</p>
