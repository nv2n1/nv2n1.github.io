---
title: "mcxarray(1)"
name: "mcxarray"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcxarray/"
description: "mcxarray – Transform array data to MCL matrices"
---

<p>mcxarray – Transform array data to MCL matrices</p> <h2>SYNOPSIS</h2>
<p>mcxarray [options]</p><p>mcxarray [-data fname (input data file)] [-imx fname (input matrix file)] [-co num ((absolute) cutoff for output values (required))] [-skipr &lt;num&gt; (skip &lt;num&gt; data rows)] [-skipc &lt;num&gt; (skip &lt;num&gt; data columns)] [-o fname (output file fname)] [--text-table (write output in full text table format)] [-write-tab &lt;fname&gt; (write row labels to file)] [-l &lt;num&gt; (take labels from column &lt;num&gt;)]</p><p>[--pearson (use Pearson correlation (default))] [--spearman (use Spearman rank correlation)] [--dot (use dot product)] [--cosine (use cosine (similarity))] [--slow-cosine (use cosine(0.5 alpha) (similarity))]</p><p>[--angle (use angle between vectors (note: a metric distance))] [--acute-angle (use acute angle between vectors)] [--angle-norm (use normalised angle between vectors (by pi))] [--acute-angle-norm (use normalised acute angle between vectors (by pi/2))] [--sine (use sine (note: a metric distance))] [--slow-sine (use sine(0.5 alpha) (note: a metric distance))] [--euclid (use Euclidean distance between vectors)] [--max (use L-oo, aka Chebyshev distance)] [--taxi (use L-1, aka taxi, aka city-block distance)] [-minkowski &lt;num&gt; (use Minkowski distance with power &lt;num&gt;)] [-fp &lt;mode&gt; (use fingerprint measure)]</p><p>[-digits &lt;num&gt; (output precision)] [--write-binary (write output in binary format)] [-t &lt;int&gt; (use &lt;int&gt; threads)] [-J &lt;intJ&gt; (a total of &lt;intJ&gt; jobs are used)] [-j &lt;intj&gt; (this job has index &lt;intj&gt;)] [-start &lt;int&gt; (start at column &lt;int&gt; inclusive)] [-end &lt;int&gt; (end at column &lt;int&gt; EXclusive)] [--transpose-data (work with the transposed data matrix)] [--rank-transform (rank transform the data first)] [-tf spec (transform result network)] [-table-tf spec (transform input table before processing)] [-n mode (normalize input)] [--zero-as-na (treat zeroes as missing data)] [--sparse (do not store zero values)] [-write-data &lt;fname&gt; (write data to file)] [-write-na &lt;fname&gt; (write NA matrix to file)] [--job-info (print index ranges for this job)] [--help (print this help)] [-h (print this help)] [--version (print version information)]</p><h2>DESCRIPTION</h2><p><b>mcxarray</b> can either read a flat file containing array data (<b>-data</b>) or a matrix file satisfying the mcl input format (<b>-imx</b>). In the former case it will by default work with the rows as the data vectors. In the latter case it will by default work with the columns as the data vectors (note that mcl matrices are presented as a listing of columns). This can be changed for both using the <b>--transpose-data</b> option.</p>
<p>The input data may contain missing data in the form of empty columns, NA values (not available/applicable), or NaN values (not a number). The program keeps track of these, and when computing the correlation between two rows or columns ignores all positions where any one of the two has missing data.</p> <h2>OPTIONS</h2><p> <br/> <b>-data</b> fname (<i>input data file</i>) <br/> Specify the data file containing the expression values. It should be tab-separated. <br/>
</p>
<p> <br/> <b>-imx</b> fname (<i>input matrix file</i>) <br/> The expression values are read from a file in mcl matrix format. <br/>
</p>
<p> <br/> <b>--pearson</b> (<i>use Pearson correlation (default)</i>) <br/> <br/> <br/> <b>--spearman</b> (<i>use Spearman rank correlation</i>) <br/> <br/> <br/> <b>--cosine</b> (<i>use cosine</i>) <br/> <br/> <br/> <b>--slow-cosine</b> (<i>use cosine(0.5 alpha) (similarity)</i>) <br/> <br/> <br/> <b>--dot</b> (<i>use the dot product</i>) <br/> <br/> <br/> All these measures express the level of similarity or correlation between two vectors. Note that the dot product is not normalised and should only be used with very good reason. A few more similarity measures are provided by the fingerprint option <b>-fp</b> described below. <br/>
</p>
<p> <br/> <b>-fp</b> &lt;mode&gt; (<i>specify fingerprint measure</i>) <br/> Fingerprints are used to define an entity in terms of it having or not having certain traits. This means that a fingerprint can be represented by a boolean vector, and a set of fingerprints can be represented by an array of such vectors. In the presence of many traits and entities the dimensions of such a matrix can grow large. The sparse storage employed by MCL-edge is ideally suited to this, and mcxarray is ideally suited to the computation of all pairwise comparisons between such fingerprints. Currently mcxarray supports five different types of fingerprint, described below. Given two fingerprints, the number of traits unique to the first is denoted by <i>a</i>, the number unique to the second is denoted by <i>b</i>, and the number that they have in common is denoted by <i>c</i>.</p>
<p> <br/> hamming <br/> The Hamming distance, defined as <i>a</i>+<i>b</i>. <br/>
</p>
<p> <br/> tanimoto <br/> The Tanimoto similarity measure, <i>c</i>/(<i>a</i>+<i>b</i>+<i>c</i>). <br/>
</p>
<p> <br/> cosine <br/> The cosine similarity measure, <i>c</i>/sqrt((<i>a</i>+<i>c</i>)*(<i>b</i>+<i>c</i>)). <br/>
</p>
<p> <br/> meet <br/> Simply the number of shared traits, identical to <i>c</i>. <br/>
</p>
<p> <br/> cover <br/> A normalised and non-symmetric similarity measure, representing the fraction of traits shared relative to the number of traits by a single entity. This gives the value <i>c</i>/(<i>a</i>+<i>c</i>) in one direction, and the value <i>c</i>/(<i>b</i>+<i>c</i>) in the other. <br/> <br/>
</p>
<p> <br/> <b>--sine</b> (<i>use sine (note: a metric distance)</i>) <br/> <br/> <br/> <b>--slow-sine</b> (<i>use sine(0.5 alpha) (note: a metric distance)</i>) <br/> <br/> <br/> <b>--angle</b> (<i>use angle between vectors (note: a metric distance)</i>) <br/> <br/> <br/> <b>--acute-angle</b> (<i>use acute angle between vectors</i>) <br/> <br/> <br/> <b>--angle-norm</b> (<i>use normalised angle between vectors (by pi)</i>) <br/> <br/> <br/> <b>--acute-angle-norm</b> (<i>use normalised acute angle between vectors (by pi/2)</i>) <br/> <br/> <br/> <b>--euclid</b> (<i>use Euclidean distance between vectors</i>) <br/> <br/> <br/> <b>--max</b> (<i>use L-oo, aka Chebyshev distance</i>) <br/> <br/> <br/> <b>--taxi</b> (<i>use L-1, aka taxi, aka city-block, aka Manhattan distance</i>) <br/> <br/> <br/> <b>-minkowski</b> &lt;num&gt; (<i>use Minkowski distance with power &lt;num&gt;</i>) <br/> <br/> <br/> All these measures express the level of dissimilarity or distance between two vectors. <br/>
</p>
<p> <br/> <b>-skipr</b> &lt;num&gt; (<i>skip &lt;num&gt; data rows</i>) <br/> Skip the first <i>&lt;num&gt;</i> data rows. <br/>
</p>
<p> <br/> <b>-skipc</b> &lt;num&gt; (<i>skip &lt;num&gt; data columns</i>) <br/> Ignore the first <i>&lt;num&gt;</i> data columns. <br/>
</p>
<p> <br/> <b>-l</b> &lt;num&gt; (<i>take labels from column &lt;num&gt;</i>) <br/> Specifies to construct a tab of labels from this data column. The tab can be written to file using <b>-write-tab</b> <i>fname</i>. <br/>
</p>
<p> <br/> <b>-write-tab</b> &lt;fname&gt; (<i>write row labels to file</i>) <br/> Write a tab file. In the simple case where the labels are in the first data column it is sufficient to issue <b>-skipc</b> <b>1</b>. If more data columns need to be skipped one must explicitly specify the data column to take labels from with <b>-l</b> <i>l</i>. <br/>
</p>
<p> <br/> <b>-t</b> &lt;int&gt; (<i>use &lt;int&gt; threads</i>) <br/> <br/> <br/> <b>-J</b> &lt;intJ&gt; (<i>a total of &lt;intJ&gt; jobs are used</i>) <br/> <br/> <br/> <b>-j</b> &lt;intj&gt; (<i>this job has index &lt;intj&gt;</i>) <br/> <br/> <br/> Computing all pairwise correlations is time-intensive for large input. If you have multiple CPUs available consider using as many threads. Additionally it is possible to spread the computation over multiple jobs/machines. These three options are described in the <b>clmprotocols</b> manual page. The following set of options, if given to as many commands, defines three jobs, each running four threads.</p>

