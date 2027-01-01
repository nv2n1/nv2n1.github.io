---
title: "gdal-raster-info(1)"
name: "gdal-raster-info"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-info/"
description: "gdal-raster-info – Get information on a raster dataset"
---

<p>gdal-raster-info – Get information on a raster dataset</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster info [OPTIONS] &lt;INPUT&gt;
Return information on a raster dataset.
Positional arguments:
  -i, --dataset, --input &lt;INPUT&gt;                       Input raster dataset [required] [not available in pipelines]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format. OUTPUT-FORMAT=json|text
  --mm, --min-max                                      Compute minimum and maximum value
  --stats                                              Retrieve or compute statistics, using all pixels
                                                       Mutually exclusive with --approx-stats
  --approx-stats                                       Retrieve or compute statistics, using a subset of pixels
                                                       Mutually exclusive with --stats
  --hist                                               Retrieve or compute histogram
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]
  --no-gcp                                             Suppress ground control points list printing
  --no-md                                              Suppress metadata printing
  --no-ct                                              Suppress color table printing
  --no-fl                                              Suppress file list printing
  --checksum                                           Compute pixel checksum
  --list-metadata-domains, --list-mdd                  List all metadata domains available for the dataset
  --mdd, --metadata-domain &lt;METADATA-DOMAIN&gt;           Report metadata for the specified domain. 'all' can be used to report metadata in all domains
Esoteric Options:
  --no-nodata                                          Suppress retrieving nodata value
  --no-mask                                            Suppress mask band information
  --subdataset &lt;SUBDATASET&gt;                            Use subdataset of specified index (starting at 1), instead of the source dataset itself
  --crs-format &lt;CRS-FORMAT&gt;                            Which format to use to report CRS. CRS-FORMAT=AUTO|WKT2|PROJJSON (default: AUTO)</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster info</b> lists various information about a GDAL supported raster dataset, and returns them on the standard output stream when used from the command line, or in the <b>output</b> parameter when used from the API.</p>
