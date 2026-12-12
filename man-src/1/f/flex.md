---

title: "flex(1)"
name: "flex"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flex/"
description: "flex – the fast lexical analyser generator"
---

<p> flex &#8211; the fast lexical analyser generator</p>
<h2>SYNOPSIS</h2>
<p> <code>flex</code> [<i>OPTIONS</i>] [<i>FILE</i>]&#8230;</p>
<h2>DESCRIPTION</h2>
<p> Generates programs that perform pattern-matching on text.</p>
<h3>Table Compression:</h3>
<dl>
<dt><code>-Ca</code>, <code>--align</code></dt>
<dd> trade off larger tables for better memory alignment</dd>
<dt><code>-Ce</code>, <code>--ecs</code></dt>
<dd> construct equivalence classes</dd>
<dt><code>-Cf</code></dt>
<dd> do not compress tables; use <code>-f</code> representation</dd>
<dt><code>-CF</code></dt>
<dd> do not compress tables; use <code>-F</code> representation</dd>
<dt><code>-Cm</code>, <code>--meta-ecs</code></dt>
<dd> construct meta-equivalence classes</dd>
<dt><code>-Cr</code>, <code>--read</code></dt>
<dd> use read() instead of stdio for scanner input</dd>
<dt><code>-f</code>, <code>--full</code></dt>
<dd> generate fast, large scanner. Same as <code>-Cfr</code></dd>
<dt><code>-F</code>, <code>--fast</code></dt>
<dd> use alternate table representation. Same as <code>-CFr</code></dd>
<dt><code>-Cem</code></dt>
<dd> default compression (same as <code>--ecs</code> <code>--meta-ecs</code>)</dd></dl>
<h3>Debugging:</h3>
<dl>
<dt><code>-d</code>, <code>--debug</code></dt>
<dd> enable debug mode in scanner</dd>
<dt><code>-b</code>, <code>--backup</code></dt>
<dd> write backing-up information to lex.backup</dd>
<dt><code>-p</code>, <code>--perf-report</code></dt>
<dd> write performance report to stderr</dd>
<dt><code>-s</code>, <code>--nodefault</code></dt>
<dd> suppress default rule to ECHO unmatched text</dd>
<dt><code>-T</code>, <code>--trace</code></dt>
<dd> flex should run in trace mode</dd>
<dt><code>-w</code>, <code>--nowarn</code></dt>
<dd> do not generate warnings</dd>
<dt><code>-v</code>, <code>--verbose</code></dt>
<dd> write summary of scanner statistics to stdout</dd></dl>
<h3>Files:</h3>
<dl>
<dt><code>-o</code>, <code>--outfile</code>=<i>FILE</i></dt>
<dd> specify output filename</dd>
<dt><code>-S</code>, <code>--skel</code>=<i>FILE</i></dt>
<dd> specify skeleton file</dd>
<dt><code>-t</code>, <code>--stdout</code></dt>
<dd> write scanner on stdout instead of lex.yy.c</dd>
<dt><code>--yyclass</code>=<i>NAME</i></dt>
<dd> name of C++ class</dd>
<dt><code>--header-file</code>=<i>FILE</i></dt>
<dd> create a C header file in addition to the scanner</dd>
<dt> <code>--tables-file</code>[=<i>FILE</i>] write tables to FILE</dt></dl>
<h3>Scanner behavior:</h3>
<dl>
<dt><code>-7</code>, <code>--7bit</code></dt>
<dd>generate 7-bit scanner</dd>
<dt><code>-8</code>, <code>--8bit</code></dt>
<dd> generate 8-bit scanner</dd>
<dt><code>-B</code>, <code>--batch</code></dt>
<dd> generate batch scanner (opposite of <code>-I</code>)</dd>
<dt><code>-i</code>, <code>--case-insensitive</code></dt>
<dd> ignore case in patterns</dd>
<dt><code>-l</code>, <code>--lex-compat</code></dt>
<dd> maximal compatibility with original lex</dd>
<dt><code>-X</code>, <code>--posix-compat</code></dt>
<dd> maximal compatibility with POSIX lex</dd>
<dt><code>-I</code>, <code>--interactive</code></dt>
<dd> generate interactive scanner (opposite of <code>-B</code>)</dd>
<dt><code>--yylineno</code></dt>
<dd> track line count in yylineno</dd></dl>
<h3>Generated code:</h3>
<dl>
<dt>-+, <code>--c</code>++</dt>
<dd> generate C++ scanner class</dd>
<dt><code>-Dmacro</code>[=<i>defn</i>]</dt>
<dd> #define macro defn (default defn is &#8216;1&#8217;)</dd>
<dt><code>-L</code>, <code>--noline</code></dt>
<dd> suppress #line directives in scanner</dd>
<dt><code>-P</code>, <code>--prefix</code>=<i>STRING</i></dt>
<dd> use STRING as prefix instead of &quot;yy&quot;</dd>
<dt><code>-R</code>, <code>--reentrant</code></dt>
<dd> generate a reentrant C scanner</dd>
<dt><code>--bison-bridge</code></dt>
<dd> scanner for bison pure parser.</dd>
<dt><code>--bison-locations</code></dt>
<dd> include yylloc support.</dd>
<dt><code>--stdinit</code></dt>
<dd> initialize yyin/yyout to stdin/stdout</dd>
<dt> <code>--noansi-definitions</code> old-style function definitions</dt>
<dt><code>--noansi-prototypes</code></dt>
<dd>empty parameter list in prototypes</dd>
<dt><code>--nounistd</code></dt>
<dd> do not include &lt;unistd.h&gt;</dd>
<dt><code>--noFUNCTION</code></dt>
<dd> do not generate a particular FUNCTION</dd></dl>
<h3>Miscellaneous:</h3>
<dl>
<dt><code>-c</code></dt>
<dd> do-nothing POSIX option</dd>
<dt><code>-n</code></dt>
<dd> do-nothing POSIX option</dd>
<dt> -?</dt>
<dt><code>-h</code>, <code>--help</code></dt>
<dd>produce this help message</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd> report flex version</dd></dl>
<h2>SEE ALSO</h2>
<p> The full documentation for <code>flex</code> is maintained as a Texinfo manual. If the <code>info</code> and <code>flex</code> programs are properly installed at your site, the command</p>
<dl>
<dd> <code>info flex</code></dd></dl>
<p> should give you access to the complete manual. </p>
