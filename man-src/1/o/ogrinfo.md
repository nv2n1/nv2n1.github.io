---

title: "ogrinfo(1)"
name: "ogrinfo"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ogrinfo/"
description: "ogrinfo – Lists information about an OGR-supported data source."
---

<p>ogrinfo – Lists information about an OGR-supported data source.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: ogrinfo [--help] [--long-usage] [--help-general]
               [-json] [-ro] [-update] [--quiet] [-fid &lt;FID&gt;]
               [-spat &lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;] [-geomfield &lt;field&gt;]
               [-where &lt;restricted_where&gt;]
               [[-sql &lt;statement|@filename&gt;]|[-rl]]
               [-dialect &lt;dialect&gt;] [-al]
               [[-summary]|[-features]]
               [-limit &lt;nb_features&gt;] [-fields YES|NO]
               [-geom YES|NO|SUMMARY|WKT|ISO_WKT] [-oo &lt;NAME=VALUE&gt;]... [-nomd]
               [-listmdd] [-mdd &lt;domain&gt;]... [-nocount] [-noextent] [-extent3D]
               [-nogeomtype] [-wkt_format WKT1|WKT2|WKT2_2015|WKT2_2019]
               [-fielddomain &lt;name&gt;] [-if &lt;format&gt;]...
               filename [&lt;layer_name&gt;]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ogrinfo</b> program lists various information about an OGR-supported data source to stdout (the terminal). By executing SQL statements it is also possible to edit data.</p>
