---

title: "ompi_info(1)"
name: "ompi_info"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ompi_info/"
description: "ompi_info – Display information about the Open MPI installation"
---

<p>ompi_info – Display information about the Open MPI installation</p> <h2>SYNOPSIS</h2>
<pre><code>ompi_info [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>ompi_info</b> provides detailed information about the Open MPI installation. It can be useful for at least three common scenarios:</p> <dl> 
<dt>1.</dt> 
<dd>Checking local configuration and seeing how Open MPI was installed.</dd> 
<dt>2.</dt> 
<dd>Submitting bug reports / help requests to the Open MPI community (see Getting help).</dd> 
<dt>3.</dt> 
<dd>Seeing a list of installed Open MPI plugins and querying what MCA parameters they support.</dd>
</dl><p><b>Note:</b></p> <p><b>ompi_info</b> defaults to only showing a few MCA parameters by default (i.e., level 1 parameters). Use the <b>--level</b> option to enable showing more options (see the LEVELS section for more information).</p><h2>OPTIONS</h2>
<p><b>ompi_info</b> accepts the following options:</p> <ul> <li><b>-a</b>, <b>--all</b>: Show all configuration options and MCA parameters. Also changes the default MCA parameter level to 9, unless <b>--level</b> is also specified.</li> <li><b>--arch</b>: Show architecture on which Open MPI was compiled.</li> <li><b>-c</b>, <b>--config</b>: Show configuration options</li> <li><b>-gmca</b>, <b>--gmca &lt;param&gt; &lt;value&gt;</b>: Pass global MCA parameters that are applicable to all contexts.</li> <li><b>-h</b>, <b>--help</b>: Shows help / usage message.</li> <li><b>--hostname</b>: Show the hostname on which Open MPI was configured and built.</li> <li><b>--internal</b>: Show internal MCA parameters (not meant to be modified by users).</li> <li><b>--level &lt;level&gt;</b>: Show only variables with at most this level (1-9). The default is 1 unless <b>--all</b> is specified without <b>--level</b>, in which case the default is 9. See the LEVELS section for more information.</li> <li><b>-mca</b>, <b>--mca &lt;param&gt; &lt;value&gt;</b>: Pass context-specific MCA parameters; they are considered global if <b>--gmca</b> is not used and only one context is specified.</li> <li><b>--param &lt;type&gt; &lt;component&gt;</b>: Show MCA parameters. The first parameter is the type of the component to display; the second parameter is the specific component to display (or the keyword <b>all</b>, meaning “display all components of this type”).</li> <li><b>-t</b>, <b>--type</b>: Show MCA parameters of the type specified in the parameter. Accepts the following parameters: <b>unsigned_int</b>, <b>unsigned_long</b>, <b>unsigned_long_long</b>, <b>size_t</b>, <b>string</b>, <b>version_string</b>, <b>bool</b>, <b>double</b>. By default level is 1 unless it is specified with <b>--level</b>.</li> <li><b>--parsable</b>: When used in conjunction with other parameters, the output is displayed in a machine-parsable format <b>--parseable</b> Synonym for <b>--parsable</b>.</li> <li><b>--path &lt;type&gt;</b>: Show paths that Open MPI was configured with. Accepts the following parameters: <b>prefix</b>, <b>bindir</b>, <b>libdir</b>, <b>incdir</b>, <b>pkglibdir</b>, <b>sysconfdir</b>.</li> <li><b>--pretty</b>: When used in conjunction with other parameters, the output is displayed in “prettyprint” format (default)</li> <li><b>--selected-only</b>: Show only variables from selected components.</li> <li><b>-V</b>, <b>--version</b>: Show version of Open MPI.</li>
</ul><h2>LEVELS</h2>
<p>Open MPI has many, many run-time tunable parameters (called “MCA parameters”), and usually only a handful of them are useful to a given user.</p>
<p>As such, Open MPI has divided these parameters up into nine distinct levels, broken down into three categories, each with three sub-categories.</p>
<p>Note that since each MCA parameter is accessible through the MPI_T control variable API (introduced in MPI-3.0), these levels exactly correspond to the nine MPI_T cvar levels.</p>
<p>The three categories are:</p> <dl> 
<dt>1.</dt> 
<dd><b>End user</b>: Generally, these are parameters that are required for correctness, meaning that a user may need to set these just to get their MPI application to run correctly. For example, BTL <b>if_include</b> and <b>if_exclude</b> parameters fit into this category.</dd> 
<dt>2.</dt> 
<dd><b>Application tuner</b>: Generally, these are parameters that can be used to tweak MPI application performance. This even includes parameters that control resource exhaustion levels (e.g., number of free list entries, size of buffers, etc.), and could be considered “correctness” parameters if they’re set too low. But, really — they’re tuning parameters.</dd> 
<dt>3.</dt> 
<dd><b>Open MPI developer</b>: Parameters in this category either don’t fit in the other two, or are specifically intended for debugging / development of Open MPI itself.</dd>
</dl><p>And within each category, there are three sub-categories:</p> <dl> 
<dt>1.</dt> 
<dd><b>Basic</b>: This sub-category is for parameters that everyone in this category will want to see — even less-advanced end users, application tuners, and new OMPI developers.</dd> 
<dt>2.</dt> 
<dd><b>Detailed</b>: This sub-category is for parameters that are generally useful, but users probably won’t need to change them often.</dd> 
<dt>3.</dt> 
<dd><b>All</b>: This sub-category is for all other parameters. Such parameters are likely fairly esoteric.</dd>
</dl><p>Combining the categories and sub-categories, here’s how Open MPI defines all nine levels:</p> <dl> 
<dt>1.</dt> 
<dd>Basic information of interest to end users.</dd> 
<dt>2.</dt> 
<dd>Detailed information of interest to end users.</dd> 
<dt>3.</dt> 
<dd>All remaining information of interest to end users.</dd> 
<dt>4.</dt> 
<dd>Basic information required for application tuners.</dd> 
<dt>5.</dt> 
<dd>Detailed information required for application tuners.</dd> 
<dt>6.</dt> 
<dd>All remaining information required for application tuners.</dd> 
<dt>7.</dt> 
<dd>Basic information for Open MPI implementors.</dd> 
<dt>8.</dt> 
<dd>Detailed information for Open MPI implementors.</dd> 
<dt>9.</dt> 
<dd>All remaining information for Open MPI implementors.</dd>
</dl><p>By default, <b>ompi_info</b> only shows level 1 MCA parameters. To see more MCA parameters, use the <b>--level</b> command line option.</p> <h2>EXAMPLES</h2>
<p>Show the default output of options and listing of installed components in a human-readable / prettyprint format:</p> 
<pre>ompi_info
</pre>
<p>Show the default output of options and listing of installed components in a machine-parsable format:</p> 
<pre>ompi_info --parsable
</pre>
<p>Show the level 1 MCA parameters of the “tcp” BTL component in a human-readable / prettyprint format:</p> 
<pre>ompi_info --param btl tcp
</pre>
<p>Show the level 1 through level 6 MCA parameters of the “tcp” BTL component in a human-readable / prettyprint format:</p> 
<pre>ompi_info --param btl tcp --level 6
</pre>
<p>Show the level 1 MCA parameters of the “tcp” BTL component in a machine-parsable format:</p> 
<pre>ompi_info --param btl tcp --parsable
</pre>
<p>Show the level 1 through level 3 MCA parameters of string type in a human-readable / prettyprint format:</p> 
<pre>ompi_info --type string --pretty-print --level 3
</pre>
<p>Show the “bindir” that Open MPI was configured with:</p> 
<pre>ompi_info --path bindir
</pre>
<p>Show the version of Open MPI version numbers in a prettyprint format:</p> 
<pre>ompi_info --version
</pre>
<p>Show <i>all</i> information about the Open MPI installation, including all components that can be found, all the MCA parameters that they support (i.e., levels 1 through 9), versions of Open MPI and the components, etc.:</p> 
<pre>ompi_info --all
</pre>
<h2>Copyright</h2>
<p>2003-2026, The Open MPI Community</p>