<p>The following items will be reported (when known):</p> <ul> <li>The format driver used to access the file.</li> <li>Raster size (in pixels and lines).</li> <li>The coordinate system for the file (in short form AUTH_NAME:CODE when possible, or otherwise OGC WKT2:2019).</li> <li>The geotransform associated with the file (rotational coefficients are currently not reported).</li> <li>Corner coordinates in georeferenced, and if possible lat/long based on the full geotransform (but not GCPs).</li> <li>Ground control points.</li> <li>File wide (including subdatasets) metadata.</li> <li>Band data types.</li> <li>Band color interpretations.</li> <li>Band block size.</li> <li>Band descriptions.</li> <li>Band min/max values (internally known and possibly computed).</li> <li>Band checksum (if computation asked).</li> <li>Band NODATA value.</li> <li>Band overview resolutions available.</li> <li>Band unit type (i.e.. &quot;meters&quot; or &quot;feet&quot; for elevation bands).</li> <li>Band pseudo-color tables.</li>
</ul><p>Starting with GDAL 3.12, <b>gdal raster info</b> can be used as the last step of a pipeline.</p>
<p>The following options are available:</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--approx-stats</b></dt> 
<dd>Read and display image statistics. Force computation if no statistics are stored in an image. However, they may be computed based on overviews or a subset of all tiles. Useful if you are in a hurry and don't need precise stats.</dd>
</dl><dl> 
<dt><b>--checksum</b></dt> 
<dd>Force computation of the checksum for each band in the dataset.</dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format json|text</b></dt> 
<dd>Which output format to use. Default is JSON, and starting with GDAL 3.12, text when invoked from command line.</dd>
</dl><dl> 
<dt><b>--crs-format AUTO|WKT2|PROJJSON</b></dt> 
<dd>Added in version 3.13.  <p>Which format to use to report the CRS. In AUTO default mode, if the CRS can be captured with an authority name and code (known of PROJ), only a summary of the CRS, including its name, ID, type and area of use will be reported. Otherwise a full WKT2:2019 definition will be reported.</p> <p><b>NOTE:</b></p> </dd>
</dl> <p><i>--crs-format</i> can only be set when <i>--output-format</i> is set to <b>text</b>. The JSON text format includes both WKT2 and PROJJSON.</p><dl> 
<dt><b>--hist</b></dt> 
<dd>Report histogram information for all bands.</dd>
</dl><dl> 
<dt><b>--list-mdd</b></dt> 
<dd>List all metadata domains available for the dataset.</dd>
</dl><dl> 
<dt><b>--mdd, --metadata-domain &lt;domain&gt;|all</b></dt> 
<dd>adds metadata using: <p><b>domain</b> Report metadata for the specified domain.</p> <p><b>all</b> Report metadata for all domains.</p> </dd>
</dl><dl> 
<dt><b>--mm, --min-max</b></dt> 
<dd>Force computation of the actual min/max values for each band in the dataset.</dd>
</dl><dl> 
<dt><b>--no-ct</b></dt> 
<dd>Suppress printing of color table.</dd>
</dl><dl> 
<dt><b>--no-fl</b></dt> 
<dd>Only display the first file of the file list.</dd>
</dl><dl> 
<dt><b>--no-gcp</b></dt> 
<dd>Suppress ground control points list printing. It may be useful for datasets with huge amount of GCPs, such as L1B AVHRR or HDF4 MODIS which contain thousands of them.</dd>
</dl><dl> 
<dt><b>--no-mask</b></dt> 
<dd>Suppress band mask printing. Is implied if <i>--no-nodata</i> is specified.</dd>
</dl><dl> 
<dt><b>--no-md</b></dt> 
<dd>Suppress metadata printing. Some datasets may contain a lot of metadata strings.</dd>
</dl><dl> 
<dt><b>--no-nodata</b></dt> 
<dd>Suppress nodata printing. Implies <i>--no-mask</i>. <p>Can be useful for example when querying a remove GRIB2 dataset that has an index .idx side-car file, together with <i>--no-md</i></p> </dd>
</dl><dl> 
<dt><b>--stats</b></dt> 
<dd>Read and display image statistics. Force computation if no statistics are stored in an image.</dd>
</dl><dl> 
<dt><b>--subdataset &lt;n&gt;</b></dt> 
<dd>If the input dataset contains several subdatasets read and display a subdataset with specified <b>n</b> number (starting from 1). This is an alternative of giving the full subdataset name.</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Getting information on the file utmsmall.tif as text output</h3> 
<pre>$ gdal raster info utmsmall.tif
Driver: GTiff/GeoTIFF
Files: utmsmall.tif
Size is 100, 100
Coordinate Reference System:
  - name: NAD27 / UTM zone 11N
  - ID: EPSG:26711
  - type: Projected
  - projection type: Transverse Mercator
  - units: metre
Data axis to CRS axis mapping: 1,2
Origin = (440720.000000000000000,3751320.000000000000000)
Pixel Size = (60.000000000000000,-60.000000000000000)
Metadata:
  AREA_OR_POINT=Area
Image Structure Metadata:
  INTERLEAVE=BAND
