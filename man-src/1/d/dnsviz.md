---
title: "dnsviz(1)"
name: "dnsviz"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsviz/"
description: "dnsviz – issue and assess diagnostic DNS queries"
---

<p>dnsviz – issue and assess diagnostic DNS queries</p> <h2>SYNOPSIS</h2>
<p>dnsviz [ options ] command [ args ]</p><dl> 
<dt><b>dnsviz</b></dt> 
<dd>[ <i>options </i> ] <b>help</b> [ <i>command</i> ]</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>dnsviz</b> is a tool for assessing the health of DNS deployments by issuing diagnostic queries, assessing the responses, and outputting the results in one of several formats. The assessment may be directed towards recursive or authoritative DNS servers, and the output may be textual, graphical, or serialized for programmatic review.</p>
<p><b>dnsviz</b> is invoked by specifying one of its commands as the first argument on the command line, followed by arguments specific to that command. If the first argument is &quot;help&quot;, then the usage of the command specified by the second argument is displayed. If no second argument is provided, then a general usage message is given.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Show version information and exit.</dd> 
<dt><b>-p <i>path</i></b></dt> 
<dd>Add a path to the python path.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>probe</b></dt> 
<dd>Issue diagnostic DNS queries. See <b>dnsviz-probe(1)</b>.</dd> 
<dt><b>grok</b></dt> 
<dd>Assess diagnostic DNS queries See <b>dnsviz-grok(1)</b>.</dd> 
<dt><b>graph</b></dt> 
<dd>Graph the assessment of diagnostic DNS queries See <b>dnsviz-graph(1)</b>.</dd> 
<dt><b>print</b></dt> 
<dd>Process diagnostic DNS queries to textual output See <b>dnsviz-print(1)</b>.</dd> 
<dt><b>query</b></dt> 
<dd>Assess a DNS query See <b>dnsviz-query(1)</b>.</dd> 
<dt><b><b>help</b> [ <i>command</i> ]</b></dt> 
<dd>Show usage generally, or for a specific command.</dd>
</dl> <h2>EXIT CODES</h2>
<p>The exit codes are:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Program terminated normally.</dd> 
<dt><b>1</b></dt> 
<dd>Incorrect usage.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsviz-probe(1),</b> <b>dnsviz-grok(1),</b> <b>dnsviz-graph(1),</b> <b>dnsviz-print(1),</b> <b>dnsviz-query(1)</b></p>
