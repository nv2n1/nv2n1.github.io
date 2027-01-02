---
title: "viewperl(1)"
name: "viewperl"
section: "1"
letter: "v"
url: "/docs/linux/man/1-viewperl/"
description: "viewperl – quickly view syntax highlighted Perl code"
---

<p>viewperl – quickly view syntax highlighted Perl code</p> <h2>SYNOPSIS</h2>
<pre><code>viewperl [OPTION]... FILE...</code></pre><h2>DESCRIPTION</h2>
<p>View a Perl source code file, syntax highlighted.</p>
<dl> 
<dt><b>-c</b>, <b>--code</b>=<i>CODE</i></dt> 
<dd>view CODE, syntax highlighted</dd> 
<dt><b>-l</b>, <b>--lines</b></dt> 
<dd>display line numbers</dd> 
<dt><b>-L</b>, <b>--no-lines</b></dt> 
<dd>suppress display of line numbers (default)</dd> 
<dt><b>-m</b>, <b>--module</b>=<i>FILE</i></dt> 
<dd>consider FILE the name of a module, not a file name</dd> 
<dt><b>-n</b>, <b>--name</b></dt> 
<dd>display the name of each file (default)</dd> 
<dt><b>-N</b>, <b>--no-name</b></dt> 
<dd>suppress display of file names (implied by <b>--no-reset</b>)</dd> 
<dt><b>-p</b>, <b>--pod</b></dt> 
<dd>display inline POD documentation (default)</dd> 
<dt><b>-P</b>, <b>--no-pod</b></dt> 
<dd>hide POD documentation (line numbers still increment)</dd> 
<dt><b>-r</b>, <b>--reset</b></dt> 
<dd>reset formatting and line numbers each file (default)</dd> 
<dt><b>-R</b>, <b>--no-reset</b></dt> 
<dd>suppress resetting of formatting and line numbers</dd> 
<dt><b>-s</b>, <b>--shift</b>=<i>WIDTH</i></dt> 
<dd>set tab width (default is 4)</dd> 
<dt><b>-t</b>, <b>--tabs</b></dt> 
<dd>translate tabs into spaces (default)</dd> 
<dt><b>-T</b>, <b>--no-tabs</b></dt> 
<dd>suppress translating of tabs into spaces</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd>
</dl>
<p>Note that module names should be given as they would appear after a Perl `use' or `require' statement. `Getopt::Long', for example.</p>
<p>Each string given using <b>-c</b> is considered a different file, so line number and formatting resets will apply.</p>
<p>View a Perl source code file, syntax highlighted.</p>
<dl> 
<dt><b>-c</b>, <b>--code</b>=<i>CODE</i></dt> 
<dd>view CODE, syntax highlighted</dd> 
<dt><b>-l</b>, <b>--lines</b></dt> 
<dd>display line numbers</dd> 
<dt><b>-L</b>, <b>--no-lines</b></dt> 
<dd>suppress display of line numbers (default)</dd> 
<dt><b>-m</b>, <b>--module</b>=<i>FILE</i></dt> 
<dd>consider FILE the name of a module, not a file name</dd> 
<dt><b>-n</b>, <b>--name</b></dt> 
<dd>display the name of each file (default)</dd> 
<dt><b>-N</b>, <b>--no-name</b></dt> 
<dd>suppress display of file names (implied by <b>--no-reset</b>)</dd> 
<dt><b>-p</b>, <b>--pod</b></dt> 
<dd>display inline POD documentation (default)</dd> 
<dt><b>-P</b>, <b>--no-pod</b></dt> 
<dd>hide POD documentation (line numbers still increment)</dd> 
<dt><b>-r</b>, <b>--reset</b></dt> 
<dd>reset formatting and line numbers each file (default)</dd> 
<dt><b>-R</b>, <b>--no-reset</b></dt> 
<dd>suppress resetting of formatting and line numbers</dd> 
<dt><b>-s</b>, <b>--shift</b>=<i>WIDTH</i></dt> 
<dd>set tab width (default is 4)</dd> 
<dt><b>-t</b>, <b>--tabs</b></dt> 
<dd>translate tabs into spaces (default)</dd> 
<dt><b>-T</b>, <b>--no-tabs</b></dt> 
<dd>suppress translating of tabs into spaces</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd>
</dl>
<p>Note that module names should be given as they would appear after a Perl `use' or `require' statement. `Getopt::Long', for example.</p>
<p>Each string given using <b>-c</b> is considered a different file, so line number and formatting resets will apply.</p>
