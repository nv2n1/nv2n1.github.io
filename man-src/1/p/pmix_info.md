---
title: "pmix_info(1)"
name: "pmix_info"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmix_info/"
description: "pmix_info – Display information about the PMIx installation"
---

<p>pmix_info - Display information about the PMIx installation</p> <h2>SYNOPSIS</h2>
<pre><code>pmix_info [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmix_info</b> provides detailed information about the PMIx installation. It can be useful for at least three common scenarios:</p> <dl> 
<dt>1.</dt> 
<dd>Checking local configuration and seeing how PMIx was installed.</dd> 
<dt>2.</dt> 
<dd>Submitting bug reports / help requests to the PMIx community (see Getting help).</dd> 
<dt>3.</dt> 
<dd>Seeing a list of installed PMIx plugins and querying what MCA parameters they support.</dd>
</dl><h2>OPTIONS</h2>
<p><b>pmix_info</b> accepts the following options:</p> <ul> <li><b>-h</b> | <b>--help &lt;arg0&gt;</b>: Show help message. If the optional argument is not provided, then a generalized help message similar to the information provided here is returned. If an argument is provided, then a more detailed help message for that specific command line option is returned.</li> <li><b>-v</b> | <b>--verbose</b>: Enable debug output.</li> <li><b>-V</b> | <b>--version</b>: Print version and exit.</li> <li><b>-a</b> | <b>--all</b>: Show all configuration options and MCA parameters.</li> <li><b>--arch</b>: Show architecture on which PMIx was compiled.</li> <li><b>-c</b> | <b>--config</b>: Show configuration options</li> <li><b>--hostname</b>: Show the hostname on which PMIx was configured and built.</li> <li><b>--internal</b>: Show internal MCA parameters (not meant to be modified by users).</li> <li><b>--param &lt;arg0&gt;:&lt;arg1&gt;,&lt;arg2&gt;</b>: Show MCA parameters. The first parameter is the framework (or the keyword “all”); the second parameter is a comma-delimited list of specific component names (if only &lt;arg0&gt; is given, then all components will be reported).</li> <li><b>--path &lt;type&gt;</b>: Show paths that PMIx was configured with. Accepts the following parameters: <b>all</b>, <b>prefix</b>, <b>bindir</b>, <b>libdir</b>, <b>incdir</b>, <b>pkglibdir</b>, <b>sysconfdir</b>.</li> <li><b>--pretty-print</b>: When used in conjunction with other parameters, the output is displayed in “prettyprint” format (default)</li> <li><b>--parsable</b>: When used in conjunction with other parameters, the output is displayed in a machine-parsable format</li> <li><b>--parseable</b>: Synonym for <b>--parsable</b></li> <li><b>--color &lt;hue&gt;</b>: Control color coding: auto (default), never, always</li> <li><b>--show-failed</b>: Show the components that failed to load along with the reason why they failed</li> <li><b>--selected-only</b>: Show only variables from selected components.</li>
</ul><h2>EXIT STATUS</h2>
<p>Returns 0 if successful, non-zero if an error is encountered</p> <h2>EXAMPLES</h2>
<p>Examples of using this command.</p>
<p>Show the default output of options and listing of installed components in a human-readable / prettyprint format:</p> 
<pre>pmix_info
</pre>
<p>Show the default output of options and listing of installed components in a machine-parsable format:</p> 
<pre>pmix_info --parsable
</pre>
<p>Show the MCA parameters of the “opa” PNET component in a human-readable / prettyprint format:</p> 
<pre>pmix_info --param pnet opa
</pre>
<p>Show the “bindir” that PMIx was configured with:</p> 
<pre>pmix_info --path bindir
</pre>
<p>Show the version of PMIx version numbers in a prettyprint format:</p> 
<pre>pmix_info --version
</pre>
<p>Show <i>all</i> information about the PMIx installation, including all components that can be found, all the MCA parameters that they support, versions of PMIx and the components, etc.:</p> 
<pre>pmix_info --all
</pre>
<p><b>See also:</b></p> <p><a href="/docs/linux/man/5-openpmix/">openpmix</a>(5)</p><h2>Copyright</h2>
<p>2014-2026, OpenPMIx Community</p>
