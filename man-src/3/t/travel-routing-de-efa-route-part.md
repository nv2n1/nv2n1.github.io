---
title: "Travel::Routing::DE::EFA::Route::Part(3)"
name: "travel-routing-de-efa-route-part"
section: "3"
letter: "t"
url: "/docs/linux/man/3-travel-routing-de-efa-route-part/"
description: "Travel::Routing::DE::EFA::Route::Part – Describes one connection between two points, without interchanges"
---

<p>Travel::Routing::DE::EFA::Route::Part – Describes one connection between two points, without interchanges</p> <h2>SYNOPSIS</h2>
<pre><code>        for my $part ( $route-&gt;parts ) {
                if ( $part-&gt;regular_notes ) {
                        say join( "\n", $part-&gt;regular_notes );
                }
                if ( $part-&gt;current_notes ) {
                        say join( "\n", map [ $_-&gt;{summary} ] $part-&gt;current_notes );
                }
                printf(
                        "%s at %s -&gt; %s at %s, via %s to %s",
                        $part-&gt;departure_time, $part-&gt;departure_stop,
                        $part-&gt;arrival_time,   $part-&gt;arrival_stop,
                        $part-&gt;train_line,     $part-&gt;train_destination,
                );
        }</code></pre><h2>VERSION</h2>
<p>version 2.24</p> <h2>DESCRIPTION</h2>
<p><b>Travel::Routing::DE::EFA::Route::Part</b> holds one specific connection (without interchanges) between two points. It specifies the start/stop point and time, the train line and its destination, and optional additional data.</p>
<p>It is usually obtained by a call to <b>Travel::Routing::DE::EFA::Route</b>(3pm)'s <b>parts</b> method.</p> <h2>METHODS</h2> <h3>ACCESSORS</h3>
<p>&quot;Actual&quot; in the description means that the delay (if available) is already included in the calculation, &quot;Scheduled&quot; means it isn't.</p>
<dl> 
<dt>$part-&gt;arrival_delay</dt> 
<dd>arrival delay in minutes, 0 if unknown</dd> 
<dt>$part-&gt;arrival_stop</dt> 
<dd>arrival stop (city name plus station name)</dd> 
<dt>$part-&gt;arrival_platform</dt> 
<dd>arrival platform (either &quot;Gleis x&quot; or &quot;Bstg. x&quot;)</dd> 
<dt>$part-&gt;arrival_stop_and_platform</dt> 
<dd>&quot;stop: platform&quot; concatenation</dd> 
<dt>$part-&gt;arrival_date</dt> 
<dd>Actual arrival date in DD.MM.YYYY format</dd> 
<dt>$part-&gt;arrival_time</dt> 
<dd>Actual arrival time in HH:MM format</dd> 
<dt>$part-&gt;arrival_sdate</dt> 
<dd>Scheduled arrival date in DD.MM.YYYY format</dd> 
<dt>$part-&gt;arrival_stime</dt> 
<dd>Scheduled arrival time in HH:MM format</dd> 
<dt>$part-&gt;arrival_routemaps</dt> 
<dd>List of URLs, may be empty. Each URL poinst to a transfer map for the arrival station, usually outlining how to transfer from this train to the next one (if applicable).</dd> 
<dt>$part-&gt;arrival_stationmaps</dt> 
<dd>List of URLs, may be empty. Each URL points to an HTML map of the arrival station.</dd> 
<dt>$part-&gt;current_notes</dt> 
<dd>Remarks about unscheduled changes to the line serving this connaction part, such as cancelled stops. Most times, the EFA service does not include this information in its route calculations. <p>Returns a list of <b>Travel::Routing::DE::EFA::Route::Message</b>(3pm) objects.</p> </dd> 
<dt>$part-&gt;delay</dt> 
<dd>alias for departure_delay</dd> 
<dt>$part-&gt;departure_delay</dt> 
<dd>departure delay in minutes, 0 if unknown</dd> 
<dt>$part-&gt;departure_stop</dt> 
<dd>departure stop (city name plus station name)</dd> 
<dt>$part-&gt;departure_platform</dt> 
<dd>departure platform (either &quot;Gleis x&quot; or &quot;Bstg. x&quot;)</dd> 
<dt>$part-&gt;departure_stop_and_platform</dt> 
<dd>&quot;stop: platform&quot; concatenation</dd> 
<dt>$part-&gt;departure_date</dt> 
<dd>Actual departure date in DD.MM.YYYY format</dd> 
<dt>$part-&gt;departure_time</dt> 
<dd>Actual departure time in HH:MM format</dd> 
<dt>$part-&gt;departure_sdate</dt> 
<dd>Scheduled departure date in DD.MM.YYYY format</dd> 
<dt>$part-&gt;departure_stime</dt> 
<dd>Scheduled departure time in HH:MM format</dd> 
<dt>$part-&gt;departure_routemaps</dt> 
<dd>List of URLs, may be empty. Each URL points to a PDF a transfer map for the departure station, usually outlining how to transfer from thep previous train (if applicable) to this one.</dd> 
<dt>$part-&gt;departure_stationmaps</dt> 
<dd>List of URLs, may be empty. Each URL poinst to an HTML map of the departure station.</dd> 
<dt>$part-&gt;footpath_duration</dt> 
<dd>Walking duration when transferring before / after / during this trip in minutes. The meaning depends on the value of <b>footpath_type</b>.</dd> 
<dt>$part-&gt;footpath_parts</dt> 
<dd>Returns a list of [<i>type</i>, <i>level</i>] arrayrefs describing the footpath. For instance, [&quot;ESCALATOR&quot;, &quot;UP&quot;], [&quot;LEVEL&quot;, &quot;LEVEL&quot;], [&quot;STAIRS&quot;, &quot;UP&quot;] means first taking an escalator up, then walking a while, and then taking a flight of stairs up again. <p>The content of <i>type</i> and <i>level</i> comes directly from the EFA backend. At the moment, the following values are known:</p> </dd>
</dl> <dl> 
<dt>type: ESCALATOR, LEVEL, STAIRS</dt> 
 
