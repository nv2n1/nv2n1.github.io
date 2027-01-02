---
title: "rgbasm(1)"
name: "rgbasm"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rgbasm/"
description: "rgbasm – Game Boy assembler"
---

<p><code>rgbasm</code> – Game Boy assembler</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rgbasm</code></td> <td>[<code>-EhVvw</code>] [<code>-B</code> <var>param</var>] [<code>-b</code> <var>chars</var>] [<code>--color</code> <var>when</var>] [<code>-D</code> <var>name</var>[=<var>value</var>]] [<code>-g</code> <var>chars</var>] [<code>-I</code> <var>path</var>] [<code>-M</code> <var>depend_file</var>] [<code>-MG</code>] [<code>-MC</code>] [<code>-MP</code>] [<code>-MT</code> <var>target_file</var>] [<code>-MQ</code> <var>target_file</var>] [<code>-o</code> <var>out_file</var>] [<code>-P</code> <var>include_file</var>] [<code>-p</code> <var>pad_value</var>] [<code>-Q</code> <var>fix_precision</var>] [<code>-r</code> <var>recursion_depth</var>] [<code>-s</code> <var>features</var>:<var>state_file</var>] [<code>-W</code> <var>warning</var>] [<code>-X</code> <var>max_errors</var>] <var>asmfile</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>rgbasm</code> program creates an RGB object file from an assembly source file. The object file format is documented in rgbds(5).</p> <h2>ARGUMENTS</h2>
<p><code>rgbasm</code> accepts the usual short and long options, such as <code>-V</code> and <code>--version</code>. Options later in the command line override those set earlier, except for when duplicate options are considered an error. Options can be abbreviated as long as the abbreviation is unambiguous: <code>--verb</code> is <code>--verbose</code>, but <code>--ver</code> is invalid because it could also be <code>--version</code>.</p>
<p>Unless otherwise noted, passing ‘<code>-</code>’ (a single dash) as a file name makes <code>rgbasm</code> use standard input (for input files) or standard output (for output files). To suppress this behavior, and open a file in the current directory actually called ‘<code>-</code>’, pass ‘<code>./-</code>’ instead. Using standard input or output for more than one file in a single command may produce unexpected results.</p>
<p><code>rgbasm</code> accepts decimal, hexadecimal, octal, and binary for numeric option arguments. Decimal numbers are written as usual; hexadecimal numbers must be prefixed with either ‘<code>$</code>’ or ‘<code>0x</code>’; octal numbers must be prefixed with either ‘<code>&amp;</code>’ or ‘<code>0o</code>’; and binary numbers must be prefixed with either ‘<code>%</code>’ or ‘<code>0b</code>’. (The prefixes ‘<code>$</code>’ and ‘<code>&amp;</code>’ will likely need escaping or quoting to avoid being interpreted by the shell.) Leading zeros (after the base prefix, if any) are accepted, and letters are not case-sensitive. For example, all of these are equivalent: ‘<code>42</code>’, ‘<code>042</code>’, ‘<code>0x2A</code>’, ‘<code>0X2A</code>’, ‘<code>0x2a</code>’, ‘<code>&amp;52</code>’, ‘<code>0o52</code>’, ‘<code>0O052</code>’, ‘<code>0b00101010</code>’, ‘<code>0B101010</code>’.</p>
<p>The following options are accepted:</p>
<dl> 
<dt><code>-B</code> <var>param</var>, <code>--backtrace</code> <var>param</var></dt> 
<dd>Configures how location backtraces are printed if warnings or errors occur. This flag may be specified multiple times with different parameters that combine meaningfully. If <var>param</var> is a positive number, it specifies the maximum backtrace depth, abbreviating deeper ones. Other valid parameter values are the following: <dl> 
<dt><code>0</code></dt> 
<dd>Do not limit the maximum backtrace depth; this is the default.</dd> 
<dt><code>all</code></dt> 
<dd>Force all locations to be printed, even &quot;quiet&quot; ones (see “Excluding locations from backtraces” in rgbasm(5) for details).</dd> 
<dt><code>no-all</code></dt> 
<dd>Do not print &quot;quieted&quot; locations in backtraces; this is the default.</dd> 
<dt><code>collapse</code></dt> 
<dd>Print all locations on one line.</dd> 
<dt><code>no-collapse</code></dt> 
<dd>Print one location per line; this is the default.</dd> </dl> </dd> 
<dt><code>-b</code> <var>chars</var>, <code>--binary-digits</code> <var>chars</var></dt> 
<dd>Allow two characters to be used for binary constants in addition to the default ‘0’ and ‘1’. Valid characters are numbers other than ‘0’ and ‘1’, letters, ‘.’, ‘#’, or ‘@’.</dd> 
<dt><code>--color</code> <var>when</var></dt> 
<dd>Specify when to highlight warning and error messages with color: ‘<code>always</code>’, ‘<code>never</code>’, or ‘<code>auto</code>’. ‘<code>auto</code>’ determines whether to use colors based on the ‘<code><a href="https://no-color.org/">NO_COLOR</a></code>’ or ‘<code><a href="https://force-color.org/">FORCE_COLOR</a></code>’ environment variables, or whether the output is to a TTY.</dd> 
<dt><code>-D</code> <var>name</var>[=<var>value</var>], <code>--define</code> <var>name</var>[=<var>value</var>]</dt> 
<dd>Add a string symbol to the compiled source code. This is equivalent to ‘<code><var>name</var> <code>EQUS</code> &quot;<var>value</var>&quot;</code>’ in code, or ‘<code><var>name</var> <code>EQUS</code> &quot;1&quot;</code>’ if <var>value</var> is not specified.</dd> 
<dt><code>-E</code>, <code>--export-all</code></dt> 
<dd>Export all labels, including unreferenced and local labels.</dd> 
<dt><code>-g</code> <var>chars</var>, <code>--gfx-chars</code> <var>chars</var></dt> 
<dd>Allow four characters to be used for graphics constants in addition to the default ‘0’, ‘1’, ‘2’, and ‘3’. Valid characters are numbers other than ‘0’ to ‘3’, letters, ‘.’, ‘#’, or ‘@’. The defaults are 0123.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Print help text for the program and exit. (Help text wraps to the value of the <code>COLUMNS</code> environment variable if that is defined as nonzero; or else to the console window width if output is to a TTY.)</dd> 
<dt><code>-I</code> <var>path</var>, <code>--include</code> <var>path</var></dt> 
<dd>Add a new “include path”; <var>path</var> must point to a directory. When any <code>INCLUDE</code> (including the implicit one from <code>-P</code>), <code>INCBIN</code>, or <code>READFILE</code> is attempted, <code>rgbasm</code> first looks up the provided path from its working directory; if this fails, it tries again from each of the “include path” directories, in the order they were provided.</dd> 
<dt><code>-M</code> <var>depend_file</var>, <code>--dependfile</code> <var>depend_file</var></dt> 
<dd>Write <a href="/docs/linux/man/1-make/">make</a>(1) dependencies to <var>depend_file</var>.</dd> 
<dt><code>-MG</code></dt> 
<dd>To be used in conjunction with <code>-M</code>. This makes <code>rgbasm</code> assume that missing files are auto-generated: when any <code>INCLUDE</code> (including the implicit one from <code>-P</code>), <code>INCBIN</code>, or <code>READFILE</code> is attempted on a non-existent file, it is added as a dependency, then <code>rgbasm</code> exits normally or continues processing (depending on whether <code>-MC</code> was enabled) instead of erroring out. This feature is used in automatic updating of Makefiles.</dd> 
<dt><code>-MC</code></dt> 
<dd>Implies <code>-MG</code>. This makes <code>rgbasm</code> continue processing after a non-existent dependency file, instead of exiting. Note that this is <i>not</i> recommended if any non-existent dependencies would have influenced subsequent processing, e.g. by causing an <code>IF</code> condition to take a different branch.</dd> 
<dt><code>-MP</code></dt> 
<dd>When enabled, this adds a phony target to the rules emitted by <code>-M</code> for each dependency other than the main file. This prevents <a href="/docs/linux/man/1-make/">make</a>(1) from erroring out when dependency files are deleted.</dd> 
<dt><code>-MT</code> <var>target_file</var></dt> 
<dd>Add a target to the rules emitted by <code>-M</code>. The exact string provided will be written, including spaces and special characters. <p><code><code>-MT</code> fileA <code>-MT</code> fileB</code></p> is equivalent to <p><code><code>-MT</code> 'fileA fileB'</code></p> . If neither this nor <code>-MQ</code> is specified, the output file name is used.</dd> 
<dt><code>-MQ</code> <var>target_file</var></dt> 
<dd>Same as <code>-MT</code>, but additionally escapes any special <a href="/docs/linux/man/1-make/">make</a>(1) characters, essentially ‘$’.</dd> 
<dt><code>-o</code> <var>out_file</var>, <code>--output</code> <var>out_file</var></dt> 
<dd>Write an object file to the given filename.</dd> 
<dt><code>-P</code> <var>include_file</var>, <code>--preinclude</code> <var>include_file</var></dt> 
<dd>Pre-include a file. This acts as if a ‘<code><code>INCLUDE</code> &quot;<var>include_file</var>&quot;</code>’ was read before the input <var>asmfile</var>. Multiple files can be pre-included in the order they were provided.</dd> 
<dt><code>-p</code> <var>pad_value</var>, <code>--pad-value</code> <var>pad_value</var></dt> 
<dd>Use this as the value for <code>DS</code> directives in ROM sections, unless overridden. The default is 0x00.</dd> 
<dt><code>-Q</code> <var>fix_precision</var>, <code>--q-precision</code> <var>fix_precision</var></dt> 
<dd>Use this as the precision of fixed-point numbers after the decimal point, unless they specify their own precision. The default is 16, so fixed-point numbers are Q16.16 (since they are 32-bit integers). The argument may start with a ‘<code>.</code>’ to match the Q notation, for example, ‘<code><code>-Q</code> <var>.16</var></code>’.</dd> 
<dt><code>-r</code> <var>recursion_depth</var>, <code>--recursion-depth</code> <var>recursion_depth</var></dt> 
<dd>Specifies the recursion depth past which <code>rgbasm</code> will assume being in an infinite loop. The default is 64.</dd> 
<dt><code>-s</code> <var>features</var>:<var>state_file</var>, <code>--state</code> <var>features</var>:<var>state_file</var></dt> 
<dd>Write the specified <var>features</var> to <var>state_file</var>, based on the final state of <code>rgbasm</code> at the end of its input. The expected <var>features</var> are a comma-separated subset of the following: <dl> 
<dt><code>equ</code></dt> 
<dd>Write all numeric constants as ‘<code><code>def</code> <var>name</var> <code>equ</code> <var>value</var></code>’.</dd> 
<dt><code>var</code></dt> 
<dd>Write all variables as ‘<code><code>def</code> <var>name</var> <code>=</code> <var>value</var></code>’.</dd> 
<dt><code>equs</code></dt> 
<dd>Write all string constants as ‘<code><code>def</code> <var>name</var> <code>equs</code> &quot;<var>value</var>&quot;</code>’.</dd> 
<dt><code>char</code></dt> 
<dd>Write all characters as ‘<code><code>charmap</code> <var>name</var>, <var>value</var></code>’.</dd> 
<dt><code>macro</code></dt> 
<dd>Write all macros as ‘<code><code>macro</code> <var>name</var> ... <code>endm</code></code>’.</dd> 
<dt><code>all</code></dt> 
<dd>Acts like <code>equ,var,equs,char,macro</code>.</dd> </dl> <p>This flag may be specified multiple times with different feature subsets to write them to different files (see EXAMPLES below).</p> </dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Print the version of the program and exit.</dd> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Be verbose. The verbosity level is increased by one each time the flag is specified, with each level including the previous: <ol> <li>Print the <code>rgbasm</code> configuration before taking actions.</li> <li>Print a notice before significant actions.</li> <li>Print some of the actions' intermediate results.</li> <li>Print some internal debug information.</li> <li>Print detailed internal information.</li> </ol> The verbosity level does not go past 6. <p>Note that verbose output is only intended to be consumed by humans, and may change without notice between RGBDS releases; relying on those for scripts is not advised.</p> </dd> 
<dt><code>-W</code> <var>warning</var>, <code>--warning</code> <var>warning</var></dt> 
<dd>Set warning flag <var>warning</var>. A warning message will be printed if <var>warning</var> is an unknown warning flag. See the DIAGNOSTICS section for a list of warnings.</dd> 
<dt><code>-w</code></dt> 
<dd>Disable all warning output, even when turned into errors.</dd> 
<dt><code>-X</code> <var>max_errors</var>, <code>--max-errors</code> <var>max_errors</var></dt> 
<dd>If more than this number of errors (not warnings) occur, then abort the assembly process; <code>-X</code> <var>0</var> disables this behavior. The default is 100 if <code>rgbasm</code> is printing errors to a terminal, and 0 otherwise.</dd> 
<dt>@<var>at_file</var></dt> 
<dd>Read more options and arguments from a file, as if its contents were given on the command line. Arguments are separated by whitespace or newlines. Lines starting with a hash sign (‘<code>#</code>’) are considered comments and ignored. <p>No shell processing is performed, such as wildcard or variable expansion. There is no support for escaping or quoting whitespace to be included in arguments. The standard ‘<code>--</code>’ to stop option processing also disables at-file processing. Note that while ‘<code>--</code>’ can be used <i>inside</i> an at-file, it only disables option processing within that at-file, and processing continues in the parent scope.</p> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Warnings are diagnostic messages that indicate possibly erroneous behavior that does not necessarily compromise the assembling process. The following options alter the way warnings are processed.</p>
<dl> 
<dt><code>-Werror</code></dt> 
<dd>Make all warnings into errors. This can be negated as <code>-Wno-error</code> to prevent turning all warnings into errors.</dd> 
<dt><code>-Werror=</code></dt> 
<dd>Make the specified warning or meta warning into an error. A warning's name is appended (example: <code>-Werror=obsolete</code>), and this warning is implicitly enabled and turned into an error. This can be negated as <code>-Wno-error=</code> to prevent turning a specified warning into an error, even if <code>-Werror</code> is in effect.</dd>
</dl>
<p>The following warnings are “meta” warnings, that enable a collection of other warnings. If a specific warning is toggled via a meta flag and a specific one, the more specific one takes priority. The position on the command-line acts as a tie breaker, the last one taking effect.</p>
<dl> 
<dt><code>-Wall</code></dt> 
<dd>This enables warnings that are likely to indicate an error or undesired behavior, and that can easily be fixed.</dd> 
<dt><code>-Wextra</code></dt> 
<dd>This enables extra warnings that are less likely to pose a problem, but that may still be wanted.</dd> 
<dt><code>-Weverything</code></dt> 
<dd>Enables literally every warning.</dd>
</dl>
<p>The following warnings are actual warning flags; with each description, the corresponding warning flag is included. Note that each of these flags also has a negation (for example, <code>-Wobsolete</code> enables the warning that <code>-Wno-obsolete</code> disables; and <code>-Wall</code> enables every warning that <code>-Wno-all</code> disables). Only the non-default flag is listed here. Ignoring the “no-” prefix, entries are listed alphabetically.</p>
<dl> 
<dt><code>-Wno-assert</code></dt> 
<dd>Warn when <code>WARN</code>-type assertions fail. (See “Aborting the assembly process” in rgbasm(5) for <code>ASSERT</code>).</dd> 
<dt><code>-Wbackwards-for</code></dt> 
<dd>Warn when <code>FOR</code> loops have their start and stop values switched according to the step value. This warning is enabled by <code>-Wall</code>.</dd> 
<dt><code>-Wbuiltin-args</code></dt> 
<dd>Warn about incorrect arguments to built-in functions, such as <code>STRSLICE</code>() with indexes outside of the string's bounds. This warning is enabled by <code>-Wall</code>.</dd> 
<dt><code>-Wcharmap-redef</code></dt> 
<dd>Warn when re-defining a charmap mapping. This warning is enabled by <code>-Wall</code>.</dd> 
<dt><code>-Wdiv</code></dt> 
<dd>Warn when dividing the smallest negative integer (-2**31) by -1, which yields itself due to integer overflow.</dd> 
<dt><code>-Wempty-data-directive</code></dt> 
<dd>Warn when <code>DB</code>, <code>DW</code>, or <code>DL</code> is used without an argument in a ROM section. This warning is enabled by <code>-Wall</code>.</dd> 
<dt><code>-Wempty-macro-arg</code></dt> 
<dd>Warn when a macro argument is empty. This warning is enabled by <code>-Wextra</code>.</dd> 
<dt><code>-Wempty-strrpl</code></dt> 
<dd>Warn when <code>STRRPL</code>() is called with an empty string as its second argument (the substring to replace). This warning is enabled by <code>-Wall</code>.</dd> 
<dt><code>-Wexport-undefined</code></dt> 
<dd>Warn when exporting an undefined symbol. This warning is enabled by <code>-Wall</code>.</dd> 
<dt><code>-Wno-large-constant</code></dt> 
<dd>Warn when a constant too large to fit in a signed 32-bit integer is encountered.</dd> 
<dt><code>-Wmacro-shift</code></dt> 
<dd>Warn when shifting macro arguments past their limits. This warning is enabled by <code>-Wextra</code>.</dd> 
<dt><code>-Wno-nested-comment</code></dt> 
<dd>Warn when the block comment start sequence ‘<code>/*</code>’ is found inside of a block comment. Block comments cannot be nested, so the first ‘<code>*/</code>’ will end the whole comment.</dd> 
<dt><code>-Wno-obsolete</code></dt> 
<dd>Warn when obsolete features are encountered, which have been deprecated and may later be removed.</dd> 
<dt><code>-Wnumeric-string=</code></dt> 
<dd>Warn when a multi-character string is treated as a number. <code>-Wnumeric-string=0</code> or <code>-Wno-numeric-string</code> disables this warning. <code>-Wnumeric-string=1</code> or just <code>-Wnumeric-string</code> warns about strings longer than four characters, since four or fewer characters fit within a 32-bit integer. <code>-Wnumeric-string=2</code> warns about any multi-character string.</dd> 
<dt><code>-Wpurge=</code></dt> 
<dd>Warn when purging symbols which are likely to have been necessary. <code>-Wpurge=0</code> or <code>-Wno-purge</code> disables this warning. <code>-Wpurge=1</code> warns when purging any exported symbol (regardless of type). <code>-Wpurge=2</code> or just <code>-Wpurge</code> also warns when purging any label (even if not exported).</dd> 
<dt><code>-Wshift</code></dt> 
<dd>Warn when shifting right a negative value. Use a division by 2**N instead.</dd> 
<dt><code>-Wshift-amount</code></dt> 
<dd>Warn when a shift's operand is negative or greater than 32.</dd> 
<dt><code>-Wtruncation=</code></dt> 
<dd>Warn when an implicit truncation (for example, <code>db</code> to an 8-bit value) loses some bits. <code>-Wtruncation=0</code> or <code>-Wno-truncation</code> disables this warning. <code>-Wtruncation=1</code> or just <code>-Wtruncation</code> warns when an N-bit value is 2**N or greater, or less than -2**N. <code>-Wtruncation=2</code> also warns when an N-bit value is less than -2**(N-1), which will not fit in two's complement encoding.</dd> 
<dt><code>-Wunmapped-char=</code></dt> 
<dd>Warn when a character goes through charmap conversion but has no defined mapping. <code>-Wunmapped-char=0</code> or <code>-Wno-unmapped-char</code> disables this warning. <code>-Wunmapped-char=1</code> or just <code>-Wunmapped-char</code> only warns if the active charmap is not empty. <code>-Wunmapped-char=2</code> warns if the active charmap is empty, and/or is not the default charmap ‘main’.</dd> 
<dt><code>-Wunmatched-directive</code></dt> 
<dd>Warn when a <code>PUSHC</code>, <code>PUSHO</code>, or <code>PUSHS</code> directive does not have a corresponding <code>POPC</code>, <code>POPO</code>, or <code>POPS</code>. This warning is enabled by <code>-Wextra</code>.</dd> 
<dt><code>-Wunterminated-load</code></dt> 
<dd>Warn when a <code>LOAD</code> block is not terminated by an <code>ENDL</code>. This warning is enabled by <code>-Wextra</code>.</dd> 
<dt><code>-Wno-user</code></dt> 
<dd>Warn when the <code>WARN</code> built-in is executed. (See “Aborting the assembly process” in rgbasm(5) for <code>WARN</code>).</dd>
</dl> <h2>EXAMPLES</h2>
<p>You can assemble a source file in two ways.</p>
<p>Straightforward way:</p>
<p><code>$ rgbasm -o bar.o foo.asm</code></p>
<p>Pipes way:</p>
<p><code>$ cat foo.asm | rgbasm -o bar.o -</code></p>
<p><code>$ rgbasm -o bar.o - &lt; foo.asm</code></p>
<p>The resulting object file is not yet a usable ROM image—it must first be run through rgblink(1) and then rgbfix(1).</p>
<p>Writing the final assembler state to a file:</p>
<p><code>$ rgbasm -s all:state.dump.asm foo.asm</code></p>
<p>Or to multiple files:</p>
<p><code>$ rgbasm -s equ,var:numbers.dump.asm -s equs:strings.dump.asm foo.asm</code></p> <h2>BUGS</h2>
<p>Please report bugs or mistakes in this documentation on <a href="https://github.com/gbdev/rgbds/issues">GitHub</a>.</p> <h2>SEE ALSO</h2>
<p>rgbasm(5), rgblink(1), rgbfix(1), rgbgfx(1), gbz80(7), rgbasm-old(5), rgbds(5), rgbds(7)</p> <h2>HISTORY</h2>
<p><code>rgbasm</code> was originally written by Carsten Sørensen as part of the ASMotor package, and was later repackaged in RGBDS by Justin Lloyd. It is now maintained by a number of contributors at <a href="https://github.com/gbdev/rgbds">https://github.com/gbdev/rgbds</a>.</p>
