---
title: "ainsl(1)"
name: "ainsl"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ainsl/"
description: "ainsl – AppendIfNoSuchLine"
---

<p>ainsl – AppendIfNoSuchLine</p> <h2>SYNOPSIS</h2>
<pre><code>ainsl [options] FILE LINE [PATTERN]</code></pre><h2>DESCRIPTION</h2>
<p>Add LINE to the end of FILE if the file does not contain the line already. If PATTERN is given, then the LINE is only appended if PATTERN is not found in the file.</p>
<p>Since ainsl is written in Perl, you can use Perl's regular expressions in PATTERN. If PATTERN is not supplied, LINE is used instead for matching a line in FILE. LINE may also contain the anchors '^' and '$' which are only treated specially at the beginning or end of the pattern and are used for matching, not when adding the line. Additionally, the following characters are escaped in LINE: ( ) +</p>
<p>The exit code returned by ainsl is 0 on success and non-zero on error. See the section EXIT CODES.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Autocreate file if it does not exist.</dd> 
<dt><b>-D</b></dt> 
<dd>Create debugging output.</dd> 
<dt><b>-h</b></dt> 
<dd>Show help, version and summary of options.</dd> 
<dt><b>-n </b></dt> 
<dd>Print the actions, but do not execute them.</dd> 
<dt><b>-Q </b></dt> 
<dd>Quote all metacharacters in pattern. Uses perl's \Q function.</dd> 
<dt><b>-q </b></dt> 
<dd>Quote * and + metacharacters in pattern.</dd> 
<dt><b>-s </b></dt> 
<dd>Convert white space in LINE or PATTERN to '\s+' regexp for matching.</dd> 
<dt><b>-N</b></dt> 
<dd>Don't prepend '$AINSL_TARGET/' to filename, even if it is set.</dd> 
<dt><b>-v</b></dt> 
<dd>Create verbose output.  </dd>
</dl> <h2>NOTES</h2>
<p>If the variable AINSL_TARGET is defined, its value will become the prefix for the filename. This is used in FAI for changing files in /target without specifying /target in the file name.</p>
 <h2>EXAMPLES</h2>
<p>ainsl -v /etc/fstab '/dev/fd0 /floppy auto users,noauto 0 0'</p>
<p>Append the entry for the floppy device to /etc/fstab, if the line isn't already present. If the line is already in /etc/fstab, but is commented out it will not be added unless you extend the pattern to match only at the beginning of the line:</p>
<p>ainsl -v /etc/fstab '^/dev/fd0 /floppy auto users,noauto 0 0'</p>

<p>ainsl -s /etc/exports '/srv/www @linuxhosts(async,rw) backup(async,ro)'</p>
<p>Add exports entry without exactly matching spaces.</p>
 <h2>EXIT CODES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success: Either FILE contains the LINE/PATTERN or LINE was appended to FILE.</dd> 
<dt><b>13</b></dt> 
<dd>Permissions do not allow writing to FILE and LINE/PATTERN was not found in file.</dd> 
<dt><b>28</b></dt> 
<dd>FILE cannot be written because the filesystem has no space and LINE/PATTERN was not found in file.</dd> 
<dt><b>30</b></dt> 
<dd>FILE cannot be written because the filesystem is read-only and LINE/PATTERN was not found in file.  </dd>
</dl> <h2>NOTES</h2>
<p>This is a similar function to AppendIfNoSuchLine from <a href="/docs/linux/man/8-cfengine/">cfengine</a>(8).</p> <h2>SEE ALSO</h2>
<p>This program is part of FAI (Fully Automatic Installation). See the FAI manual for more information on how to use ainsl. The FAI homepage is https://fai-project.org.</p>
 <h2>AUTHOR</h2>
<p>Thomas Lange &lt;lange@cs.uni-koeln.de&gt;</p>
