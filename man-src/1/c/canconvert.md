---
title: "canconvert(1)"
name: "canconvert"
section: "1"
letter: "c"
url: "/docs/linux/man/1-canconvert/"
description: "canconvert – convert between various CAN bus database formats"
---

<p>canconvert – convert between various CAN bus database formats</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>canconvert [options] import-file export-file</dd>
</dl>
<dl> 
<dt>import-file: *.dbc|*.dbf|*.kcd|*.arxml|*.json|*.xls(x)|*.sym</dt> 
 
<dt>export-file: *.dbc|*.dbf|*.kcd|*.arxml|*.json|*.xls(x)|*.sym</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show all options</dd> 
<dt><b>-v</b></dt> 
<dd>output verbosity</dd> 
<dt><b>-s</b></dt> 
<dd>don't print status messages to stdout. (only errors)</dd> 
<dt><b>-f</b> FORCE_OUTPUT</dt> 
<dd>enforce output format, ignoring output file extension (e.g., <b>-f</b> csv)</dd> 
<dt>For a list of all available options, please use <b>--help</b>.</dt> 

</dl> <h2>SEE ALSO</h2>
<p>cancompare(1)</p>
