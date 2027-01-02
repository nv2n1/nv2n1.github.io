---
title: "omindex(1)"
name: "omindex"
section: "1"
letter: "o"
url: "/docs/linux/man/1-omindex/"
description: "omindex – Index static website data via the filesystem"
---

<p>omindex – Index static website data via the filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>omindex [OPTIONS] --db DATABASE [BASEDIR] DIRECTORY</code></pre><h2>DESCRIPTION</h2>
<p>omindex - Index static website data via the filesystem</p>
<p>DIRECTORY is the directory to start indexing from.</p>
<p>BASEDIR is the directory corresponding to URL (default: DIRECTORY).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--duplicates</b>=<i>ARG</i></dt> 
<dd>set duplicate handling: ARG can be 'ignore' or 'replace' (default: replace)</dd> 
<dt><b>-p</b>, <b>--no-delete</b></dt> 
<dd>skip the deletion of documents corresponding to deleted files (<b>--preserve-nonduplicates</b> is a deprecated alias for <b>--no-delete</b>)</dd> 
<dt><b>-e</b>, <b>--empty-docs</b>=<i>ARG</i></dt> 
<dd>how to handle documents we extract no text from: ARG can be index, warn (issue a diagnostic and index), or skip. (default: warn)</dd> 
<dt><b>-D</b>, <b>--db</b>=<i>DATABASE</i></dt> 
<dd>path to database to use</dd> 
<dt><b>-U</b>, <b>--url</b>=<i>URL</i></dt> 
<dd>base url BASEDIR corresponds to (default: /)</dd> 
<dt><b>-M</b>, <b>--mime-type</b>=<i>EXT</i>:TYPE</dt> 
<dd>assume any file with extension EXT has MIME Content-Type TYPE, instead of using libmagic (empty TYPE removes any existing mapping for EXT; other special TYPE values: 'ignore' and 'skip')</dd> 
<dt><b>-G</b>, <b>--mime-type-match</b>=<i>GLOB</i>:TYPE</dt> 
<dd>assume any file with leaf name matching shell wildcard pattern GLOB has MIME Content-Type TYPE (special TYPE values: 'ignore' and 'skip')</dd> 
<dt><b>-F</b>, <b>--filter</b>=<i>M[</i>,[T][,C]]:CMD</dt> 
<dd>process files with MIME Content-Type M using command CMD, which produces output (on stdout or in a temporary file) with format T (Content-Type or file extension; currently txt (default), html or svg) in character encoding C (default: UTF-8). E.g. <b>-Fapplication</b>/octet-stream:'strings <b>-n8</b>' or <b>-Ftext</b>/x-foo,,utf-16:'foo2utf16 %f %t'</dd> 
<dt><b>--read-filters</b>=<i>FILE</i></dt> 
<dd>bulk-load <b>--filter</b> arguments from FILE, which should contain one such argument per line (e.g. text/x-bar:bar2txt <b>--utf8</b>). Lines starting with # are treated as comments and ignored.</dd> 
<dt><b>-l</b>, <b>--depth-limit</b>=<i>LIMIT</i></dt> 
<dd>set recursion limit (0 = unlimited)</dd> 
<dt><b>-f</b>, <b>--follow</b></dt> 
<dd>follow symbolic links</dd> 
<dt><b>-i</b>, <b>--ignore-exclusions</b></dt> 
<dd>ignore meta robots tags and similar exclusions</dd> 
<dt><b>-S</b>, <b>--spelling</b></dt> 
<dd>index data for spelling correction</dd> 
<dt><b>-m</b>, <b>--max-size</b>=<i>N[SUFFIX]</i></dt> 
<dd>maximum size of file to index (in bytes or with a suffix of 'K'/'k', 'M'/'m', 'G'/'g') (default: unlimited)</dd> 
<dt><b>--sample</b>=<i>SOURCE</i></dt> 
<dd>what to use for the stored sample of text for HTML documents - SOURCE can be 'body' or 'description' (default: 'body')</dd> 
<dt><b>-E</b>, <b>--sample-size</b>=<i>SIZE</i></dt> 
<dd>maximum size for the document text sample (supports the same formats as <b>--max-size</b>). (default: 512)</dd> 
<dt><b>-T</b>, <b>--title-size</b>=<i>SIZE</i></dt> 
<dd>maximum size for the document title (supports the same formats as <b>--max-size</b>). (default: 128)</dd> 
<dt><b>-R</b>, <b>--retry-failed</b></dt> 
<dd>retry files which omindex failed to extract text from on a previous run</dd> 
<dt><b>--opendir-sleep</b>=<i>SECS</i></dt> 
<dd>sleep for SECS seconds before opening each directory - sleeping for 2 seconds seems to reliably work around problems with indexing files on Microsoft DFS shares.</dd> 
<dt><b>-C</b>, <b>--track-ctime</b></dt> 
<dd>track each file's ctime so we can detect changes to ownership or permissions.</dd> 
<dt><b>--date-terms</b></dt> 
<dd>ignored for forward compatibility with Omega 2.</dd> 
<dt><b>--no-date-terms</b></dt> 
<dd>don't index D, M and Y prefixed terms to support date range filtering using terms (we now recommend using a value slot for this instead).</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>show more information about what is happening</dd> 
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
