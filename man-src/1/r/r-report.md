---
title: "r.report(1)"
name: "r-report"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-report/"
description: "r.report – Reports statistics for raster maps."
---

<p><i></i><b>r.report</b> - Reports statistics for raster maps.</p> <h2>KEYWORDS</h2>
<p>raster, statistics</p> <h2>SYNOPSIS</h2>
<p>r.report r.report --help r.report [-hfenaci] map=name[,name,...] [units=string[,string,...]] [output=name] [null_value=string] [page_length=integer] [page_width=integer] [nsteps=integer] [sort=string] format=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-h</b></dt> 
<dd>Suppress page headers</dd> 
<dt><b>-f</b></dt> 
<dd>Use formfeeds between pages</dd> 
<dt><b>-e</b></dt> 
<dd>Scientific format</dd> 
<dt><b>-n</b></dt> 
<dd>Do not report no data value</dd> 
<dt><b>-a</b></dt> 
<dd>Do not report cells where all maps have no data</dd> 
<dt><b>-c</b></dt> 
<dd>Report for cats floating-point ranges (floating-point maps only)</dd> 
<dt><b>-i</b></dt> 
<dd>Read floating-point map as integer (use map’s quant rules)</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of raster map(s) to report on</dd> 
<dt><b>units</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Units to report <br/> Options: <i>miles, meters, kilometers, acres, hectares, cells, percent</i> <br/> Default: <i>cells,percent</i> <br/> <b>miles</b>: area in square miles <br/> <b>meters</b>: area in square meters <br/> <b>kilometers</b>: area in square kilometers <br/> <b>acres</b>: area in acres <br/> <b>hectares</b>: area in hectares <br/> <b>cells</b>: number of cells <br/> <b>percent</b>: percent cover</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file to hold the report <br/> If no output file given report is printed to standard output</dd> 
<dt><b>null_value</b>=<i>string</i></dt> 
<dd>String representing NULL value <br/> Default: <i>*</i></dd> 
<dt><b>page_length</b>=<i>integer</i></dt> 
<dd>Page length <br/> Default: <i>0</i></dd> 
<dt><b>page_width</b>=<i>integer</i></dt> 
<dd>Page width <br/> Default: <i>79</i></dd> 
<dt><b>nsteps</b>=<i>integer</i></dt> 
<dd>Number of floating-point subranges to collect stats from <br/> Default: <i>255</i></dd> 
<dt><b>sort</b>=<i>string</i></dt> 
<dd>Sort output statistics by cell counts <br/> Default: sorted by categories or intervals <br/> Options: <i>asc, desc</i> <br/> <b>asc</b>: Sort by cell counts in ascending order <br/> <b>desc</b>: Sort by cell counts in descending order</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.report</i> allows the user to set up a series of report parameters to be applied to a raster map, and creates a report. The report will print out to the standard output if <b>output</b> parameter is not given.</p>
<p>The report itself consists of two parts, a header section and the main body of the report.</p>
<p>The header section of the report identifies the raster map(s) (by map name and title), project, mapset, report date, and the region of interest. The area of interest is described in two parts: the user’s current geographic region is presented, and the mask is presented (if any is used).</p>
<p>The main body of the report consists of from one to three tables which present the statistics for each category and the totals for each unit column. Note that the statistics is always computed in the current geographical region.</p>
<p>When multiple (typically two) raster maps are specified, cross-tabulation table for each combination of categories in the raster maps will be computed and formatted in a human-readable way (see example).</p> <h2>NOTES</h2>
<p>Note that, unlike <i>r.stats</i>, <i>r.report</i> allows the user to select the specific units of measure in which statistics will be reported. To output computer-friendly data suitable for importing into a spreadsheet use the <i>r.stats</i> module. In fact <i>r.report</i> is running <i>r.stats</i> in the background and reformatting the results to be more human-friendly.</p> <h2>EXAMPLE</h2>
<p>Report sorted areas in square miles and acres for each category. No-data are not reported (see <b>-n</b> flag). <br/>
</p>
<pre>r.report -n map=geology_30m units=mi,a sort=desc
</pre><pre>+-----------------------------------------------------------------------------+
|                         RASTER MAP CATEGORY REPORT                          |
|PROJECT: nc_spm_08_grass7                            Fri Dec  6 17:00:21 2013|
|-----------------------------------------------------------------------------|
|          north: 279073.97546639    east: 798143.31179672                    |
|REGION    south: 113673.97546639    west: 595143.31179672                    |
|          res:               200    res:              200                    |
|-----------------------------------------------------------------------------|
|MASK: none                                                                   |
|-----------------------------------------------------------------------------|
|MAP: South-West Wake county: geology derived from vector map (geology_30m in |
|-----------------------------------------------------------------------------|
|                 Category Information                  |    square|          |
|  #|description                                        |     miles|     acres|
|-----------------------------------------------------------------------------|
|217|CZfg . . . . . . . . . . . . . . . . . . . . . . . | 27.783911|17,781.703|
|270|CZig . . . . . . . . . . . . . . . . . . . . . . . | 26.162282|16,743.861|
|405|CZbg . . . . . . . . . . . . . . . . . . . . . . . |  9.698886|  6207.287|
|262|CZlg . . . . . . . . . . . . . . . . . . . . . . . |  7.629379|  4882.802|
|862|CZam . . . . . . . . . . . . . . . . . . . . . . . |  2.532830|  1621.011|
|910|CZbg . . . . . . . . . . . . . . . . . . . . . . . |  1.683405|  1077.379|
|583|CZve . . . . . . . . . . . . . . . . . . . . . . . |  0.972977|   622.706|
|921|Km . . . . . . . . . . . . . . . . . . . . . . . . |  0.463323|   296.526|
|766|CZg. . . . . . . . . . . . . . . . . . . . . . . . |  0.324326|   207.569|
|720|CZam . . . . . . . . . . . . . . . . . . . . . . . |  0.185329|   118.611|
|946|CZam . . . . . . . . . . . . . . . . . . . . . . . |  0.138997|    88.958|
|948|CZam . . . . . . . . . . . . . . . . . . . . . . . |  0.030888|    19.768|
|-----------------------------------------------------------------------------|
|TOTAL                                                  | 77.606534|49,668.182|
+-----------------------------------------------------------------------------+
</pre>
<p>Report areas for each category of land use for each zipcode (included only part of the table): <br/>
</p>
<pre>r.report map=zipcodes@PERMANENT,landclass96@PERMANENT units=h,p
</pre><pre>+-----------------------------------------------------------------------------+
|                         RASTER MAP CATEGORY REPORT                          |
|PROJECT: nc_spm_08_latest                            Tue Feb 11 10:10:46 2014|
|-----------------------------------------------------------------------------|
|          north: 228527.25    east: 644971                                   |
|REGION    south: 215018.25    west: 629980                                   |
|          res:        28.5    res:    28.5                                   |
|-----------------------------------------------------------------------------|
|MASK: none                                                                   |
|-----------------------------------------------------------------------------|
|MAPS: South West Wake: Zipcode areas derived from vector map (zipcodes@PERMAN|
|        South-West Wake county: Simplified landuse classes (landclass96@PERMA|
|-----------------------------------------------------------------------------|
|                   Category Information                    |          |   %  |
|    #|description                                          |  hectares| cover|
|-----------------------------------------------------------------------------|
|27511|CARY                                                 |  1053.813|  5.20|
|     |-----------------------------------------------------|----------|------|
|     |1|developed. . . . . . . . . . . . . . . . . . . . . |   197.214| 18.71|
|     |3|herbaceous . . . . . . . . . . . . . . . . . . . . |    25.017|  2.37|
|     |4|shrubland. . . . . . . . . . . . . . . . . . . . . |    58.563|  5.56|
|     |5|forest . . . . . . . . . . . . . . . . . . . . . . |   771.313| 73.19|
|     |6|water. . . . . . . . . . . . . . . . . . . . . . . |     1.625|  0.15|
|     |*|no data. . . . . . . . . . . . . . . . . . . . . . |     0.081|  0.01|
|-----------------------------------------------------------|----------|------|
|27513|CARY                                                 |   204.525|  1.01|
|     |-----------------------------------------------------|----------|------|
|     |1|developed. . . . . . . . . . . . . . . . . . . . . |    32.571| 15.93|
|     |3|herbaceous . . . . . . . . . . . . . . . . . . . . |     6.011|  2.94|
|     |4|shrubland. . . . . . . . . . . . . . . . . . . . . |    51.659| 25.26|
|     |5|forest . . . . . . . . . . . . . . . . . . . . . . |   114.284| 55.88|
|-----------------------------------------------------------|----------|------|
...
|-----------------------------------------------------------------------------|
|TOTAL                                                      |22,968.900|100.00|
+-----------------------------------------------------------------------------+
</pre>
<p>The output from <i>r.report</i> can be output in JSON by passing the <b>format=json</b> option. <br/>
</p>
<pre>r.report -n -a map=towns,elevation units=miles,meters,kilometers,acres,hectares,cells,percent nsteps=2 format=json
</pre><pre>{
    &quot;location&quot;: &quot;nc_spm_08_grass7&quot;,
    &quot;created&quot;: &quot;2024-07-24T14:59:09+0530&quot;,
    &quot;region&quot;: {
        &quot;north&quot;: 320000,
        &quot;south&quot;: 10000,
        &quot;east&quot;: 935000,
        &quot;west&quot;: 120000,
        &quot;ew_res&quot;: 500,
        &quot;ns_res&quot;: 500
    },
    &quot;mask&quot;: null,
    &quot;maps&quot;: [
        {
            &quot;name&quot;: &quot;towns&quot;,
            &quot;label&quot;: &quot;South West Wake: Cities and towns derived from zipcodes&quot;,
            &quot;type&quot;: &quot;raster&quot;,
        },
        {
            &quot;name&quot;: &quot;zipcodes&quot;,
            &quot;label&quot;: &quot;South West Wake: Zipcode areas derived from vector map&quot;,
            &quot;type&quot;: &quot;raster&quot;,
        }
    ],
    &quot;categories&quot;: [
        {
            &quot;category&quot;: 1,
            &quot;label&quot;: &quot;CARY&quot;,
            &quot;units&quot;: [
                {
                    &quot;unit&quot;: &quot;square miles&quot;,
                    &quot;value&quot;: 10.231707201374819
                },
                {
                    &quot;unit&quot;: &quot;square meters&quot;,
                    &quot;value&quot;: 26500000
                },
                {
                    &quot;unit&quot;: &quot;square kilometers&quot;,
                    &quot;value&quot;: 26.5
                },
                {
                    &quot;unit&quot;: &quot;acres&quot;,
                    &quot;value&quot;: 6548.2926088798722
                },
                {
                    &quot;unit&quot;: &quot;hectares&quot;,
                    &quot;value&quot;: 2650
                },
                {
                    &quot;unit&quot;: &quot;cell counts&quot;,
                    &quot;value&quot;: 106
                },
                {
                    &quot;unit&quot;: &quot;% cover&quot;,
                    &quot;value&quot;: 13.086419753086419
                }
            ],
            &quot;categories&quot;: [
                {
                    &quot;category&quot;: 1,
                    &quot;label&quot;: &quot;from to&quot;,
                    &quot;range&quot;: {
                        &quot;from&quot;: 55.578792572021484,
                        &quot;to&quot;: 105.9543285369873
                    },
                    &quot;units&quot;: [
                        {
                            &quot;unit&quot;: &quot;square miles&quot;,
                            &quot;value&quot;: 0.8687298567205034
                        },
                        {
                            &quot;unit&quot;: &quot;square meters&quot;,
                            &quot;value&quot;: 2250000
                        },
                        {
                            &quot;unit&quot;: &quot;square kilometers&quot;,
                            &quot;value&quot;: 2.25
                        },
                        {
                            &quot;unit&quot;: &quot;acres&quot;,
                            &quot;value&quot;: 555.98710830112122
                        },
                        {
                            &quot;unit&quot;: &quot;hectares&quot;,
                            &quot;value&quot;: 225
                        },
                        {
                            &quot;unit&quot;: &quot;cell counts&quot;,
                            &quot;value&quot;: 9
                        },
                        {
                            &quot;unit&quot;: &quot;% cover&quot;,
                            &quot;value&quot;: 8.4905660377358494
                        }
                    ]
                },
                {
                    &quot;category&quot;: 2,
                    &quot;label&quot;: &quot;from to&quot;,
                    &quot;range&quot;: {
                        &quot;from&quot;: 105.9543285369873,
                        &quot;to&quot;: 156.32986450195312
                    },
                    &quot;units&quot;: [
                        {
                            &quot;unit&quot;: &quot;square miles&quot;,
                            &quot;value&quot;: 9.3629773446543147
                        },
                        {
                            &quot;unit&quot;: &quot;square meters&quot;,
                            &quot;value&quot;: 24250000
                        },
                        {
                            &quot;unit&quot;: &quot;square kilometers&quot;,
                            &quot;value&quot;: 24.25
                        },
                        {
                            &quot;unit&quot;: &quot;acres&quot;,
                            &quot;value&quot;: 5992.305500578751
                        },
                        {
                            &quot;unit&quot;: &quot;hectares&quot;,
                            &quot;value&quot;: 2425
                        },
                        {
                            &quot;unit&quot;: &quot;cell counts&quot;,
                            &quot;value&quot;: 97
                        },
                        {
                            &quot;unit&quot;: &quot;% cover&quot;,
                            &quot;value&quot;: 91.509433962264154
                        }
                    ]
                }
            ]
        },
        {
            &quot;category&quot;: 2,
            &quot;label&quot;: &quot;GARNER&quot;,
            &quot;units&quot;: [
                {
                    &quot;unit&quot;: &quot;square miles&quot;,
                    &quot;value&quot;: 5.5019557592298556
                },
                {
                    &quot;unit&quot;: &quot;square meters&quot;,
                    &quot;value&quot;: 14250000
                },
                {
                    &quot;unit&quot;: &quot;square kilometers&quot;,
                    &quot;value&quot;: 14.25
                },
                {
                    &quot;unit&quot;: &quot;acres&quot;,
                    &quot;value&quot;: 3521.2516859071011
                },
                {
                    &quot;unit&quot;: &quot;hectares&quot;,
                    &quot;value&quot;: 1425
                },
                {
                    &quot;unit&quot;: &quot;cell counts&quot;,
                    &quot;value&quot;: 57
                },
                {
                    &quot;unit&quot;: &quot;% cover&quot;,
                    &quot;value&quot;: 7.0370370370370372
                }
            ],
            &quot;categories&quot;: [
                {
                    &quot;category&quot;: 1,
                    &quot;label&quot;: &quot;from to&quot;,
                    &quot;range&quot;: {
                        &quot;from&quot;: 55.578792572021484,
                        &quot;to&quot;: 105.9543285369873
                    },
                    &quot;units&quot;: [
                        {
                            &quot;unit&quot;: &quot;square miles&quot;,
                            &quot;value&quot;: 4.3436492836025176
                        },
                        {
                            &quot;unit&quot;: &quot;square meters&quot;,
                            &quot;value&quot;: 11250000
                        },
                        {
                            &quot;unit&quot;: &quot;square kilometers&quot;,
                            &quot;value&quot;: 11.25
                        },
                        {
                            &quot;unit&quot;: &quot;acres&quot;,
                            &quot;value&quot;: 2779.9355415056061
                        },
                        {
                            &quot;unit&quot;: &quot;hectares&quot;,
                            &quot;value&quot;: 1125
                        },
                        {
                            &quot;unit&quot;: &quot;cell counts&quot;,
                            &quot;value&quot;: 45
                        },
                        {
                            &quot;unit&quot;: &quot;% cover&quot;,
                            &quot;value&quot;: 78.94736842105263
                        }
                    ]
                },
                {
                    &quot;category&quot;: 2,
                    &quot;label&quot;: &quot;from to&quot;,
                    &quot;range&quot;: {
                        &quot;from&quot;: 105.9543285369873,
                        &quot;to&quot;: 156.32986450195312
                    },
                    &quot;units&quot;: [
                        {
                            &quot;unit&quot;: &quot;square miles&quot;,
                            &quot;value&quot;: 1.158306475627338
                        },
                        {
                            &quot;unit&quot;: &quot;square meters&quot;,
                            &quot;value&quot;: 3000000
                        },
                        {
                            &quot;unit&quot;: &quot;square kilometers&quot;,
                            &quot;value&quot;: 3
                        },
                        {
                            &quot;unit&quot;: &quot;acres&quot;,
                            &quot;value&quot;: 741.31614440149497
                        },
                        {
                            &quot;unit&quot;: &quot;hectares&quot;,
                            &quot;value&quot;: 300
                        },
                        {
                            &quot;unit&quot;: &quot;cell counts&quot;,
                            &quot;value&quot;: 12
                        },
                        {
                            &quot;unit&quot;: &quot;% cover&quot;,
                            &quot;value&quot;: 21.05263157894737
                        }
                    ]
                }
            ]
        },
        {
            &quot;category&quot;: 3,
            &quot;label&quot;: &quot;APEX&quot;,
            &quot;units&quot;: [
                {
                    &quot;unit&quot;: &quot;square miles&quot;,
                    &quot;value&quot;: 0.9652553963561149
                },
                {
                    &quot;unit&quot;: &quot;square meters&quot;,
                    &quot;value&quot;: 2500000
                },
                {
                    &quot;unit&quot;: &quot;square kilometers&quot;,
                    &quot;value&quot;: 2.5
                },
                {
                    &quot;unit&quot;: &quot;acres&quot;,
                    &quot;value&quot;: 617.76345366791247
                },
                {
                    &quot;unit&quot;: &quot;hectares&quot;,
                    &quot;value&quot;: 250
                },
                {
                    &quot;unit&quot;: &quot;cell counts&quot;,
                    &quot;value&quot;: 10
                },
                {
                    &quot;unit&quot;: &quot;% cover&quot;,
                    &quot;value&quot;: 1.2345679012345678
                }
            ],
            &quot;categories&quot;: [
                {
                    &quot;category&quot;: 1,
                    &quot;label&quot;: &quot;from to&quot;,
                    &quot;range&quot;: {
                        &quot;from&quot;: 55.578792572021484,
                        &quot;to&quot;: 105.9543285369873
                    },
                    &quot;units&quot;: [
                        {
                            &quot;unit&quot;: &quot;square miles&quot;,
                            &quot;value&quot;: 0.096525539635611488
                        },
                        {
                            &quot;unit&quot;: &quot;square meters&quot;,
                            &quot;value&quot;: 250000
                        },
                        {
                            &quot;unit&quot;: &quot;square kilometers&quot;,
                            &quot;value&quot;: 0.25
                        },
                        {
                            &quot;unit&quot;: &quot;acres&quot;,
                            &quot;value&quot;: 61.776345366791247
                        },
                        {
                            &quot;unit&quot;: &quot;hectares&quot;,
                            &quot;value&quot;: 25
                        },
                        {
                            &quot;unit&quot;: &quot;cell counts&quot;,
                            &quot;value&quot;: 1
                        },
                        {
                            &quot;unit&quot;: &quot;% cover&quot;,
                            &quot;value&quot;: 10
                        }
                    ]
                },
                {
                    &quot;category&quot;: 2,
                    &quot;label&quot;: &quot;from to&quot;,
                    &quot;range&quot;: {
                        &quot;from&quot;: 105.9543285369873,
                        &quot;to&quot;: 156.32986450195312
                    },
                    &quot;units&quot;: [
                        {
                            &quot;unit&quot;: &quot;square miles&quot;,
                            &quot;value&quot;: 0.8687298567205034
                        },
                        {
                            &quot;unit&quot;: &quot;square meters&quot;,
                            &quot;value&quot;: 2250000
                        },
                        {
                            &quot;unit&quot;: &quot;square kilometers&quot;,
                            &quot;value&quot;: 2.25
                        },
                        {
                            &quot;unit&quot;: &quot;acres&quot;,
                            &quot;value&quot;: 555.98710830112122
                        },
                        {
                            &quot;unit&quot;: &quot;hectares&quot;,
                            &quot;value&quot;: 225
                        },
                        {
                            &quot;unit&quot;: &quot;cell counts&quot;,
                            &quot;value&quot;: 9
                        },
                        {
                            &quot;unit&quot;: &quot;% cover&quot;,
                            &quot;value&quot;: 90
                        }
                    ]
                }
            ]
        },
        {
            &quot;category&quot;: 4,
            &quot;label&quot;: &quot;RALEIGH-CITY&quot;,
            &quot;units&quot;: [
                {
                    &quot;unit&quot;: &quot;square miles&quot;,
                    &quot;value&quot;: 6.0811089970435237
                },
                {
                    &quot;unit&quot;: &quot;square meters&quot;,
                    &quot;value&quot;: 15750000
                },
                {
                    &quot;unit&quot;: &quot;square kilometers&quot;,
                    &quot;value&quot;: 15.75
                },
                {
                    &quot;unit&quot;: &quot;acres&quot;,
                    &quot;value&quot;: 3891.9097581078486
                },
                {
                    &quot;unit&quot;: &quot;hectares&quot;,
                    &quot;value&quot;: 1575
                },
                {
                    &quot;unit&quot;: &quot;cell counts&quot;,
                    &quot;value&quot;: 63
                },
                {
                    &quot;unit&quot;: &quot;% cover&quot;,
                    &quot;value&quot;: 7.7777777777777777
                }
            ],
            &quot;categories&quot;: [
                {
                    &quot;category&quot;: 1,
                    &quot;label&quot;: &quot;from to&quot;,
                    &quot;range&quot;: {
                        &quot;from&quot;: 55.578792572021484,
                        &quot;to&quot;: 105.9543285369873
                    },
                    &quot;units&quot;: [
                        {
                            &quot;unit&quot;: &quot;square miles&quot;,
                            &quot;value&quot;: 5.3089046799586326
                        },
                        {
                            &quot;unit&quot;: &quot;square meters&quot;,
                            &quot;value&quot;: 13750000
                        },
                        {
                            &quot;unit&quot;: &quot;square kilometers&quot;,
                            &quot;value&quot;: 13.75
                        },
                        {
                            &quot;unit&quot;: &quot;acres&quot;,
                            &quot;value&quot;: 3397.6989951735186
                        },
                        {
                            &quot;unit&quot;: &quot;hectares&quot;,
                            &quot;value&quot;: 1375
                        },
                        {
                            &quot;unit&quot;: &quot;cell counts&quot;,
                            &quot;value&quot;: 55
                        },
                        {
                            &quot;unit&quot;: &quot;% cover&quot;,
                            &quot;value&quot;: 87.301587301587304
                        }
                    ]
                },
                {
                    &quot;category&quot;: 2,
                    &quot;label&quot;: &quot;from to&quot;,
                    &quot;range&quot;: {
                        &quot;from&quot;: 105.9543285369873,
                        &quot;to&quot;: 156.32986450195312
                    },
                    &quot;units&quot;: [
                        {
                            &quot;unit&quot;: &quot;square miles&quot;,
                            &quot;value&quot;: 0.7722043170848919
                        },
                        {
                            &quot;unit&quot;: &quot;square meters&quot;,
                            &quot;value&quot;: 2000000
                        },
                        {
                            &quot;unit&quot;: &quot;square kilometers&quot;,
                            &quot;value&quot;: 2
                        },
                        {
                            &quot;unit&quot;: &quot;acres&quot;,
                            &quot;value&quot;: 494.21076293432998
                        },
                        {
                            &quot;unit&quot;: &quot;hectares&quot;,
                            &quot;value&quot;: 200
                        },
                        {
                            &quot;unit&quot;: &quot;cell counts&quot;,
                            &quot;value&quot;: 8
                        },
                        {
                            &quot;unit&quot;: &quot;% cover&quot;,
                            &quot;value&quot;: 12.698412698412698
                        }
                    ]
                }
            ]
        },
        {
            &quot;category&quot;: 5,
            &quot;label&quot;: &quot;RALEIGH-SOUTH&quot;,
            &quot;units&quot;: [
                {
                    &quot;unit&quot;: &quot;square miles&quot;,
                    &quot;value&quot;: 47.394039961085241
                },
                {
                    &quot;unit&quot;: &quot;square meters&quot;,
                    &quot;value&quot;: 122750000
                },
                {
                    &quot;unit&quot;: &quot;square kilometers&quot;,
                    &quot;value&quot;: 122.75
                },
                {
                    &quot;unit&quot;: &quot;acres&quot;,
                    &quot;value&quot;: 30332.185575094503
                },
                {
                    &quot;unit&quot;: &quot;hectares&quot;,
                    &quot;value&quot;: 12275
                },
                {
                    &quot;unit&quot;: &quot;cell counts&quot;,
                    &quot;value&quot;: 491
                },
                {
                    &quot;unit&quot;: &quot;% cover&quot;,
                    &quot;value&quot;: 60.617283950617285
                }
            ],
            &quot;categories&quot;: [
                {
                    &quot;category&quot;: 1,
                    &quot;label&quot;: &quot;from to&quot;,
                    &quot;range&quot;: {
                        &quot;from&quot;: 55.578792572021484,
                        &quot;to&quot;: 105.9543285369873
                    },
                    &quot;units&quot;: [
                        {
                            &quot;unit&quot;: &quot;square miles&quot;,
                            &quot;value&quot;: 25.579268003437047
                        },
                        {
                            &quot;unit&quot;: &quot;square meters&quot;,
                            &quot;value&quot;: 66250000
                        },
                        {
                            &quot;unit&quot;: &quot;square kilometers&quot;,
                            &quot;value&quot;: 66.25
                        },
                        {
                            &quot;unit&quot;: &quot;acres&quot;,
                            &quot;value&quot;: 16370.731522199681
                        },
                        {
                            &quot;unit&quot;: &quot;hectares&quot;,
                            &quot;value&quot;: 6625
                        },
                        {
                            &quot;unit&quot;: &quot;cell counts&quot;,
                            &quot;value&quot;: 265
                        },
                        {
                            &quot;unit&quot;: &quot;% cover&quot;,
                            &quot;value&quot;: 53.971486761710793
                        }
                    ]
                },
                {
                    &quot;category&quot;: 2,
                    &quot;label&quot;: &quot;from to&quot;,
                    &quot;range&quot;: {
                        &quot;from&quot;: 105.9543285369873,
                        &quot;to&quot;: 156.32986450195312
                    },
                    &quot;units&quot;: [
                        {
                            &quot;unit&quot;: &quot;square miles&quot;,
                            &quot;value&quot;: 21.814771957648198
                        },
                        {
                            &quot;unit&quot;: &quot;square meters&quot;,
                            &quot;value&quot;: 56500000
                        },
                        {
                            &quot;unit&quot;: &quot;square kilometers&quot;,
                            &quot;value&quot;: 56.5
                        },
                        {
                            &quot;unit&quot;: &quot;acres&quot;,
                            &quot;value&quot;: 13961.454052894822
                        },
                        {
                            &quot;unit&quot;: &quot;hectares&quot;,
                            &quot;value&quot;: 5650
                        },
                        {
                            &quot;unit&quot;: &quot;cell counts&quot;,
                            &quot;value&quot;: 226
                        },
                        {
                            &quot;unit&quot;: &quot;% cover&quot;,
                            &quot;value&quot;: 46.028513238289207
                        }
                    ]
                }
            ]
        },
        {
            &quot;category&quot;: 6,
            &quot;label&quot;: &quot;RALEIGH-WEST&quot;,
            &quot;units&quot;: [
                {
                    &quot;unit&quot;: &quot;square miles&quot;,
                    &quot;value&quot;: 8.0116197897557537
                },
                {
                    &quot;unit&quot;: &quot;square meters&quot;,
                    &quot;value&quot;: 20750000
                },
                {
                    &quot;unit&quot;: &quot;square kilometers&quot;,
                    &quot;value&quot;: 20.75
                },
                {
                    &quot;unit&quot;: &quot;acres&quot;,
                    &quot;value&quot;: 5127.4366654436735
                },
                {
                    &quot;unit&quot;: &quot;hectares&quot;,
                    &quot;value&quot;: 2075
                },
                {
                    &quot;unit&quot;: &quot;cell counts&quot;,
                    &quot;value&quot;: 83
                },
                {
                    &quot;unit&quot;: &quot;% cover&quot;,
                    &quot;value&quot;: 10.246913580246913
                }
            ],
            &quot;categories&quot;: [
                {
                    &quot;category&quot;: 1,
                    &quot;label&quot;: &quot;from to&quot;,
                    &quot;range&quot;: {
                        &quot;from&quot;: 55.578792572021484,
                        &quot;to&quot;: 105.9543285369873
                    },
                    &quot;units&quot;: [
                        {
                            &quot;unit&quot;: &quot;square miles&quot;,
                            &quot;value&quot;: 0.096525539635611488
                        },
                        {
                            &quot;unit&quot;: &quot;square meters&quot;,
                            &quot;value&quot;: 250000
                        },
                        {
                            &quot;unit&quot;: &quot;square kilometers&quot;,
                            &quot;value&quot;: 0.25
                        },
                        {
                            &quot;unit&quot;: &quot;acres&quot;,
                            &quot;value&quot;: 61.776345366791247
                        },
                        {
                            &quot;unit&quot;: &quot;hectares&quot;,
                            &quot;value&quot;: 25
                        },
                        {
                            &quot;unit&quot;: &quot;cell counts&quot;,
                            &quot;value&quot;: 1
                        },
                        {
                            &quot;unit&quot;: &quot;% cover&quot;,
                            &quot;value&quot;: 1.2048192771084338
                        }
                    ]
                },
                {
                    &quot;category&quot;: 2,
                    &quot;label&quot;: &quot;from to&quot;,
                    &quot;range&quot;: {
                        &quot;from&quot;: 105.9543285369873,
                        &quot;to&quot;: 156.32986450195312
                    },
                    &quot;units&quot;: [
                        {
                            &quot;unit&quot;: &quot;square miles&quot;,
                            &quot;value&quot;: 7.9150942501201422
                        },
                        {
                            &quot;unit&quot;: &quot;square meters&quot;,
                            &quot;value&quot;: 20500000
                        },
                        {
                            &quot;unit&quot;: &quot;square kilometers&quot;,
                            &quot;value&quot;: 20.5
                        },
                        {
                            &quot;unit&quot;: &quot;acres&quot;,
                            &quot;value&quot;: 5065.6603200768823
                        },
                        {
                            &quot;unit&quot;: &quot;hectares&quot;,
                            &quot;value&quot;: 2050
                        },
                        {
                            &quot;unit&quot;: &quot;cell counts&quot;,
                            &quot;value&quot;: 82
                        },
                        {
                            &quot;unit&quot;: &quot;% cover&quot;,
                            &quot;value&quot;: 98.795180722891573
                        }
                    ]
                }
            ]
        }
    ],
    &quot;totals&quot;: [
        {
            &quot;unit&quot;: &quot;square miles&quot;,
            &quot;value&quot;: 78.185687104845314
        },
        {
            &quot;unit&quot;: &quot;square meters&quot;,
            &quot;value&quot;: 202500000
        },
        {
            &quot;unit&quot;: &quot;square kilometers&quot;,
            &quot;value&quot;: 202.5
        },
        {
            &quot;unit&quot;: &quot;acres&quot;,
            &quot;value&quot;: 50038.839747100916
        },
        {
            &quot;unit&quot;: &quot;hectares&quot;,
            &quot;value&quot;: 20250
        },
        {
            &quot;unit&quot;: &quot;cell counts&quot;,
            &quot;value&quot;: 810
        },
        {
            &quot;unit&quot;: &quot;% cover&quot;,
            &quot;value&quot;: 100
        }
    ]
}
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.stats,</i> <i>g.region,</i> <i>r.coin,</i> <i>r.describe,</i> <i>r.info,</i> <i>r.univar</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory <br/> Sort option by Martin Landa, Czech Technical University in Prague, 2013</p> <h2>SOURCE CODE</h2>
<p>Available at: r.report source code (history)</p>
<p>Latest change: Sunday Nov 09 19:22:25 2025 in commit: 7335bd572fec91187fef5f9a6c2e984caf4650fc</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
