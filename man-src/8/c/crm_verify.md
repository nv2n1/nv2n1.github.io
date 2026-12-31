---
title: "crm_verify(8)"
name: "crm_verify"
section: "8"
letter: "c"
url: "/docs/linux/man/8-crm_verify/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker – Part of the Pacemaker cluster resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>crm_verify [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Check a Pacemaker configuration for errors</p>
<p>Check the well-formedness of a complete Pacemaker XML configuration, its conformance to the configured schema, and the presence of common misconfigurations. Problems reported as errors must be fixed before the cluster will work properly. It is left to the administrator to decide whether to fix problems reported as warnings.</p> <h2>OPTIONS</h2> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-output</b></dt> 
<dd>Show output help</dd> 
<dt><b>--help-data</b></dt> 
<dd>Show data options</dd> 
<dt><b>--help-additional</b></dt> 
<dd>Show additional options</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>--output-as</b>=<i>FORMAT</i></dt> 
<dd>Specify output format as one of: text (default), xml</dd> 
<dt><b>--output-to</b>=<i>DEST</i></dt> 
<dd>Specify file name for output (or &quot;-&quot; for stdout)</dd>
</dl> <h3>Data sources:</h3>
<dl> 
<dt><b>-L</b>, <b>--live-check</b></dt> 
<dd>Check the configuration used by the running cluster</dd> 
<dt><b>-x</b>, <b>--xml-file</b>=<i>FILE</i></dt> 
<dd>Check the configuration in the named file</dd> 
<dt><b>-p</b>, <b>--xml-pipe</b></dt> 
<dd>Check the configuration piped in via stdin</dd> 
<dt><b>-X</b>, <b>--xml-text</b>=<i>XML</i></dt> 
<dd>Check the configuration in the supplied string</dd>
</dl> <h3>Additional options:</h3>
<dl> 
<dt><b>-S</b>, <b>--save-xml</b>=<i>FILE</i></dt> 
<dd>Save verified XML to named file (most useful with <b>-L</b>)</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt>-$, <b>--version</b></dt> 
<dd>Display software version and exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Increase debug output (may be specified multiple times)</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't print verify information</dd>
</dl> <h2>EXAMPLES</h2>
<p>Check the consistency of the configuration in the running cluster:</p>
<dl> 
 
<dd>crm_verify --live-check</dd>
</dl>
<p>Check the consistency of the configuration in a given file and produce quiet output:</p>
<dl> 
 
<dd>crm_verify --xml-file file.xml --quiet</dd>
</dl>
<p>Check the consistency of the configuration in a given file and produce verbose output:</p>
<dl> 
 
<dd>crm_verify --xml-file file.xml --verbose</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Beekhof and the Pacemaker project contributors</p>
