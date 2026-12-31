---

title: "ogr2ogr(1)"
name: "ogr2ogr"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ogr2ogr/"
description: "ogr2ogr – Converts simple features data between file formats."
---

<p>ogr2ogr – Converts simple features data between file formats.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: ogr2ogr [--help] [--long-usage] [--help-general]
               [-of &lt;output_format&gt;] [-dsco &lt;NAME&gt;=&lt;VALUE&gt;]...
               [-lco &lt;NAME&gt;=&lt;VALUE&gt;]...
               [[-append]|[-upsert]|[-overwrite]]
               [-update] [-sql &lt;statement&gt;|@&lt;filename&gt;] [-dialect &lt;dialect&gt;]
               [-spat &lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;]
               [-where &lt;restricted_where&gt;|@&lt;filename&gt;] [-select &lt;field_list&gt;]
               [-nln &lt;name&gt;] [-nlt &lt;type&gt;]... [-s_srs &lt;srs_def&gt;]
               [[-a_srs &lt;srs_def&gt;]|[-t_srs &lt;srs_def&gt;]]
               &lt;dst_dataset_name&gt; &lt;src_dataset_name&gt; [&lt;layer_name&gt;]...
Field related options:
               [-addfields] [-relaxedFieldNameMatch]
               [-fieldTypeToString All|&lt;type1&gt;[,&lt;type2&gt;]...]
               [-mapFieldType &lt;srctype&gt;|All=&lt;dsttype&gt;[,&lt;srctype2&gt;=&lt;dsttype2&gt;]...]
               [-fieldmap &lt;field_1&gt;[,&lt;field_2&gt;]...] [-splitlistfields]
               [-maxsubfields &lt;n&gt;] [-emptyStrAsNull] [-forceNullable]
               [-unsetFieldWidth] [-unsetDefault] [-resolveDomains]
               [-dateTimeTo UTC|UTC(+|-)&lt;HH&gt;|UTC(+|-)&lt;HH&gt;:&lt;MM&gt;] [-noNativeData]
Advanced geometry and SRS related options:
               [-dim layer_dim|2|XY|3|XYZ|XYM|XYZM] [-s_coord_epoch &lt;epoch&gt;]
               [-a_coord_epoch &lt;epoch&gt;] [-t_coord_epoch &lt;epoch&gt;]
               [-ct &lt;pipeline_def&gt;] [-ct_opt &lt;NAME&gt;=&lt;VALUE&gt;]...
               [-spat_srs &lt;srs_def&gt;] [-geomfield &lt;name&gt;]
               [-segmentize &lt;max_dist&gt;] [-simplify &lt;tolerance&gt;] [-makevalid]
               [-skipinvalid] [-wrapdateline] [-datelineoffset &lt;val_in_degree&gt;]
               [-clipsrc [&lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;]|&lt;WKT&gt;|&lt;datasource&gt;|spat_extent]
               [-clipsrcsql &lt;sql_statement&gt;] [-clipsrclayer &lt;layername&gt;]
               [-clipsrcwhere &lt;expression&gt;]
               [-clipdst [&lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;]|&lt;WKT&gt;|&lt;datasource&gt;]
               [-clipdstsql &lt;sql_statement&gt;] [-clipdstlayer &lt;layername&gt;]
               [-clipdstwhere &lt;expression&gt;] [-explodecollections]
               [-zfield &lt;name&gt;]
               [-gcp &lt;ungeoref_x&gt; &lt;ungeoref_y&gt; &lt;georef_x&gt; &lt;georef_y&gt; [&lt;elevation&gt;]]...
               [-tps] [-order 1|2|3] [-xyRes &lt;val&gt;[ m|mm|deg]]
               [-zRes &lt;val&gt;[ m|mm]] [-mRes &lt;val&gt;] [-unsetCoordPrecision]
Other options:
               [--quiet] [-progress] [-if &lt;format&gt;]... [-oo &lt;NAME&gt;=&lt;VALUE&gt;]...
               [-doo &lt;NAME&gt;=&lt;VALUE&gt;]...
               [-fid &lt;FID&gt;] [-preserve_fid] [-unsetFid]
               [[-skipfailures]|[-gt &lt;n&gt;|unlimited]]
               [-limit &lt;nb_features&gt;] [-ds_transaction] [-mo &lt;NAME&gt;=&lt;VALUE&gt;]...
               [-nomd]</code></pre><h2>DESCRIPTION</h2>
