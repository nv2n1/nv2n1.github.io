---
title: "csvjson(1)"
name: "csvjson"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csvjson/"
description: "csvjson – csvjson Documentation"
---

<p>csvjson – csvjson Documentation</p> <h2>DESCRIPTION</h2>
<p>Converts a CSV file into JSON or GeoJSON (depending on flags):</p> 
<pre>usage: csvjson [-h] [-d DELIMITER] [-t] [-q QUOTECHAR] [-u {0,1,2,3}] [-b]
               [-p ESCAPECHAR] [-z FIELD_SIZE_LIMIT] [-e ENCODING] [-L LOCALE]
               [-S] [--blanks] [--null-value NULL_VALUES [NULL_VALUES ...]]
               [--date-format DATE_FORMAT] [--datetime-format DATETIME_FORMAT]
               [-H] [-K SKIP_LINES] [-v] [-l] [--zero] [-V] [-i INDENT]
               [-k KEY] [--lat LAT] [--lon LON] [--type TYPE]
               [--geometry GEOMETRY] [--crs CRS] [--no-bbox] [--stream]
               [-y SNIFF_LIMIT] [-I]
               [FILE]
Convert a CSV file into JSON (or GeoJSON).
positional arguments:
  FILE                  The CSV file to operate on. If omitted, will accept
                        input as piped data via STDIN.
optional arguments:
  -h, --help            show this help message and exit
  -i INDENT, --indent INDENT
                        Indent the output JSON this many spaces. Disabled by
                        default.
  -k KEY, --key KEY     Output JSON as an object keyed by a given column, KEY,
                        rather than as an array. All column values must be
                        unique. If --lat and --lon are specified, this column
                        is used as the GeoJSON Feature ID.
  --lat LAT             A column index or name containing a latitude. Output
                        will be GeoJSON instead of JSON. Requires --lon.
  --lon LON             A column index or name containing a longitude. Output
                        will be GeoJSON instead of JSON. Requires --lat.
  --type TYPE           A column index or name containing a GeoJSON type.
                        Output will be GeoJSON instead of JSON. Requires --lat
                        and --lon.
  --geometry GEOMETRY   A column index or name containing a GeoJSON geometry.
                        Output will be GeoJSON instead of JSON. Requires --lat
                        and --lon.
  --crs CRS             A coordinate reference system string to be included
                        with GeoJSON output. Requires --lat and --lon.
  --no-bbox             Disable the calculation of a bounding box.
  --stream              Output JSON as a stream of newline-separated objects,
                        rather than an as an array.
  -y SNIFF_LIMIT, --snifflimit SNIFF_LIMIT
                        Limit CSV dialect sniffing to the specified number of
                        bytes. Specify &quot;0&quot; to disable sniffing entirely, or
                        &quot;-1&quot; to sniff the entire file.
  -I, --no-inference    Disable type inference (and --locale, --date-format,
                        --datetime-format, --no-leading-zeroes) when parsing
                        the input.
</pre>
<p>See also: <i>Arguments common to all tools</i>.</p> <h2>EXAMPLES</h2>
<p>Convert veteran's education dataset to JSON keyed by state abbreviation:</p> 
<pre>$ csvjson -k &quot;State Abbreviate&quot; -i 4 examples/realdata/FY09_EDU_Recipients_by_State.csv
{
    &quot;AL&quot;: {
        &quot;State Name&quot;: &quot;ALABAMA&quot;,
        &quot;State Abbreviate&quot;: &quot;AL&quot;,
        &quot;Code&quot;: 1.0,
        &quot;Montgomery GI Bill-Active Duty&quot;: 6718.0,
        &quot;Montgomery GI Bill- Selective Reserve&quot;: 1728.0,
        &quot;Dependents' Educational Assistance&quot;: 2703.0,
        &quot;Reserve Educational Assistance Program&quot;: 1269.0,
        &quot;Post-Vietnam Era Veteran's Educational Assistance Program&quot;: 8.0,
        &quot;TOTAL&quot;: 12426.0,
        &quot;j&quot;: null
    },
    &quot;...&quot;: {
        &quot;...&quot;: &quot;...&quot;
    }
}
</pre>
<p>Convert locations of public art into GeoJSON:</p> 
<pre>$ csvjson --lat latitude --lon longitude --k slug --crs EPSG:4269 -i 4 examples/test_geo.csv
{
    &quot;type&quot;: &quot;FeatureCollection&quot;,
    &quot;bbox&quot;: [
        -95.334619,
        32.299076986939205,
        -95.250699,
        32.351434
    ],
    &quot;crs&quot;: {
        &quot;type&quot;: &quot;name&quot;,
        &quot;properties&quot;: {
            &quot;name&quot;: &quot;EPSG:4269&quot;
        }
    },
    &quot;features&quot;: [
        {
            &quot;type&quot;: &quot;Feature&quot;,
            &quot;id&quot;: &quot;dcl&quot;,
            &quot;geometry&quot;: {
                &quot;type&quot;: &quot;Point&quot;,
                &quot;coordinates&quot;: [
                    -95.30181,
                    32.35066
                ]
            },
            &quot;properties&quot;: {
                &quot;title&quot;: &quot;Downtown Coffee Lounge&quot;,
                &quot;artist&quot;: null,
                &quot;description&quot;: &quot;In addition to being the only coffee shop in downtown Tyler, DCL also features regular exhibitions of work by local artists.&quot;,
                &quot;install_date&quot;: null,
                &quot;address&quot;: &quot;200 West Erwin Street&quot;,
                &quot;type&quot;: &quot;Gallery&quot;,
                &quot;photo_url&quot;: null,
                &quot;photo_credit&quot;: null,
                &quot;last_seen_date&quot;: &quot;2012-03-30&quot;
            }
        },
        {
            &quot;...&quot;: &quot;...&quot;
        }
    ],
    &quot;crs&quot;: {
        &quot;type&quot;: &quot;name&quot;,
        &quot;properties&quot;: {
            &quot;name&quot;: &quot;EPSG:4269&quot;
        }
    }
}
</pre>
<h2>AUTHOR</h2>
<p>Christopher Groskopf and contributors</p> <h2>COPYRIGHT</h2>
<p>2016, Christopher Groskopf and James McKinney</p>
