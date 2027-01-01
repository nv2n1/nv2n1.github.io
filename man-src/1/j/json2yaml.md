---
title: "json2yaml(1)"
name: "json2yaml"
section: "1"
letter: "j"
url: "/docs/linux/man/1-json2yaml/"
description: "json2yaml – convert JSON configuration files to conf2-compatible YAML format"
---

<p>json2yaml – convert JSON configuration files to conf2-compatible YAML format</p> <h2>SYNOPSIS</h2>
<pre><code>json2yaml [-h] [-oOUTPUT_DIR] SOURCE...</code></pre><h2>DESCRIPTION</h2>
<p>Converts JSON configuration files to YAML format compatible with conf2 modules. Processes individual JSON files or recursively converts all JSON files in directories. Output files retain original names with .yaml extension.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help message and exit</dd> 
<dt><b>-o</b> <i>OUTPUT_DIR</i>, <b>--output</b> <i>OUTPUT_DIR</i></dt> 
<dd>Specify output directory (default: <i>~/yaml</i>)</dd> 
<dt><i>SOURCE</i>...</dt> 
<dd>JSON file(s) or directory path(s) to process (at least one required)</dd>
</dl> <h2>CONVERSION RULES</h2>
<ul> <li>JSON objects become nested YAML structures</li> <li>All values gain metadata fields:</li>
</ul> <p><i>_default</i>: Original value
<br/>
<i>_type</i>: Type indicator (<i>'s'</i> for scalar, <i>'as'</i> for arrays)</p> <ul> <li>Array values are converted to string representations</li> <li>Output version is fixed to <i>2.0.0.0-0k0.0</i></li>
</ul> <h2>OUTPUT</h2>
<dl> 
<dt><b>Files</b></dt> 
<dd><i>&lt;original_name&gt;.yaml</i> in output directory</dd> 
<dt><b>Structure</b></dt> 

</dl> <p>&lt;filename&gt;: <br/> <i>2.0.0.0-0k0.0</i>: <br/> &lt;key1&gt;: <br/> _default: &lt;value&gt; <br/> _type: &lt;s|as&gt; <br/> &lt;key2&gt;: ...</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>HOME</b></dt> 
<dd>Used when default output directory (~/yaml) is specified</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Convert single file:</dt> 
<dd><b>json2yaml /etc/app/config.json</b></dd> 
<dt>Convert directory with custom output:</dt> 
<dd><b>json2yaml -o ~/converted /path/to/json_configs/</b></dd> 
<dt>Convert multiple sources:</dt> 
<dd><b>json2yaml file1.json file2.json ~/legacy_configs</b></dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>1</b></dt> 
<dd>Input errors (invalid files/paths)</dd> 
<dt><b>2</b></dt> 
<dd>Processing errors</dd>
</dl> <h2>NOTES</h2>
<ul> <li>Original JSON arrays become string values in YAML</li> <li>Nested objects are preserved recursively</li> <li>Non-JSON files are skipped with warning</li>
</ul> <h2>SEE ALSO</h2>
<p><b>conf2</b>(1), <b><a href="/docs/linux/man/1-jq/">jq</a></b>(1), <b><a href="/docs/linux/man/1-yq/">yq</a></b>(1)</p> <h2>AUTHOR</h2>
<p>UKUI Configuration Tools Team</p>
