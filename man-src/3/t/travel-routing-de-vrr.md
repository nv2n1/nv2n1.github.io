---
title: "Travel::Routing::DE::VRR(3)"
name: "travel-routing-de-vrr"
section: "3"
letter: "t"
url: "/docs/linux/man/3-travel-routing-de-vrr/"
description: "Travel::Routing::DE::VRR – unofficial interface to the efa.vrr.de German itinerary service"
---

<p>Travel::Routing::DE::VRR – unofficial interface to the efa.vrr.de German itinerary service</p> <h2>SYNOPSIS</h2>
<pre><code>        use Travel::Routing::DE::VRR;
        my $efa = Travel::Routing::DE::VRR-&gt;new(
                origin      =&gt; [ 'Essen',    'HBf' ],
                destination =&gt; [ 'Duisburg', 'HBf' ],
        );
        for my $route ( $efa-&gt;routes ) {
                for my $part ( $route-&gt;parts ) {
                        printf(
                                "%s at %s -&gt; %s at %s, via %s to %s",
                                $part-&gt;departure_time, $part-&gt;departure_stop,
                                $part-&gt;arrival_time,   $part-&gt;arrival_stop,
                                $part-&gt;train_line,     $part-&gt;train_destination,
                        );
                }
                print "\n\n";
        }</code></pre><h2>VERSION</h2>
<p>version 2.24</p> <h2>DESCRIPTION</h2>
<p><b>Travel::Routing::DE::VRR</b> is a client for the efa.vrr.de web interface. You pass it the start/stop of your journey, maybe a time and a date and more details, and it returns the up-to-date scheduled connections between those two stops.</p> <h2>METHODS</h2>
<dl> 
<dt>$efa = Travel::Routing::DE::VRR-&gt;new(<i></i><i>%opts</i><i></i>)</dt> 
<dd>Returns a new Travel::Routing::DE::VRR object and sets up its POST data via <i></i><i>%opts</i><i></i>. <p>Calls Travel::Routing::DE::EFA-&gt;new with the appropriate <b>efa_url</b>, all <i></i><i>%opts</i><i></i> are passed on. See <b>Travel::Routing::DE::EFA</b>(3pm) for valid parameters and methods</p> </dd>
</dl>
<p>When encountering an error, Travel::Routing::DE::VRR throws a <b>Travel::Routing::DE::EFA::Exception</b>(3pm) object.</p> <h2>DEPENDENCIES</h2>
<ul> <li><b>Travel::Routing::DE::EFA</b>(3pm)</li> <li><b>LWP::UserAgent</b>(3pm)</li> <li><b>XML::LibXML</b>(3pm)</li>
</ul> <h2>BUGS AND LIMITATIONS</h2>
<p>None known.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><b>Travel::Routing::DE::EFA</b>(3pm)</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (C) 2009-2021 by Birte Kristina Friesel &lt;derf@finalrewind.org&gt;</p> <h2>LICENSE</h2>
<p>This program is licensed under the same terms as Perl itself.</p>
