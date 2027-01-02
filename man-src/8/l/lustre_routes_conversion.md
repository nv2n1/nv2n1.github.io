---
title: "lustre_routes_conversion(8)"
name: "lustre_routes_conversion"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lustre_routes_conversion/"
description: "lustre_routes_conversion – converts a legacy routes configuration file to the new syntax."
---

<p>lustre_routes_conversion – converts a legacy routes configuration file to the new syntax.</p> <h2>SYNOPSIS</h2>
<pre><code>lustre_routes_conversion</code></pre><h2>DESCRIPTION</h2>
<p>lustre_routes_conversion takes as a first parameter a file with routes configured as follows:</p>
<p>&lt;network&gt; [&lt;hop&gt;] &lt;gateway&gt;@&lt;exit network&gt;[:&lt;priority&gt;];</p>
<p>Then converts it to:</p>
<p>&lt;network&gt;: { gateway: &lt;gateway&gt;@&lt;exit network&gt; [hop: &lt;hop&gt;] <br/> [priority: &lt;priority&gt;] }</p>
<p>and appends it to the output file passed in as the second parameter to the script.</p>
<p>Usage: <br/> lustre_routes_conversion &lt;legacy file&gt; &lt;new file&gt;</p> <h2>EXAMPLE</h2>
<p>An example of legacy configuration file:</p>
<p>tcp1 10.1.1.2@tcp0:1; <br/> tcp1 1 10.1.1.2@tcp0;</p>
<p>An example of script output:</p>
<p>tcp1: {gateway: 10.1.1.2@tcp0 priority: 1} <br/> tcp1: {gateway: 10.1.1.2@tcp0 hop: 1}</p>
<p>An example of script execution:</p>
<p>lustre_routes_conversion &lt;path/to/legacy_config_file&gt; &lt;path/to/new_config_file&gt;</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7) <b>nids</b>(5) <b>lctl</b>(8) <b>lustre_routes_config</b>(8)</p> <h2>AUTHOR</h2>
<p>Amir Shehata</p>
