---
title: "Geo::Gpx(3)"
name: "geo-gpx"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-gpx/"
description: "Geo::Gpx – Create and parse GPX files"
---

<p>Geo::Gpx – Create and parse GPX files</p> <h2>SYNOPSIS</h2>
<pre><code>    my ($gpx, $waypoints, $tracks);
    # From a filename, an open file, or an XML string:
    $gpx = Geo::Gpx-&gt;new( input =&gt; $fname );
    $gpx = Geo::Gpx-&gt;new( input =&gt; $fh    );
    $gpx = Geo::Gpx-&gt;new(   xml =&gt; $xml   );
    my $waypoints = $gpx-&gt;waypoints();
    my $tracks    = $gpx-&gt;tracks();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Geo::Gpx&quot; supports the parsing and generation of GPX data.</p> <h3>Constructor</h3>
<dl> 
<dt>new( input =&gt; ($fname | $fh) or xml =&gt; $xml [, work_dir =&gt; $working_directory ] )</dt> 
<dd>Create and return a new &quot;Geo::Gpx&quot; instance based on a *.gpx file (<i>$fname</i><i></i>), an open filehandle (<i></i><i>$fh</i><i></i>), or an XML string (<i></i><i>$xml</i><i></i>). GPX 1.0 and 1.1 are supported. <p>The optional &quot;work_dir&quot; (or &quot;wd&quot; for short) specifies where to save any working files, such as with the <b>save()</b> method. It can be supplied as a relative path or as an absolute path. If &quot;work_dir&quot; is omitted, it is set based on the path of the <i>$fname</i><i></i> supplied or the current working directory if the constructor is called with an XML string or a filehandle (see set_wd() for more info).</p> </dd> 
<dt><b>clone()</b></dt> 
<dd>Returns a deep copy of a &quot;Geo::Gpx&quot; instance.  <pre>  $clone = $self-&gt;clone;
    </pre> </dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>waypoints( $int or name =&gt; $name )</dt> 
<dd>Without arguments, returns the array reference of waypoints. <p>With an argument, returns a reference to the waypoint whose &quot;name&quot; field is an exact match with <i>$name</i><i></i>. If an integer is specified instead of the &quot;name&quot; key/value pair, returns the waypoint at position <i></i><i>$int</i><i></i> in the array reference (1-indexed with negative integers also counting from the end of the array).</p> <p>Returns &quot;undef&quot; if no corresponding waypoints are found such that this method can be used to check if a specific point exists (i.e. no exception is raised if <i>$name</i><i></i> or <i></i><i>$int</i><i></i> do not exist) .</p> </dd> 
<dt>waypoints_add( $point or \%point [, $point or \%point, … ] )</dt> 
<dd>Add one or more waypoints. Each waypoint must be either a Geo::Gpx::Point or a hash reference with fields that can be parsed by Geo::Gpx::Point's new() constructor. See the later for the possible fields.  <pre>  %point = ( lat =&gt; 54.786989, lon =&gt; -2.344214, ele =&gt; 512, name =&gt; 'My house' );
  $gpx-&gt;waypoints_add( \%point );
    or
  $pt = Geo::Gpx::Point-&gt;new( %point );
  $gpx-&gt;waypoints_add( $pt );
    </pre> </dd> 
<dt>waypoints_search( $field =&gt; $regex )</dt> 
<dd>returns an array of waypoints whose <i>$field</i><i></i> (e.g. &quot;name&quot;, &quot;desc&quot;, …) matches <i></i><i>$regex</i><i></i>. By default, the regex is case-sensitive; specify &quot;qr/(?i:search_string_here)/&quot; to ignore case.</dd> 
<dt>waypoints_clip( $name | $regex | LIST )</dt> 
 
