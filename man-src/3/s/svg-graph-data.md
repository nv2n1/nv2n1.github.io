---
title: "SVG::Graph::Data(3)"
name: "svg-graph-data"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svg-graph-data/"
description: "SVG::Graph::Data – SVG::Graph::Data object"
---

<p>SVG::Graph::Data – SVG::Graph::Data object</p> <h2>METHODS</h2> <h3>new</h3>
<pre> Title   : new
 Usage   : my $data = SVG::Graph::Data-&gt;new
 Function: creates a new SVG::Graph::Data object
 Returns : a SVG::Graph::Data object
 Args    : (optional) array of SVG::Graph::Data::Datum objects
</pre> <h3>init</h3>
<pre> Title   : init
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>data</h3>
<pre> Title   : data
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>add_data</h3>
<pre> Title   : add_data
 Usage   : $data-&gt;add_data($datum)
 Function: adds a Datum object to the current Data object
 Returns : none
 Args    : SVG::Graph::Data::Datum object
</pre> <h3>_recalculate_stats</h3>
<pre> Title   : _recalculate_stats
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>xstat</h3>
<pre> Title   : xstat
 Usage   : $obj-&gt;xstat($newval)
 Function: 
 Example : 
 Returns : value of xstat (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>ystat</h3>
<pre> Title   : ystat
 Usage   : $obj-&gt;ystat($newval)
 Function: 
 Example : 
 Returns : value of ystat (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>zstat</h3>
<pre> Title   : zstat
 Usage   : $obj-&gt;zstat($newval)
 Function: 
 Example : 
 Returns : value of zstat (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>is_changed</h3>
<pre> Title   : is_changed
 Usage   : $obj-&gt;is_changed($newval)
 Function: 
 Example : 
 Returns : value of is_changed (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>svg</h3>
<pre> Title   : svg
 Usage   : $obj-&gt;svg($newval)
 Function: 
 Example : 
 Returns : value of svg (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
