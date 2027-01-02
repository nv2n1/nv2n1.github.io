---
title: "scriptindex(1)"
name: "scriptindex"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scriptindex/"
description: "scriptindex – index arbitrary data as described by an index script"
---

<p>scriptindex – index arbitrary data as described by an index script</p> <h2>SYNOPSIS</h2>
<pre><code>scriptindex [OPTIONS] DATABASE INDEXER_SCRIPT [INPUT_FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>scriptindex - index arbitrary data as described by an index script</p>
<p>Creates or updates a Xapian database with the data from the input files listed on the command line. If no files are specified, data is read from stdin.</p>
<p>See https://xapian.org/docs/omega/scriptindex.html for documentation of the format for INDEXER_SCRIPT.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>display additional messages to aid debugging</dd> 
<dt><b>--overwrite</b></dt> 
<dd>create the database anew (the default is to update if the database already exists)</dd> 
<dt><b>-s</b>, <b>--stemmer</b>=<i>LANG</i></dt> 
<dd>set the stemming language (default: english). Possible values: arabic armenian basque catalan danish dutch earlyenglish english finnish french german german2 hungarian indonesian irish italian kraaij_pohlmann lithuanian lovins nepali norwegian porter portuguese romanian russian spanish swedish tamil turkish (pass 'none' to disable stemming)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>Please report bugs at: https://xapian.org/bugs</p>