<p><b>ogr2ogr</b> can be used to convert simple features data between file formats. It can also perform various operations during the process, such as spatial or attribute selection, reducing the set of attributes, setting the output coordinate system or even reprojecting the features during translation.</p>
<p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p>
<ul> <li><i>gdal vector clip</i> for spatial subsetting</li> <li><i>gdal vector convert</i> for format translation</li> <li><i>gdal vector explode-collections</i> to explode geometries of type collection</li> <li><i>gdal vector make-valid</i> to fix geometry validity</li> <li><i>gdal vector reproject</i> for reprojection</li> <li><i>gdal vector segmentize</i> to segmentize geometries</li> <li><i>gdal vector select</i> to select a subset of fields</li> <li><i>gdal vector set-field-type</i> to change the type of an attribute field</li> <li><i>gdal vector set-geom-type</i> to change the type of a geometry field</li> <li><i>gdal vector simplify</i> to simplify geometries</li> <li><i>gdal vector sql</i> to run SQL query</li>
</ul>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress progress messages and other non-error output.</dd>
</dl><dl> 
<dt><b>-if &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>Added in version 3.2.</p>  </dd>
</dl><dl> 
<dt><b>-of &lt;format_name&gt;, -f &lt;format_name&gt;</b></dt> 
<dd>Output file format name, e.g. <b>ESRI Shapefile</b>, <b>MapInfo File</b>, <b>PostgreSQL</b>. If not specified, the format is guessed from the extension.</dd>
</dl><dl> 
<dt><b>-append</b></dt> 
<dd>Append to existing layer instead of creating new. This option also enables <i>-update</i>.</dd>
</dl><dl> 
<dt><b>-upsert</b></dt> 
<dd>Added in version 3.6.  <p>Variant of <i>-append</i> where the <i>OGRLayer::UpsertFeature()</i> operation is used to insert or update features instead of appending with <i>OGRLayer::CreateFeature()</i>.</p> <p>This is currently implemented only in a few drivers: <i>GPKG -- GeoPackage vector</i>, <i>Elasticsearch: Geographically Encoded Objects for Elasticsearch</i> and <i>MongoDBv3</i> (drivers that implement upsert expose the <i>GDAL_DCAP_UPSERT</i> capability).</p> <p>The upsert operation uses the FID of the input feature, when it is set and is a &quot;significant&quot; (that is the FID column name is not the empty string), as the key to update existing features. It is crucial to make sure that the FID in the source and target layers are consistent.</p> <p>For the GPKG driver, it is also possible to upsert features whose FID is unset or non-significant (<i>-unsetFid</i> can be used to ignore the FID from the source feature), when there is a UNIQUE column that is not the integer primary key.</p> </dd>
</dl><dl> 
<dt><b>-overwrite</b></dt> 
<dd>Delete the output layer and recreate it empty</dd>
</dl><dl> 
<dt><b>-update</b></dt> 
<dd>Open existing output datasource in update mode rather than trying to create a new one</dd>
</dl><dl> 
<dt><b>-select &lt;field_list&gt;</b></dt> 
<dd>Comma-delimited list of fields from input layer to copy to the new layer. <p>Starting with GDAL 3.9, field names with spaces, commas or double-quote should be surrounded with a starting and ending double-quote character, and double-quote characters in a field name should be escaped with backslash.</p> <p>Depending on the shell used, this might require further quoting. For example, to select <b>regular_field</b>, <b>a_field_with space, and comma</b> and <b>a field with &quot; double quote</b> with a Unix shell:</p> </dd>
</dl> 
<pre>-select &quot;regular_field,\&quot;a_field_with space, and comma\&quot;,\&quot;a field with \\\&quot; double quote\&quot;&quot;
</pre>
<p>A field is only selected once, even if mentioned several times in the list and if the input layer has duplicate field names.</p>
<p>Geometry fields can also be specified in the list.</p>
<p>All fields are selected when -select is not specified. Specifying the empty string can be used to disable selecting any attribute field, and only keep geometries.</p>
<p>Note this setting cannot be used together with <b>-append</b>. To control the selection of fields when appending to a layer, use <b>-fieldmap</b> or <b>-sql</b>.</p><dl> 
<dt><b>-progress</b></dt> 
<dd>Display progress on terminal. Only works if input layers have the &quot;fast feature count&quot; capability.</dd>
</dl><dl> 
<dt><b>-sql &lt;sql_statement&gt;|@&lt;filename&gt;</b></dt> 
<dd>SQL statement to execute. The resulting table/layer will be saved to the output. The <b>@filename</b> syntax can be used to indicate that the content is in the pointed filename. (Cannot be used with <i>-spat_srs</i>.)</dd>
</dl><dl> 
<dt><b>-dialect &lt;dialect&gt;</b></dt> 
<dd>SQL dialect. In some cases can be used to use the (unoptimized) <i>OGR SQL dialect</i> instead of the native SQL of an RDBMS by passing the <b>OGRSQL</b> dialect value. The <i>SQL SQLite dialect</i> dialect can be chosen with the <b>SQLITE</b> and <b>INDIRECT_SQLITE</b> dialect values, and this can be used with any datasource. (<i>-dialect</i> is ignored with <i>-where</i>. Use <i>-sql</i> instead.)</dd>
</dl><dl> 
<dt><b>-where &lt;restricted_where&gt;|@&lt;filename&gt;</b></dt> 
<dd>Attribute query (like SQL WHERE). The <b>@filename</b> syntax can be used to indicate that the content is in the pointed filename. (<i>-dialect</i> is ignored with <i>-where</i>. Use <i>-sql</i> instead.)</dd>
</dl><dl> 
<dt><b>-skipfailures</b></dt> 
<dd>Continue after a failure, skipping the failed feature. Note that this option overrides the value of <i>-gt</i> to 1, which may cause severe slowdown when inserting into databases.</dd>
</dl><dl> 
<dt><b>-spat &lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;</b></dt> 
<dd>spatial query extents, in the SRS of the source layer(s) (or the one specified with <b>-spat_srs</b>). Only features whose geometry intersects the extents will be selected. The geometries will not be clipped unless <b>-clipsrc</b> is specified.</dd>
</dl><dl> 
<dt><b>-spat_srs &lt;srs_def&gt;</b></dt> 
<dd>Override spatial filter SRS. (Cannot be used with <i>-sql</i>.)</dd>
</dl><dl> 
<dt><b>-geomfield &lt;field&gt;</b></dt> 
<dd>Name of the geometry field on which the spatial filter operates on.</dd>
</dl><dl> 
<dt><b>-dsco &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset creation option (format specific)</dd>
</dl><dl> 
<dt><b>-lco &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Layer creation option (format specific)</dd>
</dl><dl> 
<dt><b>-nln &lt;name&gt;</b></dt> 
<dd>Assign an alternate name to the new layer</dd>
</dl><dl> 
<dt><b>-nlt &lt;type&gt;</b></dt> 
<dd>Define the geometry type for the created layer. One of <b>NONE</b>, <b>GEOMETRY</b>, <b>POINT</b>, <b>LINESTRING</b>, <b>POLYGON</b>, <b>GEOMETRYCOLLECTION</b>, <b>MULTIPOINT</b>, <b>MULTIPOLYGON</b>, <b>MULTILINESTRING</b>, <b>CIRCULARSTRING</b>, <b>COMPOUNDCURVE</b>, <b>CURVEPOLYGON</b>, <b>MULTICURVE</b>, and <b>MULTISURFACE</b> non-linear geometry types. Add <b>Z</b>, <b>M</b>, or <b>ZM</b> to the type name to specify coordinates with elevation, measure, or elevation and measure. <b>PROMOTE_TO_MULTI</b> can be used to automatically promote layers that mix polygon or multipolygons to multipolygons, and layers that mix linestrings or multilinestrings to multilinestrings. Can be useful when converting shapefiles to PostGIS and other target drivers that implement strict checks for geometry types. <b>CONVERT_TO_LINEAR</b> can be used to to convert non-linear geometry types into linear geometry types by approximating them, and <b>CONVERT_TO_CURVE</b> to promote a non-linear type to its generalized curve type (<b>POLYGON</b> to <b>CURVEPOLYGON</b>, <b>MULTIPOLYGON</b> to <b>MULTISURFACE</b>, <b>LINESTRING</b> to <b>COMPOUNDCURVE</b>, <b>MULTILINESTRING</b> to <b>MULTICURVE</b>). Starting with version 2.1 the type can be defined as measured (&quot;25D&quot; remains as an alias for single &quot;Z&quot;). Some forced geometry conversions may result in invalid geometries, for example when forcing conversion of multi-part multipolygons with <b>-nlt POLYGON</b>, the resulting polygon will break the Simple Features rules. <p>Starting with GDAL 3.0.5, <b>-nlt CONVERT_TO_LINEAR</b> and <b>-nlt PROMOTE_TO_MULTI</b> can be used simultaneously.</p> </dd>
</dl><dl> 
<dt><b>-dim &lt;val&gt;</b></dt> 
<dd>Force the coordinate dimension to val (valid values are <b>XY</b>, <b>XYZ</b>, <b>XYM</b>, and <b>XYZM</b> - for backwards compatibility <b>2</b> is an alias for <b>XY</b> and <b>3</b> is an alias for <b>XYZ</b>). This affects both the layer geometry type, and feature geometries. The value can be set to <b>layer_dim</b> to instruct feature geometries to be promoted to the coordinate dimension declared by the layer.</dd>
</dl><dl> 
<dt><b>-a_srs &lt;srs_def&gt;</b></dt> 
<dd>Assign an output SRS, but without reprojecting (use <i>-t_srs</i> to reproject) <p>The coordinate reference systems that can be passed are anything supported by the <i>OGRSpatialReference::SetFromUserInput()</i> call, which includes EPSG Projected, Geographic or Compound CRS (i.e. EPSG:4296), a well known text (WKT) CRS definition, PROJ.4 declarations, or the name of a .prj file containing a WKT CRS definition.</p> </dd>
</dl><dl> 
<dt><b>-a_coord_epoch &lt;epoch&gt;</b></dt> 
<dd>Added in version 3.4.  <p>Assign a coordinate epoch, linked with the output SRS. Useful when the output SRS is a dynamic CRS. Only taken into account if <i>-a_srs</i> is used.</p> </dd>
</dl><dl> 
<dt><b>-t_srs &lt;srs_def&gt;</b></dt> 
<dd>Reproject/transform to this SRS on output, and assign it as output SRS. <p>A source SRS must be available for reprojection to occur. The source SRS will be by default the one found in the source layer when it is available, or as overridden by the user with <i>-s_srs</i></p> <p>The coordinate reference systems that can be passed are anything supported by the <i>OGRSpatialReference::SetFromUserInput()</i> call, which includes EPSG Projected, Geographic or Compound CRS (i.e. EPSG:4296), a well known text (WKT) CRS definition, PROJ.4 declarations, or the name of a .prj file containing a WKT CRS definition.</p> </dd>
</dl><dl> 
<dt><b>-t_coord_epoch &lt;epoch&gt;</b></dt> 
<dd>Added in version 3.4.  <p>Assign a coordinate epoch, linked with the output SRS. Useful when the output SRS is a dynamic CRS. Only taken into account if <i>-t_srs</i> is used. It is also mutually exclusive with <i>-a_coord_epoch</i>.</p> <p>Before PROJ 9.4, <i>-s_coord_epoch</i> and <i>-t_coord_epoch</i> were mutually exclusive, due to lack of support for transformations between two dynamic CRS.</p> </dd>
</dl><dl> 
<dt><b>-s_srs &lt;srs_def&gt;</b></dt> 
<dd>Override source SRS. If not specified the SRS found in the input layer will be used. This option has only an effect if used together with <i>-t_srs</i> to reproject. <p>The coordinate reference systems that can be passed are anything supported by the <i>OGRSpatialReference::SetFromUserInput()</i> call, which includes EPSG Projected, Geographic or Compound CRS (i.e. EPSG:4296), a well known text (WKT) CRS definition, PROJ.4 declarations, or the name of a .prj file containing a WKT CRS definition.</p> </dd>
</dl><dl> 
<dt><b>-xyRes &quot;&lt;val&gt;[ m|mm|deg]&quot;</b></dt> 
<dd>Added in version 3.9.  <p>Set/override the geometry X/Y coordinate resolution. If only a numeric value is specified, it is assumed to be expressed in the units of the target SRS. The m, mm or deg suffixes can be specified to indicate that the value must be interpreted as being in meter, millimeter or degree.</p> <p>When specifying this option, the <i>OGRGeometry::SetPrecision()</i> method is run on geometries (that are not curves) before passing them to the output driver, to avoid generating invalid geometries due to the potentially reduced precision (unless the <i>OGR_APPLY_GEOM_SET_PRECISION</i> configuration option is set to <b>NO</b>)</p> <p>If neither this option nor <i>-unsetCoordPrecision</i> are specified, the coordinate resolution of the source layer, if available, is used.</p> </dd>
</dl><dl> 
<dt><b>-zRes &quot;&lt;val&gt;[ m|mm]&quot;</b></dt> 
<dd>Added in version 3.9.  <p>Set/override the geometry Z coordinate resolution. If only a numeric value is specified, it is assumed to be expressed in the units of the target SRS. The m or mm suffixes can be specified to indicate that the value must be interpreted as being in meter or millimeter. If neither this option nor <i>-unsetCoordPrecision</i> are specified, the coordinate resolution of the source layer, if available, is used.</p> </dd>
</dl><dl> 
<dt><b>-mRes &lt;val&gt;</b></dt> 
<dd>Added in version 3.9.  <p>Set/override the geometry M coordinate resolution. If neither this option nor <i>-unsetCoordPrecision</i> are specified, the coordinate resolution of the source layer, if available, is used.</p> </dd>
</dl><dl> 
<dt><b>-unsetCoordPrecision</b></dt> 
<dd>Added in version 3.9.  <p>Prevent the geometry coordinate resolution from being set on target layer(s).</p> </dd>
</dl><dl> 
<dt><b>-s_coord_epoch &lt;epoch&gt;</b></dt> 
<dd>Added in version 3.4.  <p>Assign a coordinate epoch, linked with the source SRS. Useful when the source SRS is a dynamic CRS. Only taken into account if <i>-s_srs</i> is used.</p> <p>Before PROJ 9.4, <i>-s_coord_epoch</i> and <i>-t_coord_epoch</i> were mutually exclusive, due to lack of support for transformations between two dynamic CRS.</p> </dd>
</dl><dl> 
<dt><b>-ct &lt;string&gt;</b></dt> 
<dd>Added in version 3.0.  <p>A PROJ string (single step operation or multiple step string starting with +proj=pipeline), a WKT2 string describing a CoordinateOperation, or a <i>urn:ogc:def:coordinateOperation:EPSG::XXXX</i> URN overriding the default transformation from the source to the target CRS.</p> <p>It must take into account the axis order of the source and target CRS, that is typically include a <b>step proj=axisswap order=2,1</b> at the beginning of the pipeline if the source CRS has northing/easting axis order, and/or at the end of the pipeline if the target CRS has northing/easting axis order.</p> </dd>
</dl><dl> 
<dt><b>-ct_opt &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Added in version 3.11.  <p>Specify a coordinate operation option that influences how PROJ selects coordinate operations when <i>-ct</i> is <i>not</i> set.</p> <p>The following options are available:</p> </dd>
</dl> <ul> <li><b>ONLY_BEST``=``YES</b>/<b>NO</b>. By default (at least in the PROJ 9.x series), PROJ may use coordinate operations that are not the &quot;best&quot; if resources (typically grids) needed to use them are missing. It will then fallback to other coordinate operations that have a lesser accuracy, for example using Helmert transformations, or in the absence of such operations, to ones with potential very rough accuracy, using &quot;ballpark&quot; transformations (see <i>https://proj.org/glossary.html</i>). When calling this method with YES, PROJ will only consider the &quot;best&quot; operation, and error out (at Transform() time) if they cannot be used. This method may be used together with <b>ALLOW_BALLPARK``=``NO</b> to only allow best operations that have a known accuracy. Note that this method has no effect on PROJ versions before 9.2. The default value for this option can be also set with the <b>PROJ_ONLY_BEST_DEFAULT</b> environment variable, or with the <b>only_best_default</b> setting of proj.ini. Setting ONLY_BEST=YES/NO overrides such default value.</li> <li><b>ALLOW_BALLPARK``=``YES</b>/<b>NO</b>. Whether ballpark coordinate operations are allowed. Default is YES.</li> <li><b>WARN_ABOUT_DIFFERENT_COORD_OP``=``YES</b>/<b>NO</b>. Can be set to NO to avoid GDAL warning when different coordinate operations are used to transform the different geometries of the dataset (or part of the same geometry). Default is YES.</li>
</ul>
<dl> 
<dt><b>-preserve_fid</b></dt> 
<dd>Use the FID of the source features instead of letting the output driver automatically assign a new one (for formats that require a FID). If not in append mode, this behavior is the default if the output driver has a FID layer creation option, in which case the name of the source FID column will be used and source feature IDs will be attempted to be preserved. This behavior can be disabled by setting <b>-unsetFid</b>. This option is not compatible with <b>-explodecollections</b>.</dd>
</dl><dl> 
<dt><b>-fid &lt;fid&gt;</b></dt> 
<dd>If provided, only the feature with the specified feature id will be processed. Operates exclusive of the spatial or attribute queries. Note: if you want to select several features based on their feature id, you can also use the fact the 'fid' is a special field recognized by OGR SQL. So, <i>-where &quot;fid in (1,3,5)&quot;</i> would select features 1, 3 and 5.</dd>
</dl><dl> 
<dt><b>-limit &lt;nb_features&gt;</b></dt> 
<dd>Limit the number of features per layer.</dd>
</dl><dl> 
<dt><b>-oo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>If a driver supports the <b>OGR_SCHEMA</b> open option, it can be used to partially or completely override the auto-detected schema (i.e. which fields are read, with which types, subtypes, length, precision etc.) of the dataset.</p> <p>The value of this option is a JSON string or a path to a JSON file that complies with the <i>OGR_SCHEMA open option schema definition</i></p> </dd>
</dl><dl> 
<dt><b>-doo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Destination dataset open option (format specific), only valid in -update mode.</dd>
</dl><dl> 
<dt><b>-gt &lt;n&gt;</b></dt> 
<dd>Group n features per transaction (default 100 000). Increase the value for better performance when writing into DBMS drivers that have transaction support. <b>n</b> can be set to unlimited to load the data into a single transaction.</dd>
</dl><dl> 
<dt><b>-ds_transaction</b></dt> 
<dd>Force the use of a dataset level transaction (for drivers that support such mechanism), especially for drivers such as FileGDB that only support dataset level transaction in emulation mode.</dd>
</dl><dl> 
<dt><b>-clipsrc [&lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;]|WKT|&lt;datasource&gt;|spat_extent</b></dt> 
<dd>Clip geometries (before potential reprojection) to one of the following:</dd>
</dl> <ul> <li>the specified bounding box (expressed in source SRS)</li> <li>a WKT geometry (POLYGON or MULTIPOLYGON expressed in source SRS)</li> <li>one or more geometries selected from a datasource</li> <li>the spatial extent of the -spat option if you use the spat_extent keyword.</li>
</ul>
<p>When specifying a datasource, you will generally want to use -clipsrc in combination of the -clipsrclayer, -clipsrcwhere or -clipsrcsql options.</p><dl> 
<dt><b>-clipsrcsql &lt;sql_statement&gt;</b></dt> 
<dd>Select desired geometries from the source clip datasource using an SQL query.</dd>
</dl><dl> 
<dt><b>-clipsrclayer &lt;layername&gt;</b></dt> 
<dd>Select the named layer from the source clip datasource.</dd>
</dl><dl> 
<dt><b>-clipsrcwhere &lt;expression&gt;</b></dt> 
<dd>Restrict desired geometries from the source clip layer based on an attribute query.</dd>
</dl><dl> 
<dt><b>-clipdst [&lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;]|&lt;WKT&gt;|&lt;datasource&gt;</b></dt> 
<dd>Clip geometries (after potential reprojection) to one of the following:</dd>
</dl> <ul> <li>the specified bounding box (expressed in destination SRS)</li> <li>a WKT geometry (POLYGON or MULTIPOLYGON expressed in destination SRS)</li> <li>one or more geometries selected from a datasource</li>
</ul>
<p>When specifying a datasource, you will generally want to use -clipdst in combination with the -clipdstlayer, -clipdstwhere or -clipdstsql options.</p><dl> 
<dt><b>-clipdstsql &lt;sql_statement&gt;</b></dt> 
<dd>Select desired geometries from the destination clip datasource using an SQL query.</dd>
</dl><dl> 
<dt><b>-clipdstlayer &lt;layername&gt;</b></dt> 
<dd>Select the named layer from the destination clip datasource.</dd>
</dl><dl> 
<dt><b>-clipdstwhere &lt;expression&gt;</b></dt> 
<dd>Restrict desired geometries from the destination clip layer based on an attribute query.</dd>
</dl><dl> 
<dt><b>-wrapdateline</b></dt> 
<dd>Split geometries crossing the dateline meridian (long. = +/- 180deg)</dd>
</dl><dl> 
<dt><b>-datelineoffset</b></dt> 
<dd>Offset from dateline in degrees (default long. = +/- 10deg, geometries within 170deg to -170deg will be split)</dd>
</dl><dl> 
<dt><b>-simplify &lt;tolerance&gt;</b></dt> 
<dd>Distance tolerance for simplification. Note: the algorithm used preserves topology per feature, in particular for polygon geometries, but not for a whole layer. <p>The specified value of this option is the tolerance used to merge consecutive points of the output geometry using the <i>OGRGeometry::SimplifyPreserveTopology()</i> method The unit of the distance is in georeferenced units of the source vector dataset. This option is applied before the reprojection implied by <i>-t_srs</i></p> </dd>
</dl><dl> 
<dt><b>-segmentize &lt;max_dist&gt;</b></dt> 
<dd>The specified value of this option is the maximum distance between two consecutive points of the output geometry before intermediate points are added. The unit of the distance is georeferenced units of the source layer. This option is applied before the reprojection implied by <i>-t_srs</i></dd>
</dl><dl> 
<dt><b>-makevalid</b></dt> 
<dd>Run the <i>OGRGeometry::MakeValid()</i> operation, followed by <i>OGRGeometryFactory::removeLowerDimensionSubGeoms()</i>, on geometries to ensure they are valid regarding the rules of the Simple Features specification. <p>Added in version 3.1: (requires GEOS)</p>  </dd>
</dl><dl> 
<dt><b>-skipinvalid</b></dt> 
<dd>Run the <i>OGRGeometry::IsValid()</i> operation on geometries to check if they are valid regarding the rules of the Simple Features specification. If they are not, the feature is skipped. This check is done after all other geometry operations. <p>Added in version 3.10: (requires GEOS)</p>  </dd>
</dl><dl> 
<dt><b>-fieldTypeToString All|&lt;type1&gt;[,&lt;type2&gt;]...</b></dt> 
<dd>Converts any field of the specified type to a field of type string in the destination layer. Valid types are : <b>Integer</b>, <b>Integer64</b>, <b>Real</b>, <b>String</b>, <b>Date</b>, <b>Time</b>, <b>DateTime</b>, <b>Binary</b>, <b>IntegerList</b>, <b>Integer64List</b>, <b>RealList</b>, <b>StringList</b>. Special value <b>All</b> can be used to convert all fields to strings. This is an alternate way to using the CAST operator of OGR SQL, that may avoid typing a long SQL query. Note that this does not influence the field types used by the source driver, and is only an afterwards conversion. Also note that this option is without effects on fields whose presence and type is hard-coded in the output driver (e.g KML, GPX). For an alternative way to manipulate field types earlier in the process while they are read from the input dataset see <i>-oo</i> <b>OGR_SCHEMA</b> (only available for a limited set of formats).</dd>
</dl><dl> 
<dt><b>-mapFieldType {&lt;srctype&gt;|All=&lt;dsttype&gt;[,&lt;srctype2&gt;=&lt;dsttype2&gt;]...}</b></dt> 
<dd>Converts any field of the specified type to another type. Valid types are : <b>Integer</b>, <b>Integer64</b>, <b>Real</b>, <b>String</b>, <b>Date</b>, <b>Time</b>, <b>DateTime</b>, <b>Binary</b>, <b>IntegerList</b>, <b>Integer64List</b>, <b>RealList</b>, <b>StringList</b>. Types can also include subtype between parenthesis, such as <b>Integer(Boolean)</b>, <b>Real(Float32)</b>, ... Special value <b>All</b> can be used to convert all fields to another type. This is an alternate way to using the CAST operator of OGR SQL, that may avoid typing a long SQL query. This is a generalization of -fieldTypeToString. Note that this does not influence the field types used by the source driver, and is only an afterwards conversion. Also note that this option is without effects on fields whose presence and type is hard-coded in the output driver (e.g KML, GPX). For an alternative way to manipulate field types earlier in the process while they are read from the input dataset see <i>-oo</i> <b>OGR_SCHEMA</b> (only available for a limited set of formats).</dd>
</dl><dl> 
<dt><b>-dateTimeTo {UTC|UTC(+|-)&lt;HH&gt;|UTC(+|-)&lt;HH&gt;:&lt;MM&gt;}</b></dt> 
<dd>Added in version 3.7.  <p>Converts date time values from the timezone specified in the source value to the target timezone expressed with <i>-dateTimeTo</i>. Datetime whose timezone is unknown or localtime are not modified.</p> <p>HH must be in the [0,14] range and MM=00, 15, 30 or 45.</p> </dd>
</dl><dl> 
<dt><b>-unsetFieldWidth</b></dt> 
<dd>Set field width and precision to 0.</dd>
</dl><dl> 
<dt><b>-splitlistfields</b></dt> 
<dd>Split fields of type StringList, RealList or IntegerList into as many fields of type String, Real or Integer as necessary.</dd>
</dl><dl> 
<dt><b>-maxsubfields &lt;val&gt;</b></dt> 
<dd>To be combined with <b>-splitlistfields</b> to limit the number of subfields created for each split field.</dd>
</dl><dl> 
<dt><b>-explodecollections</b></dt> 
<dd>Produce one feature for each geometry in any kind of geometry collection in the source file, applied after any <b>-sql</b> option. This options is not compatible with <b>-preserve_fid</b> but <b>-sql &quot;SELECT fid AS original_fid, * FROM ...&quot;</b> can be used to store the original FID if needed.</dd>
</dl><dl> 
<dt><b>-zfield &lt;field_name&gt;</b></dt> 
<dd>Uses the specified field to fill the Z coordinate of geometries.</dd>
</dl><dl> 
<dt><b>-gcp &lt;ungeoref_x&gt; &lt;ungeoref_y&gt; &lt;georef_x&gt; &lt;georef_y&gt; [&lt;elevation&gt;]</b></dt> 
<dd>Use the indicated ground control point to compute a coordinate transformation. The transformation method can be selected by specifying the <i>-order</i> or <i>-tps</i> options. Note that unlike raster tools such as gdal_edit or gdal_translate, GCPs are not added to the output dataset. This option may be provided multiple times to provide a set of GCPs (at least 2 GCPs are needed).</dd>
</dl><dl> 
<dt><b>-order &lt;n&gt;</b></dt> 
<dd>Order of polynomial used for warping (1 to 3). The default is to select a polynomial order based on the number of GCPs.</dd>
</dl><dl> 
<dt><b>-tps</b></dt> 
<dd>Force use of thin plate spline transformer based on available GCPs.</dd>
</dl><dl> 
<dt><b>-fieldmap</b></dt> 
<dd>Specifies the list of field indexes to be copied from the source to the destination. The (n)th value specified in the list is the index of the field in the target layer definition in which the n(th) field of the source layer must be copied. Index count starts at zero. To omit a field, specify a value of -1. There must be exactly as many values in the list as the count of the fields in the source layer. We can use the 'identity' setting to specify that the fields should be transferred by using the same order. This setting should be used along with the <b>-append</b> setting.</dd>
</dl><dl> 
<dt><b>-addfields</b></dt> 
<dd>This is a specialized version of <b>-append</b>. Contrary to <b>-append</b>, <b>-addfields</b> has the effect of adding, to existing target layers, the new fields found in source layers. This option is useful when merging files that have non-strictly identical structures. This might not work for output formats that don't support adding fields to existing non-empty layers. Note that if you plan to use -addfields, you may need to combine it with -forceNullable, including for the initial import.</dd>
</dl><dl> 
<dt><b>-relaxedFieldNameMatch</b></dt> 
<dd>Do field name matching between source and existing target layer in a more relaxed way if the target driver has an implementation for it.</dd>
</dl><dl> 
<dt><b>-forceNullable</b></dt> 
<dd>Do not propagate not-nullable constraints to target layer if they exist in source layer.</dd>
</dl><dl> 
<dt><b>-unsetDefault</b></dt> 
<dd>Do not propagate default field values to target layer if they exist in source layer.</dd>
</dl><dl> 
<dt><b>-unsetFid</b></dt> 
<dd>Can be specified to prevent the name of the source FID column and source feature IDs from being reused for the target layer. This option can for example be useful if selecting source features with a ORDER BY clause.</dd>
</dl><dl> 
<dt><b>-emptyStrAsNull</b></dt> 
<dd>Added in version 3.3.  <p>Treat empty string values as null.</p> </dd>
</dl><dl> 
<dt><b>-resolveDomains</b></dt> 
<dd>Added in version 3.3.  <p>When this is specified, any selected field that is linked to a coded field domain will be accompanied by an additional field (<b>{dstfield}_resolved</b>), that will contain the description of the coded value.</p> </dd>
</dl><dl> 
<dt><b>-nomd</b></dt> 
<dd>To disable copying of metadata from source dataset and layers into target dataset and layers, when supported by output driver.</dd>
</dl><dl> 
<dt><b>-mo &lt;META-TAG&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Passes a metadata key and value to set on the output dataset, when supported by output driver.</dd>
</dl><dl> 
<dt><b>-noNativeData</b></dt> 
<dd>To disable copying of native data, i.e. details of source format not captured by OGR abstraction, that are otherwise preserved by some drivers (like GeoJSON) when converting to same format.</dd>
</dl><dl> 
<dt><b>&lt;dst_dataset_name&gt;</b></dt> 
<dd>Output dataset name.</dd>
</dl><dl> 
<dt><b>&lt;src_dataset_name&gt;</b></dt> 
<dd>Source dataset name.</dd>
</dl><dl> 
<dt><b>&lt;layer_name&gt;</b></dt> 
<dd>One or more source layer names to copy to the output dataset. If no layer names are passed, then all source layers are copied.</dd>
</dl><h2>PERFORMANCE HINTS</h2>
<p>When writing into transactional DBMS (SQLite/PostgreSQL,MySQL, etc...), it might be beneficial to increase the number of INSERT statements executed between BEGIN TRANSACTION and COMMIT TRANSACTION statements. This number is specified with the -gt option. For example, for SQLite, explicitly defining -gt 65536 ensures optimal performance while populating some table containing many hundreds of thousands or millions of rows. However, note that -skipfailures overrides -gt and sets the size of transactions to 1.</p>
<p>For PostgreSQL, the <i>PG_USE_COPY</i> config option can be set to YES for a significant insertion performance boost. See the PG driver documentation page.</p>
<p>More generally, consult the documentation page of the input and output drivers for performance hints.</p> <h2>KNOWN ISSUES</h2>
<p>Starting with GDAL 3.8, ogr2ogr uses internally an Arrow array based API (cf <i>RFC 86: Column-oriented read API for vector layers</i>) for some source formats (in particular GeoPackage or FlatGeoBuf), and for the most basic types of operations, to improve performance. This substantial change in the ogr2ogr internal logic has required a number of fixes throughout the GDAL 3.8.x bugfix releases to fully stabilize it, and we believe most issues are resolved with GDAL 3.9. If you hit errors not met with earlier GDAL versions, you may specify <b>--config OGR2OGR_USE_ARROW_API NO</b> on the ogr2ogr command line to opt for the classic algorithm using an iterative feature based approach. If that flag is needed with GDAL &gt;= 3.9, please file an issue on the <i>GDAL issue tracker</i>.</p> <h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>C API</h2>
<p>This utility is also callable from C with <i>GDALVectorTranslate()</i>.</p> <h2>EXAMPLES</h2> <h3>Example 1: Appending to an existing layer</h3> 
<pre>ogr2ogr -append -f PostgreSQL PG:dbname=warmerda abc.tab
</pre>
<h3>Example 2: Clip input layer with a bounding box</h3> <p>The bounding box is specified as <b>&lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;</b>:</p> 
<pre>ogr2ogr -spat -13.931 34.886 46.23 74.12 output.gpkg natural_earth_vector.gpkg
</pre>
<h3>Example 3: Filter Features by a -where clause</h3> 
<pre>ogr2ogr -where &quot;\&quot;POP_EST\&quot; &lt; 1000000&quot; \
  output.gpkg natural_earth_vector.gpkg ne_10m_admin_0_countries
</pre>
<p>More examples are given in the individual format pages.</p> <h2>ADVANCED EXAMPLES</h2> <h3>Example 4: Reprojecting from ETRS_1989_LAEA_52N_10E to EPSG:4326 and clipping to a bounding box</h3> 
<pre>ogr2ogr -wrapdateline -t_srs EPSG:4326 -clipdst -5 40 15 55 france_4326.shp europe_laea.shp
</pre>
<h3>Example 5: Outputting geometries with the CSV driver.</h3>
<p>By default this driver does not preserve geometries upon layer creation. An explicit layer creation option is needed:</p> 
<pre>ogr2ogr -lco GEOMETRY=AS_XYZ TrackWaypoint.csv TrackWaypoint.kml
</pre>
<h3>Example 6: Extracting only geometries</h3>
<p>There are different situations, depending if the input layer has a named geometry column, or not. First check, with <b>ogrinfo</b> if there is a reported geometry column.</p> 
<pre>$ ogrinfo -so CadNSDI.gdb.zip PLSSPoint | grep 'Geometry Column'
Geometry Column = SHAPE
</pre>
<p>In that situation where the input format is a FileGeodatabase, it is called SHAPE and can thus be referenced directly in a SELECT statement.</p> 
<pre>ogr2ogr -sql &quot;SELECT SHAPE FROM PLSSPoint&quot; \
  -lco GEOMETRY=AS_XY -f CSV /vsistdout/ CadNSDI.gdb.zip
</pre>
<p>For a shapefile with a unnamed geometry column, <b>_ogr_geometry_</b> can be used as a special name to designate the implicit geometry column, when using the default <i>OGR SQL</i> dialect. The name begins with an underscore and SQL syntax requires that it must appear between double quotes. In addition the command line interpreter may require that double quotes are escaped and the final SELECT statement could look like:</p> 
<pre>ogr2ogr -sql &quot;SELECT \&quot;_ogr_geometry_\&quot; FROM PLSSPoint&quot; \
  -lco GEOMETRY=AS_XY -f CSV /vsistdout/ CadNSDI.shp
</pre>
<p>If using the <i>SQL SQLite</i> dialect, the special geometry name is <b>geometry</b> when the source geometry column has no name.</p> 
<pre>ogr2ogr -sql &quot;SELECT geometry FROM PLSSPoint&quot; -dialect SQLite \
  -lco GEOMETRY=AS_XY -f CSV /vsistdout/ CadNSDI.shp
</pre>
<h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;, Silke Reimer &lt;silke@intevation.de&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
