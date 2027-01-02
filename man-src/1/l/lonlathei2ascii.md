---
title: "lonlathei2ascii(1)"
name: "lonlathei2ascii"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lonlathei2ascii/"
description: "lonlathei2ascii – create 3 column ASCII files from the binary doris output"
---

<p>lonlathei2ascii – create 3 column ASCII files from the binary doris output</p> <h2>DESCRIPTION</h2>
<p>lonlathei2ascii v1.0 Doris software, bert kampes, (c)1999-2003</p>
<dl> 
 
<dd>SYNOPSIS:</dd>
</dl>
<dl> 
<dt>lonlathei2ascii</dt> 
<dd>longitude_file latitude_file height_file output_file</dd>
<dd>This csh-script creates an 3 column ASCII file with &quot;lon lat hei&quot; from the binary doris output (matrices) after step geocode. It filters out invalid data, indicated with &quot;-999&quot; by Doris.</dd> 
 
<dd>The output file can be used further with GMT to create a grd file. The format of the 3 input files are matrices in real4 float format. all of the same size. They describe the irregular geocoded position of the pixels in the interferogram, and the corresponding heights.</dd> 
 
<dd>The steps taken are within this script:</dd> 
 
<dd>1) Create 3 temporary ASCII files with all data in a single</dd> 
 
<dd>large column using cpxfiddle program;</dd> 
 
<dd>2) Create a single 3 column ASCII file (lon lat hei)</dd> 
 
<dd>using &quot;paste&quot;;</dd> 
 
<dd>3) remove <b>-999</b> invalid data using &quot;grep&quot; 4) Tidy up, remove temp files.</dd></dl>
<dl> 
<dt>These steps may take a while.</dt> 
<dd>Obviously staying in binary format</dd> 
<dt>would be better.</dt> 
<dd>This script is intented to work on all platforms,</dd>
<dd>and to be straightforward and understandable, rather than ingenious.</dd> 
 
<dd>DEPENDENCIES:</dd> 
 
<dd>cpxfiddle program, part of Doris distribution. grep utility, standard UNIX paste utility, standard UNIX Note that lambda=longitude; phi=latitude</dd> 
 
<dd>EXAMPLE:</dd></dl>
<dl> 
<dt>lonlathei2ascii Outdata/lambda.raw Outdata/phi.raw Outdata/heights.raw</dt> 
<dd>lonlathei.dat</dd>
<dd>SEE ALSO:</dd> 
 
<dd>cpxfiddle, paste, grep, http://gmt.soest.hawaii.edu/</dd> 
 
<dd>SYNOPSIS:</dd></dl>
<dl> 
<dt>lonlathei2ascii</dt> 
<dd>longitude_file latitude_file height_file output_file</dd>
<dd>This csh-script creates an 3 column ASCII file with &quot;lon lat hei&quot; from the binary doris output (matrices) after step geocode. It filters out invalid data, indicated with &quot;-999&quot; by Doris.</dd> 
 
<dd>The output file can be used further with GMT to create a grd file. The format of the 3 input files are matrices in real4 float format. all of the same size. They describe the irregular geocoded position of the pixels in the interferogram, and the corresponding heights.</dd> 
 
<dd>The steps taken are within this script:</dd> 
 
<dd>1) Create 3 temporary ASCII files with all data in a single</dd> 
 
<dd>large column using cpxfiddle program;</dd> 
 
<dd>2) Create a single 3 column ASCII file (lon lat hei)</dd> 
 
<dd>using &quot;paste&quot;;</dd> 
 
<dd>3) remove <b>-999</b> invalid data using &quot;grep&quot; 4) Tidy up, remove temp files.</dd></dl>
<dl> 
<dt>These steps may take a while.</dt> 
<dd>Obviously staying in binary format</dd> 
<dt>would be better.</dt> 
<dd>This script is intented to work on all platforms,</dd>
<dd>and to be straightforward and understandable, rather than ingenious.</dd> 
 
<dd>DEPENDENCIES:</dd> 
 
<dd>cpxfiddle program, part of Doris distribution. grep utility, standard UNIX paste utility, standard UNIX Note that lambda=longitude; phi=latitude</dd> 
 
<dd>EXAMPLE:</dd></dl>
<dl> 
<dt>lonlathei2ascii Outdata/lambda.raw Outdata/phi.raw Outdata/heights.raw</dt> 
<dd>lonlathei.dat</dd>
<dd>SEE ALSO:</dd> 
 
<dd>cpxfiddle, paste, grep, http://gmt.soest.hawaii.edu/</dd></dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>lonlathei2ascii</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>lonlathei2ascii</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info lonlathei2ascii</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
