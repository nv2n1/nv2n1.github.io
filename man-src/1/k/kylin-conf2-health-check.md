---
title: "kylin-conf2-health-check(1)"
name: "kylin-conf2-health-check"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kylin-conf2-health-check/"
description: "kylin-conf2-health-check – detect incompatible configurations in conf2 module YAML files"
---

<p>kylin-conf2-health-check – detect incompatible configurations in conf2 module YAML files</p> <h2>SYNOPSIS</h2>
<pre><code>kylin-conf2-health-check -o OUTPUT_FILE [-h]</code></pre><h2>DESCRIPTION</h2>
<p>This program scans conf2 module YAML files to identify incompatible configurations. It performs validation checks against conf2 module specifications and outputs detected issues to the specified results file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help message and exit</dd> 
<dt><b>-o</b> <i>OUTPUT_FILE</i>, <b>--output</b> <i>OUTPUT_FILE</i></dt> 
<dd>Specify output file path for validation results (required)</dd>
</dl> <h2>OPERATION</h2>
<p>The program:</p>
<dl> 
<dt>1.</dt> 
<dd>Scans the current working directory and relevant system paths</dd> 
<dt>2.</dt> 
<dd>Identifies conf2 module YAML configuration files</dd> 
<dt>3.</dt> 
<dd>Validates configurations against compatibility rules</dd> 
<dt>4.</dt> 
<dd>Writes detected issues to the specified output file</dd>
</dl> <h2>OUTPUT FORMAT</h2>
<p>The output file contains:</p>
<ul> <li>List of incompatible configurations</li> <li>File paths where issues were detected</li> <li>Specific configuration keys causing incompatibilities</li> <li>Severity level for each issue</li>
</ul> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success (no incompatible configurations found)</dd> 
<dt><b>1</b></dt> 
<dd>Validation errors detected</dd> 
<dt><b>2</b></dt> 
<dd>Execution error (invalid parameters or system issues)</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Basic usage:</dt> 
<dd><b>kylin-conf2-health-check -o validation_results.txt</b></dd> 
<dt>Check exit status:</dt> 
<dd>$ kylin-conf2-health-check -o report.log <br/> $ echo $? <br/> 1 # indicates issues found</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>conf2</b>(1), <b>yamllint</b>(1)</p> <h2>DIAGNOSTICS</h2>
<p>Output file will contain:</p> <p>ERROR: Incompatible setting detected in /etc/conf2/app.yaml <br/> Key: security.encryption_level <br/> Current value: legacy <br/> Required: modern</p> <h2>AUTHOR</h2>
<p>UKUI Quality Assurance Team</p>
