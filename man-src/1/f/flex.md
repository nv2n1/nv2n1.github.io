---

title: "flex(1)"
name: "flex"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flex/"
description: "flex – the fast lexical analyser generator"
---

<p>flex – the fast lexical analyser generator</p> <h2>SYNOPSIS</h2>
<pre><code>flex [OPTIONS] [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Generates programs that perform pattern-matching on text.</p> <h3>Table Compression:</h3>
<dl> 
<dt><b>-Ca</b>, <b>--align</b></dt> 
<dd>trade off larger tables for better memory alignment</dd> 
<dt><b>-Ce</b>, <b>--ecs</b></dt> 
<dd>construct equivalence classes</dd> 
<dt><b>-Cf</b></dt> 
<dd>do not compress tables; use <b>-f</b> representation</dd> 
<dt><b>-CF</b></dt> 
<dd>do not compress tables; use <b>-F</b> representation</dd> 
<dt><b>-Cm</b>, <b>--meta-ecs</b></dt> 
<dd>construct meta-equivalence classes</dd> 
<dt><b>-Cr</b>, <b>--read</b></dt> 
<dd>use read() instead of stdio for scanner input</dd> 
<dt><b>-f</b>, <b>--full</b></dt> 
<dd>generate fast, large scanner. Same as <b>-Cfr</b></dd> 
<dt><b>-F</b>, <b>--fast</b></dt> 
<dd>use alternate table representation. Same as <b>-CFr</b></dd> 
<dt><b>-Cem</b></dt> 
<dd>default compression (same as <b>--ecs</b> <b>--meta-ecs</b>)</dd>
</dl> <h3>Debugging:</h3>
<dl> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>enable debug mode in scanner</dd> 
<dt><b>-b</b>, <b>--backup</b></dt> 
<dd>write backing-up information to lex.backup</dd> 
<dt><b>-p</b>, <b>--perf-report</b></dt> 
<dd>write performance report to stderr</dd> 
<dt><b>-s</b>, <b>--nodefault</b></dt> 
<dd>suppress default rule to ECHO unmatched text</dd> 
<dt><b>-T</b>, <b>--trace</b></dt> 
<dd>flex should run in trace mode</dd> 
<dt><b>-w</b>, <b>--nowarn</b></dt> 
<dd>do not generate warnings</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>write summary of scanner statistics to stdout</dd> 
<dt><b>--hex</b></dt> 
<dd>use hexadecimal numbers instead of octal in debug outputs</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>-o</b>, <b>--outfile</b>=<i>FILE</i></dt> 
<dd>specify output filename</dd> 
<dt><b>-S</b>, <b>--skel</b>=<i>FILE</i></dt> 
<dd>specify skeleton file</dd> 
<dt><b>-t</b>, <b>--stdout</b></dt> 
<dd>write scanner on stdout instead of lex.yy.c</dd> 
<dt><b>--yyclass</b>=<i>NAME</i></dt> 
<dd>name of C++ class</dd> 
<dt><b>--header-file</b>=<i>FILE</i></dt> 
<dd>create a C header file in addition to the scanner</dd>
</dl>
<p><b>--tables-file</b>[=<i>FILE</i>] write tables to FILE</p>
<dl> 
<dt><b>--backup-file</b>=<i>FILE</i></dt> 
<dd>write backing-up information to FILE</dd>
</dl> <h3>Scanner behavior:</h3>
<dl> 
<dt><b>-7</b>, <b>--7bit</b></dt> 
<dd>generate 7-bit scanner</dd> 
<dt><b>-8</b>, <b>--8bit</b></dt> 
<dd>generate 8-bit scanner</dd> 
<dt><b>-B</b>, <b>--batch</b></dt> 
<dd>generate batch scanner (opposite of <b>-I</b>)</dd> 
<dt><b>-i</b>, <b>--case-insensitive</b></dt> 
<dd>ignore case in patterns</dd> 
<dt><b>-l</b>, <b>--lex-compat</b></dt> 
<dd>maximal compatibility with original lex</dd> 
<dt><b>-X</b>, <b>--posix-compat</b></dt> 
<dd>maximal compatibility with POSIX lex</dd> 
<dt><b>-I</b>, <b>--interactive</b></dt> 
<dd>generate interactive scanner (opposite of <b>-B</b>)</dd> 
<dt><b>--yylineno</b></dt> 
<dd>track line count in yylineno</dd>
</dl> <h3>Generated code:</h3>
<dl> 
<dt>-+, <b>--c</b>++</dt> 
<dd>generate C++ scanner class</dd> 
<dt><b>-Dmacro</b>[=<i>defn</i>]</dt> 
<dd>#define macro defn (default defn is '1')</dd> 
<dt><b>-L</b>, <b>--noline</b></dt> 
<dd>suppress #line directives in scanner</dd> 
<dt><b>-P</b>, <b>--prefix</b>=<i>STRING</i></dt> 
<dd>use STRING as prefix instead of &quot;yy&quot;</dd> 
<dt><b>-R</b>, <b>--reentrant</b></dt> 
<dd>generate a reentrant C scanner</dd> 
<dt><b>--bison-bridge</b></dt> 
<dd>scanner for bison pure parser.</dd> 
<dt><b>--bison-locations</b></dt> 
<dd>include yylloc support.</dd> 
<dt><b>--stdinit</b></dt> 
<dd>initialize yyin/yyout to stdin/stdout</dd> 
<dt><b>--nounistd</b></dt> 
<dd>do not include &lt;unistd.h&gt;</dd> 
<dt><b>--noFUNCTION</b></dt> 
<dd>do not generate a particular FUNCTION</dd>
</dl> <h3>Miscellaneous:</h3>
<dl> 
<dt><b>-c</b></dt> 
<dd>do-nothing POSIX option</dd> 
<dt><b>-n</b></dt> 
<dd>do-nothing POSIX option</dd>
</dl>
<p>-?</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>produce this help message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>report flex version</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>flex</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>flex</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info flex</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
