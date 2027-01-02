---
title: "stilts(1)"
name: "stilts"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts/"
description: "stilts – Starlink Tables Infrastructure Library Tool Set"
---

<p>stilts – Starlink Tables Infrastructure Library Tool Set</p> <h2>SYNOPSIS</h2>
<p>stilts [-help] [-version] [-verbose] [-allowunused] [-prompt] [-bench] [-debug] [-batch] [-memory] [-disk] [-memgui] [-checkversion &lt;vers&gt;] [-stdout &lt;file&gt;] [-stderr &lt;file&gt;] &lt;task&gt; &lt;task-args&gt;</p><p>stilts &lt;task&gt; help[=&lt;param-name&gt;|*]</p><h2>DESCRIPTION</h2>
<p>STILTS provides a number of command-line applications which can be used for manipulating tabular data. Conceptually it sits between, and uses many of the same classes as, the packages STIL, which is a set of Java APIs providing table-related functionality, and TOPCAT, which is a graphical application providing the user with an interactive platform for exploring one or more tables.</p>
<p>Detailed help for each task is available with the <b>help</b> option of the task.</p> <h2>OPTIONS</h2>
<p>Some flags are common to all the tasks in the STILTS package, and these are specified after the stilts invocation itself and before the task name. They generally have the same effect regardless of which task is running.</p>
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints a usage message for the <i>stilts</i> command itself and exits. The message contains a listing of all the known tasks.  </dd> 
<dt><b>-version</b></dt> 
<dd>Prints the STILTS version number and exits.  </dd> 
<dt><b>-verbose</b></dt> 
<dd>Causes more verbose information to be written during operation. Specifically, what this does is to boost the logging level by one notch. It may be specified multiple times to increase verbosity further. The flag <i>+verbose</i> can be used to do the opposite (reduce the logging level by one notch).  </dd> 
<dt><b>-allowunused</b></dt> 
<dd>Causes unused parameter settings on the command line to be tolerated. Normally, any unused parameters on the command line cause a usage message to be output and the command to fail, on the assumption that if you've supplied a parameter setting that's not doing anything it is probably a mistake and you should be given a chance to correct it. But if this flag is set, you just get a warning through the logging system about any unused parameters, and the command is executed as if they weren't there.  </dd> 
<dt><b>-prompt</b></dt> 
<dd>Most of the STILTS commands have a number of parameters which will assume sensible defaults if you do not give them explicit values on the command line. If you use the <i>-prompt</i> flag, then you will be prompted for every parameter you have not explicitly specified to give you an opportunity to enter a value other than the default.  </dd> 
<dt><b>-bench</b></dt> 
<dd>Outputs the elapsed time taken by the task to standard error on successful completion.  </dd> 
<dt><b>-debug</b></dt> 
<dd>Sets up output suitable for debugging. The most visible consequence of this is that if an error occurs then a full stacktrace is output, rather than just a user-friendly report.  </dd> 
<dt><b>-batch</b></dt> 
<dd>Some parameters will prompt you for their values, even if they offer legal defaults. If you use the <i>-batch</i> flag, then you won't be prompted at all.  </dd> 
<dt><b>-memory</b></dt> 
<dd>Encourages the command to use java heap memory for caching large amounts of data rather than using temporary disk files. The default is to use memory for small tables, and disk for large ones. This flag is in most cases equivalent to specifying the system property <i>-Dstartable.storage=memory</i>.  </dd> 
<dt><b>-disk</b></dt> 
<dd>Encourages the command to use temporary files on disk for caching table data. The default is to use memory for small tables, and disk for large ones. Using this flag may help if you are running out of memory. This flag is in most cases equivalent to specifying the system property <i>-Dstartable.storage=disk</i>.  </dd> 
<dt><b>-memgui</b></dt> 
<dd>Displays a graphical window while the command is running which summarises used and available heap memory. May be useful for profiling or understanding resource constraints.  </dd> 
<dt><b>-checkversion &lt;vers&gt;</b></dt> 
<dd>Requires that the version is exactly as given by the string <i>&lt;vers&gt;</i>. If it is not, STILTS will exit with an error. This can be useful when executing in certain controlled environments to ensure that the correct version of the application is being picked up.  </dd> 
<dt><b>-stdout &lt;file&gt;</b></dt> 
<dd>Sends all normal output from the run to the given file. By default this goes to the standard output stream. Supplying an empty string or &quot;<i>-</i>&quot; for <i>&lt;file&gt;</i> will restore this default behaviour.  </dd> 
<dt><b>-stderr &lt;file&gt;</b></dt> 
<dd>Sends all error output from the run to the given file. By default this goes to the standard error stream. Supplying an empty string or &quot;<i>-</i>&quot; for <i>&lt;file&gt;</i> will restore this default behaviour.  </dd>
</dl> <h2>STILT TASKS</h2>
<p>The following tasks are currently available:</p>
<dl> 
<dt><b>stilts-arrayjoin</b>(1)</dt> 
<dd>Adds table-per-row data as array-valued columns</dd> 
<dt><b>stilts-calc</b>(1)</dt> 
<dd>Evaluates expressions</dd> 
<dt><b>stilts-cdsskymatch</b>(1)</dt> 
<dd>Crossmatches table on sky position against VizieR/SIMBAD table</dd> 
<dt><b>stilts-cone</b>(1)</dt> 
<dd>Executes a Cone Search-like query</dd> 
<dt><b>stilts-coneskymatch</b>(1)</dt> 
<dd>Crossmatches table on sky position against remote cone service</dd> 
<dt><b>stilts-datalinklint</b>(1)</dt> 
<dd>Validates DataLink documents</dd> 
<dt><b>stilts-funcs</b>(1)</dt> 
<dd>Browses functions used by algebraic expression language</dd> 
<dt><b>stilts-mocshape</b>(1)</dt> 
<dd>Generates Multi-Order Coverage maps from shape values</dd> 
<dt><b>stilts-pixfoot</b>(1)</dt> 
<dd>Generates Multi-Order Coverage maps</dd> 
<dt><b>stilts-pixsample</b>(1)</dt> 
<dd>Samples from a HEALPix pixel data file</dd> 
<dt><b>stilts-plot2d</b>(1)</dt> 
<dd>Old-style 2D Scatter Plot</dd> 
<dt><b>stilts-plot3d</b>(1)</dt> 
<dd>Old-style 3D Scatter Plot</dd> 
<dt><b>stilts-plothist</b>(1)</dt> 
<dd>Old-style Histogram</dd> 
<dt><b>stilts-regquery</b>(1)</dt> 
<dd>Queries the VO registry</dd> 
<dt><b>stilts-sqlclient</b>(1)</dt> 
<dd>Executes SQL statements</dd> 
<dt><b>stilts-sqlskymatch</b>(1)</dt> 
<dd>Crossmatches table on sky position against SQL table</dd> 
<dt><b>stilts-sqlupdate</b>(1)</dt> 
<dd>Updates values in an SQL table</dd> 
<dt><b>stilts-taplint</b>(1)</dt> 
<dd>Tests TAP services</dd> 
<dt><b>stilts-tapquery</b>(1)</dt> 
<dd>Queries a Table Access Protocol server</dd> 
<dt><b>stilts-tapresume</b>(1)</dt> 
<dd>Resumes a previous query to a Table Access Protocol server</dd> 
<dt><b>stilts-tapskymatch</b>(1)</dt> 
<dd>Crossmatches table on sky position against TAP table</dd> 
<dt><b>stilts-tcat</b>(1)</dt> 
<dd>Concatenates multiple similar tables</dd> 
<dt><b>stilts-tcatn</b>(1)</dt> 
<dd>Concatenates multiple tables</dd> 
<dt><b>stilts-tcopy</b>(1)</dt> 
<dd>Converts between table formats</dd> 
<dt><b>stilts-tcube</b>(1)</dt> 
<dd>Calculates N-dimensional histograms</dd> 
<dt><b>stilts-tgridmap</b>(1)</dt> 
<dd>Calculates N-dimensional density maps</dd> 
<dt><b>stilts-tgroup</b>(1)</dt> 
<dd>Calculates aggregate functions on groups of rows</dd> 
<dt><b>stilts-tjoin</b>(1)</dt> 
<dd>Joins multiple tables side-to-side</dd> 
<dt><b>stilts-tloop</b>(1)</dt> 
<dd>Generates a single-column table from a loop variable</dd> 
<dt><b>stilts-tmatch1</b>(1)</dt> 
<dd>Performs a crossmatch internal to a single table</dd> 
<dt><b>stilts-tmatch2</b>(1)</dt> 
<dd>Crossmatches 2 tables using flexible criteria</dd> 
<dt><b>stilts-tmatchn</b>(1)</dt> 
<dd>Crossmatches multiple tables using flexible criteria</dd> 
<dt><b>stilts-tmulti</b>(1)</dt> 
<dd>Writes multiple tables to a single container file</dd> 
<dt><b>stilts-tmultin</b>(1)</dt> 
<dd>Writes multiple processed tables to single container file</dd> 
<dt><b>stilts-tpipe</b>(1)</dt> 
<dd>Performs pipeline processing on a table</dd> 
<dt><b>stilts-tskymap</b>(1)</dt> 
<dd>Calculates sky density maps</dd> 
<dt><b>stilts-tskymatch2</b>(1)</dt> 
<dd>Crossmatches 2 tables on sky position</dd> 
<dt><b>stilts-votcopy</b>(1)</dt> 
<dd>Transforms between VOTable encodings</dd> 
<dt><b>stilts-votlint</b>(1)</dt> 
<dd>Validates VOTable documents</dd> 
<dt><b>stilts-xsdvalidate</b>(1)</dt> 
<dd>Validates against XML Schema</dd> 
<dt><b>stilts-plot2plane</b>(1)</dt> 
<dd>Draws a plane plot</dd> 
<dt><b>stilts-plot2sky</b>(1)</dt> 
<dd>Draws a sky plot</dd> 
<dt><b>stilts-plot2cube</b>(1)</dt> 
<dd>Draws a cube plot</dd> 
<dt><b>stilts-plot2sphere</b>(1)</dt> 
<dd>Draws a sphere plot</dd> 
<dt><b>stilts-plot2corner</b>(1)</dt> 
<dd>Draws a matrix of plane plots</dd> 
<dt><b>stilts-plot2time</b>(1)</dt> 
<dd>Draws a time plot</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>stilts-</b><i>&lt;task&gt;</i>(1) for all tasks, <b>topcat</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>
