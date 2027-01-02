---
title: "efa(1)"
name: "efa"
section: "1"
letter: "e"
url: "/docs/linux/man/1-efa/"
description: "efa – Command line client for EFA-based public transit routing services"
---

<p>efa – Command line client for EFA-based public transit routing services</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>efa</b> <b>--from</b> <i>city</i> <i>stop</i> <b>--to</b> <i>city</i> <i>stop</i> [ <i>additional options</i> ]</dt> 
 
<dt><b>efa</b> [ <i>options</i> ] <i>from-city</i> <i>from-stop</i> [ <i>via-city</i> <i>via-stop</i> ] <i>to-city</i> <i>to-stop</i></dt> 

</dl><h2>VERSION</h2>
<p>version 2.24</p> <h2>DESCRIPTION</h2>
<p><b>efa</b> is a command line client for EFA-based public transit routing interfaces, e.g. &lt;http://efa.vrr.de&gt;. <b>efa</b> requests connections between two points and displays the results.</p>
<p>By default, the EFA service at &lt;http://efa.vrr.de&gt; (operated by Verkehrsverbund Rhein-Ruhr) is used, which supports most places in Germany. A list of all supported EFA instances can be retrieved with <b>-l</b> and a custom instance can be selected using <b>-s</b> <i>service</i> or <b>-u</b> <i>url</i>. It is also possible to probe all known EFA services for a specific connection using the <b>-A</b> and <b>-D</b> options.</p>
<p>If available, <b>efa</b> shows the expected occupancy of each route part. It ranges from &quot;[ ]&quot; (low occupancy) to &quot;[!!]&quot; (very high occupancy). Occupation data appears to be limited to certain VRR trains at the moment.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--from</b> <i>city</i> <i>stop</i></dt> 
<dd>Departure place</dd> 
<dt><b>--to</b> <i>city</i> <i>stop</i></dt> 
<dd>Arrival place</dd> 
<dt><b>--via</b> <i>city</i> <i>stop</i></dt> 
<dd>Travel via this place <p>In all cases, if you want <i>stop</i> to be an address or &quot;point of interest&quot;, you can set it to 'addr:something' or 'poi:something'.</p> </dd> 
<dt><b>-a</b>|<b>--arrive</b> <i>hh</i>:<i>mm</i></dt> 
<dd>Journey end time (overrides --time/--depart)</dd> 
<dt><b>-A</b>|<b>--auto-url</b>|<b>--discover-and-print</b></dt> 
<dd>Probe all known EFA entry points for the specified connection. Print the first result which was not an error. <p>Note that this may take a while and will not necessarily return the best result. Also, using this option by default is not recommended, as it puts EFA services under considerable additional load.</p> </dd> 
<dt><b>-b</b>|<b>--bike</b></dt> 
<dd>Request connections allowing the passenger to take a bike with them. Note that this may cause <b>efa</b> to display no routes at all -- In that case, the backend was unable to find such connections or didn't know about their bike-support.</dd> 
<dt><b>-B</b>|<b>--bike-info</b></dt> 
<dd>Show information about bike support, but do not select routes based on it. In essence, this option simply changes the <b>--ignore-info</b> default. It is useful when <b>--bike</b> did not return any routes even though most of the route has bike support.</dd> 
<dt><b>-d</b>|<b>--date</b> <i>dd</i>.<i>mm</i>.[<i>yyyy</i>]</dt> 
<dd>Journey date. Also accepts the shortcut <b>tomorrow</b>.</dd> 
<dt><b>-D</b>|<b>--discover</b></dt> 
<dd>Probe all known EFA entry points for the specified connection. No routes are returned in this case. Instead, <b>efa</b> will print the URLs and names of all entry points which did not return an error.</dd> 
<dt><b>-u</b>|<b>--efa-url</b> <i>url</i></dt> 
<dd>URL to the EFA entry point, defaults to &lt;https://app.vrr.de/vrrstd/XML_TRIP_REQUEST2&gt;. Depending on your location, some <i>url</i>s may contain more specific data than others. See <b>Travel::Routing::DE::EFA</b>(3pm) and the <b>-l</b> option for alternatives.</dd> 
<dt><b>-e</b>|<b>--exclude</b> <i>transports</i></dt> 
<dd>Exclude <i>transports</i> (comma separated list). <p>Possible transports: zug, s-bahn, u-bahn, stadtbahn, tram, stadtbus, regionalbus, schnellbus, seilbahn, schiff, ast, sonstige</p> </dd> 
<dt><b>-E</b>|<b>--extended-info</b></dt> 
<dd>Display more than just the basic route information. At the moment, the following is displayed (if available):</dd>
</dl> <ul> <li>Route duration</li> <li>Ticket fare</li> <li>transfer duration and elevation changes (via stairs / escalators) at each stop</li>
</ul> 
<dl> 
<dt><b>-f</b>|<b>--full-route</b></dt> 
<dd>Display intermediate stops (with time and platform) of each train. Note that these are not always available.</dd> 
<dt><b>-I</b>|<b>--ignore-info</b> [ <i>regex</i> ]</dt> 
<dd>Ignore additional information matching <i>regex</i> (default: /Fahrradmitnahme|Einstiegshilfe/) <p>If <i>regex</i> is not supplied, removes the default regex (-&gt; nothing will be ignored)</p> </dd> 
<dt><b>-i</b>|<b>--include</b> <i>type</i></dt> 
<dd>Include connections using trains of type <i>type</i>, where <i>type</i> may be:</dd>
</dl> <ul> <li>local (default) <p>only take local trains (&quot;Verbund-/Nahverkehrslinien&quot;). Slow, but the cheapest method if you're not traveling long distance</p> </li> <li>ic <p>Local trains + IC</p> </li> <li>ice <p>All trains (local + IC + ICE)</p> </li>
</ul> 
<dl> 
<dt><b>-l</b>|<b>--list</b></dt> 
<dd>List supported EFA services with their URLs (see <b>-u</b>) and abbreviations (see <b>-s</b>).</dd> 
<dt><b>-M</b>|<b>--maps</b></dt> 
<dd>Output links to maps of transfer paths and transfer stations where available.</dd> 
<dt><b>-m</b>|<b>--max-change</b> <i>number</i></dt> 
<dd>Print connections with at most <i>number</i> interchanges</dd> 
<dt><b>-n</b>|<b>--num-connections</b> <i>number</i></dt> 
<dd>Return up to <i>number</i> connections. If unset, the default of the respective EFA server is used (usually 4 or 5).</dd> 
<dt><b>-P</b>|<b>--prefer</b> <i>type</i></dt> 
<dd>Prefer connections of <i>type</i>:</dd>
</dl> <ul> <li>speed (default) <p>The faster, the better</p> </li> <li>nowait <p>Prefer connections with less interchanges</p> </li> <li>nowalk <p>Prefer connections with less walking (at interchanges)</p> </li>
</ul> 
<dl> 
<dt><b>-p</b>|<b>--proximity</b> [<i>minutes</i>]</dt> 
<dd>Take stops close to the stop/start into account. By default, up to 10 minutes of walking to/from the route's first/last stop is considered acceptable. You can specify <i>minutes</i> to use a custom value.</dd> 
<dt><b>-s</b>|<b>--service</b> <i>name</i></dt> 
<dd>Shortname of the EFA entry point. See <b>Travel::Routing::DE::EFA</b>(3pm) and the <b>-l</b> option for a list of services.</dd> 
<dt><b>-t</b>|<b>--time</b>|<b>--depart</b> <i>hh</i>:<i>mm</i></dt> 
<dd>Journey start time</dd> 
<dt><b>--timeout</b> <i>seconds</i></dt> 
<dd>Set timeout for HTTP requests. Default: 60 seconds.</dd> 
<dt><b>-v</b>|<b>--version</b></dt> 
<dd>Print version information</dd> 
<dt><b>-w</b>|<b>--walk-speed</b> <i>speed</i></dt> 
<dd>Set your walking speed to <i>speed</i>. Accepted values: normal (default), fast, slow</dd> 
<dt><b>-x</b>|<b>--accessibility</b> <i>types</i></dt> 
<dd>Request connections satisfying all of the specified accessibility <i>types</i> (comma-separated list, option may be repeated). Please note that this may cause the backend to return no results at all, either because no such connection exists or because the required lines do not have the correct accessibility attributes set. <p>The following <i>types</i> are supported:</p> </dd>
</dl> <dl> 
<dt>e / no-escalators</dt> 
<dd>Transfers must be possible without taking an escalator.</dd> 
<dt>E / no-elevators</dt> 
<dd>Transfers must be possible without using an elevator.</dd> 
<dt>i / info</dt> 
<dd>Does not restrict the requested connections. However, this option causes <b>efa</b> to display additional accessibility information for each route part (where available). When <b>-x w</b> or <b>-x l</b> do not return any connections, using <b>-x i</b> might be more helpful (though it cannot guarantee that any of the results satisfy the respective type).</dd> 
<dt>l / nf / low-platform</dt> 
<dd>All vehicles must be low-platform (&quot;Niederflur&quot;).</dd> 
<dt>s / no-stairs</dt> 
<dd>Transfers must be possible without stairs (e.g. via escalators/elevators or ramps).</dd> 
<dt>w / wheelchair</dt> 
<dd>All vehicles must be wheelchair accessible.</dd>
</dl>  <h2>EXIT STATUS</h2>
<pre>    0    Everything went well
    1    Invalid arguments, see error message
    2    Network error, unable to send request
    3    EFA did not return any parsable data
    4    EFA error: ambiguous input
    5    EFA error: no connections found
    10   Unknown Travel::Routing::DE::EFA error
    255  Other internal error
