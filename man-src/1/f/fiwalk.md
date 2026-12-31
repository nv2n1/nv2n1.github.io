---

title: "fiwalk(1)"
name: "fiwalk"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fiwalk/"
description: "fiwalk – print the filesystem statistics and exit"
---

<p><b>fiwalk </b>- print the filesystem statistics and exit</p> <h2>SYNOPSIS</h2>
<pre><code> fiwalk [options] iso-name</code></pre><h2>DESCRIPTION</h2>
<p><b>fiwalk</b> is a program that processes a disk image using the SleuthKit library and outputs its results in Digital Forensics XML, the Attribute Relationship File Format (ARFF) format used by the Weka Datamining Toolkit, or an easy-to-read textual format.</p>
<p>This application uses SleuthKit to generate a report of all of the files and orphaned inodes found in a disk image. It can optionally compute the MD5 of any objects, save those objects into a directory, or both.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-c</b> config.txt</b></dt> 
<dd>read config.txt for metadata extraction tools</dd> 
<dt><b><b>-C</b> nn</b></dt> 
<dd>only process nn files, then do a clean exit</dd>
</dl><p>Include/exclude parameters; may be repeated:</p> <dl> 
<dt><b><b>-n</b> pattern</b></dt> 
<dd>only match files for which the filename matches the pattern. Example: <b>-n</b> .jpeg <b>-n</b> .jpg will find all JPEG files. Case is ignored. Will not match orphan files.</dd>
</dl> <p>Ways to make this program run faster:</p> <dl> 
<dt><b><b>-I</b></b></dt> 
<dd>ignore NTFS system files</dd> 
<dt><b><b>-g</b></b></dt> 
<dd>just report the file objects - don't get the data</dd> 
<dt><b><b>-O</b></b></dt> 
<dd>only walk allocated files</dd> 
<dt><b><b>-b</b></b></dt> 
<dd>do not report byte runs if data not accessed</dd> 
<dt><b><b>-z</b></b></dt> 
<dd>do not calculate MD5 or SHA1 values</dd> 
<dt><b><b>-Gnn</b></b></dt> 
<dd>Only process the contents of files smaller than nn gigabytes (default 2). Use <b>-G0</b> to remove space restrictions.</dd>
</dl> <p>Ways to make this program run slower:</p> <dl> 
<dt><b><b>-M</b></b></dt> 
<dd>Report MD5 for each file (default on)</dd> 
<dt><b><b>-1</b></b></dt> 
<dd>Report SHA1 for each file (default on)</dd> 
<dt><b><b>-f</b></b></dt> 
<dd>Report the output of the 'file' command for each</dd>
</dl> <p>Output <i>options</i>: <b>-m</b> = Output in SleuthKit 'Body file' format</p> <dl> 
<dt><b><b>-A</b>&lt;file&gt;</b></dt> 
<dd>ARFF output to &lt;file&gt;</dd> 
<dt><b><b>-X</b>&lt;file&gt;</b></dt> 
<dd>XML output to a &lt;file&gt; (full DTD)</dd> 
<dt><b><b>-X0</b></b></dt> 
<dd>Write output to filename.xml</dd> 
<dt><b><b>-Z</b></b></dt> 
<dd>zap (erase) the output file</dd> 
<dt><b><b>-x</b></b></dt> 
<dd>XML output to stdout (no DTD)</dd> 
<dt><b><b>-T</b>&lt;file&gt;</b></dt> 
<dd>Walkfile output to &lt;file&gt;</dd> 
<dt><b><b>-a</b> &lt;audit.txt&gt;</b></dt> 
<dd>Read the scalpel audit.txt file</dd>
</dl> <p>Misc:</p> <dl> 
<dt><b><b>-d</b></b></dt> 
<dd>debug this program</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Enable SleuthKit verbose flag</dd>
</dl> <h2>AUTHOR</h2>
<p>The Sleuth Kit was written by Brian Carrier &lt;carrier@sleuthkit.org&gt;.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@debian.org&gt; for the Debian project (but may be used by others).</p>
