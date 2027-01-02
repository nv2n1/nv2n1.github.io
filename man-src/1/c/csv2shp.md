---
title: "csv2shp(1)"
name: "csv2shp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csv2shp/"
description: "csv2shp – converts a character delimited file to a ESRI shapefile"
---

<p><b>csv2shp</b> - converts a character delimited file to a ESRI shapefile</p>
<p>##SYNOPSIS <b>csv2shp</b> <i>csv_filename</i> <i>delimiter_character</i> <i>shp_filename</i></p>
<dl> 
 
<dd> <pre>    fprintf(stderr,
            &quot;csv2shp csv_filename delimiter_character shp_filename\n&quot;);
    fprintf(stderr, &quot;   csv_filename\n&quot;);
    fprintf(stderr,
            &quot;     columns named longitude and latitude must exist\n&quot;);
    fprintf(stderr, &quot;   delimiter_character\n&quot;);
    fprintf(stderr, &quot;     one character only\n&quot;);
    fprintf(stderr, &quot;   shp_filename\n&quot;);
    fprintf(stderr, &quot;     base name, do not give the extension\n&quot;);
    return EXIT_FAILURE;</pre> </dd> 
 

</dl>
<p>##DESCRIPTION This program operates on single points only (not polygons or lines).</p>
<p>The input file may be a .csv file (comma separated values) or tab-separated values, or it may be separated by any other character. The first row must contain column names. There must be each a column named longitude and latitude in the input file.</p>
<p>The .csv parser does not understand text delimiters (e.g. quotation mark). It parses fields only by the given field delimiter (e.g. comma or tab). The program has not been tested with null values, and in this case, the behavior is undefined. The program will not accept lines with a trailing delimiter character.</p>
<p>All columns (including longitude and latitude) in the input file are exported to the .dbf file.</p>
<p>The program attempts to find the best type (integer, decimal, string) and smallest size of the fields necessary for the .dbf file.</p>
<p>##OPTIONS</p>
<dl> 
<dt><i>csv_filename</i></dt> 
<dd>columns named longitude and latitude must exist</dd> 
<dt><i>delimiter_character</i></dt> 
<dd>one character only</dd> 
<dt><i>shp_filename</i></dt> 
<dd>base name, do not give the extension  </dd>
</dl>
