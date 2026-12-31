---

title: "gdalinfo(1)"
name: "gdalinfo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdalinfo/"
description: "gdalinfo – Lists various information about a GDAL supported raster dataset"
---

<p>gdalinfo – Lists various information about a GDAL supported raster dataset</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdalinfo [--help] [--long-usage] [--help-general]
                [-json] [-mm]
                [[-stats]|[-approx_stats]]
                [-hist]
                [-nogcp] [-nomd] [-norat] [-noct] [-nofl] [-nonodata] [-nomask]
                [-checksum] [-listmdd] [-proj4]
                [-wkt_format &lt;WKT1|WKT1_ESRI|WKT2|WKT2_2015|WKT2_2018|WKT2_2019&gt;]
                [-sd &lt;n&gt;] [-oo &lt;NAME&gt;=&lt;VALUE&gt;]... [-if &lt;format&gt;]...
                [-mdd &lt;domain&gt;|all]
                &lt;dataset_name&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>gdalinfo</b> program lists various information about a GDAL supported raster dataset.</p>
<p>The following command line parameters can appear in any order</p>
<p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal raster info</i>.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-json</b></dt> 
<dd>Display the output in json format. Since GDAL 3.6, this includes key-value pairs useful for building a <i>STAC item</i> , including statistics and histograms if <b>-stats</b> or <b>-hist</b> flags are passed, respectively.</dd>
</dl><dl> 
<dt><b>-mm</b></dt> 
<dd>Force computation of the actual min/max values for each band in the dataset.</dd>
</dl><dl> 
<dt><b>-stats</b></dt> 
<dd>Read and display image statistics. Force computation if no statistics are stored in an image.</dd>
</dl><dl> 
<dt><b>-approx_stats</b></dt> 
<dd>Read and display image statistics. Force computation if no statistics are stored in an image. However, they may be computed based on overviews or a subset of all tiles. Useful if you are in a hurry and don't need precise stats.</dd>
</dl><dl> 
<dt><b>-hist</b></dt> 
<dd>Report histogram information for all bands.</dd>
</dl><dl> 
<dt><b>-nogcp</b></dt> 
<dd>Suppress ground control points list printing. It may be useful for datasets with huge amount of GCPs, such as L1B AVHRR or HDF4 MODIS which contain thousands of them.</dd>
</dl><dl> 
<dt><b>-nomd</b></dt> 
<dd>Suppress metadata printing. Some datasets may contain a lot of metadata strings.</dd>
</dl><dl> 
<dt><b>-norat</b></dt> 
<dd>Suppress printing of raster attribute table.</dd>
</dl><dl> 
<dt><b>-noct</b></dt> 
<dd>Suppress printing of color table.</dd>
</dl><dl> 
<dt><b>-nonodata</b></dt> 
<dd>Added in version 3.10.  <p>Suppress nodata printing. Implies <i>-nomask</i>.</p> <p>Can be useful for example when querying a remove GRIB2 dataset that has an index .idx side-car file, together with <i>-nomd</i></p> </dd>
</dl><dl> 
<dt><b>-nomask</b></dt> 
<dd>Added in version 3.10.  <p>Suppress band mask printing. Is implied if <i>-nonodata</i> is specified.</p> </dd>
</dl><dl> 
<dt><b>-checksum</b></dt> 
<dd>Force computation of the checksum for each band in the dataset.</dd>
</dl><dl> 
<dt><b>-listmdd</b></dt> 
<dd>List all metadata domains available for the dataset.</dd>
</dl><dl> 
<dt><b>-mdd &lt;domain&gt;|all</b></dt> 
<dd>adds metadata using: <p><b>domain</b> Report metadata for the specified domain.</p> <p><b>all</b> Report metadata for all domains.</p> </dd>
</dl><dl> 
<dt><b>-nofl</b></dt> 
<dd>Only display the first file of the file list.</dd>
</dl><dl> 
<dt><b>-wkt_format WKT1|WKT1_ESRI|WKT2|WKT2_2015|WKT2_2018|WKT2_2019</b></dt> 
<dd>WKT format used to display the SRS. Currently the supported values are: <p><b>WKT1</b></p> <p><b>WKT1_ESRI</b></p> <p><b>WKT2</b> (latest WKT version, currently <i>WKT2_2019</i>)</p> <p><b>WKT2_2015</b></p> <p><b>WKT2_2018</b> (deprecated)</p> <p><b>WKT2_2019</b></p> <p>Added in version 3.0.0.</p>  </dd>
</dl><dl> 
<dt><b>-sd &lt;n&gt;</b></dt> 
<dd>If the input dataset contains several subdatasets read and display a subdataset with specified <b>n</b> number (starting from 1). This is an alternative of giving the full subdataset name.</dd>
</dl><dl> 
<dt><b>-proj4</b></dt> 
<dd>Report a PROJ.4 string corresponding to the file's coordinate system.</dd>
</dl><dl> 
<dt><b>-oo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific).</dd>
</dl><dl> 
<dt><b>-if &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>Added in version 3.2.</p>  </dd>
</dl><p>The gdalinfo will report all of the following (if known):</p> <ul> <li>The format driver used to access the file.</li> <li>Raster size (in pixels and lines).</li> <li>The coordinate system for the file (in OGC WKT).</li> <li>The geotransform associated with the file (rotational coefficients are currently not reported).</li> <li>Corner coordinates in georeferenced, and if possible lat/long based on the full geotransform (but not GCPs).</li> <li>Ground control points.</li> <li>File wide (including subdatasets) metadata.</li> <li>Band data types.</li> <li>Band color interpretations.</li> <li>Band block size.</li> <li>Band descriptions.</li> <li>Band min/max values (internally known and possibly computed).</li> <li>Band checksum (if computation asked).</li> <li>Band NODATA value.</li> <li>Band overview resolutions available.</li> <li>Band unit type (i.e.. &quot;meters&quot; or &quot;feet&quot; for elevation bands).</li> <li>Band pseudo-color tables.</li>
</ul><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>C API</h2>
<p>This utility is also callable from C with <i>GDALInfo()</i>.</p> <h2>EXAMPLES</h2> <h3>Example 1: Default output format</h3> 
<pre>$ gdalinfo utmsmall.tif
Driver: GTiff/GeoTIFF
Files: utmsmall.tif
Size is 100, 100
Coordinate System is:
PROJCRS[&quot;NAD27 / UTM zone 11N&quot;,
    BASEGEOGCRS[&quot;NAD27&quot;,
        DATUM[&quot;North American Datum 1927&quot;,
            ELLIPSOID[&quot;Clarke 1866&quot;,6378206.4,294.978698213898,
                LENGTHUNIT[&quot;metre&quot;,1]]],
        PRIMEM[&quot;Greenwich&quot;,0,
            ANGLEUNIT[&quot;degree&quot;,0.0174532925199433]],
        ID[&quot;EPSG&quot;,4267]],
    CONVERSION[&quot;Transverse Mercator&quot;,
        METHOD[&quot;Transverse Mercator&quot;,
            ID[&quot;EPSG&quot;,9807]],
        PARAMETER[&quot;Latitude of natural origin&quot;,0,
            ANGLEUNIT[&quot;degree&quot;,0.0174532925199433],
            ID[&quot;EPSG&quot;,8801]],
        PARAMETER[&quot;Longitude of natural origin&quot;,-117,
            ANGLEUNIT[&quot;degree&quot;,0.0174532925199433],
            ID[&quot;EPSG&quot;,8802]],
        PARAMETER[&quot;Scale factor at natural origin&quot;,0.9996,
            SCALEUNIT[&quot;unity&quot;,1],
            ID[&quot;EPSG&quot;,8805]],
        PARAMETER[&quot;False easting&quot;,500000,
            LENGTHUNIT[&quot;metre&quot;,1],
            ID[&quot;EPSG&quot;,8806]],
        PARAMETER[&quot;False northing&quot;,0,
            LENGTHUNIT[&quot;metre&quot;,1],
            ID[&quot;EPSG&quot;,8807]]],
    CS[Cartesian,2],
        AXIS[&quot;easting&quot;,east,
            ORDER[1],
            LENGTHUNIT[&quot;metre&quot;,1]],
        AXIS[&quot;northing&quot;,north,
            ORDER[2],
            LENGTHUNIT[&quot;metre&quot;,1]],
    ID[&quot;EPSG&quot;,26711]]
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
<h3>Example 2: JSON output</h3>
<p>For corner coordinates formatted as decimal degree instead of the above degree, minute, second, inspect the <b>wgs84Extent</b> member of <b>gdalinfo -json</b>:</p>
<p>Example of JSON output with <b>gdalinfo -json utmsmall.tif</b>:</p> 
<pre>{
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
      &quot;metadata&quot;:{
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
        &quot;data_type&quot;:&quot;uint8&quot;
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
<h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
