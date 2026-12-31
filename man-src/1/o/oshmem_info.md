---

title: "oshmem_info(1)"
name: "oshmem_info"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oshmem_info/"
description: "oshmem_info – Display information about the OpenSHMEM installation"
---

<p>oshmem_info - Display information about the OpenSHMEM installation</p> <h2>SYNOPSIS</h2>
<pre><code>oshmem_info [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>oshmem_info</b> provides detailed information about the OpenSHMEM installation. It can be useful for at least three common scenarios:</p> <dl> 
<dt>1.</dt> 
<dd>Checking local configuration and seeing how OpenSHMEM was installed.</dd> 
<dt>2.</dt> 
<dd>Submitting bug reports / help requests to the OpenSHMEM community (see Getting help).</dd> 
<dt>3.</dt> 
<dd>Seeing a list of installed OpenSHMEM plugins and querying what MCA parameters they support.</dd>
</dl><p><b>Note:</b></p> <p><b>oshmem_info</b> defaults to only showing a few MCA parameters by default (i.e., level 1 parameters). Use the <b>--level</b> option to enable showing more options (see the LEVELS section for more information).</p><h2>OPTIONS</h2>
<p><b>oshmem_info</b> accepts the following options:</p> <ul> <li><b>-a</b>, <b>--all</b>: Show all configuration options and MCA parameters</li> <li><b>--arch</b>: Show architecture OpenSHMEM was compiled on</li> <li><b>-c</b>, <b>--config</b>: Show configuration options</li> <li><b>-gmca</b>, <b>--gmca &lt;param&gt; &lt;value&gt;*</b>: Pass global MCA parameters that are applicable to all contexts.</li> <li><b>-h</b>, <b>--help*</b>: Shows help / usage message</li> <li><b>--hostname</b>: Show the hostname that OpenSHMEM was configured and built on</li> <li><b>--internal</b>: Show internal MCA parameters (not meant to be modified by users)</li> <li><b>--level</b>: Show only variables with at most this level (1-9). The default is 1 unless <b>--all</b> is specified without <b>--level</b> in which case the default is 9. See the LEVELS section for more information.</li> <li><b>-mca</b>, <b>--mca &lt;param&gt; &lt;value&gt;</b>: Pass context-specific MCA parameters; they are considered global if <b>--gmca</b> is not used and only one context is specified.</li> <li><b>--param &lt;type&gt; &lt;component&gt;</b>: Show MCA parameters. The first parameter is the type of the component to display; the second parameter is the specific component to display (or the keyword <b>all</b>, meaning “display all components of this type”).</li> <li><b>--parsable</b>: When used in conjunction with other parameters, the output is displayed in a machine-parsable format <b>--parseable</b> Synonym for <b>--parsable</b>.</li> <li><b>--path &lt;type&gt;</b>: Show paths that OpenSHMEM was configured with. Accepts the following parameters: <b>prefix</b>, <b>bindir</b>, <b>libdir</b>, <b>incdir</b>, <b>pkglibdir</b>, <b>sysconfdir</b>.</li> <li><b>--pretty</b>: When used in conjunction with other parameters, the output is displayed in prettyprint format (default)</li> <li><b>--selected-only</b>: Show only variables from selected components.</li> <li><b>-V</b>, <b>--version*</b>: Show version of OpenSHMEM.</li>
</ul><h2>LEVELS</h2> <dl> 
<dt>1.</dt> 
<dd>Basic information of interest to users</dd> 
<dt>2.</dt> 
<dd>Detailed information of interest to users</dd> 
<dt>3.</dt> 
<dd>All remaining information of interest to users</dd> 
<dt>4.</dt> 
<dd>Basic information required for tuning</dd> 
<dt>5.</dt> 
<dd>Detailed information required for tuning</dd> 
<dt>6.</dt> 
<dd>All remaining information required for tuning</dd> 
<dt>7.</dt> 
<dd>Basic information for OpenSHMEM implementors</dd> 
<dt>8.</dt> 
<dd>Detailed information for OpenSHMEM implementors</dd> 
<dt>9.</dt> 
<dd>All remaining information for OpenSHMEM implementors</dd>
</dl><h2>EXAMPLES</h2> 
<pre>shell$ oshmem_info
</pre>
<p>Show the default output of options and listing of installed components in a human-readable / prettyprint format.</p> 
<pre>shell$ oshmem_info --parsable
</pre>
<p>Show the default output of options and listing of installed components in a machine-parsable format.</p> 
<pre>shell$ oshmem_info --param btl openib
</pre>
<p>Show the MCA parameters of the “openib” BTL component in a human-readable / prettyprint format.</p> 
<pre>shell$ oshmem_info --param btl openib --parsable
</pre>
<p>Show the MCA parameters of the “openib” BTL component in a machine-parsable format.</p> 
<pre>shell$ oshmem_info --path bindir
</pre>
<p>Show the “bindir” that OpenSHMEM was configured with.</p> 
<pre>shell$ oshmem_info --version ompi full --parsable
</pre>
<p>Show the full version numbers of OpenSHMEM (including the ORTE and OPAL version numbers) in a machine-readable format.</p> 
<pre>shell$ oshmem_info --version btl major
</pre>
<p>Show the major version number of all BTL components in a prettyprint format.</p> 
<pre>shell$ oshmem_info --version btl:tcp minor
</pre>
<p>Show the minor version number of the TCP BTL component in a prettyprint format.</p> 
<pre>shell$ oshmem_info --all
</pre>
<p>Show <i>all</i> information about the OpenSHMEM installation, including all components that can be found, the MCA parameters that they support, versions of OpenSHMEM and the components, etc.</p> <h2>Copyright</h2>
<p>2003-2026, The Open MPI Community</p>
