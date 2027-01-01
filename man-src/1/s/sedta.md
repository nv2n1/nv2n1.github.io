---
title: "sedta(1)"
name: "sedta"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sedta/"
description: "sedta – Domain transition analysis for SELinux policies"
---

<p>sedta – Domain transition analysis for SELinux policies</p>
 <h2>SYNOPSIS</h2>
<pre><code>sedta [OPTIONS] -s SOURCE [-t TARGET (-S|-A LIMIT)] [EXCLUDE [EXCLUDE ...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>sedta</b> is a command line tool that allows the user to perform domain transition analyses on an SELinux policy.</p>
 <h2>POLICY</h2>
<p>A single file containing a binary policy. This file is usually named by version on Linux systems, for example, <i>policy.30</i>. This file is usually named <i>sepolicy</i> on Android systems. If no policy file is provided, <b>sedta</b> will search for the policy running on the current system. If no policy can be found, <b>sedta</b> will print an error message and exit.</p>
 <h2>OPTIONS</h2> <h3>Analysis Settings</h3>
<dl> 
<dt>-p POLICY</dt> 
<dd>Specify the policy to analyze. If none is specified, <b>sedta</b> will search for the policy running on the current system.</dd> 
<dt>-s SOURCE</dt> 
<dd>Specify the source type to use in the domain transition analysis.</dd> 
<dt>-t TARGET</dt> 
<dd>Specify the target type to use in the domain transition analysis. Using this option will also require specifying an analysis algorithm.  </dd>
</dl> <h3>Analysis Algorithms</h3>
<p><b>sedta</b> uses graph algorithms to analyze the domain transition paths of an SELinux policy. The following algorithms are options for determining paths from a source type to a target type.</p>
<dl> 
<dt>-S</dt> 
<dd>Print the shortest domain transition path(s) from the source type to the target type. If multiple paths have the same length, all will be displayed.</dd> 
<dt>-A LIMIT</dt> 
<dd>Print all domain transition path(s) up to LIMIT steps long. Depending on the connectiveness of the policy, this may be extremely expensive.  </dd>
</dl> <h3>Analysis Options</h3>
<dl> 
<dt>-r</dt> 
<dd>Perform a reverse domain transition analysis. The domain transitions will be analyzed to find the the parent domains, instead of finding the child domains.</dd> 
<dt>-l LIMIT_TRANS</dt> 
<dd>Specify the maximum number of domain transitions to output. The default is unlimited.</dd> 
<dt>-o OUTPUT_PATH</dt> 
<dd>Generate a graphical representation of the analysis in PNG format at the specified path.</dd> 
<dt>EXCLUDE</dt> 
<dd>A space-separated list of types to exclude from the analysis.  </dd>
</dl> <h3>General Options</h3>
<dl> 
<dt>--full</dt> 
<dd>Print rule lists for transitions.</dd> 
<dt>--stats</dt> 
<dd>Print domain transition graph statistics at the end of the analysis.</dd> 
<dt>-h, --help</dt> 
<dd>Print help information and exit.</dd> 
<dt>--version</dt> 
<dd>Print version information and exit.</dd> 
<dt>-v, --verbose</dt> 
<dd>Print additional informational messages.</dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>Show the shortest transition paths from httpd_t to unconfined_t, while not using container_runtime_t
# sedta -s httpd_t -t unconfined_t -S container_runtime_t
List all domain transition paths shorter than 3 steps from init_t to smbd_t
# sedta -s init_t -t smbd_t -A 3
</pre> <h2>AUTHOR</h2>
<p>Chris PeBenito &lt;pebenito@ieee.org&gt;</p>
 <h2>BUGS</h2>
<p>Please report bugs via the SETools bug tracker, https://github.com/SELinuxProject/setools/issues</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-apol/">apol</a>(1), <a href="/docs/linux/man/1-sediff/">sediff</a>(1), <a href="/docs/linux/man/1-seinfo/">seinfo</a>(1), seinfoflow(1), <a href="/docs/linux/man/1-sesearch/">sesearch</a>(1)</p>
