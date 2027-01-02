---
title: "bundle-issue(1)"
name: "bundle-issue"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-issue/"
description: "bundle-issue – Get help reporting Bundler issues"
---

<p><b>bundle-issue</b> - Get help reporting Bundler issues</p> <h2>SYNOPSIS</h2>
<pre><code>bundle issue</code></pre><h2>DESCRIPTION</h2>
<p>Provides guidance on reporting Bundler issues and outputs detailed system information that should be included when filing a bug report. This command:</p>
<dl> 
<dt>1.</dt> 
<dd>Displays links to troubleshooting resources</dd> 
<dt>2.</dt> 
<dd>Shows instructions for reporting issues</dd> 
<dt>3.</dt> 
<dd>Outputs comprehensive environment information needed for debugging</dd> 
 

</dl>
<p>The command helps ensure that bug reports include all necessary system details for effective troubleshooting.</p> <h2>OUTPUT</h2>
<p>The command outputs several sections:</p>
<ul> <li>Troubleshooting links and resources</li> <li>Link to the GitHub issue template</li> <li>Environment information including: Bundler version and platforms, Ruby version and configuration, RubyGems version and paths, Development tool versions (Git, RVM, rbenv, chruby)</li> <li>Bundler build metadata</li> <li>Current Bundler settings</li> <li>Bundle Doctor output</li>
</ul>
<dl> 
 

</dl> <h2>EXAMPLES</h2>
<p>Get issue reporting information:</p>
<dl> 
 
<dd> <pre>$ bundle issue</pre> </dd> 
 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>bundle-doctor(1)</dd>
</dl>
