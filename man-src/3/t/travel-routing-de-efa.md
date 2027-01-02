---
title: "Travel::Routing::DE::EFA(3)"
name: "travel-routing-de-efa"
section: "3"
letter: "t"
url: "/docs/linux/man/3-travel-routing-de-efa/"
description: "Travel::Routing::DE::EFA – unofficial interface to EFA-based itinerary services"
---

<p>Travel::Routing::DE::EFA – unofficial interface to EFA-based itinerary services</p> <h2>SYNOPSIS</h2>
<pre><code>        use Travel::Routing::DE::EFA;
        my $efa = Travel::Routing::DE::EFA-&gt;new(
                efa_url     =&gt; 'https://app.vrr.de/vrrstd/XML_TRIP_REQUEST2';',
                origin      =&gt; [ 'Essen',    'HBf' ],
                destination =&gt; [ 'Duisburg', 'HBf' ],
        );
        for my $route ( $efa-&gt;routes ) {
                for my $part ( $route-&gt;parts ) {
                        printf(
                                "%s at %s -&gt; %s at %s, via %s to %s\n",
                                $part-&gt;departure_time, $part-&gt;departure_stop,
                                $part-&gt;arrival_time,   $part-&gt;arrival_stop,
                                $part-&gt;train_line,     $part-&gt;train_destination,
                        );
                }
                print "\n";
        }</code></pre><h2>VERSION</h2>
<p>version 2.24</p> <h2>DESCRIPTION</h2>
<p><b>Travel::Routing::DE::EFA</b> is a client for EFA-based itinerary services. You pass it the start/stop of your journey, maybe a time and a date and more details, and it returns the up-to-date scheduled connections between those two stops.</p>
<p>It uses <b>LWP::UserAgent</b> and <b>XML::LibXML</b> for this.</p> <h2>METHODS</h2>
<dl> 
<dt>$efa = Travel::Routing::DE::EFA-&gt;new(<i></i><i>%opts</i><i></i>)</dt> 
<dd>Returns a new Travel::Routing::DE::EFA object and sets up its POST data via %opts. <p>Valid hash keys and their values are:</p> </dd>
</dl> <dl> 
<dt><b>efa_url</b> =&gt; <i>efa_url</i></dt> 
<dd>Mandatory. Sets the entry point to the EFA itinerary service. See &quot;efa --list&quot; for a list of supported services. <p>If you found a URL not listed there, please send it to &lt;derf@finalrewind.org&gt;.</p> </dd> 
<dt><b>origin</b> =&gt; <b>[</b> <i>city</i><b>,</b> <i>stop</i> [ <b>,</b> <i>type</i> ] <b>]</b></dt> 
<dd>Mandatory. Sets the start of the journey. <i>type</i> is optional and may be one of <b>stop</b> (default), <b>address</b> (street and house number) or <b>poi</b> (&quot;point of interest&quot;).</dd> 
<dt><b>destination</b> =&gt; <b>[</b> <i>city</i><b>,</b> <i>stop</i> [ <b>,</b> <i>type</i> ] <b>]</b></dt> 
<dd>Mandatory. Sets the end of the journey, see <b>origin</b>.</dd> 
<dt><b>via</b> =&gt; <b>[</b> <i>city</i><b>,</b> <i>stop</i> [ <b>,</b> <i>type</i> ] <b>]</b></dt> 
<dd>Optional. Specifies an intermediate stop which the resulting itinerary must contain. See <b>origin</b> for arguments.</dd> 
<dt><b>arrival_time</b> =&gt; <i>HH:MM</i></dt> 
<dd>Journey end time</dd> 
<dt><b>departure_time</b> =&gt; <i>HH:MM</i></dt> 
<dd>Journey start time. Default: now</dd> 
<dt><b>date</b> =&gt; <i>DD.MM.</i>[<i>YYYY</i>]</dt> 
<dd>Journey date. Also accepts the string <b>tomorrow</b>. Default: today</dd> 
<dt><b>exclude</b> =&gt; \@exclude</dt> 
<dd>Do not use certain transport types for itinerary. Accepted arguments: zug, s-bahn, u-bahn, stadtbahn, tram, stadtbus, regionalbus, schnellbus, seilbahn, schiff, ast, sonstige</dd> 
<dt><b>max_interchanges</b> =&gt; <i>num</i></dt> 
<dd>Set maximum number of interchanges</dd> 
<dt><b>num_results</b> =&gt; <i>num</i></dt> 
<dd>Return up to <i>num</i> connections. If unset, the default of the respective EFA server is used (usually 4 or 5).</dd> 
<dt><b>select_interchange_by</b> =&gt; <b>speed</b>|<b>waittime</b>|<b>distance</b></dt> 
<dd>Prefer either fast connections (default), connections with low wait time or connections with little distance to walk</dd> 
<dt><b>use_near_stops</b> =&gt; <i></i><i>$int</i><i></i></dt> 
<dd>If <i></i><i>$int</i><i></i> is a true value: Take stops close to the stop/start into account and possibly use them instead. Up to <i></i><i>$int</i><i></i> minutes of walking are considered acceptable. <p>Otherwise: Do not take stops close to stop/start into account.</p> </dd> 
<dt><b>train_type</b> =&gt; <b>local</b>|<b>ic</b>|<b>ice</b></dt> 
<dd>Include only local trains into itinerary (default), all but ICEs, or all. <p>The latter two are usually way more expensive for short routes.</p> </dd> 
<dt><b>walk_speed</b> =&gt; <b>slow</b>|<b>fast</b>|<b>normal</b></dt> 
<dd>Set walk speed. Default: <b>normal</b></dd> 
<dt><b>with_bike</b> =&gt; <b>0</b>|<b>1</b></dt> 
<dd>If true: Request connections allowing passengers with bikes. Note that the backed may return an empty result if no such connection exists or bike-support simply isn't known.</dd> 
<dt><b>with_low_platform</b> =&gt; <b>0</b>|<b>1</b></dt> 
<dd>If true: Request connections which only use low-platform (&quot;Niederflur&quot;) vehicles. Note that the backed will return an empty result if no such connection exists.</dd> 
<dt><b>with_wheelchair</b> =&gt; <b>0</b>|<b>1</b></dt> 
<dd>If true: Request connections which are wheelchair-accessible. Again, note that the backend may return an empty result if no such connection exists or wheelchair-support isn't known.</dd> 
<dt><b>without_elevators</b> =&gt; <b>0</b>|<b>1</b></dt> 
<dd>If true: Request that transfers do not require usage of elevators.</dd> 
<dt><b>without_escalators</b> =&gt; <b>0</b>|<b>1</b></dt> 
<dd>If true: Request that transfers do not require usage of escalators.</dd> 
<dt><b>without_solid_stairs</b> =&gt; <b>0</b>|<b>1</b></dt> 
<dd>If true: Request that transfers do not require stairs to be taken (i.e. ramps, escalators, elevators or similar must be available).</dd> 
<dt><b>lwp_options</b> =&gt; <i>\%hashref</i></dt> 
<dd>Options to pass to &quot;LWP::UserAgent-&gt;new&quot;.</dd> 
<dt><b>submit</b> =&gt; <b>0</b>|<b>1</b></dt> 
<dd>By default, <b>new</b> will create a POST request and submit it. If you do not want it to be submitted yet, set this to <b>0</b>.</dd>
</dl> 
<dl> 
<dt>$efa-&gt;submit(<i></i><i>%opts</i><i></i>)</dt> 
<dd>Submit the query to <i>efa_url</i>. <i></i><i>%opts</i><i></i> is passed on to &quot;LWP::UserAgent-&gt;new&quot;.</dd> 
<dt>$efa-&gt;routes</dt> 
<dd>Returns a list of <b>Travel::Routing::DE::EFA::Route</b>(3pm) elements. Each one contains one method of getting from start to stop.</dd>
</dl> <h3>ACCESSORS</h3>
<p>The following methods act like the arguments to <b>new</b>. See there.</p>
<dl> 
<dt>$efa-&gt;departure_time(<i></i><i>$time</i><i></i>)</dt> 
 
