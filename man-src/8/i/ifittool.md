---
title: "ifittool(8)"
name: "ifittool"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ifittool/"
description: "ifittool – Utility for modifying Intel Firmware Interface Table"
---

<p>ifittool – Utility for modifying Intel Firmware Interface Table</p> <h2>SYNOPSIS</h2>
<pre><code>ifittool [-h]
ifittool [-H] [-v] [-D] [-c] &lt;-f|--file name&gt; &lt;-s|--max-table-size size&gt; &lt;-r|--region fmap region&gt; OPERATION</code></pre><h2>DESCRIPTION</h2>
<p>Utility for modifying Intel Firmware Interface Table</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>|--add-entry</dt> 
<dd>Add a CBFS file as new entry to FIT</dd> 
<dt><b>-A</b>|--add-region</dt> 
<dd>Add region as new entry to FIT (for microcodes)</dd> 
<dt><b>-d</b>|--del-entry number :</dt> 
<dd>Delete existing &lt;number&gt; entry</dd> 
<dt><b>-F</b>|--set-fit-pointer</dt> 
<dd>Set the FIT pointer to a CBFS file</dd> 
<dt><b>-t</b>|--fit-type</dt> 
<dd>Type of new entry</dd> 
<dt><b>-n</b>|--name</dt> 
<dd>The CBFS filename or region to add to table</dd>
</dl> <h2>OPTIONAL ARGUMENTS:</h2>
<dl> 
<dt><b>-h</b>|--help</dt> 
<dd>Display this text</dd> 
<dt><b>-H</b>|--header-offset</dt> 
<dd>Do not search for header, use this offset</dd> 
<dt><b>-v</b>|--verbose</dt> 
<dd>Be verbose (<b>-v</b>=<i>INFO</i> <b>-vv</b>=<i>DEBUG</i> output)</dd> 
<dt><b>-D</b>|--dump</dt> 
<dd>Dump FIT table (at end of operation)</dd> 
<dt><b>-c</b>|--clear-table</dt> 
<dd>Remove all existing entries (do not update)</dd> 
<dt><b>-j</b>|--topswap-size</dt> 
<dd>Use second FIT table if non zero</dd>
</dl> <h2>REQUIRED ARGUMENTS:</h2>
<dl> 
<dt><b>-f</b>|--file name</dt> 
<dd>The file containing the CBFS</dd> 
<dt><b>-s</b>|--max-table-size</dt> 
<dd>The number of possible FIT entries in table</dd> 
<dt><b>-r</b>|--region</dt> 
<dd>The FMAP region to operate on</dd>
</dl> <h2>AUTHORS</h2>
<pre>coresystems GmbH.
Man page written by Ahmad Khalifa.</pre>
