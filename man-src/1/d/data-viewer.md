---
title: "data-viewer(1)"
name: "data-viewer"
section: "1"
letter: "d"
url: "/docs/linux/man/1-data-viewer/"
description: "data_viewer – Open a data viewer widget for you JSON or YAML data"
---

<p>data_viewer – Open a data viewer widget for you JSON or YAML data</p> <h2>SYNOPSIS</h2>
<pre><code>  # view json file
  data_viewer file.json
  # viewn yaml file
  data_viewer file.yml
  # pipe json data
  data_viewer -json &lt; file.json
  # pipe yaml data
  data_viewer -yaml &lt; file.yml</code></pre><h2>DESCRIPTION</h2>
<p>This command opens a Tk::ObjScanner widget for the data stored in YAML or JSON file.</p>
<p>This command can be applied on a file passed as argument or data can be piped to &quot;data_viewer&quot;. Yaml file suffix can be &quot;yaml&quot; or &quot;yml&quot;.</p> <h2>OPTIONS</h2> <h3>-json</h3>
<p>Parse the data as JSON.</p> <h3>-yaml</h3>
<p>Parse the data as YAML.</p> <h2>BUGS</h2>
<ul> <li>YAML anchor and aliases are ignored. Data is seen as duplicated in the widget.</li> <li>JSON object are showed as &quot;HASH&quot;, which is Perl terminology.</li>
</ul> <h2>SEE ALSO</h2>
<p>Tk::ObjScanner</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 120:</dt> 
<dd>=cut found outside a pod block. Skipping to next block.</dd>
</dl>