</pre> <h2>CONFIGURATION</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>efa Do Hbf MH Hbf</dt> 
<dd>Look up a connection from Dortmund (Do) Hbf to Muelheim (MH) Hbf</dd> 
<dt>efa --include ice Essen Hbf Hamburg Dammtor</dt> 
<dd>Look up a connection with long-distance trains</dd> 
<dt>efa --arrive 18:00 -e zug,s-bahn -M E Wickenburgstr D Oststr</dt> 
<dd>Look up a connection from Essen Wickenburgstr to Duesseldorf Oststr. Do not use any trains, make sure to arrive around 18:00 and print links to maps of all interchange stations.</dd> 
<dt>efa -s vvs Stuttgart Hbf Stuttgart Marienplatz</dt> 
<dd>Use the VVS (Verkehrsverbund Stuttgart) EFA service to look up a connection.</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>This script requires perl 5.10 (or higher) with the following modules:</p>
<ul> <li>Class::Accessor</li> <li>Exception::Class</li> <li>LWP::UserAgent</li> <li>XML::LibXML</li>
</ul> <h2>BUGS AND LIMITATIONS</h2>
<p>The EFA backend is not able to calculate &quot;two-way&quot; routes, i.e. from -&gt; via -&gt; to routes with from == to. If from and to are the same stop, it doesn't even try to calculate a route (&quot;we recommend walking instead&quot;), if they are close to each other it may or may not work. Workaround: Request from -&gt; via using the normal four-argument efa invocation, read the time, use efa -t time via via to to to request via -&gt; to.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2009-2023 by Birte Kristina Friesel &lt;derf@finalrewind.org&gt;</p> <h2>LICENSE</h2>
<p>This program is licensed under the same terms as Perl itself.</p>