<dt>way_clip( )</dt> 
<dd>Sends the coordinates of the waypoint(s) whose name is either $name or matches $regex to the clipboard (all points found are sent to the clipboard) and returns an array of points found. By default, the regex is case-sensitive; specify &quot;qr/(?i:...)/&quot; to ignore case. <p>Alternatively, an array of &quot;Geo::GXP::Points&quot; can be provided. way_clip() is a short-hand for this method (convenient when used interactively in the debugger).</p> <p>This method is only supported on unix-based systems that have the &quot;xclip&quot; utility installed (see DEPENDENCIES).</p> </dd> 
<dt><b>waypoints_delete_all()</b></dt> 
<dd>delete all waypoints. Returns true.</dd> 
<dt>waypoint_delete( $name )</dt> 
<dd>delete the waypoint whose &quot;name&quot; field is an exact match for <i>$name</i><i></i> (case sensitively). Returns true if successful, &quot;undef&quot; if the name cannot be found.</dd> 
<dt>waypoint_rename( $name, $new_name )</dt> 
<dd>rename the waypoint whose &quot;name&quot; field is an exact match for <i>$name</i><i></i> (case sensitively) to <i></i><i>$new_name</i><i></i>. Returns the point's new name if successful, &quot;undef&quot; otherwise.</dd> 
<dt>waypoints_merge( $gpx, $regex )</dt> 
<dd>Merge waypoints with those contained in the Geo::Gpx instance provide as argument. Waypoints are compared based on their respective &quot;name&quot; fields, which must exist in <i>$gpx</i><i></i> (if names are missing in the current instance, all points will be merged). <p>A <i>$regex</i><i></i> may be provided to limit the merge to a subset of waypoints from <i></i><i>$gpx</i><i></i>.</p> <p>Returns the number of points successfully merged (i.e. the difference in &quot;$gps-&gt;waypoints_count&quot; before and after the merge).</p> </dd> 
<dt>waypoint_closest_to( $point or $tcx_trackpoint )</dt> 
 
<dt>trackpoint_closest_to( … )</dt> 
 
<dt>routepoint_closest_to( … )</dt> 
 