<dt>level: DOWN, LEVEL, UP</dt> 

</dl> 
<dl> 
<dt>$part-&gt;footpath_type</dt> 
<dd>type of this footpath, passed through from the EFA backend. The value &quot;AFTER&quot; indicates a footpath (transfer) after this route part. The value &quot;IDEST&quot; indicates that this route part already is a footpath (aka a walking connection between two stops), so the <b>footpath</b> accessors contain redundant information. Other values such as &quot;BEFORE&quot; may also be returned, but this is unknown at this point.</dd> 
<dt>$part-&gt;is_cancelled</dt> 
<dd>Returns true if this part of the route has been cancelled (i.e., the entire route is probably useless), false otherwise. For unknown reasons, EFA may sometimes return routes which contain cancelled departures.</dd> 
<dt>$part-&gt;occupancy</dt> 
<dd>Returns expected occupancy, if available. Values range from 1 (low occupancy) to 3 (very high occupancy).</dd> 
<dt>$part-&gt;regular_notes</dt> 
<dd>Remarks about the line serving this connaction part. Returns a list of <b>Travel::Routing::DE::EFA::Route::Message</b>(3pm) objects.</dd> 
<dt>$part-&gt;train_destination</dt> 
<dd>Destination of the line providing the connection. May be empty.</dd> 
<dt>$part-&gt;train_line</dt> 
<dd>Name / number of the line. May be empty.</dd> 
<dt>$part-&gt;train_product</dt> 
<dd>Usually the prefix of <b>train_line</b>, for instance &quot;U-Bahn&quot; or &quot;Niederflurstrab&quot;. However, it may also contain special values such as &quot;Fussweg&quot; (for a direct connection without transit vehicles) or &quot;nicht umsteigen&quot; (in case a vehicle changes its line number at a stop). In those cases, <b>train_destination</b> and <b>train_line</b> are usually empty.</dd> 
<dt>$part-&gt;via</dt> 
<dd>Returns a list of &quot;[ &quot;DD.MM.YYYY&quot;, &quot;HH:MM&quot;, stop, platform, delay ]&quot; arrayrefs encoding the stops passed between <b>departure_stop</b> and <b>arrival_stop</b>, if supported by the backend. Returns nothing / an empty list otherwise. Date and time refer to schedule data and do not account for delays.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>•</dt> 
<dd><b>Class::Accessor</b>(3pm)</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>$part-&gt;via does not work reliably.</p> <h2>SEE ALSO</h2>
<p><b>Travel::Routing::DE::EFA::Route::Message</b>(3pm), <b>Travel::Routing::DE::EFA</b>(3pm), <b>Class::Accessor</b>(3pm).</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2011-2021 by Birte Kristina Friesel &lt;derf@finalrewind.org&gt;</p> <h2>LICENSE</h2>
<p>This program is licensed under the same terms as Perl itself.</p>
