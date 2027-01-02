---
title: "Config::Model::AnyThing(3)"
name: "config-model-anything"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-anything/"
description: "Config::Model::AnyThing – Base class for configuration tree item"
---

<p>Config::Model::AnyThing – Base class for configuration tree item</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> # internal class</code></pre><h2>DESCRIPTION</h2>
<p>This class must be inherited by all nodes or leaves of the configuration tree.</p>
<p>AnyThing provides some methods and no constructor.</p> <h2>Introspection methods</h2> <h3>element_name</h3>
<p>Returns the element name that contain this object.</p> <h3>index_value</h3>
<p>For object stored in an array or hash element, returns the index (or key) containing this object.</p> <h3>parent</h3>
<p>Returns the node containing this object. May return undef if &quot;parent&quot; is called on the root of the tree.</p> <h3>container</h3>
<p>A bit like parent, this method returns the element containing this object. See &quot;container_type&quot;</p> <h3>container_type</h3>
<p>Returns the type (e.g. &quot;list&quot; or &quot;hash&quot; or &quot;leaf&quot; or &quot;node&quot; or &quot;warped_node&quot;) of the element containing this object.</p> <h3>root</h3>
<p>Returns the root node of the configuration tree.</p> <h3>location</h3>
<p>Returns the node location in the configuration tree. This location conforms with the syntax defined by grab method.</p> <h3>location_short</h3>
<p>Returns the node location in the configuration tree. This location truncates long indexes to be readable. It cannot be used by grab method.</p> <h3>composite_name</h3>
<p>Return the element name with its index (if any). I.e. returns &quot;foo:bar&quot; or &quot;foo&quot;.</p> <h3>composite_name_short</h3>
<p>Return the element name with its index (if any). Too long indexes are truncated to be readable.</p> <h2>Annotation</h2>
<p>Annotation is a way to store miscellaneous information associated to each node. (Yeah... comments). Reading and writing annotation makes sense only if they can be read from and written to the configuration file, hence the need for the following method:</p> <h3>backend_support_annotation</h3>
<p>Returns 1 if at least one of the backends attached to a parent node support to read and write annotations (aka comments) in the configuration file.</p> <h3>support_annotation</h3>
<p>Returns 1 if at least one of the backends support to read and write annotations (aka comments) in the configuration file.</p> <h3>annotation</h3>
<p>Parameters: &quot;( [ note1, [ note2 , ... ] ] )&quot;</p>
<p>Without argument, return a string containing the object's annotation (or an empty string).</p>
<p>With several arguments, join the arguments with &quot;\n&quot;, store the annotations and return the resulting string.</p> <h3>clear_annotation</h3>
<p>Clear the annotation of an element</p> <h2>Information management</h2> <h3>notify_change</h3>
<p>Notify the instance of semantic changes. Parameters are:</p>
<dl> 
<dt>old</dt> 
<dd>old value. (optional)</dd> 
<dt>new</dt> 
<dd>new value (optional)</dd> 
<dt>path</dt> 
<dd>Location of the changed parameter starting from root node. Default to &quot;$self-&quot;location&gt;.</dd> 
<dt>name</dt> 
<dd>element name. Default to &quot;$self-&quot;element_name&gt;</dd> 
<dt>index</dt> 
<dd>If the changed parameter is part of a hash or an array, &quot;index&quot; contains the key or the index to get the changed parameter.</dd> 
<dt>note</dt> 
<dd>information about the change. Mandatory when neither old or new value are defined.</dd> 
<dt>really</dt> 
<dd>When set to 1, force recording of change even if in initial load phase.</dd> 
<dt>needs_save</dt> 
<dd>internal parameter.</dd>
</dl> <h3>show_message</h3>
<p>Parameters: &quot;( string )&quot;</p>
<p>Forwarded to &quot;show_message&quot; in Config::Model::Instance.</p> <h3>root_path</h3>
<p>Forwarded to &quot;root_path&quot; in Config::Model::Instance.</p> <h3>model_searcher</h3>
<p>Returns an object dedicated to search an element in the configuration model.</p>
<p>This method returns a Config::Model::SearchElement object. See Config::Model::Searcher for details on how to handle a search.</p> <h3>dump_as_data</h3>
<p>Dumps the configuration data of the node and its siblings into a perl data structure.</p>
<p>Returns a hash ref containing the data. See Config::Model::DumpAsData for details.</p> <h3>warp_error</h3>
<p>Returns a string describing any issue with Config::Model::Warper object. Returns '' if invoked on a tree object without warp specification.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::Instance, Config::Model::Node, Config::Model::Loader, Config::Model::Dumper</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