<pre>-t 4 -J 3 -j 0 -o out.0
-t 4 -J 3 -j 1 -o out.1
-t 4 -J 3 -j 2 -o out.2</pre>
<p>The output can then be collected with</p>

<pre>mcx collect --add-matrix -o out.all out.[0-2]</pre>

<p> <br/> <b>--job-info</b> (<i>print index ranges for this job</i>) <br/> <br/> <br/> <b>-start</b> &lt;int&gt; (<i>start at column &lt;int&gt; inclusive</i>) <br/> <br/> <br/> <b>-end</b> &lt;int&gt; (<i>end at column &lt;int&gt; EXclusive</i>) <br/> <br/> <br/> <b>--job-info</b> can be used to list the set of column ranges to be processed by the job as a result of the command line options <b>-t</b>, <b>-J</b>, and <b>-j</b>. If a job has failed, this option can be used to manually split those ranges into finer chunks, each to be processed as a new sub-job specified with <b>-start</b> and <b>-end</b>. With the latter two options, it is impossible to use parallelization of any kind (i.e. any of the <b>-t</b>, <b>-J</b>, and <b>-j</b> options). <br/>
</p>
<p> <br/> <b>-o</b> fname (<i>output file fname</i>) <br/> Output file name. <br/>
</p>
<p> <br/> <b>--text-table</b> (<i>write output in full text table format</i>) <br/> The output will be written in tabular format rather than native <b>mcl-edge</b> format. <br/>
</p>
<p> <br/> <b>-digits</b> &lt;num&gt; (<i>output precision</i>) <br/> Specify the precision to use in native interchange format. <br/>
</p>
<p> <br/> <b>--write-binary</b> (<i>write output in binary format</i>) <br/> Write output matrices in native binary format. <br/>
</p>
<p> <br/> <b>-co</b> num (<i>(absolute) cutoff for output values</i>) <br/> <br/> <br/> Output values of magnitude smaller than <i>num</i> are removed (set to zero). Thus, negative values are removed only if their positive counterpart is smaller than <i>num</i>. <br/>
</p>
<p> <br/> <b>--transpose-data</b> (<i>work with the transpose</i>) <br/> Work with the transpose of the input data matrix. <br/>
</p>
<p> <br/> <b>--rank-transform</b> (<i>rank transform the data first</i>) <br/> The data is rank-transformed prior to the computation of pairwise measures. <br/>
</p>
<p> <br/> <b>-write-data</b> &lt;fname&gt; (<i>write data to file</i>) <br/> This writes the data that was read in to file. If <b>--spearman</b> is specified the data will be rank-transformed. <br/>
</p>
<p> <br/> <b>-write-na</b> &lt;fname&gt; (<i>write NA matrix to file</i>) <br/> This writes all positions for which no data was found to file, in native mcl matrix format. <br/>
</p>
<p> <br/> <b>--zero-as-na</b> (<i>treat zeroes as missing data</i>) <br/> This option can be useful when reading data with the <b>-imx</b> option, for example after it has been loaded from label input by <b>mcxload</b>. An example case is the processing of a large number of probe rankings, where not all rankings contain all probe names. The rankings can be loaded using <b>mcxload</b> with a tab file containing all probe names. Probes that are present in the ranking are given a positive ordinal number reflecting the ranking, and probes that are absent are implicitly given the value zero. With the present option mcxarray will handle the correlation computation in a reasonable way. <br/>
</p>
<p> <br/> <b>--sparse</b> (<i>do not store zero data value</i>) <br/> With this option internal calculations are performed on compressed data where zeroes are not stored. This can be useful when the input data is very large. <br/>
</p>
<p> <br/> <b>-n</b> mode (<i>normalization mode</i>) <br/> If <i>mode</i> is set to <b>z</b> the data will be normalized based on z-score. No other modes are currently supported. <br/>
</p>
<p> <br/> <b>-tf</b> spec (<i>transform result network</i>) <br/> <br/> <br/> <b>-table-tf</b> spec (<i>transform input table before processing</i>) <br/> <br/> <br/> The transformation syntax is described in <b>mcxio(5)</b>. <br/>
</p>
<p> <br/> <b>--help</b> (<i>print help</i>) <br/> <br/> <br/> <b>-h</b> (<i>print help</i>) <br/> <br/> <br/> <br/>
</p>
<p> <br/> <b>--version</b> (<i>print version information</i>) <br/> <br/>
</p> <h2>AUTHOR</h2><p>Stijn van Dongen.</p> <h2>SEE ALSO</h2><p><b>mcl(1)</b>, <b>mclfaq(7)</b>, and <b>mclfamily(7)</b> for an overview of all the documentation and the utilities in the mcl family.</p>
