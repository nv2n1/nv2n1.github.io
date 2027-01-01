---
title: "gschema_xml2yaml(1)"
name: "gschema_xml2yaml"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gschema_xml2yaml/"
description: "gschema2yaml – convert gschema.xml files to YAML format"
---

<p>gschema2yaml – convert gschema.xml files to YAML format</p> <h2>SYNOPSIS</h2>
<pre><code>gschema2yaml [-h] -i SCHEMA_ID [-vVERSION] [-pPATH]</code></pre><h2>DESCRIPTION</h2>
<p>This program converts gschema.xml files into YAML format. It requires a schema identifier and allows customization of the output version and destination path.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message and exit</dd> 
<dt><b>-i</b> <i>SCHEMA_ID</i>, <b>--id</b> <i>SCHEMA_ID</i></dt> 
<dd>Specify the gschema.xml ID (e.g., <i>org.ukui.control-center</i>). This parameter is required.</dd> 
<dt><b>-v</b> <i>VERSION</i>, <b>--version</b> <i>VERSION</i></dt> 
<dd>Specify configuration version for the YAML output (default: <i>2.0.0.0-0k0.0</i>)</dd> 
<dt><b>-p</b> <i>PATH</i>, <b>--path</b> <i>PATH</i></dt> 
<dd>Specify output directory for YAML files (default: <i>${HOME}/yaml</i>)</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>HOME</b></dt> 
<dd>Determines the default output directory when <b>--path</b> is not specified</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Convert schema with default settings:</dt> 
<dd><b>gschema2yaml --id org.ukui.example</b></dd> 
<dt>Custom version and output path:</dt> 
<dd><b>gschema2yaml -i org.ukui.demo -v 3.1.0 -p ~/custom_dir</b></dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gsettings/">gsettings</a></b>(1), <b><a href="/docs/linux/man/1-glib-compile-schemas/">glib-compile-schemas</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Written for the UKUI project.</p>