<dt>point_closest_to( … )</dt> 
<dd>From any Geo::Gpx::Point or Geo::TCX::Trackpoint object, return the Geo::Gpx::Point that is closest to it. If called in list context, returns a two-element array consisting of that point, and the distance from the coordinate (in meters).</dd> 
<dt><b>waypoints_print()</b></dt> 
<dd>print the list of waypoints to screen, along with their names and descriptions if defined. Returns true.</dd> 
<dt><b>waypoints_count()</b></dt> 
<dd>returns the number of waypoints in the object.</dd> 
<dt>routes( integer or name =&gt; 'name' )</dt> 
<dd>Returns the array reference of routes when called without argument. Optionally accepts a single integer referring to the route number from routes aref (1-indexed with negative integers also counting from the end of the array) or a key value pair with the name of the route to be returned.</dd> 
<dt>routes_add( $route or $points_aref [, name =&gt; $route_name )</dt> 
<dd>Add a route to a &quot;Geo::Gpx&quot; object. The <i>$route</i><i></i> is expected to be an existing route (i.e. a hash ref). Returns true. A new route can also be created based an array reference(s) of Geo::Gpx::Point objects and added to the &quot;Geo::Gpx&quot; instance. <p>&quot;name&quot; and all other meta fields supported by routes can be provided and will overwrite any existing fields in <i>$route</i><i></i>.</p> </dd> 
<dt><b>routes_delete_all()</b></dt> 
<dd>delete all routes. Returns true.</dd> 
<dt><b>routes_count()</b></dt> 
<dd>returns the number of routes in the object.</dd> 
<dt>tracks( integer or name =&gt; 'name' )</dt> 
<dd>Returns the array reference of tracks when called without argument. Optionally accepts a single integer referring to the track number from the tracks aref (1-indexed with negative integers also counting from the end of the array) or a key value pair with the name of the track to be returned.</dd> 
<dt>tracks_add( $track or $points_aref [, $points_aref, … ] [, name =&gt; $track_name ] )</dt> 
<dd>Add a track to a &quot;Geo::Gpx&quot; object. The <i>$track</i><i></i> is expected to be an existing track (i.e. a hash ref). Returns true. <p>If <i>$track</i><i></i> has no &quot;name&quot; field and none is provided, the timestamp of the first point of the track will be used (this is experimental and may change in the future). All other fields supported by tracks can be provided and will overwrite any existing fields in <i></i><i>$track</i><i></i>.</p> <p>A new track can also be created based an array reference(s) of Geo::Gpx::Point objects and added to the &quot;Geo::Gpx&quot; instance. If more than one array reference is supplied, the resulting track will contain as many segments as the number of aref's provided.</p> </dd> 
<dt><b>tracks_delete_all()</b></dt> 
<dd>delete all tracks. Returns true.</dd> 
<dt>track_delete( $name )</dt> 
<dd>delete the track whose &quot;name&quot; field is an exact match for <i>$name</i><i></i> (case sensitively). Returns true if successful, &quot;undef&quot; if the name cannot be found.</dd> 
<dt>track_rename( $name, $new_name )</dt> 
<dd>rename the track whose &quot;name&quot; field is an exact match for <i>$name</i><i></i> (case sensitively) to <i></i><i>$new_name</i><i></i>. Returns the track's new name if successful, &quot;undef&quot; otherwise. <p>Alternatively, an integer may be specified as the first argument, referring to the track number from tracks aref (1-indexed). This is a convenience as it is quite common for tracks to be named with the timestamp fo the first point.</p> </dd> 
<dt><b>tracks_print()</b></dt> 
<dd>print the list of tracks to screen, by their &quot;name&quot; field. Returns true.</dd> 
<dt><b>tracks_count()</b></dt> 
<dd>returns the number of tracks in the object.</dd> 
<dt><b>iterate_waypoints()</b></dt> 
 
<dt><b>iterate_trackpoints()</b></dt> 
 
<dt><b>iterate_routepoints()</b></dt> 
<dd>Get an iterator for all of the waypoints, trackpoints, or routepoints in a &quot;Geo::Gpx&quot; instance, as per the iterator chosen.</dd> 
<dt><b>iterate_points()</b></dt> 
<dd>Get an iterator for all of the points in a &quot;Geo::Gpx&quot; instance, including waypoints, trackpoints, and routepoints.  <pre>    my $iter = $gpx-&gt;iterate_points();
    while ( my $pt = $iter-&gt;() ) {
        print &quot;Point: &quot;, join( ', ', $pt-&gt;{lat}, $pt-&gt;{lon} ), &quot;\n&quot;;
    }
    </pre> </dd> 
<dt>bounds( $iterator )</dt> 
<dd>Compute the bounding box of all the points in a &quot;Geo::Gpx&quot; returning the result as a hash reference.  <pre>  my $gpx = Geo::Gpx-&gt;new( xml =&gt; $some_xml );
  my $bounds = $gpx-&gt;bounds();
    </pre> <p>returns a structure like this:</p>  <pre>  $bounds = {
    minlat =&gt; 57.120939,
    minlon =&gt; -2.9839832,
    maxlat =&gt; 57.781729,
    maxlon =&gt; -1.230902
  };
    </pre> <p>$iterator defaults to &quot;$self-&gt;iterate_points&quot; if not specified.</p> </dd> 
<dt>xml( key/values )</dt> 
<dd>Generate and return an XML string representation of the instance. <p><i>key/values</i> are (all optional):</p> <p> <br/> &quot;version&quot;: specifies the GPX XML version scheme to use (defaults to 1.0). <br/> &quot;unsafe_chars&quot;: the set of characters to be considered unsafe for the XML mark-up and encoded as an entity.</p> <p>If &quot;version&quot; is omitted, it defaults to the value of the &quot;version&quot; attribute. Parsing a GPX document sets the version. If the &quot;version&quot; attribute is unset defaults to 1.0.</p> <p>&quot;unsafe_chars&quot; can be provided to specify which characters to consider unsafe in generating the XML mark-up. This field is then passed through to HTML::Entities function calls whose documentation describes that this field is &quot;specified using the regular expression character class syntax (what you find within brackets in regular expressions)&quot;.</p> <p>As of version <i>1.11</i> of &quot;Geo::Gpx&quot;, the default set of characters are the '&lt;', '&amp;', '&gt;', '&quot;' characters. To revert to the pre-version <i>1.11</i> default, which is equivalent to that in &lt;&quot;HTML::Entities&quot;, explicitly specify &quot;unsafe_chars =&gt; undef&quot;. This will encode as the latter module describes the &quot;control chars, high-bit chars, and the '&lt;', '&amp;', '&gt;', &quot;'&quot;, '&quot;' characters&quot;.</p> </dd> 
<dt>TO_JSON</dt> 
<dd>For compatibility with JSON modules. Convert this object to a hash with keys that correspond to the above methods. Generated ala:  <pre>    my %json = map { $_ =&gt; $self-&gt;$_ }
        qw( name desc author keywords copyright
            time link waypoints tracks routes version );
    $json{bounds} = $self-&gt;bounds( $iter );
    </pre> <p>With one difference: the keys will only be set if they are defined.</p> </dd> 
<dt>save( filename =&gt; $fname, key/values )</dt> 
<dd>Saves the &quot;Geo::Gpx&quot; instance as a file. <p>The filename field is optional unless the instance was created without a filename (i.e with an XML string or a filehandle) and set_filename() has not been called yet. If the filename is a relative path, the file will be saved in the instance's working directory (not the caller's, &quot;Cwd&quot;).</p> <p><i>key/values</i> are (all optional):</p> <p> <br/> &quot;force&quot;: overwrites existing files if true, otherwise it won't. <br/> &quot;extensions&quot;: save &quot;&lt;extensions&gt;…&lt;/extension&gt;&quot; tags if true (defaults to false). <br/> &quot;meta_time&quot;: save the &quot;&lt;time&gt;…&lt;/time&gt;&quot; tag in the file's meta information tags if true (defaults to false). Some applications like MapSource return an error if this tags is present. (All other time tags elsewhere are kept.) <br/> &quot;unsafe_chars&quot;: see the documentation for xml() above.</p> </dd> 
<dt>set_filename( $filename )</dt> 
<dd>Sets/gets the filename. Returns the name of the file with the complete path.</dd> 
<dt>set_wd( $folder )</dt> 
<dd>Sets/gets the working directory for any eventual saving of the *.gpx file and checks the validity of that path. It can be set as a relative path (i.e. relative to the actual Cwd) or as an absolute path, but is always returned as a full path. <p>This working directory is always defined. The previous one is also stored in memory, such that set_wd('-') switches back and forth between two directories. The module never actually &quot;chdir&quot;'s, it just keeps track of where the user wishes to save files.</p> </dd>
</dl> <h3>Accessors</h3>
<dl> 
<dt>name( $str )</dt> 
 
