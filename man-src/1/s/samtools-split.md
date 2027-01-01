---
title: "samtools-split(1)"
name: "samtools-split"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-split/"
description: "samtools-split – splits a file by read group."
---

<p>samtools-split – splits a file by read group.</p> <h2>SYNOPSIS</h2>
<pre><code>samtools split [options] merged.sam|merged.bam|merged.cram</code></pre><h2>DESCRIPTION</h2>
<p>Splits a file by read group, or a specified tag, producing one or more output files matching a common prefix (by default based on the input filename).</p>
<p>Unless the <b>-d</b> option is used, the file will be split according to the <b>@RG</b> tags listed in the header. Records without an RG tag or with an RG tag undefined in the header will cause the program to exit with an error unless the <b>-u</b> option is used.</p>
<p>RG values defined in the header but with no records will produce an output file only containing a header.</p>
<p>If the <b>-d </b><i>TAG</i> option is used, the file will be split on the value in the given aux tag. Only string (type <b>Z</b>) and integer (type <b>i</b> in SAM, plus equivalents in BAM/CRAM) tags are currently supported. Unless the <b>-u</b> option is used, the program will exit with an error if it finds a record without the given tag.</p>
<p>Note that attempting to split on a tag with high cardinality may result in the creation of a large number of output files. To prevent this, the <b>-M</b> option can be used to set a limit on the number of splits made.</p>
<p>Using <b>-d RG</b> behaves in a similar way to the default (without <b>-d</b>), opening an output file for each <b>@RG</b> line in the header. However, unlike the default, new output files will be opened for any RG tags found in the alignment records irrespective of if they have a matching header <b>@RG</b> line.</p>
<p>The <b>-u</b> option may be used to specify the output filename for any records with a missing or unrecognised tag. This option will always write out a file even if there are no records.</p>
<p>Output format defaults to BAM. For SAM or CRAM then either set the format with <b>--output-fmt</b> or use <b>-f</b> to set the file extension e.g. <b>-f %*_%#.sam</b>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-u </b><i>FILE1</i></dt> 
<dd>Put reads with no tag or an unrecognised tag into <i>FILE1</i></dd> 
<dt><b>-h </b><i>FILE2</i></dt> 
<dd>Use the header from <i>FILE2</i> when writing the file given in the <i>-u</i> option. This header completely replaces the one from the input file. It must be compatible with the input file header, which means it must have the same number of references listed in the @SQ lines and the references must be in the same order and have the same lengths.</dd> 
<dt><b>-f </b><i>STRING</i></dt> 
<dd>Output filename format string (see below) [&quot;%*_%#.%.&quot;]</dd> 
<dt><b>-d </b><i>TAG</i></dt> 
<dd>Split reads by TAG value into distinct files. Only the TAG key must be supplied with the option. The value of the TAG has to be a string (i.e. <b>key:Z:value</b>) or an integer (<b>key:i:value</b>). <p>Using this option changes the default filename format string to &quot;%*_%!.%.&quot;, so that tag values appear in the output file names. This can be overridden by using the <b>-f</b> option.</p> </dd> 
<dt><b>-p </b><i>NUMBER</i></dt> 
<dd>Pad numeric values in <b>%#</b> and <b>%!</b> format expansions to this many digits using leading zeros. For <b>%!</b>, only integer tag values will be padded. String tag values will be left unchanged, even if the value only includes digits.</dd> 
<dt><b>-M,--max-split </b><i>NUM</i></dt> 
<dd>Limit the number of files created by the <b>-d</b> option to <i>NUM</i> (default 100). This prevents accidents where trying to split on a tag with high cardinality could result in the creation of a very large number of output files. Once the file limit is reached, any tag values not already seen will be treated as unmatched and the program will exit with an error unless the <b>-u</b> option is in use. <p>If desired, the limit can be removed using <b>-M -1</b>, although in practice the number of outputs will still be restricted by system limits on the number of files that can be open at once.</p> <p>If splitting by read group, and the read group count in the header is higher than the requested limit then the limit will be raised to match.</p> </dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output</dd> 
<dt><b>--no-PG</b></dt> 
<dd>Do not add a @PG line to the header of the output file.</dd>
</dl>
<p>Format string expansions:</p>
<table> <tr> <td><b>%%</b></td> <td>%</td> </tr> <tr> <td><b>%*</b></td> <td>basename</td> </tr> <tr> <td><b>%#</b></td> <td>index (of @RG in the header, or count of TAG values seen so far)</td> </tr> <tr> <td><b>%!</b></td> <td>@RG ID or TAG value</td> </tr> <tr> <td><b>%.</b></td> <td>output format filename extension</td> </tr>
</table>
<dl> 
<dt><b>-@, --threads </b><i>INT</i></dt> 
<dd>Number of input/output compression threads to use in addition to main thread [0].  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Martin Pollard from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-addreplacerg</i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
