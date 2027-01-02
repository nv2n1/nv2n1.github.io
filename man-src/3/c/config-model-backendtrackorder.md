---
title: "Config::Model::BackendTrackOrder(3)"
name: "config-model-backendtrackorder"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backendtrackorder/"
description: "Config::Model::BackendTrackOrder – Track read order of elements from configuration"
---

<p>Config::Model::BackendTrackOrder – Track read order of elements from configuration</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> # inside a backend
 use Config::Model::BackendTrackOrder;
 has tracker =&gt; (
    is =&gt; 'ro',
    isa =&gt; 'Config::Model::BackendTrackOrder',
    lazy_build =&gt; 1,
 );
 sub _build_tracker {
    my $self = shift;
    return Config::Model::BackendTrackOrder-&gt;new(
        backend_obj =&gt; $self,
        node =&gt; $self-&gt;node,
    ) ;
 }
 # register elements to record user order
 $self-&gt;tracker-&gt;register_element('foo');
 $self-&gt;tracker-&gt;register_element('bar');
 # later, when writing data back
 foreach my $elt ( $self-&gt;tracker-&gt;get_ordered_element_names ) {
      # write data
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module is used by backends to record the order of the configuration elements found in user file. Later these elements can be written back in the file using the same order.</p>
<p>Data are written in canonical order if &quot;canonical&quot; method of the &quot;Config::Model::Instance&quot; in instance returns true.</p> <h2>CONSTRUCTOR</h2>
<p>THe constructor accepts the following parameters:</p>
<dl> 
<dt>backend_obj</dt> 
<dd>The backend object holding this tracker (required).</dd> 
<dt>node</dt> 
<dd>The node holding the backend above</dd>
</dl> <h2>METHODS</h2> <h3>register_element</h3>
<p>Register the element and keep track of the registration order during initial load</p>
<p>Element registered after initial load (i.e . user modification) are registered using canonical order.</p> <h3>get_ordered_element_names</h3>
<p>Returns a list of elements respecting user's order.</p>
<p>Returns the canonical list if Instance canonical attribute is 1.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
