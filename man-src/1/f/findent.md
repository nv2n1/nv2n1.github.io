---
title: "findent(1)"
name: "findent"
section: "1"
letter: "f"
url: "/docs/linux/man/1-findent/"
description: "findent – Indents, converts and relabels Fortran programs."
---

<p>findent – Indents, converts and relabels Fortran programs.</p> <h2>SYNOPSIS</h2>
<p>findent [OPTION]...</p><p>Findent reads from STDIN and writes to STDOUT.</p><h2>DESCRIPTION</h2>
<p>Findent indents and optionally relabels a Fortran source. Findent can convert from fixed form to free form and vice-versa, and can supplement single END statements, see 'Refactor' below. Comment lines with '!' in column one are not indented. <br/> You can correct findent related indenting errors by inserting comment lines: <br/> ! findentfix: &lt;fortran statement&gt; <br/> where &lt;fortran statement&gt; is for example DO, END, WHERE() etcetera. Findent will adjust the indentation according to &lt;fortran statement&gt;. <br/> Errors in OPTIONS are silently ignored. <br/> Options marked with [NO_ENV] are ignored if given via environment variable FINDENT_FLAGS. <br/> In the long options, you can replace '_' with '-'. <br/> Below: &lt;n&gt; denotes an unsigned decimal number. <br/> &lt;c&gt; denotes a character.</p> <h3>General options:</h3>
<dl> 
<dt><b>-h, --help </b></dt> 
<dd>print this text. [NO_ENV]</dd> 
<dt><b>-H, --manpage </b></dt> 
<dd>print man page. [NO_ENV]</dd> 
<dt><b>--readme </b></dt> 
<dd>print some background information. [NO_ENV]</dd> 
<dt><b>--changelog </b></dt> 
<dd>print ChangeLog. [NO_ENV]</dd> 
<dt><b>-v, --version </b></dt> 
<dd>prints findent version. [NO_ENV]</dd> 
<dt><b>-q, --query_fix_free </b></dt> 
<dd>guess free or fixed, prints 'fixed' or 'free' and exits. [NO_ENV]</dd> 
<dt><b>--continuation=&lt;c&gt; </b></dt> 
<dd>' ': (default) do not change continuation characters. <br/> '0': create numbered continuation characters. <br/> other: use that continuation character. <br/> default for conversion from free to fixed is '&amp;'.</dd> 
<dt><b>--include_left=&lt;n&gt; </b></dt> 
<dd>(0/1) 1: indent include statements to starting indent (default:0).</dd> 
<dt><b>-l&lt;n&gt;, --label_left=&lt;n&gt; </b></dt> 
<dd>(0/1) 1: move statement labels to start of line. <br/> (default: free: 1, fixed: 0)</dd> 
<dt><b>-lastindent, --last_indent </b></dt> 
<dd>prints computed indentation of last line. <br/> (for usage with vim) [NO_ENV]</dd> 
<dt><b>-lastusable, --last_usable </b></dt> 
<dd>prints line number of last line usable. <br/> as start for indenting(for usage with vim). [NO_ENV]</dd> 
<dt><b>-iauto, --input_format=auto </b></dt> 
<dd>determine automatically input format (free or fixed).</dd> 
<dt><b>-ifixed, --input_format=fixed </b></dt> 
<dd>force input format fixed (default: auto).</dd> 
<dt><b>-ifree, --input_format=free </b></dt> 
<dd>force input format free (default:auto).</dd> 
<dt><b>-i-, --indent=none </b></dt> 
<dd>do not change indent (useful in combination with -R).</dd> 
<dt><b>-L&lt;n&gt;, --input_line_length=&lt;n&gt; </b></dt> 
<dd>use only first &lt;n&gt; characters of each line. <br/> default=0: take whole lines.</dd> 
<dt><b>-L&lt;n&gt;g, --input_line_length=&lt;n&gt;g </b></dt> 
<dd>same as above, but use gfortran convention. <br/> for counting the characters with tabbed lines. <br/> example: --input_line_length=72g.</dd> 
<dt><b>-M&lt;n&gt;, --max_indent=&lt;n&gt; </b></dt> 
<dd>maximum output indent, default 100, 0: no limit.</dd> 
<dt><b>-ofixed, --output_format=fixed </b></dt> 
<dd>force fixed format output.</dd> 
<dt><b>-ofree, --output_format=free </b></dt> 
<dd>force free format output.</dd> 
<dt><b>-osame, --output_format=same </b></dt> 
<dd>output format same is input format.</dd> 
<dt><b>--openmp=&lt;n&gt; </b></dt> 
<dd>1/0: do/don't indent openmp conditionals (default: 1). <br/> NOTE: for free format, the omp sentinel must be '!$ '.</dd> 
<dt><b>-Rr, --refactor_end </b></dt> 
<dd>refactor subroutines etc: the END line. <br/> of a subroutine, program etc. is, if possible, replaced by <br/> 'end subroutine &lt;name&gt;' or <br/> 'end function &lt;name&gt;' or <br/> 'end procedure &lt;name&gt;' or <br/> 'end program &lt;name&gt;' or <br/> 'end block data &lt;name&gt;' or <br/> 'end module &lt;name&gt;' or <br/> 'end submodule &lt;name&gt;' <br/> 'end interface &lt;name&gt;' <br/> 'end type &lt;name&gt;' <br/> where &lt;name&gt; is the name of the appropriate procedure, subroutine etc. <br/> NOTE1: if the END line contains a continuation the results are undefined. <br/> NOTE2: a line like 'end function fun' will be replaced by. <br/> 'end subroutine sub' if the END line ends 'subroutine sub'. <br/> NOTE3: the flag --refactor_procedures is deprecated, use --refactor_end.</dd> 
<dt><b>-RR, --refactor_end=upcase </b></dt> 
<dd>same as -Rr, but 'END SUBROUTINE &lt;name&gt;'. in stead of 'end subroutine &lt;name&gt;' etc.</dd> 
<dt><b>--relabel=shuffle </b></dt> 
<dd>shuffles existing labels, <br/> primarily meant for demo and debugging. <br/> see also the notes under --relabel below.</dd> 
<dt><b>--relabel, --relabel=&lt;n1&gt;,&lt;n2&gt; </b></dt> 
<dd>renumber labels: n1 = starting index, <br/> n2 is increment (default:1000,10). <br/> if n1=0 or n2=0, relabeling is disabled. <br/> see also RELABEL below. <br/> NOTE1: use only SYNTAX-CORRECT SOURCES with this option. <br/> NOTE2: CHECK the functionality of your program after using this option. <br/> NOTE3: after finding an error (missing label, ill formatted label list, ...) <br/> findent will stop relabeling, but will continue indenting <br/> and/or converting.</dd> 
<dt><b>--relabel_reset=&lt;n&gt; </b></dt> 
<dd>1: reset label numbering at start of subroutine/function/program. 0: do not reset label numbering (default: 0).</dd> 
<dt><b>--query_relabel[=&lt;n&gt;] </b></dt> 
<dd>generate report. [NO_ENV] <br/> n=0, or flag omitted: do not generate report. <br/> n=1: generate summary (only error message or OK message). <br/> n=2: generate report of original and renumbered labels (default). <br/> NOTE: if n &gt;= 0, no output of the fortran source.</dd> 
<dt><b>--ws_remred[=&lt;n&gt;] </b></dt> 
<dd>replace redundant white space with one space. <br/> n=0, or flag omitted: do not replace redundant spaces. <br/> NOTE1: use with care, avoid pieces of code with not terminated <br/> strings and use Fortran code without syntax errors: <br/> changes are irreversible. <br/> NOTE2: for statements containing an hollerith, this flag is ignored.</dd> 
<dt><b>--safe </b></dt> 
<dd>ignore next flags marked with [NO_ENV] (used by wfindent).</dd>
</dl> <h3>Indenting options:</h3>
<dl> 
<dt><b>-I&lt;n&gt;, --start_indent=&lt;n&gt; </b></dt> 
<dd>starting indent (default:0).</dd> 
<dt><b>-Ia, --start_indent=a </b></dt> 
<dd>determine starting indent from first line.</dd> 
<dt><b>-i&lt;n&gt;, --indent=&lt;n&gt; </b></dt> 
<dd>all indents except I,c,C,e (default: 3).</dd> 
<dt><b>-a&lt;n&gt;, --indent_associate=&lt;n&gt; </b></dt> 
<dd>ASSOCIATE indent.</dd> 
<dt><b>-b&lt;n&gt;, --indent_block=&lt;n&gt; </b></dt> 
<dd>BLOCK indent.</dd> 
<dt><b>-d&lt;n&gt;, --indent_do=&lt;n&gt; </b></dt> 
<dd>DO indent.</dd> 
<dt><b>-f&lt;n&gt;, --indent_if=&lt;n&gt; </b></dt> 
<dd>IF indent.</dd> 
<dt><b>-E&lt;n&gt;, --indent_enum=&lt;n&gt; </b></dt> 
<dd>ENUM indent.</dd> 
<dt><b>-F&lt;n&gt;, --indent_forall=&lt;n&gt; </b></dt> 
<dd>FORALL indent.</dd> 
<dt><b>-j&lt;n&gt;, --indent_interface=&lt;n&gt; </b></dt> 
<dd>INTERFACE indent.</dd> 
<dt><b>-m&lt;n&gt;, --indent_module=&lt;n&gt; </b></dt> 
<dd>MODULE indent.</dd> 
<dt><b>-r&lt;n&gt;, --indent_procedure=&lt;n&gt; </b></dt> 
<dd>FUNCTION, <br/> SUBROUTINE and PROGRAM indent.</dd> 
<dt><b>-s&lt;n&gt;, --indent_select=&lt;n&gt; </b></dt> 
<dd>SELECT indent.</dd> 
<dt><b>-t&lt;n&gt;, --indent_type=&lt;n&gt; </b></dt> 
<dd>TYPE, STRUCTURE, UNION, MAP indent.</dd> 
<dt><b>-w&lt;n&gt;, --indent_where=&lt;n&gt; </b></dt> 
<dd>WHERE indent.</dd> 
<dt><b>-x&lt;n&gt;, --indent_critical=&lt;n&gt; </b></dt> 
<dd>CRITICAL indent.</dd> 
<dt><b>--indent_changeteam=&lt;n&gt; </b></dt> 
<dd>CHANGE TEAM indent.</dd> 
<dt><b>-C-, --indent_contains=restart, </b></dt> 
<dd>restart indent after CONTAINS.</dd> 
<dt><b>-k&lt;n&gt;, --indent_continuation=&lt;n&gt; </b></dt> 
<dd>continuation indent except <br/> for lines starting with '&amp;' (see flag -K). <br/> NOTE: free to free only.</dd> 
<dt><b>-k-, --indent_continuation=none </b></dt> 
<dd>continuation lines not preceded <br/> by '&amp;' are untouched. <br/> NOTE: free to free only.</dd> 
<dt><b>-kd, --indent_continuation=default</b></dt> 
<dd>continuation lines not preceded <br/> by '&amp;' are default indented. <br/> NOTE: free to free only.</dd> 
<dt><b>-K, --indent_ampersand </b></dt> 
<dd>indent lines starting with '&amp;' (free only).</dd> 
<dt><b>--align_paren[=&lt;n&gt;] </b></dt> 
<dd>align continuation lines not preceded <br/> by '&amp;' with preceding unmatched left parenthesis. <br/> n=0, or flag omitted: do not align. <br/> n=1: do align (default). <br/> NOTE1: free to free only. <br/> NOTE1: for statements containing an hollerith, this flag is ignored.</dd> 
<dt><b> </b></dt> 
<dd>Next defaults are: all - all/2.</dd> 
<dt><b>-c&lt;n&gt;, --indent_case=&lt;n&gt; </b></dt> 
<dd>CASE negative indent. <br/> NOTE: also for RANK, TYPEIS and CLASSIS.</dd> 
<dt><b>-C&lt;n&gt;, --indent_contains=&lt;n&gt; </b></dt> 
<dd>CONTAINS negative indent.</dd> 
<dt><b>-e&lt;n&gt;, --indent_entry=&lt;n&gt; </b></dt> 
<dd>ENTRY negative indent.  </dd>
</dl> <h3>Dependencies:</h3>
<dl> 
<dt><b>--deps </b></dt> 
<dd>output dependency information only, other flags are ignored. [NO_ENV] <br/> This can be used to generate a dependencies file for usage with <a href="/docs/linux/man/1-make/">make</a>(1). <br/> The format of this information: <br/> Fortran source -&gt; findent output <br/> include &quot;file1&quot; -&gt; inc file1 <br/> #include &quot;file2&quot; -&gt; cpp file2 <br/> #include &lt;file3&gt; -&gt; std file3 <br/> ??include 'file4' -&gt; coc file4 <br/> use module1 -&gt; use module1 <br/> submodule(m) subm -&gt; use m <br/> mod m:subm <br/> module module2 -&gt; mod module2</dd> 
<dt><b>--makefdeps </b></dt> 
<dd>outputs a <a href="/docs/linux/man/1-sh/">sh</a>(1) script that serves as a an example <br/> to generate dependencies for use in <a href="/docs/linux/man/1-make/">make</a>(1). [NO_ENV]  </dd>
</dl> <h3>Environment:</h3>
<p>findent parses the environment variable FINDENT_FLAGS before the command-line flags.</p> <h3>Usage with vim:</h3>
<dl> 
<dt><b>--vim_help </b></dt> 
<dd>outputs directions to use findent in (g)vim. [NO_ENV]</dd> 
<dt><b>--vim_fortran </b></dt> 
<dd>outputs file 'fortran.vim', see --vim_help. [NO_ENV]</dd> 
<dt><b>--vim_findent </b></dt> 
<dd>outputs file 'findent.vim', see --vim_help. [NO_ENV]  </dd>
</dl> <h3>Usage with gedit:</h3>
<dl> 
<dt><b>--gedit_help </b></dt> 
<dd>outputs directions to use findent in gedit. [NO_ENV]</dd> 
<dt><b>--gedit_external </b></dt> 
<dd>outputs script 'findent-gedit', see --gedit_help. [NO_ENV]</dd> 
<dt><b>--gedit_plugin </b></dt> 
<dd>outputs file 'findent.plugin', see --gedit_help. [NO_ENV]</dd> 
<dt><b>--gedit_plugin_py </b></dt> 
<dd>outputs file 'python.py', see --gedit_help. [NO_ENV]  </dd>
</dl> <h3>Usage with emacs:</h3>
<dl> 
<dt><b>--emacs_help </b></dt> 
<dd>outputs directions to use findent in emacs. [NO_ENV]</dd> 
<dt><b>--emacs_findent </b></dt> 
<dd>outputs script 'findent.el', see --emacs_help. [NO_ENV]  </dd>
</dl> <h3>Self replication:</h3>
<dl> 
<dt><b>--selfrep </b></dt> 
<dd>outputs source tar ball to stdout [NO_ENV] <br/> Example: create the tar.gz file: <br/> findent --selfrep &gt; findent.tar.gz <br/> Example: create the unpacked source tar ball: <br/> findent --selfrep | tar zxf -  </dd>
</dl> <h3>RELABEL:</h3>
<p>The following constructs are candidates for relabeling: <br/> - 100,110,120,130: label <br/> - X: integer or real or logical expression <br/> - I: identifier <br/> - [,]: optional comma <br/> - ...: not parsed by findent, can be anything except '=...' <br/> - [IF]: optional IF(...)</p>
<p> <br/> 100 ... ! statement or format label <br/> IF(...) 110,120,130 <br/> IF(...) 110,120 <br/> DO 100[,] I=X,... <br/> DO 100[,] WHILE(...) <br/> DO 100[,] CONCURRENT(...) <br/> DO 100 <br/> [IF] ACCEPT 100... <br/> [IF] ASSIGN 100 TO I <br/> [IF] BACKSPACE(...,ERR=100,...) <br/> [IF] CALL I(...,*100,...,$110,...,&amp;120,...) <br/> [IF] CLOSE(...,ERR=100,...) <br/> [IF] DECODE(...,100,...,ERR=110,...) <br/> [IF] DELETE(...,ERR=110,...) <br/> [IF] ENCODE(...,100,...,ERR=110,...) <br/> [IF] ENDFILE(...,ERR=100,...) <br/> [IF] FIND(...,ERR=110,...) <br/> [IF] FLUSH(...,ERR=100,...) <br/> [IF] GOTO 100 <br/> [IF] GOTO I[,](100,110,120) <br/> [IF] GOTO(100,110,120)... <br/> [IF] INQUIRE(...,ERR=100,...) <br/> [IF] OPEN(...,ERR=100,...) <br/> [IF] PRINT 100... <br/> [IF] READ 100... <br/> [IF] READ(...,100,...) <br/> [IF] READ(...,ERR=100,...,END=110,EOR=120,...,FMT=130)... <br/> [IF] REREAD 100... <br/> [IF] REREAD(...,100,...) <br/> [IF] REREAD(...,ERR=100,...,END=110,EOR=120,...,FMT=130)... <br/> [IF] REWIND(...,ERR=100,...) <br/> [IF] REWRITE(...,100) ... <br/> [IF] REWRITE(...,ERR=100,...,FMT=110,...,EOR=120)... <br/> [IF] TYPE 100... <br/> [IF] WAIT(...,ERR=100,...,END=110,...,EOR=120,...) <br/> [IF] WRITE(...,100) ... <br/> [IF] WRITE(...,ERR=100,...,FMT=110,...,EOR=120)...</p>
 <h3>Examples:</h3>
