---
title: "Class::Measure(3)"
name: "class-measure"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-measure/"
description: "Class::Measure – Create, compare, and convert units of measurement."
---

<p>Class::Measure – Create, compare, and convert units of measurement.</p> <h2>SYNOPSIS</h2>
<pre><code>See Class::Measure::Length for some examples.</code></pre><h2>DESCRIPTION</h2>
<p>This is a base class that is inherited by the Class::Measure classes. This distribution comes with the class Class::Measure::Length.</p>
<p>The classes Class::Measure::Area, Class::Measure::Mass, Class::Measure::Space, Class::Measure::Temperature, and Class::Measure::Volume are planned and will be added soon.</p>
<p>The methods described here are available in all Class::Measure classes.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $m = new Class::Measure::Length( 1, 'inch' );
</pre>
<p>Creates a new measurement object. You must pass an initial measurement and default unit.</p>
<p>In most cases the measurement class that you are using will export a method to create new measurements. For example Class::Measure::Length exports the &quot;length()&quot; method.</p> <h3>unit</h3>
<pre>  my $unit = $m-&gt;unit();
</pre>
<p>Returns the object's default unit.</p> <h3>set_unit</h3>
<pre>    $m-&gt;set_unit( 'feet' );
</pre>
<p>Sets the default unit of the measurement.</p> <h3>value</h3>
<pre>    my $yards = $m-&gt;value('yards');
    my $val = $m-&gt;value();
    print &quot;$m is the same as $val when in a string\n&quot;;
</pre>
<p>Retrieves the value of the measurement in the default unit. You may specify a unit in which case the value is converted to the unit and returned.</p>
<p>This method is also used to handle overloading of stringifying the object.</p> <h3>set_value</h3>
<pre>    my $m = length( 0, 'inches' );
    $m-&gt;set_value( 12 ); # 12 inches.
    $m-&gt;set_value( 1, 'foot' ); # 1 foot.
</pre>
<p>Sets the measurement in the default unit. You may specify a new default unit as well.</p> <h3>reg_units</h3>
<pre>    Class::Measure::Length-&gt;reg_units(
        'inch', 'foot', 'yard',
    );
</pre>
<p>Registers one or more units for use in the specified class. Units should be in the singular, most common, form.</p> <h3>units</h3>
<pre>    my @units = Class::Measure::Length-&gt;units();
</pre>
<p>Returns a list of all registered units.</p> <h3>reg_aliases</h3>
<pre>    Class::Measure::Length-&gt;reg_aliases(
        ['feet','ft'] =&gt; 'foot',
        ['in','inches'] =&gt; 'inch',
        'yards' =&gt; 'yard'
    );
</pre>
<p>Register alternate names for units. Expects two arguments per unit to alias. The first argument being the alias (scalar) or aliases (array ref), and the second argument being the unit to alias them to.</p> <h3>reg_convs</h3>
<pre>    Class::Measure::Length-&gt;reg_convs(
        12, 'inches' =&gt; 'foot',
        'yard' =&gt; '3', 'feet'
    );
</pre>
<p>Registers a unit conversion. There are three distinct ways to specify a new conversion. Each requires three arguments.</p>

<pre>    $count1, $unit1 =&gt; $unit2
    $unit1 =&gt; $count2, $unit2
</pre>
<p>These first two syntaxes create automatic reverse conversions as well. So, saying there are 12 inches in a foot implies that there are 1/12 feet in an inch.</p>

<pre>    $unit1 =&gt; $unit2, $sub
</pre>
<p>The third syntax accepts a subroutine as the last argument the subroutine will be called with the value of $unit1 and it's return value will be assigned to $unit2. This third syntax does not create a reverse conversion automatically.</p> <h2>SUPPORT</h2>
<p>Please submit bugs and feature requests to the Class-Measure GitHub issue tracker:</p>
<p>&lt;https://github.com/bluefeet/Class-Measure/issues&gt;</p> <h2>AUTHOR</h2>
<pre>    Aran Clary Deltac &lt;bluefeet@gmail.com&gt;
</pre> <h2>CONTRIBUTORS</h2>
<pre>    Roland van Ipenburg &lt;roland@rolandvanipenburg.com&gt;
</pre> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
