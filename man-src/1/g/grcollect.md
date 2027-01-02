---
title: "grcollect(1)"
name: "grcollect"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grcollect/"
description: "grcollect – performing transposition on the input tabulated data"
---

<p>grcollect – performing transposition on the input tabulated data</p> <h2>SYNOPSIS</h2>
<pre><code>grcollect [options] &lt;input&gt; [...] [-o &lt;output&gt;|-b &lt;basename&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The main purpose of the program `grcollect` is twofold. First, it is intended to do data transposition on the input data, i.e. the input (which is read from files or standard input) is sorted and splitted to separate files where the splitting is based on a respective key. These keys are taken from the input data. In such a case where the input is from more files and each key is unique in a given file, this process is called data transposition (since it is similar when a 2 dimensional data matrix is stored in the form as each row is in a separate file, and one intends to transpose the matrix, i.e. store each column in a separate file). The other feature of `grcollect` is to do some sort of statistics on data associated to different keys. These statistics include average (mean, median, mode) and scatter (standard deviation or median deviance) estimations with the optional deselection of outlier points, summation, count statistics and so on.</p> <h2>OPTIONS</h2> <h3>General options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Give general summary about the command line options.</dd> 
<dt><b>--long-help</b>, <b>--help-long</b></dt> 
<dd>Gives a detailed list of command line options.</dd> 
<dt><b>--wiki-help</b>, <b>--help-wiki</b>, <b>--mediawiki-help</b>, <b>--help-mediawiki</b></dt> 
<dd>Gives a detailed list of command line options in Mediawiki format.</dd> 
<dt><b>--version</b>, <b>--version-short</b>, <b>--short-version</b></dt> 
<dd>Give some version information about the program.</dd> 
<dt>&lt;input&gt; [,&lt;input&gt;, ...]</dt> 
<dd>Name of the input file. At least, one file should be specified. Reading from standard input can be forced using a single dash &quot;-&quot; as input file name. More dashes are silently ignored.</dd> 
<dt><b>-c</b>, <b>--col-base</b> &lt;key column index&gt;</dt> 
<dd>Column index for the key.</dd>
</dl> <h3>Data transposition specific options:</h3>
<dl> 
<dt><b>-b</b>, <b>--basename</b> &lt;base-%b-name&gt;</dt> 
<dd>Base name of the output files. The base name string should conatain at least one &quot;%b&quot; tag, which is replaced by the respective key string on the creation of the file.</dd> 
<dt><b>-x</b>, <b>--extension</b> &lt;extension&gt;, <b>-p</b>, <b>--prefix</b> &lt;prefix&gt;</dt> 
<dd>Equivalent to &quot;-b|--basename &lt;prefix&gt;%b.&lt;extension&gt;&quot;. Note that in practice, &lt;prefix&gt; might be some sort of directory name and extension is a regular file extension, but the above substitution is done literally. Therefore, the &quot;dot&quot; between the key and the &lt;extension&gt; is always inserted in the final name of the output files but a trailing slash is required at the end of &lt;prefix&gt; if the files are to be created in that particular directory. Note also that this case, the target directory must exist before the invocation of `grcollect`, otherwise the output files cannot be created.</dd> 
<dt><b>-C</b>, <b>--comment</b></dt> 
<dd>Insert a commented line (starting with &quot;#&quot;) containing information about the version and command line invocation syntax of `grcollect` to the beginning of the transposed files.</dd> 
<dt><b>-S</b>, <b>--additional-comment</b> &lt;...&gt;</dt> 
<dd>Insert an additional commented lines (starting with &quot;#&quot;) to the beginning of the transposed files.</dd>
</dl> <h3>Options for cumulative statistics:</h3>
<dl> 
<dt><b>-d</b>, <b>--col-stat</b> &lt;&gt;[,...]</dt> 
<dd>Comma-separated list of column indices on which the statistics are to be calculated. Columns with non-numerical contents are ignored.Note that this option imply the cumulative statistics mode of `grcollect`.</dd> 
<dt><b>-o</b>, <b>--output</b> &lt;filename&gt;</dt> 
<dd>The name of the output file to which the output statistics are written. The total number of columns in this file will be 1+C*N, where C is the number of columns (see <b>-d</b>|--col-stat) on which the statistics are calculated and N is the number of statistic quantities (see <b>--stat</b>). The first column in the output file is the key, which is followed by the per-column list of statistics, in the same order as the user defined after <b>-d</b>|--col-stat and <b>--stat</b>.</dd> 
<dt><b>-s</b>, <b>--stat</b> &lt;list of statistics&gt;</dt> 
<dd>Comma-separated list of statistics to be estimated on the input data. These can be one or more of the following:</dd> 
<dt>count</dt> 
<dd>Total number of records, for the given key.</dd> 
<dt>rcount</dt> 
<dd>The number of records after rejecting outliers (i.e. it is always the same as the &quot;count&quot; value if no &quot;--rejection&quot; was used).</dd> 
<dt>mean, median, mode</dt> 
<dd>Mean, median or mode statistics of the data.</dd> 
<dt>rmean, rmedian, rmode</dt> 
<dd>Mean, median or mode, after rejecting outliers.</dd> 
<dt>{mean|median|mode}stddev, {mean|median|mode}meddev, stddev</dt> 
<dd>Scatter of the data around the mean, median or mode. The scatter can either be standard deviation (stddev) or median deviance (meddev). The literal &quot;stddev&quot; is the classic standard deviation, equivalent to &quot;meanstddev&quot;.</dd> 
<dt>r{mean|median|mode}stddev, r{mean|median|mode}meddev, rstddev</dt> 
<dd>The same scatters as above but after rejecting outliers.</dd> 
<dt>sum, rsum</dt> 
<dd>Sum of the data, esp. total sum and sum after rejecting outliers.</dd> 
<dt>sum2, rsum2</dt> 
<dd>Sum of the squares, total and after rejecting outliers.</dd> 
<dt>min, max</dt> 
<dd>Minimal and maximal data values.</dd> 
<dt>rmin, rmax</dt> 
<dd>Minimal and maximal data values after the rejection of outliers.</dd> 
<dt><b>-r</b>, <b>--rejection</b> column=&lt;index&gt;,&lt;rejection parameters&gt;</dt> 
<dd>Comma-separated directives for outlier rejection for the specified column. The rejection parameters are:</dd> 
<dt>iterations=&lt;n&gt;</dt> 
<dd>Maximum number of iterations to reject outliers.</dd> 
<dt>mean, median, mode</dt> 
<dd>Use the mean, median or mode for the center of the rejection.</dd> 
<dt>stddev, meddev, absolute=&lt;limit&gt;</dt> 
<dd>Use the standard deviation or median deviance for rejection limit units or define an absolute limit for rejection level.</dd>
</dl>
<p>Note that each column can have different kind of rejection method, thus more than one &quot;--rejection ...&quot; command line option can be used at the invocation of `grcollect`.</p> <h3>Other options:</h3>
<dl> 
<dt><b>-m</b>, <b>--max-memory</b> &lt;memory&gt;[kmg]</dt> 
<dd>Maximum amount of memory available for `grcollect`. The prefixes &quot;k&quot;, &quot;m&quot; or &quot;g&quot; can be used for kilobytes, megabytes and gigabytes, respectively. On 32bit systems, the maximum memory is limited to 3gigabytes. Note that `grcollect` does not use any kind of operating system specific methods to determine the maximum amount of memory, it always should be set by the user. The default value of 8 megabytes is somewhat small, so upon massive data transposition (tens or hundreds of gigabytes), this limit is worth to be set accordingly to the physical memory available.</dd> 
<dt><b>-t</b>, <b>--tmpdir</b> &lt;directory&gt;</dt> 
<dd>Directory for temporary file storage. Note that the default temporary directory is always the current one (which is is equivalent to define &quot;--tmpdir ./&quot;), since in a usual configuration the <i>/tmp</i> directory is small, moreover, it can be some sort of &quot;tmpfs&quot;, temporary file system mount on the physical memory itself.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;apal@szofi.net&gt;, see also https://fitsh.net/.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1996, 2002, 2004-2008, 2010-2016, 2018-2020; Pal, Andras &lt;apal@szofi.net&gt;</p>