<p>Indent: findent &lt; in.f &gt; out.f <br/> findent -i2 -r0 &lt; in.f &gt; out.f</p>
<p>Relabel: findent --relabel &lt; in.f &gt; out.f</p>
<p>Convert fixed to free form: findent -ofree &lt; prog.f &gt; prog.f90</p>
<p>Convert free to fixed form: findent -ofixed &lt; prog.f90 &gt; prog.f</p>
<p>Refactor 'end': findent -Rr &lt; in.f90 &gt; out.f90</p>
<p>NOTE: In PowerShell use something like:</p>
<p>cat in.f | findent -i2 -r0 &gt; out.f</p>
 <h3>BUGS:</h3>
<dl> 
<dt><b>*</b></dt> 
<dd>Also for free-format, findent is space-insensitive, while the standard states that space must be used as general separator.  </dd> 
<dt><b>*</b></dt> 
<dd>There are some issues with labels in a continuation when converting from free to fixed format. For example:  <p>123&amp; <br/> 4 continue</p> <p>The problems arise because it is not possible to define a statement label in a continuation in fixed format.</p>  </dd> 
<dt><b>*</b></dt> 
<dd>When converting from fixed format to free format, findent discards white space in a string if the string contains a continuation, e.g: <br/> print *,&quot;a <br/> +b&quot; <p>is converted to: <br/> print *,&quot;a&amp; <br/> &amp;b&quot;</p> </dd> 
<dt><b>*</b></dt> 
<dd>Relabel issues <br/> In some cases, findent refuses to relabel. <br/> To see the cause, use the flag '--query-relabel=1', e.g.: <br/> findent --relabel=10,10 --query-relabel=1 <br/> If the fortran source contains label-related errors, or when findent misbehaves, relabeling can create havoc. So: test.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