<p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal vector info</i>.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-if &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>Added in version 3.2.</p>  </dd>
</dl><dl> 
<dt><b>-json</b></dt> 
<dd>Display the output in json format, conforming to the ogrinfo_output.schema.json <i>ogrinfo_output.schema.json</i> schema. <p>Added in version 3.7.</p>  </dd>
</dl><dl> 
<dt><b>-ro</b></dt> 
<dd>Open the data source in read-only mode.</dd>
</dl><dl> 
<dt><b>-al</b></dt> 
<dd>List all layers (used instead of having to give layer names as arguments). In the default text output, this also enables listing all features, which can be disabled with <i>-so</i>. In JSON output, -al is implicit, but listing of features must be explicitly enabled with <i>-features</i>.</dd>
</dl><dl> 
<dt><b>-rl</b></dt> 
<dd>Enable random layer reading mode, i.e. iterate over features in the order they are found in the dataset, and not layer per layer. This can be significantly faster for some formats (for example OSM, GMLAS). -rl cannot be used with -sql.</dd>
</dl><dl> 
<dt><b>-so</b></dt> 
<dd>Summary Only: suppress listing of individual features and show only summary information like projection, schema, feature count and extents. In JSON output, -so is implicit and listing of features can be enabled with <i>-features</i>.</dd>
</dl><dl> 
<dt><b>-features</b></dt> 
<dd>Enable listing of features. This has the opposite effect of <i>-so</i>. <p>This option should be used with caution if using the library function <i>GDALVectorInfo()</i> and/or <i>-json</i>, as the whole output of ogrinfo will be built in memory. Consequently, when used on a large collection of features, RAM may be exhausted.</p> <p>Added in version 3.7.</p>  </dd>
</dl><dl> 
<dt><b>-limit &lt;nb_features&gt;</b></dt> 
<dd>Added in version 3.9.  <p>Limit the number of features per layer.</p> </dd>
</dl><dl> 
<dt><b>-q</b></dt> 
<dd>Quiet verbose reporting of various information, including coordinate system, layer schema, extents, and feature count.</dd>
</dl><dl> 
<dt><b>-where &lt;restricted_where&gt;</b></dt> 
<dd>An attribute query in a restricted form of the queries used in the SQL <i>WHERE</i> statement. Only features matching the attribute query will be reported. The <b>@&lt;filename&gt;</b> syntax can be used to indicate that the content is in the pointed filename. <p>Example of <b>-where</b> and quoting:</p> </dd>
</dl> 
<pre>-where &quot;\&quot;Corner Point Identifier\&quot; LIKE '%__00_00'&quot;
</pre>
<p>Note: -dialect is ignored with -where. Use -sql instead of -where if you want to use -dialect.</p><dl> 
<dt><b>-sql &lt;statement&gt;|@&lt;filename&gt;</b></dt> 
<dd>Execute the indicated SQL statement and return the result. The <b>@&lt;filename&gt;</b> syntax can be used to indicate that the content is in the pointed filename (e.g <b>@my_select.txt</b> where my_select.txt is a file in the current directory). Data can also be edited with SQL INSERT, UPDATE, DELETE, DROP TABLE, ALTER TABLE etc. Editing capabilities depend on the selected dialect with <i>-dialect</i>.</dd>
</dl><dl> 
<dt><b>-dialect &lt;dialect&gt;</b></dt> 
<dd>SQL dialect. In some cases can be used to use (unoptimized) <i>OGR SQL dialect</i> instead of the native SQL of an RDBMS by passing the <b>OGRSQL</b> dialect value. The <i>SQL SQLite dialect</i> can be selected with the <b>SQLITE</b> and <b>INDIRECT_SQLITE</b> dialect values, and this can be used with any datasource. Note: -dialect is ignored with -where. Use -sql instead of -where if you want to use -dialect.</dd>
</dl><dl> 
<dt><b>-spat &lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;</b></dt> 
<dd>The area of interest. Only features within the rectangle will be reported.</dd>
</dl><dl> 
<dt><b>-geomfield &lt;field&gt;</b></dt> 
<dd>Name of the geometry field on which the spatial filter operates.</dd>
</dl><dl> 
<dt><b>-fid &lt;fid&gt;</b></dt> 
<dd>If provided, only the feature with this feature id will be reported. Operates exclusive of the spatial or attribute queries. Note: if you want to select several features based on their feature id, you can also use the fact the 'fid' is a special field recognized by OGR SQL. So, <i>-where &quot;fid in (1,3,5)&quot;</i> would select features 1, 3 and 5.</dd>
</dl><dl> 
<dt><b>-fields=YES|NO</b></dt> 
<dd>If set to <b>NO</b>, the feature dump will not display field values. Default value is <b>YES</b>.</dd>
</dl><dl> 
<dt><b>-fielddomain &lt;domain_name&gt;</b></dt> 
<dd>Added in version 3.3.  <p>Display details about a field domain.</p> </dd>
</dl><dl> 
<dt><b>-geom=YES|NO|SUMMARY|WKT|ISO_WKT</b></dt> 
<dd>If set to <b>NO</b>, the feature dump will not display the geometry. If set to <b>SUMMARY</b>, only a summary of the geometry will be displayed. If set to <b>YES</b> or <b>ISO_WKT</b>, the geometry will be reported in full OGC WKT format. If set to <b>WKT</b> the geometry will be reported in legacy <b>WKT</b>. Default value is <b>YES</b>.</dd>
</dl><dl> 
<dt><b>-oo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>If a driver supports the <b>OGR_SCHEMA</b> open option, it can be used to partially or completely override the auto-detected schema (i.e. which fields are read, with which types, subtypes, length, precision etc.) of the dataset.</p> <p>The value of this option is a JSON string or a path to a JSON file that complies with the <i>OGR_SCHEMA open option schema definition</i></p> </dd>
</dl><dl> 
<dt><b>-nomd</b></dt> 
<dd>Suppress metadata printing. Some datasets may contain a lot of metadata strings.</dd>
</dl><dl> 
<dt><b>-listmdd</b></dt> 
<dd>List all metadata domains available for the dataset.</dd>
</dl><dl> 
<dt><b>-mdd &lt;domain&gt;</b></dt> 
<dd>Report metadata for the specified domain. <b>all</b> can be used to report metadata in all domains.</dd>
</dl><dl> 
<dt><b>-nocount</b></dt> 
<dd>Suppress feature count printing.</dd>
</dl><dl> 
<dt><b>-noextent</b></dt> 
<dd>Suppress spatial extent printing.</dd>
</dl><dl> 
<dt><b>-extent3D</b></dt> 
<dd>Added in version 3.9.  <p>Request a 3D extent to be reported (the default is 2D only). Note that this operation might be slower than requesting the 2D extent, depending on format and driver capabilities.</p> </dd>
</dl><dl> 
<dt><b>-nogeomtype</b></dt> 
<dd>Suppress layer geometry type printing. <p>Added in version 3.1.</p>  </dd>
</dl><dl> 
<dt><b>--formats</b></dt> 
<dd>List all vector formats supported by this GDAL build (read-only and read-write) and exit. The format support is indicated as follows:</dd>
</dl> <ul> <li><b>ro</b> is read-only driver</li> <li><b>rw</b> is read or write (i.e. supports <i>GDALDriver::CreateCopy()</i>)</li> <li><b>rw+</b> is read, write and update (i.e. supports <i>GDALDriver::Create()</i>)</li> <li>A <b>v</b> is appended for formats supporting virtual IO (<b>/vsimem</b>, <b>/vsigzip</b>, <b>/vsizip</b>, etc).</li> <li>A <b>s</b> is appended for formats supporting subdatasets.</li>
</ul>
<p>The order in which drivers are listed is the one in which they are registered, which determines the order in which they are successively probed when opening a dataset. Most of the time, this order does not matter, but in some situations, several drivers may recognize the same file. The <b>-if</b> option of some utilities can be specified to restrict opening the dataset with a subset of drivers (generally one). Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. Alternatively, the <i>GDAL_SKIP</i> configuration option can also be used to exclude one or several drivers.</p><dl> 
<dt><b>-wkt_format &lt;format&gt;</b></dt> 
<dd>The WKT format used to display the SRS. Currently supported values for the <b>format</b> are: <p><b>WKT1</b></p> <p><b>WKT2</b> (latest WKT version, currently <i>WKT2_2018</i>)</p> <p><b>WKT2_2015</b></p> <p><b>WKT2_2018</b></p> <p>Added in version 3.0.0.</p>  </dd>
</dl><dl> 
<dt><b>&lt;datasource_name&gt;</b></dt> 
<dd>The data source to open. May be a filename, directory or other virtual name. See the OGR Vector Formats list for supported datasources.</dd>
</dl><dl> 
<dt><b>&lt;layer&gt;</b></dt> 
<dd>One or more layer names may be reported. If no layer names are passed then ogrinfo will report a list of available layers (and their layer wide geometry type). If layer name(s) are given then their extents, coordinate system, feature count, geometry type, schema and all features matching query parameters will be reported to the terminal. If no query parameters are provided, all features are reported.</dd>
</dl><p>Geometries are reported in OGC WKT format.</p> <h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>C API</h2>
<p>This utility is also callable from C with <i>GDALVectorInfo()</i>.</p>
<p>Added in version 3.7.</p>
 <h2>EXAMPLES</h2> <h3>Example 1: Reporting the names of the layers in a NTF file</h3> 