<dt>desc( $str )</dt> 
 
<dt>copyright( $str )</dt> 
 
<dt>keywords( $aref )</dt> 
<dd>Accessors to get or set the &quot;name&quot;, &quot;desc&quot;, &quot;copyright&quot;, or &quot;keywords&quot; fields of the &quot;Geo::Gpx&quot; instance.</dd> 
<dt>author( $href )</dt> 
<dd>The author information is stored in a hash that reflects the structure of a GPX 1.1 document. To set it, supply a hash reference as (&quot;link&quot; and &quot;email&quot; are optional): <br/> { <br/> link =&gt; { text =&gt; 'Hexten', href =&gt; 'http://hexten.net/' }, <br/> email =&gt; { domain =&gt; 'hexten.net', id =&gt; 'andy' }, <br/> name =&gt; 'Andy Armstrong' <br/> },</dd> 
<dt>link( $href )</dt> 
<dd>The link is stored similarly to the author information, it can be set by supplying a hash reference as: <br/> { link =&gt; { text =&gt; 'Hexten', href =&gt; 'http://hexten.net/' } }</dd> 
<dt>time( $epoch )</dt> 
<dd>Accessor for the &lt;time&gt; element of a GPX. The time is converted to a Unix epoch time when a GPX document is parsed, therefore only epoch time is supported for setting.</dd> 
<dt><b>version()</b></dt> 
<dd>Returns the schema version of a GPX document. Versions 1.0 and 1.1 are supported.</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>DateTime, DateTime::Format::ISO8601, Geo::Coordinates::Transform, HTML::Entities, Math::Trig, Scalar::Util, XML::Descent</p>
<p>The waypoints_clip() method is only supported on unix-based systems that have the &quot;xclip&quot; utility installed.</p> <h2>SEE ALSO</h2>
<p>JSON</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Prior to version 1.11, xml() and save() encoded &quot;unsafe characters&quot; as per the default in HTML::Entities which resulted in erroneous codes for some multi-byte unicode characters. The current default is to only encode a short list of characters -- see xml() above. This change is motivated by the now prevalent use of unicode as the default encoding in many applications that read XML markup and *.gpx files.</p>
<p>Please report any bugs or feature requests on the github project page. Alternatively, you may submit them to &quot;bug-geo-gpx@rt.cpan.org&quot; or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Originally by Rich Bowen &quot;&lt;rbowen@rcbowen.com&gt;&quot; and Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;.</p>
<p>This version by Patrick Joly &quot;&lt;patjol@cpan.org&gt;&quot;.</p>
<p>Please visit the project page at: &lt;https://github.com/patjoly/geo-gpx&gt;.</p> <h2>VERSION</h2>
<p>1.11</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2004-2022, Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;, Patrick Joly &quot;patjol@cpan.org&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
