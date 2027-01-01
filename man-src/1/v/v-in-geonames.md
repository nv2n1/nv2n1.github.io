---
title: "v.in.geonames(1)"
name: "v-in-geonames"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-in-geonames/"
description: "v.in.geonames – Imports geonames.org country files into a vector points map."
---

<p><i></i><b>v.in.geonames</b> - Imports geonames.org country files into a vector points map.</p> <h2>KEYWORDS</h2>
<p>vector, import, gazetteer</p> <h2>SYNOPSIS</h2>
<p>v.in.geonames v.in.geonames --help v.in.geonames input=name output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of uncompressed geonames file (with .txt extension)</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.in.geonames</i> imports Geonames.org country files (Gazetteer data) into a GRASS vector points map. The country files can be downloaded from the GeoNames Data Dump Server. Only original files can be processed (unzip compressed file first). These Geonames files are encoded in UTF-8 which is maintained in the GRASS database.</p> <h2>NOTES</h2>
<p><i>v.in.geonames</i> calls <i>v.in.ascii</i> to import data into GRASS.</p>
<p>The current DB connection is used to write the database table (see <i>db.connect</i>). If importing into a DBF database, the original column names longer that 10 characters are shortened to 10 characters to meet the DBF column name restrictions. If this is a problem consider choosing another database driver with <i>db.connect</i> (eg. to SQLite driver).</p>
<p>The main ’geoname’ table has the following fields <br/>
</p>
<pre>geonameid         : integer id of record in geonames database
name              : name of geographical point (utf8) varchar(200)
asciiname         : name of geographical point in plain ascii characters, varchar(200)
alternatenames    : alternatenames, comma separated varchar(4000)
latitude          : latitude in decimal degrees (wgs84)
longitude         : longitude in decimal degrees (wgs84)
feature class     : see https://www.geonames.org/export/codes.html, char(1)
feature code      : see https://www.geonames.org/export/codes.html, varchar(10)
country code      : ISO-3166 2-letter country code, 2 characters
cc2               : alternate country codes, comma separated, ISO-3166 2-letter country code, 60 characters
admin1 code       : fipscode (subject to change to iso code), isocode for the us and ch, see file admin1Codes.txt for display names of this code; varchar(20)
admin2 code       : code for the second administrative division, a county in the US, see file admin2Codes.txt; varchar(80)
admin3 code       : code for third level administrative division, varchar(20)
admin4 code       : code for fourth level administrative division, varchar(20)
population        : integer
elevation         : in meters, integer
gtopo30           : average elevation of 30’x30’ (ca 900mx900m) area in meters, integer
timezone          : the timezone id (see file https://download.geonames.org/export/dump/timeZones.txt)
modification date : date of last modification in yyyy-MM-dd format
</pre> <h2>EXAMPLE</h2>
<p>Download and import geonames for Czech Republic. <br/>
</p>
<pre>wget https://download.geonames.org/export/dump/CZ.zip
unzip CZ.zip
v.in.geonames input=CZ.txt output=geonames_cz
</pre> <h2>REFERENCES</h2> <ul> <li>GeoNames Web site</li> <li>GeoNames Data Dump Server</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>db.connect,</i> <i>v.in.ascii,</i> <i>v.select</i> <i></i></p> <h2>AUTHOR</h2>
<p>Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: v.in.geonames source code (history)</p>
<p>Latest change: Thursday May 22 03:42:15 2025 in commit: 370bcb0490b421ac90b2dbe5766af9512cb08f92</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
