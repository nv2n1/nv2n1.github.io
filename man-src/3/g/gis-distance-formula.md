---
title: "GIS::Distance::Formula(3)"
name: "gis-distance-formula"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gis-distance-formula/"
description: "GIS::Distance::Formula – Formula base class."
---

<p>GIS::Distance::Formula – Formula base class.</p> <h2>DESCRIPTION</h2>
<p>This is the parent class for all GIS::Distance formula classes such as those listed at &quot;FORMULAS&quot; in GIS::Distance.</p>
<p>To author your own formula class:</p>

<pre>    package My::Formula;
    
    use parent 'GIS::Distance::Formula';
    
    sub _distance {
        my ($lat1, $lon1, $lat2, $lon2) = @_;
        
        # ...
        
        return $kilometers;
    }
    
    1;
</pre>
<p>Then use it:</p>

<pre>    my $gis = GIS::Distance-&gt;new('My::Formula');
    my $km = $gis-&gt;distance( @coords );
</pre>
<p>The global $GIS::Distance::Formula::SELF is available when your &quot;_distance()&quot; subroutine is called if, and only if, the entry point was &quot;distance&quot; in GIS::Distance and NOT &quot;distance_metal&quot; in GIS::Distance or otherwise.</p>
<p>Much of the interface described in GIS::Distance is actually implemented by this module.</p> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in GIS::Distance.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in GIS::Distance.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in GIS::Distance.</p>
