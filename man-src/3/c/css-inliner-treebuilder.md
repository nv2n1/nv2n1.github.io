---
title: "CSS::Inliner::TreeBuilder(3)"
name: "css-inliner-treebuilder"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-inliner-treebuilder/"
description: "CSS::Inliner::TreeBuilder – Parser that builds a HTML syntax tree"
---

<p>CSS::Inliner::TreeBuilder – Parser that builds a HTML syntax tree</p> <h2>SYNOPSIS</h2>
<pre><code> use CSS::Inliner::TreeBuilder;
 foreach my $file_name (@ARGV) {
   my $tree = CSS::Inliner::TreeBuilder-&gt;new();
   $tree-&gt;parse_file($file_name);
   print "Hey, here's a dump of the parse tree of $file_name:\n";
   $tree-&gt;dump(); # a method we inherit from HTML::Element
   print "And here it is, bizarrely rerendered as HTML:\n", $tree-&gt;as_HTML, "\n";
   $tree = $tree-&gt;delete();
 }</code></pre><h2>DESCRIPTION</h2>
<p>Class to handling parsing of generic HTML</p>
<p>This sub-module is derived from HTML::TreeBuilder. The aforementioned module is almost completely incapable of handling non-standard HTML4 documents commonly seen in the wild, let alone HTML5 documents. This module basically performs some minor adjustments to the way parsing and printing occur such that an acceptable result can be reached when handling real world documents.</p>
