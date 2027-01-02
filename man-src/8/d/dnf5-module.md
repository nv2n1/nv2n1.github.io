---
title: "dnf5-module(8)"
name: "dnf5-module"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-module/"
description: "dnf5-module – Module Command"
---

<p>dnf5-module – Module Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 module &lt;subcommand&gt; [options] [&lt;module-spec&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Modularity is an alternative way of building, organizing and delivering packages.</p>
<p>Currently, only basic support is available for managing the modules, as they are no longer supported in mainstream RPM distributions.</p>
<p>For more details see: &lt;https://docs.pagure.org/modularity/&gt;.</p> <h2>SUBCOMMANDS</h2> <dl> 
<dt><b><b>list</b></b></dt> 
<dd> <pre>List module streams. <b>--enabled</b> and <b>--disabled</b> options narrow down the requested list.</pre>  </dd> 
<dt><b><b>info</b></b></dt> 
<dd> <pre>Print details about module streams.</pre>  </dd> 
<dt><b><b>enable</b></b></dt> 
<dd> <pre>Enable module streams and make their packages available.</pre>  </dd> 
<dt><b><b>disable</b></b></dt> 
<dd> <pre>Disable modules including all their streams.</pre>  </dd> 
<dt><b><b>reset</b></b></dt> 
<dd> <pre>Reset module state so it's no longer enabled or disabled.</pre>  </dd>
</dl><h2>OPTIONS FOR LIST AND INFO</h2> <dl> 
<dt><b><b>--enabled</b></b></dt> 
<dd> <pre>Show only enabled modules.</pre>  </dd> 
<dt><b><b>--disabled</b></b></dt> 
<dd> <pre>Show only disabled modules.</pre>  </dd>
</dl><h2>OPTIONS FOR ENABLE, DISABLE, RESET</h2> <dl> 
<dt><b><b>--skip-broken</b></b></dt> 
<dd> <pre>Resolve any dependency problems by removing items that are causing problems from the transaction.
Used with <b>enable</b> command.</pre>  </dd> 
<dt><b><b>--skip-unavailable</b></b></dt> 
<dd> <pre>Allow skipping modules that are not available in repositories.
All remaining items will be processed.</pre>  </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 module list</b></b></dt> 
<dd> <pre>List all module streams available for your system.</pre>  </dd> 
<dt><b><b>dnf5 module enable nodejs:8</b></b></dt> 
<dd> <pre>Make packages from the Node.js 8 stream available for installation.</pre>  </dd>
</dl><h2>SEE ALSO</h2> <pre><b>dnf5-specs(7)</b>, Patterns specification</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
