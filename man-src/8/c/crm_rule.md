---
title: "crm_rule(8)"
name: "crm_rule"
section: "8"
letter: "c"
url: "/docs/linux/man/8-crm_rule/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker – Part of the Pacemaker cluster resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>crm_rule &lt;mode&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>evaluate rules from the Pacemaker configuration</p> <h2>OPTIONS</h2> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-output</b></dt> 
<dd>Show output help</dd> 
<dt><b>--help-modes</b></dt> 
<dd>Show modes of operation</dd> 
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
</dl> <h3>Modes (mutually exclusive):</h3>
<dl> 
<dt><b>-c</b>, <b>--check</b></dt> 
<dd>Check whether a rule is in effect</dd>
</dl> <h3>Data:</h3>
<dl> 
<dt><b>-X</b>, <b>--xml-text</b></dt> 
<dd>Use argument for XML (or stdin if '-')</dd>
</dl> <h3>Additional Options:</h3>
<dl> 
<dt><b>-d</b>, <b>--date</b></dt> 
<dd>Whether the rule is in effect on a given date</dd> 
<dt><b>-r</b>, <b>--rule</b></dt> 
<dd>The ID of the rule to check (may be specified multiple times)</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt>-$, <b>--version</b></dt> 
<dd>Display software version and exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Increase debug output (may be specified multiple times)</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Beekhof and the Pacemaker project contributors</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://bugs.clusterlabs.org/enter_bug.cgi?product=Pacemaker</p>