<pre>$ ogrinfo wrk/SHETLAND_ISLANDS.NTF
INFO: Open of `wrk/SHETLAND_ISLANDS.NTF'
using driver `UK .NTF' successful.
1: BL2000_LINK (Line String)
2: BL2000_POLY (None)
3: BL2000_COLLECTIONS (None)
4: FEATURE_CLASSES (None)
</pre>
<h3>Example 2: Retrieving a summary (-so) of a layer without showing details about every feature</h3> 
<pre>$ ogrinfo \
  -so \
  natural_earth_vector.gpkg \
  ne_10m_admin_0_antarctic_claim_limit_lines
INFO: Open of `natural_earth_vector.gpkg'
     using driver `GPKG' successful.
Layer name: ne_10m_admin_0_antarctic_claim_limit_lines
Geometry: Line String
Feature Count: 23
Extent: (-150.000000, -90.000000) - (160.100000, -60.000000)
Layer SRS WKT:
GEOGCS[&quot;WGS 84&quot;,
    DATUM[&quot;WGS_1984&quot;,
        SPHEROID[&quot;WGS 84&quot;,6378137,298.257223563,
            AUTHORITY[&quot;EPSG&quot;,&quot;7030&quot;]],
        AUTHORITY[&quot;EPSG&quot;,&quot;6326&quot;]],
    PRIMEM[&quot;Greenwich&quot;,0,
        AUTHORITY[&quot;EPSG&quot;,&quot;8901&quot;]],
    UNIT[&quot;degree&quot;,0.0174532925199433,
        AUTHORITY[&quot;EPSG&quot;,&quot;9122&quot;]],
    AUTHORITY[&quot;EPSG&quot;,&quot;4326&quot;]]
FID Column = fid
Geometry Column = geom
type: String (15.0)
scalerank: Integer (0.0)
featurecla: String (50.0)
</pre>
<h3>Example 3: Retrieving information on a file in JSON format without showing details about every feature</h3> 
<pre>ogrinfo -json poly.shp
</pre>

