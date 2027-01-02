---
title: "Config::Model::Role::Grab(3)"
name: "config-model-role-grab"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-role-grab/"
description: "Config::Model::Role::Grab – Role to grab data from elsewhere in the tree"
---

<p>Config::Model::Role::Grab – Role to grab data from elsewhere in the tree</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code>  $root-&gt;grab('foo:2 bar');
  $root-&gt;grab(steps =&gt; 'foo:2 bar');
  $root-&gt;grab(steps =&gt; 'foo:2 bar', type =&gt; 'leaf');
  $root-&gt;grab_value(steps =&gt; 'foo:2 bar');
  $root-&gt;grab_value(steps =&gt; '"a.string"'); # contains . in name -&gt; quote</code></pre><h2>DESCRIPTION</h2>
<p>Role used to let a tree item (i.e. node, hash, list or leaf) to grab another item or value from the configuration tree using a path (a bit like an xpath path with a different syntax).</p> <h2>METHODS</h2> <h3>grab</h3>
<p>Grab an object from the configuration tree.</p>
<p>Parameters are:</p>
<dl> 
<dt>&quot;steps&quot; (or &quot;step&quot;)</dt> 
<dd>A string indicating the steps to follow in the tree to find the required item. (mandatory)</dd> 
<dt>&quot;mode&quot;</dt> 
<dd>When set to &quot;strict&quot;, &quot;grab&quot; throws an exception if no object is found using the passed string. When set to &quot;adaptative&quot;, the object found last is returned. For instance, for the steps &quot;good_step wrong_step&quot;, only the object held by &quot;good_step&quot; is returned. When set to &quot;loose&quot;, grab returns undef in case of problem. (default is &quot;strict&quot;)</dd> 
<dt>&quot;type&quot;</dt> 
<dd>Either &quot;node&quot;, &quot;leaf&quot;, &quot;hash&quot; or &quot;list&quot; or an array ref containing these values. Returns only an object of requested type. Depending on &quot;strict&quot; value, &quot;grab&quot; either throws an exception or returns the last object found with the requested type. (optional, default to &quot;undef&quot;, which means any type of object) <p>Examples:</p>  <pre> $root-&gt;grab(steps =&gt; 'foo:2 bar', type =&gt; 'leaf')
 $root-&gt;grab(steps =&gt; 'foo:2 bar', type =&gt; ['leaf','check_list'])
    </pre> </dd> 
<dt>&quot;autoadd&quot;</dt> 
<dd>When set to 1, &quot;hash&quot; or &quot;list&quot; configuration elements are created when requested by the passed steps. (default is 1).</dd> 
<dt>grab_non_available</dt> 
<dd>When set to 1, &quot;grab&quot; returns an object even if this one is not available. I.e. even if this element was warped out. (default is 0).</dd>
</dl>
<p>The &quot;steps&quot; parameters is made of the following items separated by spaces:</p>
<dl> 
<dt>-</dt> 
<dd>Go up one node</dd>
</dl>
<dl> 
<dt>!</dt> 
<dd>Go to the root node.</dd> 
<dt>!Foo</dt> 
<dd>Go up the configuration tree until the &quot;Foo&quot; configuration class is found. Raise an exception if no &quot;Foo&quot; class is found when root node is reached.</dd> 
<dt>xxx</dt> 
<dd>Go down using &quot;xxx&quot; element. Quotes must be used if element name is not alphanumeric.</dd> 
<dt>xxx:yy</dt> 
<dd>Go down using &quot;xxx&quot; element and id &quot;yy&quot; (valid for hash or list elements). <br/> Quotes must be used if id is not alphanumeric.</dd> 
<dt>?xxx</dt> 
<dd>Go up the tree until a node containing element &quot;xxx&quot; is found. Then go down the tree like item &quot;xxx&quot;. <p>&quot;?xxx:yy&quot; goes up the tree the same way. But no check is done to see if id &quot;yy&quot; key actually exists or not. Only the element &quot;xxx&quot; is considered when going up the tree.</p> </dd>
</dl> <h3>grab_value</h3>
<p>Like &quot;grab&quot;, but returns the value of a leaf or check_list object, not just the leaf object.</p>
<p>&quot;grab_value&quot; raises an exception if following the steps ends on anything but a leaf or a check_list.</p> <h3>grab_annotation</h3>
<p>Like &quot;grab&quot;, but returns the annotation of an object.</p> <h3>grab_root</h3>
<p>Returns the root of the configuration tree.</p> <h3>grab_ancestor</h3>
<p>Parameter: a configuration class name</p>
<p>Go up the configuration tree until a node using the configuration class is found. Returns the found node or undef.</p>
<p>Example:</p>

<pre>  # returns a Config::Model::Node object for a Systemd::Service config class
  $self-&gt;grab('Systemd::Service');
</pre> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
