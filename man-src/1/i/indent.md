---

title: "indent(1)"
name: "indent"
section: "1"
letter: "i"
url: "/docs/linux/man/1-indent/"
description: "indent – changes the appearance of a C program by inserting or deleting whitespace."
---

<p>indent – changes the appearance of a C program by inserting or deleting whitespace.</p> <h2>SYNOPSIS</h2>
<p>indent [options] [input-files]</p><p>indent [options] [single-input-file] [-o output-file]</p><p>indent --version</p><h2>DESCRIPTION</h2>
<p>This man page is generated from the file <i>indent.texinfo</i>. This is Edition of &quot;The <b>indent</b> Manual&quot;, for Indent Version , last updated .</p>
<p>The <b>indent</b> program can be used to make code easier to read. It can also convert from one style of writing C to another.</p>
<p><b>indent understands a substantial amount about the syntax of C,</b> but it also attempts to cope with incomplete and misformed syntax.</p>
<p>In version 1.2 and more recent versions, the GNU style of indenting is the default.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-as, <b>--align-with-spaces</b></b></dt> 
<dd>If using tabs for indentation, use spaces for alignment. <br/> See <b> INDENTATION</b>.</dd> 
<dt><b>-bad, <b>--blank-lines-after-declarations</b></b></dt> 
<dd>Force blank lines after the declarations. <br/> See <b> BLANK LINES</b>.</dd> 
<dt><b>-bap, <b>--blank-lines-after-procedures</b></b></dt> 
<dd>Force blank lines after procedure bodies. <br/> See <b> BLANK LINES</b>.</dd> 
<dt><b>-bbb, <b>--blank-lines-before-block-comments</b></b></dt> 
<dd>Force blank lines before block comments. <br/> See <b> BLANK LINES</b>.</dd> 
<dt><b>-bbo, <b>--break-before-boolean-operator</b></b></dt> 
<dd>Prefer to break long lines before boolean operators. <br/> See <b> BREAKING LONG LINES</b>.</dd> 
<dt><b>-bc, <b>--blank-lines-after-commas</b></b></dt> 
<dd>Force newline after comma in declaration. <br/> See <b> DECLARATIONS</b>.</dd> 
<dt><b>-bl, <b>--braces-after-if-line</b></b></dt> 
<dd>Put braces on line after <b>if</b>, etc. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-blf, <b>--braces-after-func-def-line</b></b></dt> 
<dd>Put braces on line following function definition line. <br/> See <b> DECLARATIONS</b>.</dd> 
<dt><b>-bli<i>n</i><b></b>, <b>--brace-indent</b><i>n</i><b></b></b></dt> 
<dd>Indent braces <i>n</i> spaces. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-bls, <b>--braces-after-struct-decl-line</b></b></dt> 
<dd>Put braces on the line after <b>struct</b> declaration lines. <br/> See <b> DECLARATIONS</b>.</dd> 
<dt><b>-br, <b>--braces-on-if-line</b></b></dt> 
<dd>Put braces on line with <b>if</b>, etc. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-brf, <b>--braces-on-func-def-line</b></b></dt> 
<dd>Put braces on function definition line. <br/> See <b> DECLARATIONS</b>.</dd> 
<dt><b>-brs, <b>--braces-on-struct-decl-line</b></b></dt> 
<dd>Put braces on <b>struct</b> declaration line. <br/> See <b> DECLARATIONS</b>.</dd> 
<dt><b>-bs, <b>--Bill-Shannon</b>, <b>--blank-before-sizeof</b></b></dt> 
<dd>Put a space between <b>sizeof</b> and its argument. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-c<i>n</i><b></b>, <b>--comment-indentation</b><i>n</i><b></b></b></dt> 
<dd>Put comments to the right of code in column <i>n</i>. <br/> See <b> COMMENTS</b>.</dd> 
<dt><b>-cbi<i>n</i><b></b>, <b>--case-brace-indentation</b><i>n</i><b></b></b></dt> 
<dd>Indent braces after a case label N spaces. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-cd<i>n</i><b></b>, <b>--declaration-comment-column</b><i>n</i><b></b></b></dt> 
<dd>Put comments to the right of the declarations in column <i>n</i>. <br/> See <b> COMMENTS</b>.</dd> 
<dt><b>-cdb, <b>--comment-delimiters-on-blank-lines</b></b></dt> 
<dd>Put comment delimiters on blank lines. <br/> See <b> COMMENTS</b>.</dd> 
<dt><b>-cdw, <b>--cuddle-do-while</b></b></dt> 
<dd>Cuddle while of <b>do {} while;</b> and preceding ‘}’. <br/> See <b> COMMENTS</b>.</dd> 
<dt><b>-ce, <b>--cuddle-else</b></b></dt> 
<dd>Cuddle else and preceding ‘}’. <br/> See <b> COMMENTS</b>.</dd> 
<dt><b>-ci<i>n</i><b></b>, <b>--continuation-indentation</b><i>n</i><b></b></b></dt> 
<dd>Continuation indent of <i>n</i> spaces. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-cli<i>n</i><b></b>, <b>--case-indentation</b><i>n</i><b></b></b></dt> 
<dd>Case label indent of <i>n</i> spaces. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-cp<i>n</i><b></b>, <b>--else-endif-column</b><i>n</i><b></b></b></dt> 
<dd>Put comments to the right of <b>#else</b> and <b></b> <b>#endif</b> statements in column <i>n</i>. <br/> See <b> COMMENTS</b>.</dd> 
<dt><b>-cs, <b>--space-after-cast</b></b></dt> 
<dd>Put a space after a cast operator. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-d<i>n</i><b></b>, <b>--line-comments-indentation</b><i>n</i><b></b></b></dt> 
<dd>Set indentation of comments not to the right of code to <i>n</i> spaces. <br/> See <b> COMMENTS</b>.</dd> 
<dt><b>-bfda, <b>--break-function-decl-args</b></b></dt> 
<dd>Break the line before all arguments in a declaration. <br/> See <b> DECLARATIONS</b>.</dd> 
<dt><b>-bfde, <b>--break-function-decl-args-end</b></b></dt> 
<dd>Break the line after the last argument in a declaration. <br/> See <b> DECLARATIONS</b>.</dd> 
<dt><b>-dj, <b>--left-justify-declarations</b></b></dt> 
<dd>If -cd 0 is used then comments after declarations are left justified behind the declaration. <br/> See <b> DECLARATIONS</b>.</dd> 
<dt><b>-di<i>n</i><b></b>, <b>--declaration-indentation</b><i>n</i><b></b></b></dt> 
<dd>Put variables in column <i>n</i>. <br/> See <b> DECLARATIONS</b>.</dd> 
<dt><b>-fc1, <b>--format-first-column-comments</b></b></dt> 
<dd>Format comments in the first column. <br/> See <b> COMMENTS</b>.</dd> 
<dt><b>-fca, <b>--format-all-comments</b></b></dt> 
<dd>Do not disable all formatting of comments. <br/> See <b> COMMENTS</b>.</dd> 
<dt><b>-fnc, <b>--fix-nested-comments</b></b></dt> 
<dd>Fix nested comments. <br/> See <b> COMMENTS</b>.</dd> 
<dt><b>-gnu, <b>--gnu-style</b></b></dt> 
<dd>Use GNU coding style. This is the default. <br/> See <b> COMMON STYLES</b>.</dd> 
<dt><b>-gts, <b>--gettext-strings</b></b></dt> 
<dd>Treat gettext <b>_(&quot;...&quot;)</b> and <b>N_(&quot;...&quot;)</b> as strings rather than as functions. <br/> See <b> BREAKING LONG LINES</b>.</dd> 
<dt><b>-hnl, <b>--honour-newlines</b></b></dt> 
<dd>Prefer to break long lines at the position of newlines in the input. <br/> See <b> BREAKING LONG LINES</b>.</dd> 
<dt><b>-i<i>n</i><b></b>, <b>--indent-level</b><i>n</i><b></b></b></dt> 
<dd>Set indentation level to <i>n</i> spaces. <br/> See <b> INDENTATION</b>.</dd> 
<dt><b>-il<i>n</i><b></b>, <b>--indent-label</b><i>n</i><b></b></b></dt> 
<dd>Set offset for labels to column <i>n</i>. <br/> See <b> INDENTATION</b>.</dd> 
<dt><b>-ip<i>n</i><b></b>, <b>--parameter-indentation</b><i>n</i><b></b></b></dt> 
<dd>Indent parameter types in old-style function definitions by <i>n</i> spaces. <br/> See <b> INDENTATION</b>.</dd> 
<dt><b>-kr, <b>--k-and-r-style</b></b></dt> 
<dd>Use Kernighan &amp; Ritchie coding style. <br/> See <b> COMMON STYLES</b>.</dd> 
<dt><b>-l<i>n</i><b></b>, <b>--line-length</b><i>n</i><b></b></b></dt> 
<dd>Set maximum line length for non-comment lines to <i>n</i>. <br/> See <b> BREAKING LONG LINES</b>.</dd> 
<dt><b>-lc<i>n</i><b></b>, <b>--comment-line-length</b><i>n</i><b></b></b></dt> 
<dd>Set maximum line length for comment formatting to <i>n</i>. <br/> See <b> COMMENTS</b>.</dd> 
<dt><b>-linux, <b>--linux-style</b></b></dt> 
<dd>Use Linux coding style. <br/> See <b> COMMON STYLES</b>.</dd> 
<dt><b>-lp, <b>--continue-at-parentheses</b></b></dt> 
<dd>Line up continued lines at parentheses. <br/> See <b> INDENTATION</b>.</dd> 
<dt><b>-lps, <b>--leave-preprocessor-space</b></b></dt> 
<dd>Leave space between ‘#’ and preprocessor directive. <br/> See <b> INDENTATION</b>.</dd> 
<dt><b>-nlps, <b>--remove-preprocessor-space</b></b></dt> 
<dd>Remove space between ‘#’ and preprocessor directive. <br/> See <b> INDENTATION</b>.</dd> 
<dt><b>-nbad, <b>--no-blank-lines-after-declarations</b></b></dt> 
<dd>Do not force blank lines after declarations. <br/> See <b> BLANK LINES</b>.</dd> 
<dt><b>-nbap, <b>--no-blank-lines-after-procedures</b></b></dt> 
<dd>Do not force blank lines after procedure bodies. <br/> See <b> BLANK LINES</b>.</dd> 
<dt><b>-nbbo, <b>--break-after-boolean-operator</b></b></dt> 
<dd>Do not prefer to break long lines before boolean operators. <br/> See <b> BREAKING LONG LINES</b>.</dd> 
<dt><b>-nbc, <b>--no-blank-lines-after-commas</b></b></dt> 
<dd>Do not force newlines after commas in declarations. <br/> See <b> DECLARATIONS</b>.</dd> 
<dt><b>-nbfda, <b>--dont-break-function-decl-args</b></b></dt> 
<dd>Don’t put each argument in a function declaration on a separate line. <br/> See <b> DECLARATIONS</b>.</dd> 
<dt><b>-ncdb, <b>--no-comment-delimiters-on-blank-lines</b></b></dt> 
<dd>Do not put comment delimiters on blank lines. <br/> See <b> COMMENTS</b>.</dd> 
<dt><b>-ncdw, <b>--dont-cuddle-do-while</b></b></dt> 
<dd>Do not cuddle <b>}</b> and the <b>while</b> of a <b>do {} while;</b>. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-nce, <b>--dont-cuddle-else</b></b></dt> 
<dd>Do not cuddle <b>}</b> and <b>else</b>. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-ncs, <b>--no-space-after-casts</b></b></dt> 
<dd>Do not put a space after cast operators. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-ndj<i>n</i><b></b>, <b>--dont-left-justify-declarations</b></b></dt> 
<dd>Comments after declarations are treated the same as comments after other statements. <br/> See <b> DECLARATIONS</b>.</dd> 
<dt><b>-nfc1, <b>--dont-format-first-column-comments</b></b></dt> 
<dd>Do not format comments in the first column as normal. <br/> See <b> COMMENTS</b>.</dd> 
<dt><b>-nfca, <b>--dont-format-comments</b></b></dt> 
<dd>Do not format any comments. <br/> See <b> COMMENTS</b>.</dd> 
<dt><b>-ngts, <b>--no-gettext-strings</b></b></dt> 
<dd>Treat gettext <b>_(&quot;...&quot;)</b> and <b>N_(&quot;...&quot;)</b> as normal functions. This is the default. <br/> See <b> BREAKING LONG LINES</b>.</dd> 
<dt><b>-nhnl, <b>--ignore-newlines</b></b></dt> 
<dd>Do not prefer to break long lines at the position of newlines in the input. <br/> See <b> BREAKING LONG LINES</b>.</dd> 
<dt><b>-nip, <b>--no-parameter-indentation</b></b></dt> 
<dd>Zero width indentation for parameters. <br/> See <b> INDENTATION</b>.</dd> 
<dt><b>-nlp, <b>--dont-line-up-parentheses</b></b></dt> 
<dd>Do not line up parentheses. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-npcs, <b>--no-space-after-function-call-names</b></b></dt> 
<dd>Do not put space after the function in function calls. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-nprs, <b>--no-space-after-parentheses</b></b></dt> 
<dd>Do not put a space after every ’(’ and before every ’)’. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-npsl, <b>--dont-break-procedure-type</b></b></dt> 
<dd>Put the type of a procedure on the same line as its name. <br/> See <b> DECLARATIONS</b>.</dd> 
<dt><b>-nsaf, <b>--no-space-after-for</b></b></dt> 
<dd>Do not put a space after every <b>for</b>. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-nsai, <b>--no-space-after-if</b></b></dt> 
<dd>Do not put a space after every <b>if</b>. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-nsaw, <b>--no-space-after-while</b></b></dt> 
<dd>Do not put a space after every <b>while</b>. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-nsc, <b>--dont-star-comments</b></b></dt> 
<dd>Do not put the ‘*’ character at the left of comments. <br/> See <b> COMMENTS</b>.</dd> 
<dt><b>-nsob, <b>--leave-optional-blank-lines</b></b></dt> 
<dd>Do not swallow optional blank lines. <br/> See <b> BLANK LINES</b>.</dd> 
<dt><b>-nss, <b>--dont-space-special-semicolon</b></b></dt> 
<dd>Do not force a space before the semicolon after certain statements. Disables ‘-ss’. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-ntac, <b>--dont-tab-align-comments</b></b></dt> 
<dd>Do not pad comments out to the nearest tabstop. <br/> See <b> COMMENTS</b>.</dd> 
<dt><b>-nut, <b>--no-tabs</b></b></dt> 
<dd>Use spaces instead of tabs. <br/> See <b> INDENTATION</b>.</dd> 
<dt><b>-nv, <b>--no-verbosity</b></b></dt> 
<dd>Disable verbose mode. <br/> See <b> MISCELLANEOUS OPTIONS</b>.</dd> 
<dt><b>-orig, <b>--original</b></b></dt> 
<dd>Use the original Berkeley coding style. <br/> See <b> COMMON STYLES</b>.</dd> 
<dt><b>-npro, <b>--ignore-profile</b></b></dt> 
<dd>Do not read ‘.indent.pro’ files. <br/> See <b> INVOKING INDENT</b>.</dd> 
<dt><b>-pal, <b>--pointer-align-left</b></b></dt> 
<dd>Put asterisks in pointer declarations on the left of spaces, next to types: ‘‘char* p’’.</dd> 
<dt><b>-par, <b>--pointer-align-right</b></b></dt> 
<dd>Put asterisks in pointer declarations on the right of spaces, next to variable names: ‘‘char *p’’. This is the default behavior.</dd> 
<dt><b>-pcs, <b>--space-after-procedure-calls</b></b></dt> 
<dd>Insert a space between the name of the procedure being called and the ‘(’. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-pi<i>n</i><b></b>, <b>--paren-indentation</b><i>n</i><b></b></b></dt> 
<dd>Specify the extra indentation per open parentheses ’(’ when a statement is broken.See <b> STATEMENTS</b>.</dd> 
<dt><b>-pmt, <b>--preserve-mtime</b></b></dt> 
<dd>Preserve access and modification times on output files.See <b> MISCELLANEOUS OPTIONS</b>.</dd> 
<dt><b>-ppi<i>n</i><b></b>, <b>--preprocessor-indentation</b><i>n</i><b></b></b></dt> 
<dd>Specify the indentation for preprocessor conditional statements.See <b> INDENTATION</b>.</dd> 
<dt><b>-prs, <b>--space-after-parentheses</b></b></dt> 
<dd>Put a space after every ’(’ and before every ’)’. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-psl, <b>--procnames-start-lines</b></b></dt> 
<dd>Put the type of a procedure on the line before its name. <br/> See <b> DECLARATIONS</b>.</dd> 
<dt><b>-saf, <b>--space-after-for</b></b></dt> 
<dd>Put a space after each <b>for</b>. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-sai, <b>--space-after-if</b></b></dt> 
<dd>Put a space after each <b>if</b>. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-sar, <b>--spaces-around-initializers</b></b></dt> 
<dd>Put a space after the ‘{’ and before the ‘}’ in initializers. <br/> See <b> DECLARATIONS</b>.</dd> 
<dt><b>-saw, <b>--space-after-while</b></b></dt> 
<dd>Put a space after each <b>while</b>. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-sbi<i>n</i><b></b>, <b>--struct-brace-indentation</b><i>n</i><b></b></b></dt> 
<dd>Indent braces of a struct, union or enum N spaces. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-sc, <b>--start-left-side-of-comments</b></b></dt> 
<dd>Put the ‘*’ character at the left of comments. <br/> See <b> COMMENTS</b>.</dd> 
<dt><b>-slc, <b>--single-line-conditionals</b></b></dt> 
<dd>Allow for unbraced conditionals (<b>if</b>, <b>else</b>, etc.) to have their inner statement on the same line. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-sob, <b>--swallow-optional-blank-lines</b></b></dt> 
<dd>Swallow optional blank lines. <br/> See <b> BLANK LINES</b>.</dd> 
<dt><b>-ss, <b>--space-special-semicolon</b></b></dt> 
<dd>On one-line <b>for</b> and <b>while</b> statements, force a blank before the semicolon. <br/> See <b> STATEMENTS</b>.</dd> 
<dt><b>-st, <b>--standard-output</b></b></dt> 
<dd>Write to standard output. <br/> See <b> INVOKING INDENT</b>.</dd> 
<dt><b>-T</b></dt> 
<dd>Tell <b>indent</b> the name of typenames. <br/> See <b> DECLARATIONS</b>.</dd> 
<dt><b>-ts<i>n</i><b></b>, <b>--tab-size</b><i>n</i><b></b></b></dt> 
<dd>Set tab size to <i>n</i> spaces. <br/> See <b> INDENTATION</b>.</dd> 
<dt><b>-ut, <b>--use-tabs</b></b></dt> 
<dd>Use tabs. This is the default. <br/> See <b> INDENTATION</b>.</dd> 
<dt><b>-v, <b>--verbose</b></b></dt> 
<dd>Enable verbose mode. <br/> See <b> MISCELLANEOUS OPTIONS</b>.</dd> 
<dt><b>-version</b></dt> 
<dd>Output the version number of <b>indent</b>. <br/> See <b> MISCELLANEOUS OPTIONS</b>.  </dd>
</dl> <h2>INVOKING INDENT</h2>
<p>As of version 1.3, the format of the <b>indent</b> command is:</p>

<pre>indent [<i>options</i>] [<i>input-files</i>]
indent [<i>options</i>] [<i>single-input-file</i>] [-o <i>output-file</i>]
</pre>
<p>This format is different from earlier versions and other versions of <b>indent.</b></p>
<p>In the first form, one or more input files are specified. <b>indent</b> makes a backup copy of each file, and the original file is replaced with its indented version. See <b>BACKUP FILES</b>, for an explanation of how backups are made.</p>
<p>In the second form, only one input file is specified. In this case, or when the standard input is used, you may specify an output file after the ‘-o’ option.</p>
<p>To cause <b>indent</b> to write to standard output, use the ‘-st’ option. This is only allowed when there is only one input file, or when the standard input is used.</p>
<p>If no input files are named, the standard input is read for input. Also, if a filename named ‘-’ is specified, then the standard input is read.</p>
<p>As an example, each of the following commands will input the program ‘slithy_toves.c’ and write its indented text to ‘slithy_toves.out’:</p>

<pre>indent slithy_toves.c -o slithy_toves.out
indent -st slithy_toves.c &gt; slithy_toves.out
cat slithy_toves.c | indent -o slithy_toves.out
</pre>
<p>Most other options to <b>indent</b> control how programs are formatted. As of version 1.2, <b>indent</b> also recognizes a long name for each option name. Long options are prefixed by either ‘--’ or ‘+’. [ ‘+’ is being superseded by ‘--’ to maintain consistency with the POSIX standard.] <br/> In most of this document, the traditional, short names are used for the sake of brevity. See <b>OPTION SUMMARY</b>, for a list of options, including both long and short names.</p>
<p>Here is another example:</p>

<pre>indent -br test/metabolism.c -l85
</pre>
<p>This will indent the program ‘test/metabolism.c’ using the ‘-br’ and ‘-l85’ options, write the output back to ‘test/metabolism.c’, and write the original contents of ‘test/metabolism.c’ to a backup file in the directory ‘test’.</p>
<p>Equivalent invocations using long option names for this example would be:</p>

<pre>indent --braces-on-if-line --line-length185 test/metabolism.c
indent +braces-on-if-line +line-length185 test/metabolism.c
</pre>
<p>If you find that you often use <b>indent</b> with the same options, you may put those options into a file named ‘.indent.pro’. <b>indent will look for a profile file in three places. First it will check</b> the environment variable <b>INDENT_PROFILE</b>. If that exists its value is expected to name the file that is to be used. If the environment variable does not exist, indent looks for ‘.indent.pro’ in the current directory <br/> and use that if found. Finally <b>indent</b> will search your home directory for ‘.indent.pro’ and use that file if it is found. This behaviour is different from that of other versions of <b>indent, which load both files if they both exist.</b></p>
<p>The format of ‘.indent.pro’ is simply a list of options, just as they would appear on the command line, separated by white space (tabs, spaces, and newlines). Options in ‘.indent.pro’ may be surrounded by C or C++ comments, in which case they are ignored.</p>
<p>Command line switches are handled <i>after</i> processing ‘ ?.indent.pro’. Options specified later override arguments specified earlier, with one exception: Explicitly specified options always override background options (See <b>COMMON STYLES</b>). You can prevent <b>indent</b> from reading an ‘.indent.pro’ file by specifying the ‘-npro’ option.</p>
 <h2>BACKUP FILES</h2>
<p>As of version 1.3, GNU <b>indent</b> makes GNU-style backup files, the same way GNU Emacs does. This means that either <i>simple</i> or <i>numbered backup filenames may be made.</i></p>
<p>Simple backup file names are generated by appending a suffix to the original file name. The default for this suffix is the one-character string ‘~’ (tilde). Thus, the backup file for ‘python.c’ would be ‘python.c~’.</p>
<p>Instead of the default, you may specify any string as a suffix by setting the environment variable <b>SIMPLE_BACKUP_SUFFIX</b> to your preferred suffix.</p>
<p>Numbered backup versions of a file ‘momeraths.c’ look like ‘momeraths.c.~23~’, where 23 is the version of this particular backup. When making a numbered backup of the file ‘src/momeraths.c’, the backup file will be named ‘src/momeraths.c.~<i>V</i>~’, where <i>V is one greater than the highest version currently existing in</i> the directory ‘src’. The environment variable <b>VERSION_WIDTH</b> controls the number of digits, using left zero padding when necessary. For instance, setting this variable to &quot;2&quot; will lead to the backup file being named ‘momeraths.c.~04~’.</p>
<p>The type of backup file made is controlled by the value of the environment variable <b>VERSION_CONTROL</b>. If it is the string ‘simple’, then only simple backups will be made. If its value is the string ‘numbered’, then numbered backups will be made. If its value is ‘numbered-existing’, then numbered backups will be made if there <i>already exist</i> numbered backups for the file being indented; otherwise, a simple backup is made. If <b>VERSION_CONTROL</b> is not set, then <b>indent</b> assumes the behaviour of ‘numbered-existing’.</p>
<p>Other versions of <b>indent</b> use the suffix ‘.BAK’ in naming backup files. This behaviour can be emulated by setting <b>SIMPLE_BACKUP_SUFFIX to ‘.BAK’.</b></p>
<p>Note also that other versions of <b>indent</b> make backups in the current directory, rather than in the directory of the source file as GNU <b>indent</b> now does.</p>
 <h2>COMMON STYLES</h2>
<p>There are several common styles of C code, including the GNU style, the Kernighan &amp; Ritchie style, and the original Berkeley style. A style may be selected with a single <i>background</i> option, which specifies a set of values for all other options. However, explicitly specified options always override options implied by a background option.</p>
<p>As of version 1.2, the default style of GNU <b>indent</b> is the GNU style. Thus, it is no longer necessary to specify the option ‘-gnu’ to obtain this format, although doing so will not cause an error. Option settings which correspond to the GNU style are:</p>

<pre>-nbad -bap -nbc -bbo -bl -bli2 -bls -ncdb -nce -cp1 -cs -di2
-ndj -nfc1 -nfca -hnl -i2 -ip5 -lp -pcs -nprs -psl -saf -sai
-saw -nsc -nsob
</pre>
<p>The GNU coding style is that preferred by the GNU project. It is the style that the GNU Emacs C mode encourages and which is used in the C portions of GNU Emacs. (People interested in writing programs for Project GNU should get a copy of &quot;The GNU Coding Standards&quot;, which also covers semantic and portability issues such as memory usage, the size of integers, etc.)</p>
<p>The Kernighan &amp; Ritchie style is used throughout their well-known book &quot;The C Programming Language&quot;. It is enabled with the ‘-kr’ option. The Kernighan &amp; Ritchie style corresponds to the following set of options:</p>

<pre>-nbad -bap -bbo -nbc -br -brs -c33 -cd33 -ncdb -ce -ci4 -cli0
-cp33 -cs -d0 -di1 -nfc1 -nfca -hnl -i4 -ip0 -l75 -lp -npcs
-nprs -npsl -saf -sai -saw -nsc -nsob -nss -par
</pre>
<p>Kernighan &amp; Ritchie style does not put comments to the right of code in the same column at all times (nor does it use only one space to the right of the code), so for this style <b>indent</b> has arbitrarily chosen column 33.</p>
<p>The style of the original Berkeley <b>indent</b> may be obtained by specifying ‘-orig’ (or by specifying ‘--original’, using the long option name). This style is equivalent to the following settings:</p>

<pre>-nbad -nbap -bbo -bc -br -brs -c33 -cd33 -cdb -ce -ci4 -cli0
-cp33 -di16 -fc1 -fca -hnl -i4 -ip4 -l75 -lp -npcs -nprs -psl
-saf -sai -saw -sc -nsob -nss -ts8
</pre>
<p>The Linux style is used in the linux kernel code and drivers. Code generally has to follow the Linux coding style to be accepted. This style is equivalent to the following settings:</p>

<pre>-nbad -bap -nbc -bbo -hnl -br -brs -c33 -cd33 -ncdb -ce -ci4 
-cli0 -d0 -di1 -nfc1 -i8 -ip0 -l80 -lp -npcs -nprs -npsl -sai
-saf -saw -ncs -nsc -sob -nfca -cp33 -ss -ts8 -il1
</pre>
 <h2>BLANK LINES</h2>
<p>Various programming styles use blank lines in different places. <b>indent has a number of options to insert or delete blank lines in</b> specific places.</p>
<p>The ‘-bad’ option causes <b>indent</b> to force a blank line after every block of declarations. The ‘-nbad’ option causes <b>indent not to force such blank lines.</b></p>
<p>The ‘-bap’ option forces a blank line after every procedure body. The ‘-nbap’ option forces no such blank line.</p>
<p>The ‘-bbb’ option forces a blank line before every boxed comment (See <b>COMMENTS</b>.) The ‘-nbbb’ option does not force such blank lines.</p>
<p>The ‘-sob’ option causes <b>indent</b> to swallow optional blank lines (that is, any optional blank lines present in the input will be removed from the output). If the ‘-nsob’ is specified, any blank lines present in the input file will be copied to the output file.</p>

 <h2>--blank-lines-after-declarations</h2>
<p>The ‘-bad’ option forces a blank line after every block of declarations. The ‘-nbad’ option does not add any such blank lines.</p>
<p>For example, given the input <br/>
</p>
<pre>char *foo;
char *bar;
/* This separates blocks of declarations.  */
int baz;
</pre>
<p><b>indent -bad produces</b></p>

<pre>char *foo;
char *bar;
/* This separates blocks of declarations.  */
int baz;
</pre>
<p>and <b>indent -nbad</b> produces</p>

<pre>char *foo;
char *bar;
/* This separates blocks of declarations.  */
int baz;
</pre>
 <h2>--blank-lines-after-procedures</h2>
<p>The ‘-bap’ option forces a blank line after every procedure body.</p>
<p>For example, given the input</p>

<pre>int
foo ()
{
  puts(&quot;Hi&quot;);
}
/* The procedure bar is even less interesting.  */
char *
bar ()
{
  puts(&quot;Hello&quot;);
}
</pre>
<p><b>indent -bap produces</b></p>

<pre>int
foo ()
{
  puts (&quot;Hi&quot;);
}
/* The procedure bar is even less interesting.  */
char *
bar ()
{
  puts (&quot;Hello&quot;);
}
</pre>
<p>and <b>indent -nbap</b> produces</p>

<pre>int
foo ()
{
  puts (&quot;Hi&quot;);
}
/* The procedure bar is even less interesting.  */
char *
bar ()
{
  puts (&quot;Hello&quot;);
}
</pre>
<p>No blank line will be added after the procedure <b>foo</b>.</p>
 <h2>COMMENTS</h2>
<p><b>indent formats both C and C++ comments. C comments are begun with</b> ‘/*’, terminated with ‘*/’ and may contain newline characters. C++ comments begin with the delimiter ‘//’ and end at the newline.</p>
<p><b>indent handles comments differently depending upon their context.</b> <b>indent attempts to distinguish between comments which follow</b> statements, comments which follow declarations, comments following preprocessor directives, and comments which are not preceded by code of any sort, i.e., they begin the text of the line (although not necessarily in column 1).</p>
<p><b>indent further distinguishes between comments found outside of</b> procedures and aggregates, and those found within them. In particular, comments beginning a line found within a procedure will be indented to the column at which code is currently indented. The exception to this is a comment beginning in the leftmost column; such a comment is output at that column.</p>
<p><b>indent attempts to leave <i>boxed comments</i> unmodified. The</b> general idea of such a comment is that it is enclosed in a rectangle or ‘‘box’’ of stars or dashes to visually set it apart. More precisely, boxed comments are defined as those in which the initial ‘/*’ is followed immediately by the character ‘*’, ‘=’, ‘_’, or ‘-’, or those in which the beginning comment delimiter (‘/*’) is on a line by itself, and the following line begins with a ‘*’ in the same column as the star of the opening delimiter.</p>
<p>Examples of boxed comments are:</p>

<pre>/**********************
 * Comment in a box!! *
 **********************/
       /*
        * A different kind of scent,
        * for a different kind of comment.
        */
</pre>
<p><b>indent attempts to leave boxed comments exactly as they are found</b> in the source file. Thus the indentation of the comment is unchanged, and its length is not checked in any way. The only alteration made is that an embedded tab character may be converted into the appropriate number of spaces.</p>
<p>If the ‘-bbb’ option is specified, all such boxed comments will be preceded by a blank line, unless such a comment is preceded by code.</p>
<p>Comments which are not boxed comments may be formatted, which means that the line is broken to fit within a right margin and left-filled with whitespace. Single newlines are equivalent to a space, but blank lines (two or more newlines in a row) are taken to mean a paragraph break. Formatting of comments which begin after the first column is enabled with the ‘-fca’ option. To format those beginning in column one, specify ‘-fc1’. Such formatting is disabled by default.</p>
<p>The right margin for formatting defaults to 78, but may be changed with the ‘-lc’ option. If the margin specified does not allow the comment to be printed, the margin will be automatically extended for the duration of that comment. The margin is not respected if the comment is not being formatted.</p>
<p>If the ‘-fnc’ option is specified, all comments with ‘/*’ embedded will have that character sequence replaced by a space followed by the character ‘*’ thus eliminating nesting.</p>
<p>If the comment begins a line (i.e., there is no program text to its left), it will be indented to the column it was found in unless the comment is within a block of code. In that case, such a comment will be aligned with the indented code of that block (unless the comment began in the first column). This alignment may be affected by the ‘-d’ option, which specifies an amount by which such comments are moved to the <i>left</i>, or unindented. For example, ‘-d2’ places comments two spaces to the left of code. By default, comments are aligned with code, unless they begin in the first column, in which case they are left there by default --- to get them aligned with the code, specify ‘-fc1’.</p>
<p>Comments to the right of code will appear by default in column 33. This may be changed with one of three options. ‘-c’ will specify the column for comments following code, ‘-cd’ specifies the column for comments following declarations, and ‘-cp’ specifies the column for comments following preprocessor directives <b>#else</b> and <b>#endif</b>. ‘-dj’ together with ‘-cd0’ can be used to suppress alignment of comments to the right of declarations, causing the comment to follow one tabstop from the end of the declaration. Normally ‘-cd0’ causes ‘-c’ to become effective.</p>
<p>If the code to the left of the comment exceeds the beginning column, the comment column will be extended to the next tabstop column past the end of the code, unless the ‘-ntac’ option is specified. In the case of preprocessor directives,comments are extended to to one space past the end of the directive. This extension lasts only for the output of that particular comment.</p>
<p>The ‘-cdb’ option places the comment delimiters on blank lines. Thus, a single line comment like <b>/* Loving hug */</b> can be transformed into:</p>

<pre>/*
   Loving hug
 */
</pre>
<p>Stars can be placed at the beginning of multi-line comments with the ‘-sc’ option. Thus, the single-line comment above can be transformed (with ‘-cdb -sc’) into:</p>

<pre>/*
 * Loving hug
 */
</pre>
 <h2>STATEMENTS</h2>
<p>The ‘-br’ or ‘-bl’ option specifies how to format braces.</p>
<p>The ‘-br’ option formats statement braces like this:</p>

<pre>if (x &gt; 0) {
  x--;
}
</pre>
<p>The ‘-bl’ option formats them like this:</p>

<pre>if (x &gt; 0)
  {
    x--;
  }
</pre>
<p>If you use the ‘-bl’ option, you may also want to specify the ‘-bli’ option. This option specifies the number of spaces by which braces are indented. ‘-bli2’, the default, gives the result shown above. ‘-bli0’ results in the following:</p>

<pre>if (x &gt; 0)
{
  x--;
}
</pre>
<p>If you are using the ‘-br’ option, you probably want to also use the ‘-ce’ option. This causes the <b>else</b> in an if-then-else construct to cuddle up to the immediately preceding ‘}’. For example, with ‘-br -ce’ you get the following:</p>

<pre>if (x &gt; 0) {
  x--;
} else {
  fprintf (stderr, &quot;...something wrong?\n&quot;);
}
</pre>
<p>With ‘-br -nce’ that code would appear as</p>

<pre>if (x &gt; 0) {
  x--;
}
else {
  fprintf (stderr, &quot;...something wrong?\n&quot;);
}
</pre>
<p>An exception to the behavior occurs when there is a comment between the right brace and the subsequent else statement. While the ‘-br’ option will cause a left brace to jump over the comment, the else does not jump over the comment to cuddle because it has a strong likelihood of changing the meaning of the comment.</p>
<p>The ‘-cdw’ option causes the <b>while</b> in a do-while loop to cuddle up to the immediately preceding ‘}’. For example, with ‘-cdw’ you get the following:</p>

