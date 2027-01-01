---
title: "gdal-vector-combine(1)"
name: "gdal-vector-combine"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vector-combine/"
description: "gdal-vector-combine – Combine geometries into geometry collections"
---

<p>gdal-vector-combine – Combine geometries into geometry collections</p>
<p>Added in version 3.13.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vector combine [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Combine features into collections
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input vector datasets [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                                Output vector dataset [required] [not available in pipelines]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
  -q, --quiet                                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -l, --layer, --input-layer &lt;INPUT-LAYER&gt;             Input layer name(s) [may be repeated] [not available in pipelines]
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format ("GDALG" allowed) [not available in pipelines]
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated] [not available in pipelines]
  --lco, --layer-creation-option &lt;KEY&gt;=&lt;VALUE&gt;         Layer creation option [may be repeated] [not available in pipelines]
  --overwrite                                          Whether overwriting existing output dataset is allowed [not available in pipelines]
  --update                                             Whether to open existing dataset in update mode [not available in pipelines]
  --overwrite-layer                                    Whether overwriting existing output layer is allowed [not available in pipelines]
  --append                                             Whether appending to existing layer is allowed [not available in pipelines]
                                                       Mutually exclusive with --upsert
  --output-layer &lt;OUTPUT-LAYER&gt;                        Output layer name [not available in pipelines]
  --skip-errors                                        Skip errors when writing features [not available in pipelines]
  --group-by &lt;GROUP-BY&gt;                                Names of field(s) by which inputs should be grouped [may be repeated]
  --keep-nested                                        Avoid combining the components of multipart geometries
  --add-extra-fields &lt;ADD-EXTRA-FIELDS&gt;                Whether to add extra fields, depending on if they have identical values within each group. ADD-EXTRA-FIELDS=no|sometimes-identical|always-identical (default: no)
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]
  --output-oo, --output-open-option &lt;KEY&gt;=&lt;VALUE&gt;      Output open options [may be repeated] [not available in pipelines]
  --upsert                                             Upsert features (implies 'append') [not available in pipelines]
                                                       Mutually exclusive with --append</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal vector combine</b> combines geometries into geometry collections.</p>
