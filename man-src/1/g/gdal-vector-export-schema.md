---
title: "gdal-vector-export-schema(1)"
name: "gdal-vector-export-schema"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vector-export-schema/"
description: "gdal-vector-export-schema – Export the OGR_SCHEMA from a vector dataset"
---

<p>gdal-vector-export-schema – Export the OGR_SCHEMA from a vector dataset</p>
<p>Added in version 3.13.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vector export-schema [OPTIONS] &lt;INPUT&gt;...
Export the OGR_SCHEMA from a vector dataset.
Positional arguments:
  -i, --dataset, --input &lt;INPUT&gt;            Input vector datasets [may be repeated] [required]
Common Options:
  -h, --help                                Display help message and exit
  --json-usage                              Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                    Configuration option [may be repeated]
Options:
  -l, --layer, --input-layer &lt;INPUT-LAYER&gt;  Input layer name [may be repeated]
Advanced Options:
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;         Open options [may be repeated]
  --if, --input-format &lt;INPUT-FORMAT&gt;       Input formats [may be repeated]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal vector export-schema</b> exports the <b>OGR_SCHEMA</b> from a GDAL-supported vector dataset, and returns it on the standard output stream when used from the command line, or in the <b>output</b> parameter when used from the API.</p>
<p><b>OGR_SCHEMA</b> is a JSON object describing the structure of a vector dataset according to the schema definition at <i>ogr_fields_override.schema.json</i></p>
<p><b>gdal vector export-schema</b> can be used as the last step of a pipeline.</p>
<p>The following options are available:</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>-l, --layer, --input-layer &lt;INPUT-LAYER&gt;</b></dt> 
<dd>Name of one or more layers to inspect. If no layer names are passed, then all layers will be selected.</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Extracting the OGR_SCHEMA from the file poly.gpkg</h3> 
<pre>gdal vector export-schema poly.gpkg
</pre>
<h3>Example 2: Save the OGR_SCHEMA to a file</h3>
<p>When using Windows PowerShell 5.1, redirecting output with <b>&gt;</b> or <b>Out-File -Encoding utf8</b> produces UTF-8 with a BOM (Byte Order Mark). When using the schema with <i>gdal vector create</i> it may fail with <b>ERROR 1: JSON parsing error: unexpected character (at offset 0)</b>.</p>
<p>In PowerShell 5.1, use <b>-Encoding ascii</b> for JSON output that contains no non-ASCII characters. Bash</p> 
<pre>gdal vector export-schema natural_earth_vector.gpkg --layer &quot;ne_50m_admin_0_countries&quot; &gt; countries.json
</pre>
<p><br/>
PowerShell</p>
<pre># PowerShell 5.1
gdal vector export-schema natural_earth_vector.gpkg --layer &quot;ne_50m_admin_0_countries&quot; | Out-File countries.json -Encoding ascii
# PowerShell 7+
gdal vector export-schema natural_earth_vector.gpkg --layer &quot;ne_50m_admin_0_countries&quot; | Out-File countries.json -Encoding utf8
</pre>
<h3>Example 3: Validate an OGR_SCHEMA file using Python</h3>
<p>Validate against the latest version of the schema definition at <i>ogr_fields_override.schema.json</i> using the Python package <i>check-jsonschema</i> available on PyPI.</p> 
<pre>$ pip install check-jsonschema
$ check-jsonschema --schemafile https://raw.githubusercontent.com/OSGeo/gdal/master/ogr/data/ogr_fields_override.schema.json countries.json --verbose
</pre>
<h3>Example 4: Create an OGR_SCHEMA at the end of a pipeline</h3>
<p>This example renames the field <b>pop_est</b> to <b>estimated_population</b> and changes its type from <b>Real</b> to <b>Integer</b>, before exporting the resulting OGR_SCHEMA. Bash</p> 
<pre>gdal vector pipeline \
    ! read natural_earth_vector.gpkg --layer ne_50m_admin_0_countries \
    ! sql --sql &quot;SELECT geom,name,abbrev,pop_est AS estimated_population FROM ne_50m_admin_0_countries&quot; --output-layer &quot;countries&quot; \
    ! set-field-type --field-name &quot;estimated_population&quot; --field-type Integer \
    ! export-schema
</pre>
<p><br/>
PowerShell</p>
<pre>gdal vector pipeline `
    ! read natural_earth_vector.gpkg --layer ne_50m_admin_0_countries `
    ! sql --sql &quot;SELECT geom,name,abbrev,pop_est AS estimated_population FROM ne_50m_admin_0_countries&quot; --output-layer &quot;countries&quot; `
    ! set-field-type --field-name &quot;estimated_population&quot; --field-type Integer `
    ! export-schema
</pre>
<h2>AUTHOR</h2>
<p>Alessandro Pasotti &lt;elpaso@itopen.it&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