<pre>{
  &quot;description&quot;:&quot;autotest/ogr/data/poly.shp&quot;,
  &quot;driverShortName&quot;:&quot;ESRI Shapefile&quot;,
  &quot;driverLongName&quot;:&quot;ESRI Shapefile&quot;,
  &quot;layers&quot;:[
    {
      &quot;name&quot;:&quot;poly&quot;,
      &quot;metadata&quot;:{
        &quot;&quot;:{
          &quot;DBF_DATE_LAST_UPDATE&quot;:&quot;2018-08-02&quot;
        },
        &quot;SHAPEFILE&quot;:{
          &quot;SOURCE_ENCODING&quot;:&quot;&quot;
        }
      },
      &quot;geometryFields&quot;:[
        {
          &quot;name&quot;:&quot;&quot;,
          &quot;type&quot;:&quot;Polygon&quot;,
          &quot;nullable&quot;:true,
          &quot;extent&quot;:[
            478315.53125,
            4762880.5,
            481645.3125,
            4765610.5
          ],
          &quot;coordinateSystem&quot;:{
            &quot;wkt&quot;:&quot;PROJCRS[\&quot;OSGB36 / British National Grid\&quot;,BASEGEOGCRS[\&quot;OSGB36\&quot;,DATUM...&quot;,
            &quot;projjson&quot;:{
              &quot;$schema&quot;:&quot;https://proj.org/schemas/v0.6/projjson.schema.json&quot;,
              &quot;type&quot;:&quot;ProjectedCRS&quot;,
              &quot;name&quot;:&quot;OSGB36 / British National Grid&quot;,
              &quot;base_crs&quot;:{
                &quot;name&quot;:&quot;OSGB36&quot;,
                &quot;datum&quot;:{
                  &quot;type&quot;:&quot;GeodeticReferenceFrame&quot;,
                  &quot;name&quot;:&quot;Ordnance Survey of Great Britain 1936&quot;,
                  &quot;ellipsoid&quot;:{
                    &quot;name&quot;:&quot;Airy 1830&quot;,
                    &quot;semi_major_axis&quot;:6377563.396,
                    &quot;inverse_flattening&quot;:299.3249646
                  }
                },
                &quot;coordinate_system&quot;:{
                  &quot;subtype&quot;:&quot;ellipsoidal&quot;,
                  &quot;axis&quot;:[
                    {
                      &quot;name&quot;:&quot;Geodetic latitude&quot;,
                      &quot;abbreviation&quot;:&quot;Lat&quot;,
                      &quot;direction&quot;:&quot;north&quot;,
                      &quot;unit&quot;:&quot;degree&quot;
                    },
                    {
                      &quot;name&quot;:&quot;Geodetic longitude&quot;,
                      &quot;abbreviation&quot;:&quot;Lon&quot;,
                      &quot;direction&quot;:&quot;east&quot;,
                      &quot;unit&quot;:&quot;degree&quot;
                    }
                  ]
                },
                &quot;id&quot;:{
                  &quot;authority&quot;:&quot;EPSG&quot;,
                  &quot;code&quot;:4277
                }
              },
              &quot;conversion&quot;:{
                &quot;name&quot;:&quot;British National Grid&quot;,
                &quot;method&quot;:{
                  &quot;name&quot;:&quot;Transverse Mercator&quot;,
                  &quot;id&quot;:{
                    &quot;authority&quot;:&quot;EPSG&quot;,
                    &quot;code&quot;:9807
                  }
                },
                &quot;parameters&quot;:[
                  {
                    &quot;name&quot;:&quot;Latitude of natural origin&quot;,
                    &quot;value&quot;:49,
                    &quot;unit&quot;:&quot;degree&quot;,
                    &quot;id&quot;:{
                      &quot;authority&quot;:&quot;EPSG&quot;,
                      &quot;code&quot;:8801
                    }
                  },
                  {
                    &quot;name&quot;:&quot;Longitude of natural origin&quot;,
                    &quot;value&quot;:-2,
                    &quot;unit&quot;:&quot;degree&quot;,
                    &quot;id&quot;:{
                      &quot;authority&quot;:&quot;EPSG&quot;,
                      &quot;code&quot;:8802
                    }
                  },
                  {
                    &quot;name&quot;:&quot;Scale factor at natural origin&quot;,
                    &quot;value&quot;:0.9996012717,
                    &quot;unit&quot;:&quot;unity&quot;,
                    &quot;id&quot;:{
                      &quot;authority&quot;:&quot;EPSG&quot;,
                      &quot;code&quot;:8805
                    }
                  },
                  {
                    &quot;name&quot;:&quot;False easting&quot;,
                    &quot;value&quot;:400000,
                    &quot;unit&quot;:&quot;metre&quot;,
                    &quot;id&quot;:{
                      &quot;authority&quot;:&quot;EPSG&quot;,
                      &quot;code&quot;:8806
                    }
                  },
                  {
                    &quot;name&quot;:&quot;False northing&quot;,
                    &quot;value&quot;:-100000,
                    &quot;unit&quot;:&quot;metre&quot;,
                    &quot;id&quot;:{
                      &quot;authority&quot;:&quot;EPSG&quot;,
                      &quot;code&quot;:8807
                    }
                  }
                ]
              },
              &quot;coordinate_system&quot;:{
                &quot;subtype&quot;:&quot;Cartesian&quot;,
                &quot;axis&quot;:[
                  {
                    &quot;name&quot;:&quot;Easting&quot;,
                    &quot;abbreviation&quot;:&quot;E&quot;,
                    &quot;direction&quot;:&quot;east&quot;,
                    &quot;unit&quot;:&quot;metre&quot;
                  },
                  {
                    &quot;name&quot;:&quot;Northing&quot;,
                    &quot;abbreviation&quot;:&quot;N&quot;,
                    &quot;direction&quot;:&quot;north&quot;,
                    &quot;unit&quot;:&quot;metre&quot;
                  }
                ]
              },
              &quot;scope&quot;:&quot;Engineering survey, topographic mapping.&quot;,
              &quot;area&quot;:&quot;United Kingdom (UK) - offshore to boundary of UKCS within 49°45...&quot;,
              &quot;bbox&quot;:{
                &quot;south_latitude&quot;:49.75,
                &quot;west_longitude&quot;:-9,
                &quot;north_latitude&quot;:61.01,
                &quot;east_longitude&quot;:2.01
              },
              &quot;id&quot;:{
                &quot;authority&quot;:&quot;EPSG&quot;,
                &quot;code&quot;:27700
              }
            },
            &quot;dataAxisToSRSAxisMapping&quot;:[
              1,
              2
            ]
          }
        }
      ],
      &quot;featureCount&quot;:10,
      &quot;fields&quot;:[
        {
          &quot;name&quot;:&quot;AREA&quot;,
          &quot;type&quot;:&quot;Real&quot;,
          &quot;width&quot;:12,
          &quot;precision&quot;:3,
          &quot;nullable&quot;:true,
          &quot;uniqueConstraint&quot;:false
        },
        {
          &quot;name&quot;:&quot;EAS_ID&quot;,
          &quot;type&quot;:&quot;Integer64&quot;,
          &quot;width&quot;:11,
          &quot;nullable&quot;:true,
          &quot;uniqueConstraint&quot;:false
        },
        {
          &quot;name&quot;:&quot;PRFEDEA&quot;,
          &quot;type&quot;:&quot;String&quot;,
          &quot;width&quot;:16,
          &quot;nullable&quot;:true,
          &quot;uniqueConstraint&quot;:false
        }
      ]
    }
  ],
  &quot;metadata&quot;:{
  },
  &quot;domains&quot;:{
  },
  &quot;relationships&quot;:{
  }
}
</pre>
<h3>Example 4: Using -q and an attribute query to restrict the output to certain features in a layer</h3> 
<pre>$ ogrinfo -q -ro \
    -where 'GLOBAL_LINK_ID=185878' \
    wrk/SHETLAND_ISLANDS.NTF BL2000_LINK
Layer name: BL2000_LINK
OGRFeature(BL2000_LINK):2
  LINE_ID (Integer) = 2
  GEOM_ID (Integer) = 2
  FEAT_CODE (String) = (null)
  GLOBAL_LINK_ID (Integer) = 185878
  TILE_REF (String) = SHETLAND I
  LINESTRING (419832.100 1069046.300,419820.100 1069043.800,...
</pre>
<h3>Example 5: Updating a value of an attribute in a shapefile with SQL by using the SQLite dialect</h3> 
<pre>ogrinfo test.shp -dialect sqlite -sql &quot;update test set attr='bar' where attr='foo'&quot;
</pre>
<h3>Example 6: Adding a column to an input file</h3> 
<pre>ogrinfo input.shp -sql &quot;ALTER TABLE input ADD fieldX float&quot;
</pre>
<h3>Example 7: Performing a SQL query without an input file</h3>
<p>Sometimes there is no input file involved in a calculation. In such cases one may use the <b>:memory:</b> input file which is a in-memory empty SQLite file (and the SQLite SQL dialect will be implicitly used).</p> 
<pre>ogrinfo :memory: -sql &quot;SELECT ST_Buffer(ST_GeomFromText('POINT(0 0)'), 1)&quot;
</pre>
<h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;, Silke Reimer &lt;silke@intevation.de&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
