---
title: "fitsdiff(1)"
name: "fitsdiff"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fitsdiff/"
description: "fitsdiff – compare two FITS image files and report the differences in header keywords and data."
---

<p>fitsdiff – compare two FITS image files and report the differences in header keywords and data.</p> <h2>SYNOPSIS</h2>
<pre><code>fitsdiff [OPTION]... FILE1 FILE2</code></pre><h2>DESCRIPTION</h2>
<p><b>fitsdiff</b> is a command line script based on pyfits to compare two FITS image files and report the differences in header keywords and data.</p>
<p><i>FILE1</i> and <i>FILE2</i> are the two files to be compared. They may also be wild cards, in such cases, they must be enclosed by double or single quotes, or they may be directory names. If both are directory names, all files in each of the directories will be included; if only one is directory name, then the directory name will be prefixed to the file name(s) specified by the other argument. For example:</p>
<dl> 
<dt><b>% fitsdiff &quot;*.fits&quot; &quot;/machine/data1&quot;</b></dt> 

</dl>
<p>will compare all FITS files in the current directory to the corresponding files in the directory <i>/machine/data1</i>.</p>
<p>If the two files are identical within the specified conditions, it will report &quot;No difference is found.&quot; If the value(s) of <i>-c</i> and <i>-k</i> takes the form <i>@filename</i>, list is in the text file <i>filename</i>, and each line in that text file contains one keyword.</p>
<p><b>fitsdiff</b> commandline arguments can also be set using the environment variable <i>FITSDIFF_SETTINGS</i>. If the <i>FITSDIFF_SETTINGS</i> environment variable is present, each argument present will override the corresponding argument on the commandline. This environment variable exists to make it easier to change the behavior of <b>fitsdiff</b> on a global level, such as in a set of regression tests.</p> <h2>GENERIC OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display terse usage information (help).</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Produce no output and just return a status code.</dd> 
<dt><b>-n</b> <i>INTEGER</i>, <b>--num-diffs</b>=<i>INTEGER</i></dt> 
<dd>Max number of data differences (image pixel or table element) to report per extension (default 10).</dd> 
<dt><b>-d</b> <i>NUMBER</i>, <b>--difference-tolerance</b>=<i>NUMBER</i></dt> 
<dd>The relative tolerance for comparison of two numbers, specifically two floating point numbers. This applies to data in both images and tables, and to floating point keyword values in headers (default 0.0).</dd> 
<dt><b>-b</b>, <b>--no-ignore-blanks</b></dt> 
<dd>Don't ignore trailing blanks (whitespace) in string values. Otherwise trailing blanks both in header keywords/values and in table column values) are not treated as significant i.e. without this option 'ABC ' and 'ABC' are considered equivalent.</dd> 
<dt><b>--no-ignore-blank-cards</b></dt> 
<dd>Don't ignore entirely blank cards in headers. Normally <i>fitsdiff</i> does not consider blank cards when comparing headers, but this will ensure that even blank cards match up.</dd> 
<dt><b>-o</b> <i>FILE</i>, <b>--output-file</b>=<i>FILE</i></dt> 
<dd>Output results to this file; otherwise results are printed to stdout.</dd>
</dl> <h2>HEADER COMPARISON OPTIONS</h2>
<dl> 
<dt><b>-k</b> <i>KEYWORDS</i>, <b>--ignore-keywords</b>=<i>KEYWORDS</i></dt> 
<dd>Comma-separated list of keywords not to be compared. Keywords may contain wildcard patterns. To exclude all keywords, use &quot;*&quot;; make sure to have double or single quotes around the asterisk.</dd> 
<dt><b>-c</b> <i>KEYWORDS</i>, <b>--ignore-comments</b>=<i>KEYWORDS</i></dt> 
<dd>Comma-separated list of keywords whose comments will not be compared. Wildcards may be used as with <i>--ignore-keywords</i>.</dd>
</dl> <h2>TABLE COMPARISON OPTIONS</h2>
<dl> 
<dt><b>-f</b> <i>COLUMNS</i>, <b>--ignore-fields</b>=<i>COLUMNS</i></dt> 
<dd>Comma-separated list of fields (i.e. columns) not to be compared. All columns may be excluded using &quot;*&quot; as with <i>--ignore-keywords</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>% fitsdiff -k filename,filtnam1 -n 5 -d 1.e-6 test1.fits test2</b> <br/> This command will compare files <i>test1.fits</i> and <i>test2.fits</i>, report maximum of 5 different pixels values per extension, only report data values larger than 1.e-6 relative to each other, and will neglect the different values of keywords <i>FILENAME</i> and <i>FILTNAM1</i> (or their very existence).</p>