<dt>$efa-&gt;arrival_time(<i></i><i>$time</i><i></i>)</dt> 
 
<dt>$efa-&gt;date(<i></i><i>$date</i><i></i>)</dt> 
 
<dt>$efa-&gt;exclude(<i></i><i>@exclude</i><i></i>)</dt> 
 
<dt>$efa-&gt;max_interchanges(<i></i><i>$num</i><i></i>)</dt> 
 
<dt>$efa-&gt;select_interchange_by(<i></i><i>$selection</i><i></i>)</dt> 
 
<dt>$efa-&gt;train_type(<i></i><i>$type</i><i></i>)</dt> 
 
<dt>$efa-&gt;use_near_stops(<i></i><i>$duration</i><i></i>)</dt> 
 
<dt>$efa-&gt;walk_speed(<i></i><i>$speed</i><i></i>)</dt> 
 
<dt>$efa-&gt;with_bike(<i></i><i>$bool</i><i></i>)</dt> 

</dl> <h3>STATIC METHODS</h3>
<dl> 
<dt><b>Travel::Routing::DE::EFA::get_efa_urls()</b></dt> 
<dd>Returns a list of known EFA entry points. Each list element is a hashref with the following elements.</dd>
</dl> <dl> 
<dt><b>url</b>: service URL as passed to <b>efa_url</b></dt> 
 
<dt><b>name</b>: Name of the entity operating this service</dt> 
 
<dt><b>shortname</b>: Short name of the entity</dt> 

</dl>  <h2>DIAGNOSTICS</h2>
<p>When encountering an error, Travel::Routing::DE::EFA throws a <b>Travel::Routing::DE::EFA::Exception</b>(3pm) object.</p> <h2>DEPENDENCIES</h2>
<ul> <li><b>LWP::UserAgent</b>(3pm)</li> <li><b>XML::LibXML</b>(3pm)</li>
</ul> <h2>BUGS AND LIMITATIONS</h2>
<p>None known.</p> <h2>SEE ALSO</h2>
<ul> <li><b>Travel::Routing::DE::EFA::Exception</b>(3pm)</li> <li><b>Travel::Routing::DE::EFA::Route</b>(3pm)</li> <li>WWW::EFA is another implementation, using Moose.</li>
</ul> <h2>AUTHOR</h2>
<p>Copyright (C) 2009-2023 by Birte Kristina Friesel &lt;derf@finalrewind.org&gt;</p> <h2>LICENSE</h2>
<p>This program is licensed under the same terms as Perl itself.</p>