<pre>do {
  x--;
} while (x);
</pre>
<p>With ‘-ncdw’ that code would appear as</p>

<pre>do {
  x--;
}
while (x);
</pre>
<p>The ‘-slc’ option allows for an unbraced conditional and its inner statement to appear on the same line. For example:</p>

<pre>if (x) x--;
else x++;
</pre>
<p>Without ‘-slc’ that code would appear as</p>

<pre>if (x)
  x--;
else
  x++;
</pre>
<p>The ‘-cli’ option specifies the number of spaces that case labels should be indented to the right of the containing <b>switch</b> statement.</p>
<p>The default gives code like:</p>

<pre>switch (i)
  {
  case 0:
    break;
  case 1:
    {
      ++i;
    }
  default:
    break;
  }
</pre>
<p>Using the ‘-cli2’ that would become:</p>

<pre>switch (i)
  {
    case 0:
      break;
    case 1:
      {
        ++i;
      }
    default:
      break;
  }
</pre>
<p>The indentation of the braces below a case statement can be controlled with the ‘-cbi<i>n</i>’ option. For example, using ‘-cli2 -cbi0’ results in:</p>

<pre>switch (i)
  {
    case 0:
      break;
    case 1:
    {
      ++i;
    }
    default:
      break;
  }
</pre>
<p>If a semicolon is on the same line as a <b>for</b> or <b>while</b> statement, the ‘-ss’ option will cause a space to be placed before the semicolon. This emphasizes the semicolon, making it clear that the body of the <b>for</b> or <b>while</b> statement is an empty statement. ‘-nss’ disables this feature.</p>
<p>The ‘-pcs’ option causes a space to be placed between the name of the procedure being called and the ‘(’ (for example, <b>puts (&quot;Hi&quot;);</b>. The ‘-npcs’ option would give <b>puts(&quot;Hi&quot;);</b>).</p>

<p>If the ‘-cs’ option is specified, <b>indent</b> puts a space between a cast operator and the object to be cast. The ‘-ncs’ ensures that there is no space between the cast operator and the object. Remember that <b>indent</b> only knows about the standard C data types and so cannot recognise user-defined types in casts. Thus <b>(mytype)thing</b> is not treated as a cast.</p>
<p>The ‘-bs’ option ensures that there is a space between the keyword <b>sizeof</b> and its argument. In some versions, this is known as the ‘Bill_Shannon’ option.</p>
<p>The ‘-saf’ option forces a space between a <b>for</b> and the following parenthesis. This is the default.</p>
<p>The ‘-sai’ option forces a space between a <b>if</b> and the following parenthesis. This is the default.</p>
<p>The ‘-saw’ option forces a space between a <b>while</b> and the following parenthesis. This is the default.</p>
<p>The ‘-prs’ option causes all parentheses to be separated with a space from whatever is between them. For example, using ‘-prs’ results in code like:</p>

<pre>  while ( ( e_code - s_code ) &lt; ( dec_ind - 1 ) )
    {
      set_buf_break ( bb_dec_ind );
      *e_code++ = ’ ’;
    }
</pre>
 <h2>DECLARATIONS</h2>
<p>By default <b>indent</b> will line up identifiers, in the column specified by the ‘-di’ option. For example, ‘-di16’ makes things look like:</p>

<pre>int             foo;
char           *bar;
</pre>
<p>Using a small value (such as one or two) for the ‘-di’ option can be used to cause the identifiers to be placed in the first available position; for example:</p>

<pre>int foo;
char *bar;
</pre>
<p>The value given to the ‘-di’ option will still affect variables which are put on separate lines from their types, for example ‘-di2’ will lead to:</p>

<pre>int
  foo;
</pre>
<p>If the ‘-bc’ option is specified, a newline is forced after each comma in a declaration. For example,</p>

<pre>int a,
  b,
  c;
</pre>
<p>With the ‘-nbc’ option this would look like</p>

<pre>int a, b, c;
</pre>
<p>The ‘-bfda’ option causes a newline to be forced after the comma separating the arguments of a function declaration. The arguments will appear at one indention level deeper than the function declaration. This is particularly helpful for functions with long argument lists. The option ‘-bfde’ causes a newline to be forced before the closing bracket of the function declaration. For both options the ’n’ setting is the default: -nbfda and -nbfde.</p>

<p>For example,</p>

<pre>void foo (int arg1, char arg2, int *arg3, long arg4, char arg5);
</pre><p>With the ‘-bfda’ option this would look like</p>
<pre>void foo (
    int arg1,
    char arg2,
    int *arg3,
    long arg4,
    char arg5);
</pre>
<p>With, in addition, the ‘-bfde’ option this would look like</p>

<pre>void foo (
    int arg1,
    char arg2,
    int *arg3,
    long arg4,
    char arg5
    );
</pre>
<p>The ‘-psl’ option causes the type of a procedure being defined to be placed on the line before the name of the procedure. This style is required for the <b>etags</b> program to work correctly, as well as some of the <b>c-mode</b> functions of Emacs.</p>
<p>You must use the ‘-T’ option to tell <b>indent</b> the name of all the typenames in your program that are defined by <b>typedef</b>. ‘-T’ can be specified more than once, and all names specified are used. For example, if your program contains</p>

<pre>typedef unsigned long CODE_ADDR;
typedef enum {red, blue, green} COLOR;
</pre>
<p>you would use the options ‘-T CODE_ADDR -T COLOR’.</p>

<p>The ‘-brs’ or ‘-bls’ option specifies how to format braces in struct declarations. The ‘-brs’ option formats braces like this:</p>

<pre>struct foo {
  int x;
};
</pre>
<p>The ‘-bls’ option formats them like this:</p>

<pre>struct foo
{
  int x;
};
</pre>

<p>Similarly to the structure brace ‘-brs’ and ‘-bls’ options, <br/> the function brace options ‘-brf’ or ‘-blf’ specify how to format the braces in function definitions. The ‘-brf’ option formats braces like this:</p>

<pre>int one(void) {
  return 1;
};
</pre>
<p>The ‘-blf’ option formats them like this:</p>

<pre>int one(void)
{
  return 1;
};
</pre>

<p>The ‘-sar’ option affects how <b>indent</b> will render initializer lists. Without ‘-sar’ they are formatted like this:</p>

<pre>int a[] = {1, 2, 3, 4};
struct s {
  const char *name;
  int x;
} a[] = {
  {&quot;name&quot;, 0},
  {&quot;a&quot;, 1}
};
</pre>
<p>With ‘-sar’ they are formatted like this, with spaces inside the braces:</p>

<pre>int a[] = { 1, 2, 3, 4 };
struct s {
  const char *name;
  int x;
} a[] = {
  { &quot;name&quot;, 0 },
  { &quot;a&quot;, 1 }
};
</pre>
 <h2>INDENTATION</h2>
<p>The most basic, and most controversial issues with regard to code formatting is precisely how indentation should be acoomplished. Fortunately, <b>indent</b> supports several different styles of identation. The default is to use tabs for indentation, which is specified by the ‘-ut’ option. Assuming the default tab size of 8, the code would look like this:</p>

<pre>int a(int b)
{
        return b;
|------|
 1 tab
}
</pre>
<p>For those that prefer spaces to tabs, ‘indent’ provides the ‘-nut’ option. The same code would look like this:</p>

<pre>int a(int b)
{
        return b;
|------|
8 spaces
}
</pre>
<p>Another issue in the formatting of code is how far each line should be indented from the left margin. When the beginning of a statement such as <b>if</b> or <b>for</b> is encountered, the indentation level is increased by the value specified by the ‘-i’ option. For example, use ‘-i8’ to specify an eight character indentation for each level. When a statement is broken across two lines, the second line is indented by a number of additional spaces specified by the ‘-ci’ option. ‘-ci’ defaults to 0. However, if the ‘-lp’ option is specified, and a line has a left parenthesis which is not closed on that line, then continuation lines will be lined up to start at the character position just after the left parenthesis. This processing also applies to ‘[’ and applies to ‘{’ when it occurs in initialization lists. For example, a piece of continued code might look like this with ‘-nlp -ci3’ in effect:</p>

<pre>  p1 = first_procedure (second_procedure (p2, p3),
     third_procedure (p4, p5));
</pre>
<p>With ‘-lp’ in effect the code looks somewhat clearer:</p>

<pre>  p1 = first_procedure (second_procedure (p2, p3),
                        third_procedure (p4, p5));
</pre>
<p>When a statement is broken in between two or more paren pairs (...), each extra pair causes the indentation level extra indentation:</p>

<pre>if ((((i &lt; 2 &amp;&amp;
        k &gt; 0) || p == 0) &amp;&amp;
    q == 1) ||
  n = 0)
</pre>
<p>The option ‘-ip<i>N</i>’ can be used to set the extra offset per paren. For instance, ‘-ip0’ would format the above as:</p>

<pre>if ((((i &lt; 2 &amp;&amp;
  k &gt; 0) || p == 0) &amp;&amp;
  q == 1) ||
  n = 0)
</pre>
<p><b>indent assumes that tabs are placed at regular intervals of both</b> input and output character streams. These intervals are by default 8 columns wide, but (as of version 1.2) may be changed by the ‘-ts’ option. Tabs are treated as the equivalent number of spaces.</p>
<p>By default, <b>indent</b> will use tabs to indent as far as possible, and then pad with spaces until the desired position is reached. However, with the ‘-as’ option, spaces will be used for alignment beyond the current indentation level. By default, assuming ‘-lp’ is enabled, the code would be indented like so (‘t’ represents tabs, ‘s’ represents spaces):</p>

<pre>unsigned long really_long_proc_name(unsigned long x, unsigned long y,
                                    int a)
|------||-------||------||-------|__
   t        t       t       t     ss
{
        p1 = first_procedure (second_procedure (p2, p3),
                              third_procedure (p4, p5));
|------||------||------|_____
   t       t       t    sssss
}
</pre>
<p>This is fine, if you assume that whoever is reading the code will honor your assumption of 8-space tabs. If the reader was using 4-space tabs, it would look like this:</p>

<pre>unsigned long really_long_proc_name(unsigned long x, unsigned long y,
                      int a)
|---||---||---||---|__
  t    t    t    t  ss
{
        p1 = first_procedure (second_procedure (p2, p3),
                     third_procedure (p4, p5));
|---||---||---|______
  t    t    t  ssssss
}
</pre>
<p>The ‘-as’ option fixes this so that the code will appear consistent regardless of what tab size the user users to read the code. This looks like:</p>

<pre>unsigned long really_long_proc_name(unsigned long x, unsigned long y,
                                    int a)
____________________________________
ssssssssssssssssssssssssssssssssssss
{
        p1 = first_procedure (second_procedure (p2, p3),
                              third_procedure (p4, p5));
|------|______________________
   t    ssssssssssssssssssssss
}
</pre>
<p>The indentation of type declarations in old-style function definitions is controlled by the ‘-ip’ parameter. This is a numeric parameter specifying how many spaces to indent type declarations. For example, the default ‘-ip5’ makes definitions look like this:</p>

<pre>char *
create_world (x, y, scale)
     int x;
     int y;
     float scale;
{
  . . .
}
</pre>
<p>For compatibility with other versions of indent, the option ‘-nip’ is provided, which is equivalent to ‘-ip0’.</p>
<p>ANSI C allows white space to be placed on preprocessor command lines between the character ‘#’ and the command name. By default, <b>indent removes this space, but specifying the ‘-lps’ option</b> directs <b>indent</b> to leave this space unmodified. The option ‘-ppi’ overrides ‘-nlps’ and ‘-lps’.</p>
<p>This option can be used to request that preprocessor conditional statements can be indented by to given number of spaces, for example with the option ‘-ppi 3’</p>

<pre>#if X
#if Y
#define Z 1
#else
#define Z 0
#endif
#endif
</pre><p>becomes
</p><pre>#if X
#   if Y
#      define Z 1
#   else
#      define Z 0
#   endif
#endif
</pre>
<p>This option sets the offset at which a label (except case labels) will be positioned. If it is set to zero or a positive number, this indicates how far from the left margin to indent a label. If it is set to a negative number, this indicates how far back from the current indent level to place the label. The default setting is -2 which matches the behaviour of earlier versions of indent. Note that this parameter does not affect the placing of case labels; see the ‘-cli’ parameter for that. For example with the option ‘-il 1’</p>

<pre>group
function()
{
    if (do_stuff1() == ERROR)
        goto cleanup1;
    if (do_stuff2() == ERROR)
        goto cleanup2;
    return SUCCESS;
  cleanup2:
    do_cleanup2();
  cleanup1:
    do_cleanup1();
    return ERROR;
}
</pre><p>becomes
</p><pre>group
function()
{
    if (do_stuff1() == ERROR)
        goto cleanup1;
    if (do_stuff2() == ERROR)
        goto cleanup2;
    return SUCCESS;
 cleanup2:
    do_cleanup2();
 cleanup1:
    do_cleanup1();
    return ERROR;
}
</pre>
 <h2>BREAKING LONG LINES</h2>
<p>With the option ‘-l<i>n</i>’, or ‘--line-length<i>n</i>’, it is possible to specify the maximum length of a line of C code, not including possible comments that follow it.</p>
<p>When lines become longer than the specified line length, GNU <b>indent</b> tries to break the line at a logical place. This is new as of version 2.1 however and not very intelligent or flexible yet.</p>
<p>Currently there are three options that allow one to interfere with the algorithm that determines where to break a line.</p>
<p>The ‘-bbo’ option causes GNU <b>indent</b> to prefer to break long lines before the boolean operators <b>&amp;&amp;</b> and <b>||</b>. The ‘-nbbo’ option causes GNU <b>indent</b> not have that preference. For example, the default option ‘-bbo’ (together with ‘--line-length60’ and ‘--ignore-newlines’) makes code look like this:</p>

<pre>  if (mask
      &amp;&amp; ((mask[0] == ’\0’)
          || (mask[1] == ’\0’
              &amp;&amp; ((mask[0] == ’0’) || (mask[0] == ’*’)))))
</pre>
<p>Using the option ‘-nbbo’ will make it look like this:</p>

<pre>  if (mask &amp;&amp;
      ((mask[0] == ’\0’) ||
       (mask[1] == ’\0’ &amp;&amp;
        ((mask[0] == ’0’) || (mask[0] == ’*’)))))
</pre>
<p>The default ‘-hnl’, however, honours newlines in the input file by giving them the highest possible priority to break lines at. For example, when the input file looks like this:</p>

<pre>  if (mask
      &amp;&amp; ((mask[0] == ’\0’)
      || (mask[1] == ’\0’ &amp;&amp; ((mask[0] == ’0’) || (mask[0] == ’*’)))))
</pre>
<p>then using the option ‘-hnl’, or ‘--honour-newlines’, together with the previously mentioned ‘-nbbo’ and ‘--line-length60’, will cause the output not to be what is given in the last example but instead will prefer to break at the positions where the code was broken in the input file:</p>

<pre>  if (mask
      &amp;&amp; ((mask[0] == ’\0’)
          || (mask[1] == ’\0’ &amp;&amp;
              ((mask[0] == ’0’) || (mask[0] == ’*’)))))
</pre>
<p>The idea behind this option is that lines which are too long, but are already broken up, will not be touched by GNU <b>indent</b>. Really messy code should be run through <b>indent</b> at least once using the ‘--ignore-newlines’ option though.</p>
<p>The ‘-gts’ option affects how the gettext standard macros <b>_()</b> and <b>N_()</b> are treated. The default behavior (or the use of ‘-ngts’) causes indent to treat them as it does other functions, so that a long string is broken like the following example.</p>

<pre>  if (mask)
    {
      warning (_
               (&quot;This is a long string that stays together.&quot;));
    }
</pre>
<p>With the ‘-gts’ option, the underscore is treated as a part of the string, keeping it tied to the string, and respecting the fact that gettext is unobtrusively providing a localized string. This only works if <b>_(&quot;</b> is together as a unit at the beginning of the string and <b>&quot;)</b> is together as a unit at the end.</p>

<pre>  if (mask)
    {
      warning 
        (_(&quot;This is a long string that stays together.&quot;));
    }
</pre>
 <h2>DISABLING FORMATTING</h2>
<p>Formatting of C code may be disabled for portions of a program by embedding special <i>control comments</i> in the program. To turn off formatting for a section of a program, place the disabling control comment <b>/* *INDENT-OFF* */</b> on a line by itself just before that section. Program text scanned after this control comment is output precisely as input with no modifications until the corresponding enabling comment is scanned on a line by itself. The enabling control comment is <b>/* *INDENT-ON* */</b>, and any text following the comment on the line is also output unformatted. Formatting begins again with the input line following the enabling control comment.</p>
<p>More precisely, <b>indent</b> does not attempt to verify the closing delimiter (<b>*/</b>) for these C comments, and any whitespace on the line is totally transparent.</p>
<p>These control comments also function in their C++ formats, namely <b>// *INDENT-OFF* and <b>// *INDENT-ON*</b>.</b></p>
<p>It should be noted that the internal state of <b>indent</b> remains unchanged over the course of the unformatted section. Thus, for example, turning off formatting in the middle of a function and continuing it after the end of the function may lead to bizarre results. It is therefore wise to be somewhat modular in selecting code to be left unformatted.</p>
<p>As a historical note, some earlier versions of <b>indent</b> produced error messages beginning with <b>*INDENT**</b>. These versions of <b>indent were written to ignore any input text lines which began</b> with such error messages. I have removed this incestuous feature from GNU <b>indent</b>.</p>
 <h2>MISCELLANEOUS OPTIONS</h2>
<p>To find out what version of <b>indent</b> you have, use the command <b>indent -version. This will report the version number of</b> <b>indent, without doing any of the normal processing.</b></p>
<p>The ‘-v’ option can be used to turn on verbose mode. When in verbose mode, <b>indent</b> reports when it splits one line of input into two more more lines of output, and gives some size statistics at completion.</p>
<p>The ‘-pmt’ option causes <b>indent</b> to preserve the access and modification times on the output files. Using this option has the advantage that running indent on all source and header files in a project won’t cause <b>make</b> to rebuild all targets. This option is only available on Operating Systems that have the POSIX <b><a href="/docs/linux/man/2-utime/">utime</a>(2)</b> function.</p>
 <h2>BUGS</h2>
<p>Please report any bugs to bug-indent@gnu.org.</p>
<p>When <b>indent</b> is run twice on a file, with the same profile, it should <i>never</i> change that file the second time. With the current design of <b>indent</b>, this can not be guaranteed, and it has not been extensively tested.</p>
<p><b>indent does not understand C. In some cases this leads to</b> the inability to join lines. The result is that running a file through <b>indent</b> is <i>irreversible</i>, even if the used input file was the result of running <b>indent</b> with a given profile (‘.indent.pro’).</p>
<p>While an attempt was made to get <b>indent</b> working for C++, it will not do a good job on any C++ source except the very simplest.</p>
<p><b>indent does not look at the given ‘--line-length’ option</b> when writing comments to the output file. This results often in comments being put far to the right. In order to prohibit <b>indent</b> from joining a broken line that has a comment at the end, make sure that the comments start on the first line of the break.</p>
<p><b>indent does not count lines and comments (see the ‘-v’</b> option) when <b>indent</b> is turned off with <b>/* *INDENT-OFF* */.</b></p>
<p>Comments of the form <b>/*UPPERCASE*/</b> are not treated as comment but as an identifier, causing them to be joined with the next line. This renders comments of this type useless, unless they are embedded in the code to begin with.</p>
 <h2>COPYRIGHT</h2>
<p>The following copyright notice applies to the <b>indent</b> program. The copyright and copying permissions for this manual appear near the beginning of ‘indent.texinfo’ and ‘indent.info’, and near the end of ‘indent.1’.</p>

<pre>Copyright (c) 2015 Tim Hentenaar.
Copyright (c) 2001 David Ingamells.
Copyright (c) 1999 Carlo Wood.
Copyright (c) 1995, 1996 Joseph Arceneaux.
Copyright (c) 1989, 1992, 1993, 1994, 1995, 1996, 2014 Free Software Foundation
Copyright (c) 1985 Sun Microsystems, Inc.
Copyright (c) 1980 The Regents of the University of California.
Copyright (c) 1976 Board of Trustees of the University of Illinois.
All rights reserved.
Redistribution and use in source and binary forms are permitted
provided that the above copyright notice and this paragraph are
duplicated in all such forms and that any documentation,
advertising materials, and other materials related to such
distribution and use acknowledge that the software was developed
by the University of California, Berkeley, the University of Illinois,
Urbana, and Sun Microsystems, Inc.  The name of either University
or Sun Microsystems may not be used to endorse or promote products
derived from this software without specific prior written permission.
THIS SOFTWARE IS PROVIDED ‘‘AS IS’’ AND WITHOUT ANY EXPRESS OR
IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED
WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR
PURPOSE.</pre>
 <h2>Options’ Cross Key</h2>
<p>Here is a list of options alphabetized by long option, to help you find the corresponding short option.</p>

<pre>--align-with-spaces                             -as
--blank-lines-after-commas                      -bc             
--blank-lines-after-declarations                -bad            
--blank-lines-after-procedures                  -bap            
--blank-lines-before-block-comments             -bbb            
--braces-after-if-line                          -bl             
--braces-after-func-def-line                    -blf
--brace-indent                                  -bli
--braces-after-struct-decl-line                 -bls
--braces-on-if-line                             -br             
--braces-on-func-def-line                       -brf
--braces-on-struct-decl-line                    -brs
--break-after-boolean-operator                  -nbbo
--break-before-boolean-operator                 -bbo
--break-function-decl-args                      -bfda
--break-function-decl-args-end                  -bfde
--case-indentation                              -cli<i>n</i>     
--case-brace-indentation                        -cbi<i>n</i>
--comment-delimiters-on-blank-lines             -cdb            
--comment-indentation                           -c<i>n</i>       
--continuation-indentation                      -ci<i>n</i>      
--continue-at-parentheses                       -lp             
--cuddle-do-while                               -cdw
--cuddle-else                                   -ce             
--declaration-comment-column                    -cd<i>n</i>      
--declaration-indentation                       -di<i>n</i>      
--dont-break-function-decl-args                 -nbfda
--dont-break-function-decl-args-end             -nbfde
--dont-break-procedure-type                     -npsl           
--dont-cuddle-do-while                          -ncdw
--dont-cuddle-else                              -nce            
--dont-format-comments                          -nfca           
--dont-format-first-column-comments             -nfc1           
--dont-line-up-parentheses                      -nlp            
--dont-left-justify-declarations                -ndj  
--dont-space-special-semicolon                  -nss
--dont-star-comments                            -nsc            
--dont-tab-align-comments                       -ntac
--else-endif-column                             -cp<i>n</i>
--format-all-comments                           -fca            
--format-first-column-comments                  -fc1            
--gnu-style                                     -gnu            
--honour-newlines                               -hnl
--ignore-newlines                               -nhnl
--ignore-profile                                -npro           
--indent-label                                  -il<i>n</i>       
--indent-level                                  -i<i>n</i>       
--k-and-r-style                                 -kr             
--leave-optional-blank-lines                    -nsob           
--leave-preprocessor-space                      -lps
--left-justify-declarations                     -dj 
--line-comments-indentation                     -d<i>n</i>       
--line-length                                   -l<i>n</i>       
--linux-style                                   -linux             
--no-blank-lines-after-commas                   -nbc            
--no-blank-lines-after-declarations             -nbad           
--no-blank-lines-after-procedures               -nbap           
--no-blank-lines-before-block-comments          -nbbb           
--no-comment-delimiters-on-blank-lines          -ncdb           
--no-space-after-casts                          -ncs            
--no-parameter-indentation                      -nip            
--no-space-after-for				-nsaf
--no-space-after-function-call-names            -npcs           
--no-space-after-if				-nsai
--no-space-after-parentheses                    -nprs
--no-space-after-while				-nsaw
--no-tabs                                       -nut
--no-verbosity                                  -nv             
--original                                      -orig
--parameter-indentation                         -ip<i>n</i>      
--paren-indentation                             -pi<i>n</i>
--preserve-mtime				-pmt
--preprocessor-indentation                      -ppi<i>n</i>
--procnames-start-lines                         -psl            
--remove-preprocessor-space                     -nlps
--single-line-conditionals                      -slc
--space-after-cast                              -cs             
--space-after-for				-saf
--space-after-if				-sai
--space-after-parentheses                       -prs
--space-after-procedure-calls                   -pcs            
--space-after-while				-saw
--space-special-semicolon                       -ss             
--spaces-around-initializers                    -sar
--standard-output                               -st             
--start-left-side-of-comments                   -sc             
--struct-brace-indentation                      -sbi<i>n</i>
--swallow-optional-blank-lines                  -sob            
--tab-size                                      -ts<i>n</i>      
--use-tabs                                      -ut
--verbose                                       -v              
</pre>
 <h2>RETURN VALUE</h2>
<ul> <li>0 means no errors or warnings were found during a successful invocation of the program.</li> <li>2 is returned if errors occur during formatting which do not prevent completion of the formatting, but which appear to be manifested by incorrect code (i.e. code which wouldn't compile).</li> <li>3 is returned if formatting of a file is halted because of an error with the file which prevents completion of formatting. If more than one input file was specified, indent continues to the next file.</li> <li>4 is returned if a serious internal problem occurs and the entire indent process is terminated, even if all specified files have not been processed.</li> <li>64 is returned if an invocation problem (like an incorrect option) prevents any formatting to occur.</li>
</ul> <h2>FILES</h2>
<pre><i>$HOME/.indent.pro</i>	holds default options for indent.</pre> <h2>AUTHORS</h2>
<p>Tim Hentenaar <br/> Carlo Wood <br/> Joseph Arceneaux <br/> Jim Kingdon <br/> David Ingamells</p> <h2>HISTORY</h2>
<p>Derived from the UCB program &quot;indent&quot;.</p> <h2>COPYING</h2>
<p>Copyright (C) 1989, 1992, 1993, 1994, 1995, 1996, 2014, 2015 Free Software Foundation, Inc. Copyright (C) 1995, 1996 Joseph Arceneaux. Copyright (C) 1999 Carlo Wood. Copyright (C) 2001 David Ingamells. Copyright (C) 2013 Łukasz Stelmach. Copyright (C) 2015 Tim Hentenaar.</p>
<p>Permission is granted to make and distribute verbatim copies of this manual provided the copyright notice and this permission notice are preserved on all copies.</p>
