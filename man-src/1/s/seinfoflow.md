---
title: "seinfoflow(1)"
name: "seinfoflow"
section: "1"
letter: "s"
url: "/docs/linux/man/1-seinfoflow/"
description: "seinfoflow – Information flow analysis for SELinux policies"
---

<p>seinfoflow – Information flow analysis for SELinux policies</p>
 <h2>SYNOPSIS</h2>
<pre><code>seinfoflow [OPTIONS] -m MAP -s SOURCE [-t TARGET (-S|-A LIMIT)] [EXCLUDE [EXCLUDE ...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>seinfoflow</b> is a command line tool that allows the user to perform information flow analyses on an SELinux policy.</p>
 <h2>POLICY</h2>
<p>A single file containing a binary policy. This file is usually named by version on Linux systems, for example, <i>policy.30</i>. This file is usually named <i>sepolicy</i> on Android systems. If no policy file is provided, <b>seinfoflow</b> will search for the policy running on the current system. If no policy can be found, <b>seinfoflow</b> will print an error message and exit.</p>
 <h2>PERMISSION MAP</h2>
<p>A file containing mappings of object permissions for object classes. These mappings are the basis on how to compute the infoflow between types. On Debian a standard permission map can be found when the package <b>python3-sepolgen</b> is installed at <i>/var/lib/sepolgen/perm_map</i>.</p>
 <h2>OPTIONS</h2> <h3>Analysis Settings</h3>
<dl> 
<dt>-p POLICY</dt> 
<dd>Specify the policy to analyze. If none is specified, <b>seinfoflow</b> will search for the policy running on the current system.</dd> 
<dt>-m MAP</dt> 
<dd>Specify the path to the permission map file to use in the information flow analysis.</dd> 
<dt>-s SOURCE</dt> 
<dd>Specify the source type to use in the information flow analysis.</dd> 
<dt>-t TARGET</dt> 
<dd>Specify the target type to use in the information flow analysis. Using this option will also require specifying an analysis algorithm.  </dd>
</dl> <h3>Analysis Algorithms</h3>
<p><b>seinfoflow</b> uses graph algorithms to analyze the information flow paths of an SELinux policy. The following algorithms are options for determining paths from a source type to a target type.</p>
<dl> 
<dt>-S</dt> 
<dd>Print the shortest information flow path(s) from the source type to the target type. If multiple paths have the same length, all will be displayed.</dd> 
<dt>-A LIMIT</dt> 
<dd>Print all information flow path(s) up to LIMIT steps long. Depending on the connectiveness of the policy, a limit of 5 or more may be extremely expensive.  </dd>
</dl> <h3>Analysis Options</h3>
<dl> 
<dt>-w MIN_WEIGHT</dt> 
<dd>Specify the minimum permission weight to consider for the analysis (1-10). The default is 3.</dd> 
<dt>-l LIMIT_FLOWS</dt> 
<dd>Specify the maximum number of information flows to output. The default is unlimited.</dd> 
<dt>-o OUTPUT_PATH</dt> 
<dd>Generate a graphical representation of the analysis in PNG format at the specified path.</dd> 
<dt>-b &lt;boolname&gt;:true[,&lt;boolname2&gt;:false,...]</dt> 
<dd>Specify boolean values to use in the analysis. Multiple booleans can be specified, separated by commas. Alternatively, this option can be set with the special value &quot;-b default&quot; to use the default boolean values from the policy. If this option is not specified, the analysis will include all possible infomation flows, including both &quot;if&quot; and &quot;else&quot; branches of boolean expressions.</dd> 
<dt>EXCLUDE</dt> 
<dd>A space-separated list of types to exclude from the analysis.  </dd>
</dl> <h3>General Options</h3>
<dl> 
<dt>-r, --reverse</dt> 
<dd>Display information flows into the source type. No effect if a target type is specified.</dd> 
<dt>--stats</dt> 
<dd>Print information flow graph statistics at the end of the analysis.</dd> 
<dt>-h, --help</dt> 
<dd>Print help information and exit.</dd> 
<dt>--full</dt> 
<dd>Print full rule lists for information flows.</dd> 
<dt>--version</dt> 
<dd>Print version information and exit.</dd> 
<dt>-v, --verbose</dt> 
<dd>Print additional informational messages.</dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>Show the shortest paths for process running as httpd_t to access user home files, using the default permission map:
# seinfoflow -s httpd_t -t user_home_t -S
List all data paths shorter than 3 steps from smbd_t to httpd_log_t, when samba_enable_home_dirs and samba_create_home_dirs booleans are enabled
# seinfoflow -s smbd_t -t user_home_t -A 3 -b &quot;samba_enable_home_dirs:true,samba_create_home_dirs:true&quot;
</pre> <h2>AUTHOR</h2>
<p>Chris PeBenito &lt;pebenito@ieee.org&gt;</p>
 <h2>BUGS</h2>
<p>Please report bugs via the SETools bug tracker, https://github.com/SELinuxProject/setools/issues</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-apol/">apol</a>(1), <a href="/docs/linux/man/1-sediff/">sediff</a>(1), sedta(1), <a href="/docs/linux/man/1-seinfo/">seinfo</a>(1), <a href="/docs/linux/man/1-sesearch/">sesearch</a>(1)</p>
