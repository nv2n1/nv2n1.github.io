---
title: "Geo::Coordinates::OSGB::Grid(3)"
name: "geo-coordinates-osgb-grid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-coordinates-osgb-grid/"
description: "Geo::Coordinates::OSGB::Grid – Format and parse British National Grid references"
---

<p>Geo::Coordinates::OSGB::Grid – Format and parse British National Grid references</p> <h2>VERSION</h2>
<p>2.20</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geo::Coordinates::OSGB::Grid qw/parse_grid format_grid/;
  my ($e,$n) = parse_grid('TQ 23451 09893');
  my $gr     = format_grid($e, $n); # "TQ 234 098"</code></pre><h2>DESCRIPTION</h2>
<p>This module provides useful functions for parsing and formatting OSGB grid references. Some detailed background is given in &quot;background.pod&quot; and on the OS web site.</p> <h2>SUBROUTINES AND METHODS</h2> <h3>&quot;format_grid(e, n)&quot;</h3>
<p>Formats an (easting, northing) pair into traditional `full national grid reference' with two letters and two sets of three numbers, like this `SU 387 147'.</p>

<pre>    $gridref = format_grid(438710.908, 114792.248); # SU 387 147
</pre>
<p>If you want the individual components call it in a list context.</p>

<pre>    ($sq, $e, $n) = format_grid(438710.908, 114792.248); # ('SU', 387, 147)
</pre>
<p>Note that rather than being rounded, the easting and northing are <b>truncated</b> to hectometres (as the OS system demands), so the grid reference refers to the lower left corner of the relevant 100m square. The system is described below the legend on all OS Landranger maps.</p>
<p>The format grid routine takes an optional third argument to control the form of grid reference returned. This should be a hash reference with one or more of the keys shown below (with the default values).</p>

<pre>    format_grid(e, n, {form =&gt; 'SS EEE NNN', maps =&gt; 0, series =&gt; 'ABCHJ'})
</pre>
<p><i>Options for </i><i>&quot;format_grid&quot;</i><i></i></p>
<dl> 
<dt>form</dt> 
<dd>Controls the format of the grid reference. With &quot;$e, $n&quot; set as above:  <pre>    Format          produces        Format            produces
    ----------------------------------------------------------------
    'SS'            SU
    'SSEN'          SU31            'SS E N'          SU 3 1
    'SSEENN'        SU3814          'SS EE NN'        SU 38 14
    'SSEEENNN'      SU387147        'SS EEE NNN'      SU 387 147
    'SSEEEENNNN'    SU38711479      'SS EEEE NNNN'    SU 3871 1479
    'SSEEEEENNNNN'  SU3871014792    'SS EEEEE NNNNN'  SU 38710 14792
    </pre> <p>You can't leave out the SS, you can't have N before E, and there must be the same number of Es and Ns.</p> <p>There are two other special formats:</p>  <pre>     form =&gt; 'TRAD' is equivalent to form =&gt; 'SS EEE NNN'
     form =&gt; 'GPS'  is equivalent to form =&gt; 'SS EEEEE NNNNN'
    </pre> <p>In a list context, this option means that the individual components are returned appropriately truncated as shown. So with &quot;SS EEE NNN&quot; you get back &quot;('SU', 387, 147)&quot; and <b>not</b> &quot;('SU', 387.10908, 147.92248)&quot;. The format can be given as upper case or lower case or a mixture. If you want just the local easting and northing without the grid square, get the individual parts in a list context and format them yourself:</p>  <pre>    my $gr = sprintf('Grid ref %2$s %3$s on Sheet %4$s', format_grid_landranger($e, $n))
    # returns: Grid ref 387 147 on Sheet 196
    </pre> </dd> 
<dt>maps</dt> 
<dd>Controls whether to include a list of map sheets after the grid reference. Set it to 1 (or any true value) to include the list, and to 0 (or any false value) to leave it out. The default is &quot;maps =&gt; 0&quot;. <p>In a scalar context you get back a string like this:</p>  <pre>    SU 387 147 on A:196, B:OL22E, C:180
    </pre> <p>In a list context you get back a list like this:</p>  <pre>    ('SU', 387, 147, A:196, B:OL22E, C:180)
    </pre> </dd> 
