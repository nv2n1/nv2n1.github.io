---
title: "HTML::TreeBuilder::LibXML::Node(3)"
name: "html-treebuilder-libxml-node"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-treebuilder-libxml-node/"
description: "HTML::TreeBuilder::LibXML::Node – HTML::Element compatible API for HTML::TreeBuilder::LibXML"
---

<p>HTML::TreeBuilder::LibXML::Node – HTML::Element compatible API for HTML::TreeBuilder::LibXML</p> <h2>SYNOPSIS</h2>
<pre><code>  my $value = $node-&gt;attr('name');
  my $string = $node-&gt;string_value;
  my $text   = $node-&gt;as_text;
  my $t_text = $node-&gt;as_trimmed_text;
  my $xml    = $node-&gt;as_XML;
  my $html   = $node-&gt;as_HTML;
  my $tag    = $node-&gt;tag;
  my $id     = $node-&gt;id;
  my $clone  = $node-&gt;clone;
  $node-&gt;delete;
  my $prev_sib = $node-&gt;left;
  my $next_sib = $node-&gt;right;
  $node-&gt;look_down(@args);
  my %attr     = $node-&gt;all_attr;
  my %attr     = $node-&gt;all_external_attr;
  my @names    = $node-&gt;all_attr_names;
  my @names    = $node-&gt;all_external_attr_names;
  my @elements = $node-&gt;find($elem_name);
  my @child_nodes = $node-&gt;content_list;
  my $parent = $node-&gt;parent;
  my $old_parent = $node-&gt;detach;
  $node-&gt;postinsert($element_or_text, ...);
  $node-&gt;preinsert($element_or_text, ...);
  $node-&gt;push_content($element_or_text, ...);
  $node-&gt;unshift_content($element_or_text, ...);
  $node-&gt;replace_with($element_or_text, ...);
  
  my @clones = HTML::TreeBuilder::LibXML::Node-&gt;clone_list(@nodes);
  # HTML::TreeBuilder::XPath
  my @nodes  = $node-&gt;find($xpath)
  my @nodes  = $node-&gt;findnodes($xpath);
  my $value  = $node-&gt;findvalue($xpath);
  my @values = $node-&gt;findvalues($xpath);
  $node-&gt;isTextNode;
  my $child = $node-&gt;getFirstChild;
  my $bool  = $node-&gt;exists($xpath);
  my $bool  = $node-&gt;matches($xpath);
  my $value  = $node-&gt;findnodes_as_string($xpath);
  my @values = $node-&gt;findnodes_as_strings($xpath);</code></pre>
