---
title: "xtokid(1)"
name: "xtokid"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xtokid/"
description: "xtokid – Print all tokens found in a source file"
---

<p>xtokid – Print all tokens found in a source file</p> <h2>SYNOPSIS</h2>
<pre><code>xtokid [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Print all tokens found in a source file.</p>
<dl> 
<dt><b>-i</b>, <b>--include</b>=<i>LANGS</i></dt> 
<dd>include languages in LANGS (default: &quot;C C++ asm&quot;)</dd> 
<dt><b>-x</b>, <b>--exclude</b>=<i>LANGS</i></dt> 
<dd>exclude languages in LANGS</dd>
</dl>
<p><b>-l</b>, <b>--lang-option</b>=<i>L</i>:OPT pass OPT as a default for language L (see below)</p>
<dl> 
<dt><b>-m</b>, <b>--lang-map</b>=<i>MAPFILE</i></dt> 
<dd>use MAPFILE to map file names onto source language</dd> 
<dt><b>-d</b>, <b>--default-lang</b>=<i>LANG</i></dt> 
<dd>make LANG the default source language</dd> 
<dt><b>-p</b>, <b>--prune</b>=<i>NAMES</i></dt> 
<dd>exclude the named files and/or directories</dd> 
<dt><b>--files0-from</b>=<i>F</i></dt> 
<dd>tokenize only the files specified by NUL-terminated names in file F</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit <b>--version</b> output version information and exit</dd>
</dl>
<p>The following arguments apply to the language-specific scanners:</p> <h3>C language:</h3>
<dl> 
<dt><b>-k</b>,--keep=CHARS</dt> 
<dd>Allow CHARS in single-token strings, keep the result</dd> 
<dt><b>-i</b>,--ignore=CHARS</dt> 
<dd>Allow CHARS in single-token strings, toss the result</dd> 
<dt><b>-u</b>,--strip-underscore</dt> 
<dd>Strip a leading underscore from single-token strings</dd>
</dl> <h3>C++ language:</h3>
<dl> 
<dt><b>-k</b>,--keep=CHARS</dt> 
<dd>Allow CHARS in single-token strings, keep the result</dd> 
<dt><b>-i</b>,--ignore=CHARS</dt> 
<dd>Allow CHARS in single-token strings, toss the result</dd> 
<dt><b>-u</b>,--strip-underscore</dt> 
<dd>Strip a leading underscore from single-token strings</dd>
</dl> <h3>Java language:</h3>
<dl> 
<dt><b>-k</b>,--keep=CHARS</dt> 
<dd>Allow CHARS in single-token strings, keep the result</dd> 
<dt><b>-i</b>,--ignore=CHARS</dt> 
<dd>Allow CHARS in single-token strings, toss the result</dd> 
<dt><b>-u</b>,--strip-underscore</dt> 
<dd>Strip a leading underscore from single-token strings</dd>
</dl> <h3>Assembly language:</h3>
<dl> 
<dt><b>-c</b>,--comment=CHARS</dt> 
<dd>Any of CHARS starts a comment until end-of-line</dd> 
<dt><b>-k</b>,--keep=CHARS</dt> 
<dd>Allow CHARS in tokens, and keep the result</dd> 
<dt><b>-i</b>,--ignore=CHARS</dt> 
<dd>Allow CHARS in tokens, and toss the result</dd> 
<dt><b>-u</b>,--strip-underscore</dt> 
<dd>Strip a leading underscore from tokens</dd> 
<dt><b>-n</b>,--no-cpp</dt> 
<dd>Don't handle C pre-processor directives</dd>
</dl> <h3>Text language:</h3>
<dl> 
<dt><b>-i</b>,--include=CHAR-CLASS</dt> 
<dd>Treat characters of CHAR-CLASS as token constituents</dd> 
<dt><b>-x</b>,--exclude=CHAR-CLASS</dt> 
<dd>Treat characters of CHAR-CLASS as token delimiters</dd>
</dl> <h3>Perl language:</h3>
<dl> 
<dt><b>-i</b>,--include=CHAR-CLASS</dt> 
<dd>Treat characters of CHAR-CLASS as token constituents</dd> 
<dt><b>-x</b>,--exclude=CHAR-CLASS</dt> 
<dd>Treat characters of CHAR-CLASS as token delimiters</dd> 
<dt><b>-d</b>,--dtags</dt> 
<dd>Include documentation tags</dd>
</dl>
<p>Lisp language:</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-idutils@gnu.org</p> <h2>SEE ALSO</h2>
<p>The full documentation for the <b>id-utils</b> package is maintained as a Texinfo manual. If the <b>info</b> and <b>id-utils</b> packages are properly installed, the command</p>
<dl> 
 
<dd><b>info 'ID database'</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