Corner Coordinates:
Upper Left  (  440720.000, 3751320.000) (117d38'28.21&quot;W, 33d54' 8.47&quot;N)
Lower Left  (  440720.000, 3745320.000) (117d38'26.75&quot;W, 33d50'53.66&quot;N)
Upper Right (  446720.000, 3751320.000) (117d34'34.59&quot;W, 33d54' 9.62&quot;N)
Lower Right (  446720.000, 3745320.000) (117d34'33.28&quot;W, 33d50'54.82&quot;N)
Center      (  443720.000, 3748320.000) (117d36'30.71&quot;W, 33d52'31.66&quot;N)
Band 1 Block=100x81 Type=Byte, ColorInterp=Gray
</pre>
<h3>Example 2: Getting information on the file utmsmall.tif as JSON output, including statistics</h3> 
<pre>$ gdal raster info --format=JSON --stats utmsmall.tif
{
  &quot;description&quot;:&quot;utmsmall.tif&quot;,
  &quot;driverShortName&quot;:&quot;GTiff&quot;,
  &quot;driverLongName&quot;:&quot;GeoTIFF&quot;,
  &quot;files&quot;:[
    &quot;utmsmall.tif&quot;
  ],
  &quot;size&quot;:[
    100,
    100
  ],
  &quot;coordinateSystem&quot;:{
    &quot;wkt&quot;:&quot;PROJCRS[\&quot;NAD27 / UTM zone 11N\&quot;,\n    BASEGEOGCRS[\&quot;NAD27\&quot;,\n        DATUM[\&quot;North American Datum 1927\&quot;,\n            ELLIPSOID[\&quot;Clarke 1866\&quot;,6378206.4,294.978698213898,\n                LENGTHUNIT[\&quot;metre\&quot;,1]]],\n        PRIMEM[\&quot;Greenwich\&quot;,0,\n            ANGLEUNIT[\&quot;degree\&quot;,0.0174532925199433]],\n        ID[\&quot;EPSG\&quot;,4267]],\n    CONVERSION[\&quot;Transverse Mercator\&quot;,\n        METHOD[\&quot;Transverse Mercator\&quot;,\n            ID[\&quot;EPSG\&quot;,9807]],\n        PARAMETER[\&quot;Latitude of natural origin\&quot;,0,\n            ANGLEUNIT[\&quot;degree\&quot;,0.0174532925199433],\n            ID[\&quot;EPSG\&quot;,8801]],\n        PARAMETER[\&quot;Longitude of natural origin\&quot;,-117,\n            ANGLEUNIT[\&quot;degree\&quot;,0.0174532925199433],\n            ID[\&quot;EPSG\&quot;,8802]],\n        PARAMETER[\&quot;Scale factor at natural origin\&quot;,0.9996,\n            SCALEUNIT[\&quot;unity\&quot;,1],\n            ID[\&quot;EPSG\&quot;,8805]],\n        PARAMETER[\&quot;False easting\&quot;,500000,\n            LENGTHUNIT[\&quot;metre\&quot;,1],\n            ID[\&quot;EPSG\&quot;,8806]],\n        PARAMETER[\&quot;False northing\&quot;,0,\n            LENGTHUNIT[\&quot;metre\&quot;,1],\n            ID[\&quot;EPSG\&quot;,8807]]],\n    CS[Cartesian,2],\n        AXIS[\&quot;easting\&quot;,east,\n            ORDER[1],\n            LENGTHUNIT[\&quot;metre\&quot;,1]],\n        AXIS[\&quot;northing\&quot;,north,\n            ORDER[2],\n            LENGTHUNIT[\&quot;metre\&quot;,1]],\n    ID[\&quot;EPSG\&quot;,26711]]&quot;,
    &quot;dataAxisToSRSAxisMapping&quot;:[
      1,
      2
    ]
  },
  &quot;geoTransform&quot;:[
    440720.0,
    60.0,
    0.0,
    3751320.0,
    0.0,
    -60.0
  ],
  &quot;metadata&quot;:{
    &quot;&quot;:{
      &quot;AREA_OR_POINT&quot;:&quot;Area&quot;
    },
    &quot;IMAGE_STRUCTURE&quot;:{
      &quot;INTERLEAVE&quot;:&quot;BAND&quot;
    }
  },
  &quot;cornerCoordinates&quot;:{
    &quot;upperLeft&quot;:[
      440720.0,
      3751320.0
    ],
    &quot;lowerLeft&quot;:[
      440720.0,
      3745320.0
    ],
    &quot;lowerRight&quot;:[
      446720.0,
      3745320.0
    ],
    &quot;upperRight&quot;:[
      446720.0,
      3751320.0
    ],
    &quot;center&quot;:[
      443720.0,
      3748320.0
    ]
  },
  &quot;wgs84Extent&quot;:{
    &quot;type&quot;:&quot;Polygon&quot;,
    &quot;coordinates&quot;:[
      [
        [
          -117.6420428,
          33.9023684
        ],
        [
          -117.6416377,
          33.848257
        ],
        [
          -117.5767844,
          33.8485775
        ],
        [
          -117.5771485,
          33.9026895
        ],
        [
          -117.6420428,
          33.9023684
        ]
      ]
    ]
  },
  &quot;bands&quot;:[
    {
      &quot;band&quot;:1,
      &quot;block&quot;:[
        100,
        81
      ],
      &quot;type&quot;:&quot;Byte&quot;,
      &quot;colorInterpretation&quot;:&quot;Gray&quot;,
      &quot;minimum&quot;:0.0,
      &quot;maximum&quot;:255.0,
      &quot;mean&quot;:154.621,
      &quot;stdDev&quot;:54.251,
      &quot;metadata&quot;:{
        &quot;&quot;:{
          &quot;STATISTICS_MINIMUM&quot;:&quot;0&quot;,
          &quot;STATISTICS_MAXIMUM&quot;:&quot;255&quot;,
          &quot;STATISTICS_MEAN&quot;:&quot;154.6212&quot;,
          &quot;STATISTICS_STDDEV&quot;:&quot;54.250980733624&quot;,
          &quot;STATISTICS_VALID_PERCENT&quot;:&quot;100&quot;
        }
      }
    }
  ],
  &quot;stac&quot;:{
    &quot;proj:shape&quot;:[
      100,
      100
    ],
    &quot;proj:wkt2&quot;:&quot;PROJCRS[\&quot;NAD27 / UTM zone 11N\&quot;,\n    BASEGEOGCRS[\&quot;NAD27\&quot;,\n        DATUM[\&quot;North American Datum 1927\&quot;,\n            ELLIPSOID[\&quot;Clarke 1866\&quot;,6378206.4,294.978698213898,\n                LENGTHUNIT[\&quot;metre\&quot;,1]]],\n        PRIMEM[\&quot;Greenwich\&quot;,0,\n            ANGLEUNIT[\&quot;degree\&quot;,0.0174532925199433]],\n        ID[\&quot;EPSG\&quot;,4267]],\n    CONVERSION[\&quot;Transverse Mercator\&quot;,\n        METHOD[\&quot;Transverse Mercator\&quot;,\n            ID[\&quot;EPSG\&quot;,9807]],\n        PARAMETER[\&quot;Latitude of natural origin\&quot;,0,\n            ANGLEUNIT[\&quot;degree\&quot;,0.0174532925199433],\n            ID[\&quot;EPSG\&quot;,8801]],\n        PARAMETER[\&quot;Longitude of natural origin\&quot;,-117,\n            ANGLEUNIT[\&quot;degree\&quot;,0.0174532925199433],\n            ID[\&quot;EPSG\&quot;,8802]],\n        PARAMETER[\&quot;Scale factor at natural origin\&quot;,0.9996,\n            SCALEUNIT[\&quot;unity\&quot;,1],\n            ID[\&quot;EPSG\&quot;,8805]],\n        PARAMETER[\&quot;False easting\&quot;,500000,\n            LENGTHUNIT[\&quot;metre\&quot;,1],\n            ID[\&quot;EPSG\&quot;,8806]],\n        PARAMETER[\&quot;False northing\&quot;,0,\n            LENGTHUNIT[\&quot;metre\&quot;,1],\n            ID[\&quot;EPSG\&quot;,8807]]],\n    CS[Cartesian,2],\n        AXIS[\&quot;easting\&quot;,east,\n            ORDER[1],\n            LENGTHUNIT[\&quot;metre\&quot;,1]],\n        AXIS[\&quot;northing\&quot;,north,\n            ORDER[2],\n            LENGTHUNIT[\&quot;metre\&quot;,1]],\n    ID[\&quot;EPSG\&quot;,26711]]&quot;,
    &quot;proj:epsg&quot;:26711,
    &quot;proj:projjson&quot;:{
      &quot;$schema&quot;:&quot;https://proj.org/schemas/v0.7/projjson.schema.json&quot;,
      &quot;type&quot;:&quot;ProjectedCRS&quot;,
      &quot;name&quot;:&quot;NAD27 / UTM zone 11N&quot;,
      &quot;base_crs&quot;:{
        &quot;name&quot;:&quot;NAD27&quot;,
        &quot;datum&quot;:{
          &quot;type&quot;:&quot;GeodeticReferenceFrame&quot;,
          &quot;name&quot;:&quot;North American Datum 1927&quot;,
          &quot;ellipsoid&quot;:{
            &quot;name&quot;:&quot;Clarke 1866&quot;,
            &quot;semi_major_axis&quot;:6378206.4,
            &quot;inverse_flattening&quot;:294.978698213898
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
          &quot;code&quot;:4267
        }
      },
      &quot;conversion&quot;:{
        &quot;name&quot;:&quot;Transverse Mercator&quot;,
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
            &quot;value&quot;:0,
            &quot;unit&quot;:&quot;degree&quot;,
            &quot;id&quot;:{
              &quot;authority&quot;:&quot;EPSG&quot;,
              &quot;code&quot;:8801
            }
          },
          {
            &quot;name&quot;:&quot;Longitude of natural origin&quot;,
            &quot;value&quot;:-117,
            &quot;unit&quot;:&quot;degree&quot;,
            &quot;id&quot;:{
              &quot;authority&quot;:&quot;EPSG&quot;,
              &quot;code&quot;:8802
            }
          },
          {
            &quot;name&quot;:&quot;Scale factor at natural origin&quot;,
            &quot;value&quot;:0.9996,
            &quot;unit&quot;:&quot;unity&quot;,
            &quot;id&quot;:{
              &quot;authority&quot;:&quot;EPSG&quot;,
              &quot;code&quot;:8805
            }
          },
          {
            &quot;name&quot;:&quot;False easting&quot;,
            &quot;value&quot;:500000,
            &quot;unit&quot;:&quot;metre&quot;,
            &quot;id&quot;:{
              &quot;authority&quot;:&quot;EPSG&quot;,
              &quot;code&quot;:8806
            }
          },
          {
            &quot;name&quot;:&quot;False northing&quot;,
            &quot;value&quot;:0,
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
            &quot;abbreviation&quot;:&quot;&quot;,
            &quot;direction&quot;:&quot;east&quot;,
            &quot;unit&quot;:&quot;metre&quot;
          },
          {
            &quot;name&quot;:&quot;Northing&quot;,
            &quot;abbreviation&quot;:&quot;&quot;,
            &quot;direction&quot;:&quot;north&quot;,
            &quot;unit&quot;:&quot;metre&quot;
          }
        ]
      },
      &quot;id&quot;:{
        &quot;authority&quot;:&quot;EPSG&quot;,
        &quot;code&quot;:26711
      }
    },
    &quot;proj:transform&quot;:[
      60.0,
      0.0,
      440720.0,
      0.0,
      -60.0,
      3751320.0
    ],
    &quot;raster:bands&quot;:[
      {
        &quot;data_type&quot;:&quot;uint8&quot;,
        &quot;stats&quot;:{
          &quot;minimum&quot;:0.0,
          &quot;maximum&quot;:255.0,
          &quot;mean&quot;:154.621,
          &quot;stddev&quot;:54.251
        }
      }
    ],
    &quot;eo:bands&quot;:[
      {
        &quot;name&quot;:&quot;b1&quot;,
        &quot;description&quot;:&quot;Gray&quot;
      }
    ]
  }
}
</pre>
<h3>Example 3: Check if a remote GeoTIFF is a COG</h3>
<p>Search for <b>LAYOUT=COG</b> in the <b>Image Structure Metadata</b>. The example below uses <i>jq</i> and returns <i>true</i> if the remote image is a COG. Bash</p> 
<pre>$ gdal raster info https://sentinel-cogs.s3.us-west-2.amazonaws.com/sentinel-s2-l2a-cogs/36/Q/WD/2020/7/S2A_36QWD_20200701_0_L2A/TCI.tif --of=JSON \
| jq '.metadata.IMAGE_STRUCTURE.LAYOUT == &quot;COG&quot;'
</pre>
<p><br/>
PowerShell</p>
<pre>&gt; gdal raster info https://sentinel-cogs.s3.us-west-2.amazonaws.com/sentinel-s2-l2a-cogs/36/Q/WD/2020/7/S2A_36QWD_20200701_0_L2A/TCI.tif --of=JSON `
| jq '.metadata.IMAGE_STRUCTURE.LAYOUT == \&quot;COG\&quot;'
</pre>
<h3>Example 4: Return the CRS used by the raster using jq</h3>
<p>Bash</p> 
<pre>gdal raster info in.tif --of json | jq -r '.stac.&quot;proj:projjson&quot;.id | .authority + &quot;:&quot; + (.code|tostring)'
</pre>
<p><br/>
PowerShell</p>
<pre>gdal raster info in.tif --of json | jq -r '.stac.\&quot;proj:projjson\&quot;.id | .authority + \&quot;:\&quot; + (.code|tostring)'
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
