---
title: "Travel::Routing::DE::EFA::Route(3)"
name: "travel-routing-de-efa-route"
section: "3"
letter: "t"
url: "/docs/linux/man/3-travel-routing-de-efa-route/"
description: "Travel::Routing::DE::EFA::Route – Single route (connection) between two points"
---

<p>Travel::Routing::DE::EFA::Route – Single route (connection) between two points</p> <h2>SYNOPSIS</h2>
<pre><code>        for my $route ( $efa-&gt;routes ) {
                for my $part ( $route-&gt;parts ) {
                        # $part is a Travel::Routing::DE::EFA::Route::Part object
                }
        }</code></pre><h2>VERSION</h2>
<p>version 2.24</p> <h2>DESCRIPTION</h2>
<p>Travel::Routing::DE::EFA::Route describes a single method of getting from one point to another. It holds a bunch of <b>Travel::Routing::DE::EFA::Route::Part</b>(3pm) objects describing the parts of the route in detail. Each part depends on the previous one.</p>
<p>You usually want to acces it via &quot;$efa-&gt;routes&quot;.</p> <h2>METHODS</h2> <h3>ACCESSORS</h3>
<dl> 
<dt>$route-&gt;duration</dt> 
<dd>route duration as string in HH:MM format</dd> 
<dt>$route-&gt;parts</dt> 
<dd>Returns a list of <b>Travel::Routing::DE::EFA::Route::Part</b>(3pm) elements describing the actual route</dd> 
<dt>$route-&gt;ticket_type</dt> 
<dd>Type of the required ticket for this route, if available (empty string otherwise)</dd> 
<dt>$route-&gt;fare_adult</dt> 
<dd>ticket price for an adult in EUR</dd> 
<dt>$route-&gt;fare_child</dt> 
<dd>ticket price for a child in EUR</dd> 
<dt>$route-&gt;vehicle_time</dt> 
<dd>on-vehicle time (excluding waiting time) of the route in minutes</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>DEPENDENCIES</h2>
<p>None.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>None known.</p> <h2>SEE ALSO</h2>
<p><b>Travel::Routing::DE::EFA</b>(3pm), <b>Travel::Routing::DE::EFA::Route::Part</b>(3pm).</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2011-2015 by Birte Kristina Friesel &lt;derf@finalrewind.org&gt;</p> <h2>LICENSE</h2>
<p>This program is licensed under the same terms as Perl itself.</p>
