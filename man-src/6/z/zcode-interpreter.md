---
title: "zcode-interpreter(6)"
name: "zcode-interpreter"
section: "6"
letter: "z"
url: "/docs/linux/man/6-zcode-interpreter/"
description: "jzip – execute Infocom v1-5 and Inform v1-5 & v8 game files"
---

<p>jzip – execute Infocom v1-5 and Inform v1-5 &amp; v8 game files</p> <h2>SYNOPSIS</h2>
<pre><code>jzip [ options ] z-file-name</code></pre><h2>DESCRIPTION</h2>
<p><b>jzip</b> invokes the Z-code Interpreter.</p> <h2>REQUIREMENTS</h2>
<p><b>jzip</b> will run under most (if not all) flavors of Unix, including AIX, Solaris, SunOS, HP/UX, Linux, Free/NetBSD, IRIX, NeXT Mach, DEC OSF/1, and others.</p> <h2>EDITING</h2>
<p>JZip now supports arrowkey editing in UNIX.</p>
<dl> 
<dt><i>Up/Down</i></dt> 
<dd>selects the previous / next command in history</dd> 
<dt><i>Left/Right</i></dt> 
<dd>moves the cursor over the line.</dd> 
<dt><i>Backspace</i></dt> 
<dd>deletes</dd> 
<dt><i>Typing</i></dt> 
<dd>inserts under the cursor</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><i>-l n</i></dt> 
<dd>lines in display</dd> 
<dt><i>-c n</i></dt> 
<dd>columns in display</dd> 
<dt><i>-r n</i></dt> 
<dd>text right margin (default = 1)</dd> 
<dt><i>-t n</i></dt> 
<dd>text top margin (default = 0)</dd> 
<dt><i>-v</i></dt> 
<dd>display version information</dd> 
<dt><i>-m</i></dt> 
<dd>monochrome mode</dd> 
<dt><i>-y</i></dt> 
<dd>set Tandy bit</dd> 
<dt><i>-s n</i></dt> 
<dd>zmachine strict level, from 0 (none), 1 (report once, recommended) to 3.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>jzip</b> looks for the environment variable <b>INFOCOM_PATH</b> and will use the path found there to look for the story file specified on the command line if the story file cannot be found in the current directory.</p> <h2>CREDITS</h2>
<p><b>jzip</b> is written and maintained by John Holder (j-holder@home.com), based on the ZIP v2.0 sources by Mark Howell and Olaf 'Olsen' Barthel.</p> <h2>AVAILABILITY</h2>
<p>The most recent version of <b>jzip</b> can be downloaded from one of:</p>
<dl> 
<dt>http://www.jzip.sourceforge.net/</dt> 
 
<dt>ftp://ifarchive.org/infocom/interpreters/zip/</dt> 

</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/games/jzip</i></dt> 
<dd>The Z-Code Interpreter Program</dd> 
<dt><i>/usr/lib/games/zfiles</i></dt> 
<dd>Recommended location for Zcode files</dd>
</dl> <h2>RELATED USENET NEWSGROUPS</h2>
<p>Interactive Fiction (IF) authors should check out <i>rec.arts.int-fiction,</i> and IF players should check out <i>rec.games.int-fiction.</i></p>