<p>The <i>--group-by</i> argument can be used to determine which features are combined.</p>
<p>By default, the parts of multipart geometries will be combined into an un-nested collection of the most specific type possible (e.g., <b>MultiPolygon</b> rather than <b>GeometryCollection</b>). For example, a Polygon and a two-part MultiPolygon would be combined into a three-part MultiPoygon. This is done because many GIS file formats and software packages do not handle nested GeometryCollections types. If the nested representation in the manner of PostGIS' <b>ST_Collect</b> is preferred (a two-component GeometryCollection containing the Polygon and MultiPolygon), then <i>--keep-nested</i> can be used.</p>
<p><b>combine</b> can be used as a step of <i>gdal vector pipeline</i>.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--group-by &lt;FIELD_NAMES&gt;</b></dt> 
<dd>The names of fields whose unique values will be used to collect input geometries. Any fields not listed in <i>--group-by</i> will be removed from the source layer. If <i>--group-by</i> is omitted, the entire layer will be combined into a single feature.</dd>
</dl><dl> 
<dt><b>--keep-nested</b></dt> 
<dd>If input geometries have multiple parts, combine them into a GeometryCollection of the input geometries.</dd>
</dl><dl> 
<dt><b>--add-extra-fields no|sometimes-identical|always-identical</b></dt> 
<dd>Whether fields from source features that have the same value among the features belonging to a same group are copied to the corresponding output feature. <p>By default, <b>no</b>, only fields listed in <i>--group-by</i> are copied to the output layer.</p> <p>When specifying <b>sometimes-identical</b>, fields, for which all input features within at least one output group have the same value, will be copied to the output layer schema. The value of the field is the value that is common for all input features of a group. If the input features within some group are not identical, the field value in the output for this group will be set to null.</p> <p>When specifying <b>always-identical</b>, fields for which all input features within a given output group have the same value are copied to the output layer, provided this condition holds for all output groups.</p> <p>For example, let's suppose we have four input features with the following content, and we group them by <b>country</b></p> </dd>
</dl> <h2>INPUT FEATURES</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">country</td> <td style="border-right-style: solid;">country_fr</td> <td>type</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Mainland France</td> <td style="border-right-style: solid;">France</td> <td style="border-right-style: solid;">France</td> <td>continental</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Corsica</td> <td style="border-right-style: solid;">France</td> <td style="border-right-style: solid;">France</td> <td>island</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Mainland USA</td> <td style="border-right-style: solid;">USA</td> <td style="border-right-style: solid;">Etats-Unis d'Amérique</td> <td>continental</td> </tr> <tr> <td style="border-right-style: solid;">Alaska</td> <td style="border-right-style: solid;">USA</td> <td style="border-right-style: solid;">Etats-Unis d'Amérique</td> <td>continental</td> </tr>
</table>
<p>With <b>sometimes-identical</b>, the output will be:</p> <h2>OUTPUT WITH SOMETIMES-IDENTICAL</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">country</td> <td style="border-right-style: solid;">country_fr</td> <td>type</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">France</td> <td style="border-right-style: solid;">France</td> <td></td> </tr> <tr> <td style="border-right-style: solid;">USA</td> <td style="border-right-style: solid;">Etats-Unis d'Amérique</td> <td>continental</td> </tr>
</table>
<p>The <b>name</b> field has been removed because it is distinct for each input feature. The <b>type</b> field appears as an output field, because at least for the USA, the two grouped input features that makes it have the same value. For France, its content is set to null, because its value is different in the two input features.</p>
<p>With <b>always-identical</b>, the output will be:</p> <h2>OUTPUT WITH ALWAYS-IDENTICAL</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">country</td> <td>country_fr</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">France</td> <td>France</td> </tr> <tr> <td style="border-right-style: solid;">USA</td> <td>Etats-Unis d'Amérique</td> </tr>
</table>
<p>The <b>type</b> field has been removed because its value is different in the two input features of France. <br/> <br/>
</p> <h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--append</b></dt> 
<dd>Whether appending features to existing layer(s) is allowed. This also creates the output dataset if it does not exist yet.</dd>
</dl><dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional dataset creation options that can be used to control particulars about the file created. For instance, the GeoPackage driver supports creation options to control the version. <p>May be repeated.</p> <p>The dataset creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Vector drivers</i> format specific documentation for legal creation options for each format.</p> <p>Note that dataset creation options are different from layer creation options.</p> </dd>
</dl><dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--lco, --layer-creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional layer creation options that can be used to control particulars about the layer created. For instance, the GeoPackage driver supports layer creation options to control the feature identifier or geometry column name, setting the identifier or description, etc. <p>May be repeated.</p> <p>The layer creation options available vary by format driver, and some simple formats have no layer creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Vector drivers</i> format specific documentation for legal creation options for each format.</p> <p>Note that layer creation options are different from dataset creation options.</p> </dd>
</dl><dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;</b></dt> 
<dd>Which output vector format to use. Allowed values may be given by <b>gdal --formats | grep vector | grep rw | sort</b></dd>
</dl><dl> 
<dt><b>--output-open-option, --output-oo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Added in version 3.12.  <p>Dataset open option for output dataset (format specific).</p> <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><dl> 
<dt><b>--overwrite-layer</b></dt> 
<dd>Whether overwriting the existing output vector layer is allowed.</dd>
</dl><dl> 
<dt><b>--skip-errors</b></dt> 
<dd>Added in version 3.12.  <p>Whether failures to write feature(s) should be ignored. Note that this option sets the size of the transaction unit to one feature at a time, which may cause severe slowdown when inserting into databases.</p> </dd>
</dl><dl> 
<dt><b>--update</b></dt> 
<dd>Whether to open an existing output dataset in update mode.</dd>
</dl><dl> 
<dt><b>--upsert</b></dt> 
<dd>Added in version 3.12.  <p>Variant of <i>--append</i> where the <i>OGRLayer::UpsertFeature()</i> operation is used to insert or update features instead of appending with <i>OGRLayer::CreateFeature()</i>.</p> <p>This is currently implemented only in a few drivers: <i>GPKG -- GeoPackage vector</i>, <i>Elasticsearch: Geographically Encoded Objects for Elasticsearch</i> and <i>MongoDBv3</i> (drivers that implement upsert expose the <i>GDAL_DCAP_UPSERT</i> capability).</p> <p>The upsert operation uses the FID of the input feature, when it is set (and the FID column name is not the empty string), as the key to update existing features. It is crucial to make sure that the FID in the source and target layers are consistent.</p> <p>For the GPKG driver, it is also possible to upsert features whose FID is unset or non-significant (the <b>--unset-fid</b> option of <i>gdal vector edit</i> can be used to ignore the FID from the source feature), when there is a UNIQUE column that is not the integer primary key.</p> </dd>
</dl><h2>AUTHOR</h2>
<p>Dan Baston &lt;dbaston@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
