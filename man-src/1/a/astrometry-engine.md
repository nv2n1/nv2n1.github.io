---
title: "astrometry-engine(1)"
name: "astrometry-engine"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astrometry-engine/"
description: "astrometry-engine – Identify where a list of stars is on the sky"
---

<p>astrometry-engine – Identify where a list of stars is on the sky</p> <h2>SYNOPSIS</h2>
<pre><code>astrometry-engine [options] file [...]</code></pre><h2>DESCRIPTION</h2>
<p>This does the actual work of identifying where the list of stars is on the sky. It is run by solve-field.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose</dd> 
<dt><b>-c</b>, <b>--config</b> <i>file</i></dt> 
<dd>Use this config file (default: &quot;/etc/astrometry.cfg&quot;); &quot;none&quot; for no config file</dd> 
<dt><b>-d</b>, <b>--base-dir</b> <i>dir</i></dt> 
<dd>Set base directory of all output filenames.</dd> 
<dt><b>-C</b>, <b>--cancel</b> <i>file</i></dt> 
<dd>Quit solving if this file appears</dd> 
<dt><b>-s</b>, <b>--solved</b> <i>file</i></dt> 
<dd>Write to this file when a field is solved</dd> 
<dt><b>-E</b>, <b>--to-stderr</b></dt> 
<dd>Send log message to stderr</dd> 
<dt><b>-f</b>, <b>--inputs-from</b> <i>file</i></dt> 
<dd>Read input filenames from the given file, &quot;-&quot; for stdin</dd> 
<dt><b>-i</b>, <b>--index</b> <i>file(s)</i></dt> 
<dd>Use the given index files (in addition to any specified in the config file); put in quotes to use wildcards, eg: &quot;<b>-i</b> 'index-*.fits'&quot;</dd> 
<dt><b>-p</b>, <b>--in-parallel</b></dt> 
<dd>Run the index files in parallel</dd> 
<dt><b>-D</b>, <b>--data-log</b> file <i>file</i></dt> 
<dd>Log data to the given filename</dd>
</dl> <h2>AUTHOR</h2>
<p>The Astrometry.net team. Principal investigators are David W. Hogg (NYU) and Dustin Lang (CMU).</p> <h2>SEE ALSO</h2>
<p>http://astrometry.net</p>
