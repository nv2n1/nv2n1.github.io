---
title: "Monitoring::Livestatus::Class::Base::Abstract(3)"
name: "monitoring-livestatus-class-base-abstract"
section: "3"
letter: "m"
url: "/docs/linux/man/3-monitoring-livestatus-class-base-abstract/"
description: "Monitoring::Livestatus::Class::Base::Abstract – Base class to generate livestatus statments"
---

<p>Monitoring::Livestatus::Class::Base::Abstract – Base class to generate livestatus statments</p> <h3>SYNOPSIS</h3> <h2>ATTRIBUTES</h2> <h3>ctx</h3>
<p>Reference to context object Monitoring::Livestatus::Class</p> <h3>mode</h3> <h3>compining_prefix</h3> <h2>METHODS</h2> <h3>apply</h3>
<p>Example usage:</p>

<pre>    my $filter_obj         = Monitoring::Livestatus::Class::Abstract::...-&gt;new();
    $filter_obj-&gt;apply( { name =&gt; 'localhost' } );
    $filter_obj-&gt;apply( { name =&gt; [ 'localhost', 'gateway' ] } );
    $filter_obj-&gt;apply( [ { name =&gt; 'localhost' }, { name =&gt; 'gateway' } ] );
</pre>
<p>Returns: @statments|\@statments</p> <h2>INTERNAL METHODS</h2>
<dl> 
<dt>build_mode</dt> 
 
<dt>build_compining_prefix</dt> 
 
<dt>build_operators</dt> 
 
<dt>_execute</dt> 
 
<dt>_recurse_cond</dt> 
 
<dt>_cond_UNDEF</dt> 
 
<dt>_cond_ARRAYREF</dt> 
 
<dt>_cond_HASHREF</dt> 
 
<dt>_cond_hashpair_SCALAR</dt> 
 
<dt>_cond_hashpair_ARRAYREF</dt> 
 
<dt>_cond_hashpair_HASHREF</dt> 
 
<dt>_refkind</dt> 
 
<dt>_dispatch_refkind</dt> 
 
<dt>_METHOD_FOR_refkind</dt> 

</dl> <h2>AUTHOR</h2>
<p>See &quot;AUTHOR&quot; in Monitoring::Livestatus::Class and &quot;CONTRIBUTORS&quot; in Monitoring::Livestatus::Class.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 Robert Bohne.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
