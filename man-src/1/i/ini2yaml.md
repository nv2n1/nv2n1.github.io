---
title: "ini2yaml(1)"
name: "ini2yaml"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ini2yaml/"
description: "ini2yaml – convert INI configuration files to YAML format"
---

<p>ini2yaml – convert INI configuration files to YAML format</p> <h2>SYNOPSIS</h2>
<pre><code>ini2yaml [-h] -f SOURCE [-nAPP_NAME] [-vVERSION] [-pPATH]</code></pre><h2>DESCRIPTION</h2>
<p>This program converts INI configuration files (with extensions .ini, .cf, or .conf) into YAML format. It can process either a single file or all valid files in a directory. Output is saved in the specified directory with YAML formatting.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help message and exit</dd> 
<dt><b>-f</b> <i>SOURCE</i>, <b>--file</b> <i>SOURCE</i></dt> 
<dd>Specify input source (required). Can be either:</dd>
</dl> <ul> <li>A single INI file (.ini, .cf, or .conf extension)</li> <li>A directory containing INI files</li>
</ul> <dl> 
<dt><b>-n</b> <i>APP_NAME</i>, <b>--name</b> <i>APP_NAME</i></dt> 
<dd>Specify application name for YAML metadata. Default: <i>'app'</i></dd> 
<dt><b>-v</b> <i>VERSION</i>, <b>--version</b> <i>VERSION</i></dt> 
<dd>Specify configuration version. Default: <i>'1.0.0'</i></dd> 
<dt><b>-p</b> <i>PATH</i>, <b>--path</b> <i>PATH</i></dt> 
<dd>Specify output directory. Default: <i>${HOME}/yaml</i></dd>
</dl> <h2>PROCESSING DETAILS</h2>
<ul> <li>Converts each INI section to a YAML object</li> <li>Preserves option values while stripping surrounding quotes</li> <li>Adds metadata fields:</li>
</ul> <p><i>_default</i>: Original value from INI
<br/>
<i>_type</i>: Always 's' (string type)</p> <dl> 
<dt>•</dt> 
<dd>Output filename: <i>&lt;APP_NAME&gt;.yaml</i></dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>HOME</b></dt> 
<dd>Determines default output directory when <b>-p</b> is not specified</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Convert single file with defaults:</dt> 
<dd><b>ini2yaml -f /etc/dput.cf</b></dd> 
<dt>Convert directory with custom parameters:</dt> 
<dd><b>ini2yaml -f ~/configs/ -n myapp -v 2.1.0 -p /tmp/output</b></dd> 
<dt>Process system configurations:</dt> 
<dd><b>ini2yaml -f /etc/sysconfig/ -n system_cfg</b></dd>
</dl> <h2>SEE ALSO</h2>
<p><b>configparser</b>(3python), <b>PyYAML</b>(3python)</p> <h2>NOTES</h2>
<ul> <li>Nested INI sections are not supported</li> <li>All values are treated as strings</li> <li>Existing YAML files will be overwritten</li>
</ul> <h2>AUTHOR</h2>
<p>Written for the UKUI project.</p>