<dt>series</dt> 
<dd>This option is only used when &quot;maps&quot; is true. It controls which series of maps to include in the list of sheets. Currently the series included are: <p>&quot;A&quot; : OS Landranger 1:50000 maps</p> <p>&quot;B&quot; : OS Explorer 1:25000 maps (some of these are designated as `Outdoor Leisure' maps)</p> <p>&quot;C&quot; : OS Seventh Series One-Inch 1:63360 maps</p> <p>&quot;H&quot; : Harvey British Mountain maps - mainly at 1:40000</p> <p>&quot;J&quot; : Harvey Super Walker maps - mainly at 1:25000</p> <p>so if you only want Explorer maps use: &quot;series =&gt; 'B'&quot;, and if you want only Explorers and Landrangers use: &quot;series =&gt; 'AB'&quot;, and so on.</p> <p>Note that the numbers returned for the Harvey maps have been invented for the purposes of this module. They do not appear on the maps themselves; instead the maps have titles. You can use the numbers returned as an index to the data in Geo::Coordinates::OSGB::Maps to find the appropriate title.</p> </dd>
</dl> <h3>&quot;format_grid_trad(e,n)&quot;</h3>
<p>Equivalent to &quot;format_grid(e,n, { form =&gt; 'trad' })&quot;.</p> <h3>&quot;format_grid_GPS(e,n)&quot;</h3>
<p>Equivalent to &quot;format_grid(e,n, { form =&gt; 'gps' })&quot;.</p> <h3>&quot;format_grid_map(e,n)&quot;</h3>
<p>Equivalent to &quot;format_grid(e,n, { maps =&gt; 1 })&quot;.</p> <h3>&quot;format_grid_landranger(e,n)&quot;</h3>
<p>Equivalent to</p>

<pre>   format_grid(e,n,{ form =&gt; 'ss eee nnn', maps =&gt; 1, series =&gt; 'A' })
</pre>
<p>except that the leading &quot;A:&quot; will be stripped from any sheet names returned, and you get a slightly fancier set of phrases in a scalar context depending on how many map numbers are in the list of sheets.</p> <h3>&quot;parse_grid&quot;</h3>
<p>The &quot;parse_grid&quot; routine extracts an (easting, northing) pair from a string or a list of arguments representing a grid reference. The pair returned are in units of metres from the false origin of the grid, so that you can pass them to &quot;format_grid&quot; or &quot;grid_to_ll&quot;.</p>
<p>The arguments should be in one of the following forms</p>
<ul> <li>A single string representing a grid reference  <pre>  String                        -&gt;  interpreted as
  --------------------------------------------------
  parse_grid(&quot;TA 123 678&quot;)      -&gt;  (512300, 467800)
  parse_grid(&quot;TA 12345 67890&quot;)  -&gt;  (512345, 467890)
    </pre> <p>The spaces are optional in all cases. You can also refer to a 100km square as &quot;TA&quot; which will return &quot;(500000,400000)&quot;, a 10km square as &quot;TA16&quot; which will return &quot;(510000, 460000)&quot;, or to a kilometre square as &quot;TA1267&quot; which gives &quot;(512000, 467000)&quot;. For completeness you can also use &quot;TA 1234 6789&quot; to refer to a decametre square &quot;(512340, 467890)&quot; but you might struggle to find a use for that one.</p> </li> <li>A list representing a grid reference  <pre>  List                             -&gt;  interpreted as
  -----------------------------------------------------
  parse_grid('TA', 0, 0)           -&gt;  (500000, 400000)
  parse_grid('TA', 123, 678)       -&gt;  (512300, 467800)
  parse_grid('TA', 12345, 67890)   -&gt;  (512345, 467890)
  parse_grid('TA', '123 678')      -&gt;  (512300, 467800)
  parse_grid('TA', '12345 67890')  -&gt;  (512345, 467890)
    </pre> <p>If you are processing grid references from some external data source beware that if you use a list with bare numbers you may lose any leading zeros for grid references close to the SW corner of a grid square. This can lead to some ambiguity. Either make the numbers into strings to preserve the leading digits or supply a hash of options as a fourth argument with the `figs' option to define how many figures are supposed to be in each easting and northing. Like this:</p>  <pre>  List                                     -&gt;  interpreted as
  -------------------------------------------------------------
  parse_grid('TA', 123, 8)                 -&gt;  (512300, 400800)
  parse_grid('TA', 123, 8, { figs =&gt; 5 })  -&gt;  (500123, 400008)
    </pre> <p>The default setting of figs is 3, which assumes you are using hectometres as in a traditional grid reference.</p> </li> <li>A string or list representing a map sheet and a grid reference on that sheet  <pre>     Map input                      -&gt;  interpreted as
     ----------------------------------------------------
     parse_grid('A:164/352194')     -&gt;  (435200, 219400)
     parse_grid('B:OL43E/914701')   -&gt;  (391400, 570100)
     parse_grid('B:OL43E 914 701')  -&gt;  (391400, 570100)
     parse_grid('B:OL43E','914701') -&gt;  (391400, 570100)
     parse_grid('B:OL43E',914,701)  -&gt;  (391400, 570100)
    </pre> <p>Again spaces are optional, but you need some non-digit between the map identifier and the grid reference. There are also some constraints: the map identifier must be one defined in Geo::Coordinates::OSGB::Maps; and the following grid reference must actually be on the given sheet. Note also that you need to supply a specific sheet for a map that has more than one. The given example would fail if the map was given as `B:OL43', since that map has two sheets: `B:OL43E' and `B:OL43W'.</p> <p>If you give the identifier as just a number, it's assumed that you wanted a Landranger map;</p>  <pre>     parse_grid('176/224711')  -&gt;  (522400, 171100)
     parse_grid(164,513,62)    -&gt;  (451300, 206200)
    </pre> <p>&quot;parse_grid&quot; will croak of you pass it a sheet identifier that is not defined in Geo::Coordinates::OSGB::Maps. It will also croak if the supplied easting and northing are not actually on the sheet.</p> <p>If you just want the corner of a particular map, just pass the sheet name:</p>  <pre>     parse_grid('A:82')        -&gt; (195000, 530000)
     parse_grid(161)           -&gt; (309000, 205000)
    </pre> <p>Again, it's assumed that you want a Landranger map. The grid reference returned is the SW corner of the particular sheet. This is usually obvious, but less so for some of the oddly shaped 1:25000 sheets, or Harvey's maps. What you actually get is the first point defined in the maps polygon, as defined in Maps. If in doubt you should work directly with the data in Geo::Coordinates::OSGB::Maps.</p> </li>
</ul> <h3>&quot;parse_trad_grid(grid_ref)&quot;</h3>
<p>This is included only for backward compatibility. It is now just a synonym for &quot;parse_grid&quot;.</p> <h3>&quot;parse_GPS_grid(grid_ref)&quot;</h3>
<p>This is included only for backward compatibility. It is now just a synonym for &quot;parse_grid&quot;.</p> <h3>&quot;parse_landranger_grid(sheet, e, n)&quot;</h3>
<p>This is included only for backward compatibility. It is now just a synonym for &quot;parse_grid&quot;.</p> <h3>&quot;parse_map_grid(sheet, e, n)&quot;</h3>
<p>This is included only for backward compatibility. It is now just a synonym for &quot;parse_grid&quot;.</p> <h3>&quot;random_grid([sheet1, sheet2, ...])&quot;</h3>
<p>Takes an optional list of map sheet identifiers, and returns a random easting and northing for some place covered by one of the maps. There's no guarantee that the point will not be in the sea, but it will be within the bounding box of one of the maps.</p>
<ul> <li>If you omit the list of sheets, then one of map sheets defined in Geo::Coordinates::OSGB::Maps will be picked at random.</li> <li>As a convenience whole numbers in the range 1..204 will be interpreted as Landranger sheets, as if you had written &quot;A:1&quot;, &quot;A:2&quot;, etc.</li> <li>Any sheet identifiers in the list that are not defined in Geo::Coordinates::OSGB::Maps will be (silently) ignored.</li> <li>The easting and northing are returned as meters from the grid origin, so that they are suitable for input to the &quot;format_grid&quot; routines.</li>
</ul> <h2>EXAMPLES</h2>
<pre>  use Geo::Coordinates::OSGB::Grid
     qw/parse_grid
        format_grid
        format_grid_landranger/;
  # Get full coordinates in metres from GR
  my ($e,$n) = parse_grid('TQ 23451 09893');
  # Reading and writing grid references
  # Format full easting and northing into traditional formats
  my $gr1 = format_grid($e, $n);                              # &quot;TQ 234 098&quot;
  my $gr2 = format_grid($e, $n, { form =&gt; 'SSEEENNN' } );     # &quot;TQ234098&quot;
  my $gr3 = format_grid($e, $n, { form =&gt; 'SSEEEEENNNNN'} );  # &quot;TQ 23451 09893&quot;
  my $gr4 = format_grid($e, $n, { form =&gt; 'gps'} );           # &quot;TQ 23451 09893&quot;
  my $gr5 = format_grid_landranger($e, $n);# &quot;TQ 234 098 on Landranger sheet 198&quot;
  # or call in list context to get the individual parts
  my ($sq, $ee, $nn) = format_grid($e, $n); # ('TQ', 234, 98)
  # parse routines to convert from these formats to full e,n
  ($e,$n) = parse_grid('TQ 234 098');
  ($e,$n) = parse_grid('TQ234098'); # spaces optional
  ($e,$n) = parse_grid('TQ',234,98); # or even as a list
  ($e,$n) = parse_grid('TQ 23451 09893'); # as above..
  # You can also get grid refs from individual maps.
  # Sheet between 1..204; gre &amp; grn must be 3 or 5 digits long
  ($e,$n) = parse_grid(176,123,994);
  # put leading zeros in quotes
  ($e,$n) = parse_grid(196,636,'024');
</pre>
<p>For more examples of parsing and formatting look at the test files.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>The useful area of these routines is confined to the British Isles, not including Ireland or the Channel Islands. But very little range checking is done, so you can generate pseudo grid references for points that are some way outside this useful area. For example we have St Peter Port in Guernsey at &quot;XD 611 506&quot; and Rockall at &quot;MC 035 165&quot;. The working area runs from square &quot;AA&quot; in the far north west to &quot;ZZ&quot; in the far south east. In WGS84 terms the corners run from 64.75N 32.33W (Iceland) to 65.8N 22.65E (Norway) to 44.5N 11.8E (Venice) to 44N 19.5W (the Western Approaches). This is something of a geodesy toy rather than a useful function.</p> <h2>DIAGNOSTICS</h2> <h3>Messages from &quot;format_grid&quot;</h3>
<p>In case of error &quot;format_grid&quot; will die with a message. Possible messages are:</p>
<ul> <li>Format ... was not recognized <p>The format code you supplied with &quot;{ form =&gt; ... }&quot; did not match any of the expected patterns.</p> </li> <li>Too far off the grid: ... <p>The (easting, northing) pair you supplied are too far away from the OS grid to be formatted with a valid grid square letter combination.</p> </li>
</ul> <h3>Messages from &quot;parse_grid&quot;</h3>
<p>In case of error &quot;parse_grid&quot; will die with one of the following messages:</p>
<ul> <li>No easting or northing found <p>This means you passed something more than a 2-letter grid square but there were no numbers found in the latter part of the string.</p> </li> <li>Easting and northing have different lengths in ... <p>The easting and northing you supply must have same length to avoid ambiguity.</p> </li> <li>Too many digits in ... <p>You have supplied more than 10 digits.</p> </li> <li>Grid reference .... is not on sheet ... <p>You can get this if you pass a map sheet identifier and a short grid ref, but the grid ref is not actually on that particular sheet.</p> </li> <li>Failed to parse a grid reference from ... <p>This is the catch all message issued if none of the patterns matches your input.</p> </li>
</ul>
<p>If you get an unexpected result from any of these subroutines, please generate a test case to reproduce your result and get in touch to ask me about it.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>There is no configuration required either of these modules or your environment. It should work on any recent version of Perl better than 5.10, on any platform.</p> <h2>DEPENDENCIES</h2>
<p>Perl 5.10 or better.</p> <h2>INCOMPATIBILITIES</h2>
<p>None known.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2002-2017 Toby Thurston</p>
<p>OSTN02 transformation data included in this module is freely available from the Ordnance Survey but remains Crown Copyright (C) 2002</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>AUTHOR</h2>
<p>Toby Thurston -- 30 Jul 2017</p>
<p>toby@cpan.org</p> <h2>SEE ALSO</h2>
<p>See Geo::Coordinates::OSGB.</p>
