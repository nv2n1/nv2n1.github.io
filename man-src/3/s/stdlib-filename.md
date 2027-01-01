---
title: "Stdlib.Filename(3)"
name: "stdlib-filename"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-filename/"
description: "Stdlib.Filename – no description"
---

<p>Stdlib.Filename – no description</p> <h2>Module</h2>
<p>Module Stdlib.Filename</p> <h2>Documentation</h2>
<p>Module <b>Filename</b> <br/> : <b>(module Stdlib__Filename)</b></p>

<p><i>val current_dir_name</i> : <b>string</b></p>
<p>The conventional name for the current directory (e.g. <b>.</b> in Unix).</p>

<p><i>val parent_dir_name</i> : <b>string</b></p>
<p>The conventional name for the parent of the current directory (e.g. <b>..</b> in Unix).</p>

<p><i>val dir_sep</i> : <b>string</b></p>
<p>The directory separator (e.g. <b>/</b> in Unix).</p>

<p><b>Since</b> 3.11.2</p>

<p><i>val concat</i> : <b>string -&gt; string -&gt; string</b></p>

<p><b>concat dir file</b> returns a file name that designates file <b>file</b> in directory <b>dir</b> .</p>

<p><i>val is_relative</i> : <b>string -&gt; bool</b></p>
<p>Return <b>true</b> if the file name is relative to the current directory, <b>false</b> if it is absolute (i.e. in Unix, starts with <b>/</b> ).</p>

<p><i>val is_implicit</i> : <b>string -&gt; bool</b></p>
<p>Return <b>true</b> if the file name is relative and does not start with an explicit reference to the current directory ( <b>./</b> or <b>../</b> in Unix), <b>false</b> if it starts with an explicit reference to the root directory or the current directory.</p>

<p><i>val check_suffix</i> : <b>string -&gt; string -&gt; bool</b></p>

<p><b>check_suffix name suff</b> returns <b>true</b> if the filename <b>name</b> ends with the suffix <b>suff</b> .</p>
<p>Under Windows ports (including Cygwin), comparison is case-insensitive, relying on <b>String.lowercase_ascii</b> . Note that this does not match exactly the interpretation of case-insensitive filename equivalence from Windows.</p>

<p><i>val chop_suffix</i> : <b>string -&gt; string -&gt; string</b></p>

<p><b>chop_suffix name suff</b> removes the suffix <b>suff</b> from the filename <b>name</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>name</b> does not end with the suffix <b>suff</b> .</p>

<p><i>val chop_suffix_opt</i> : <b>suffix:string -&gt; string -&gt; string option</b></p>

<p><b>chop_suffix_opt ~suffix filename</b> removes the suffix from the <b>filename</b> if possible, or returns <b>None</b> if the filename does not end with the suffix.</p>
<p>Under Windows ports (including Cygwin), comparison is case-insensitive, relying on <b>String.lowercase_ascii</b> . Note that this does not match exactly the interpretation of case-insensitive filename equivalence from Windows.</p>

<p><b>Since</b> 4.08</p>

<p><i>val extension</i> : <b>string -&gt; string</b></p>

<p><b>extension name</b> is the shortest suffix <b>ext</b> of <b>name0</b> where:</p>

<p>- <b>name0</b> is the longest suffix of <b>name</b> that does not contain a directory separator;</p>
<p>- <b>ext</b> starts with a period;</p>
<p>- <b>ext</b> is preceded by at least one non-period character in <b>name0</b> .</p>
<p>If such a suffix does not exist, <b>extension name</b> is the empty string.</p>

<p><b>Since</b> 4.04</p>

<p><i>val remove_extension</i> : <b>string -&gt; string</b></p>
<p>Return the given file name without its extension, as defined in <b>Filename.extension</b> . If the extension is empty, the function returns the given file name.</p>
<p>The following invariant holds for any file name <b>s</b> :</p>

<p><b>remove_extension s ^ extension s = s</b></p>

<p><b>Since</b> 4.04</p>

<p><i>val chop_extension</i> : <b>string -&gt; string</b></p>
<p>Same as <b>Filename.remove_extension</b> , but raise <b>Invalid_argument</b> if the given name has an empty extension.</p>

<p><i>val basename</i> : <b>string -&gt; string</b></p>
<p>Split a file name into directory name / base file name. If <b>name</b> is a valid file name, then <b>concat (dirname name) (basename name)</b> returns a file name which is equivalent to <b>name</b> . Moreover, after setting the current directory to <b>dirname name</b> (with <b>Sys.chdir</b> ), references to <b>basename name</b> (which is a relative file name) designate the same file as <b>name</b> before the call to <b>Sys.chdir</b> .</p>
<p>This function conforms to the specification of POSIX.1-2008 for the <b>basename</b> utility.</p>

<p><i>val dirname</i> : <b>string -&gt; string</b></p>
<p>See <b>Filename.basename</b> . This function conforms to the specification of POSIX.1-2008 for the <b>dirname</b> utility.</p>

<p><i>val null</i> : <b>string</b></p>

<p><b>null</b> is <b>&quot;/dev/null&quot;</b> on POSIX and <b>&quot;NUL&quot;</b> on Windows. It represents a file on the OS that discards all writes and returns end of file on reads.</p>

<p><b>Since</b> 4.10</p>

<p><i>val temp_file</i> : <b>?temp_dir:string -&gt; string -&gt; string -&gt; string</b></p>

<p><b>temp_file prefix suffix</b> returns the name of a fresh temporary file in the temporary directory. The base name of the temporary file is formed by concatenating <b>prefix</b> , then a suitably chosen integer number, then <b>suffix</b> . The optional argument <b>temp_dir</b> indicates the temporary directory to use, defaulting to the current result of <b>Filename.get_temp_dir_name</b> . The temporary file is created empty, with permissions <b>0o600</b> (readable and writable only by the file owner). The file is guaranteed to be different from any other file that existed when <b>temp_file</b> was called.</p>

<p><b>Before3.11.2</b> no ?temp_dir optional argument</p>

<p><b>Raises Sys_error</b> if the file could not be created.</p>

<p><i>val open_temp_file</i> : <b>?mode:open_flag list -&gt;</b> <b>?perms:int -&gt;</b> <b>?temp_dir:string -&gt; string -&gt; string -&gt; string * out_channel</b></p>
<p>Same as <b>Filename.temp_file</b> , but returns both the name of a fresh temporary file, and an output channel opened (atomically) on this file. This function is more secure than <b>temp_file</b> : there is no risk that the temporary file will be modified (e.g. replaced by a symbolic link) before the program opens it. The optional argument <b>mode</b> is a list of additional flags to control the opening of the file. It can contain one or several of <b>Open_append</b> , <b>Open_binary</b> , and <b>Open_text</b> . The default is <b>[Open_text]</b> (open in text mode). The file is created with permissions <b>perms</b> (defaults to readable and writable only by the file owner, <b>0o600</b> ).</p>

<p><b>Before4.03</b> no ?perms optional argument</p>

<p><b>Before3.11.2</b> no ?temp_dir optional argument</p>

<p><b>Raises Sys_error</b> if the file could not be opened.</p>

<p><i>val temp_dir</i> : <b>?temp_dir:string -&gt; ?perms:int -&gt; string -&gt; string -&gt; string</b></p>

<p><b>temp_dir prefix suffix</b> creates and returns the name of a fresh temporary directory with permissions <b>perms</b> (defaults to 0o700) inside <b>temp_dir</b> . The base name of the temporary directory is formed by concatenating <b>prefix</b> , then a suitably chosen integer number, then <b>suffix</b> . The optional argument <b>temp_dir</b> indicates the temporary directory to use, defaulting to the current result of <b>Filename.get_temp_dir_name</b> . The temporary directory is created empty, with permissions <b>0o700</b> (readable, writable, and searchable only by the file owner). The directory is guaranteed to be different from any other directory that existed when <b>temp_dir</b> was called.</p>
<p>If temp_dir does not exist, this function does not create it. Instead, it raises Sys_error.</p>

<p><b>Since</b> 5.1</p>

<p><b>Raises Sys_error</b> if the directory could not be created.</p>

<p><i>val get_temp_dir_name</i> : <b>unit -&gt; string</b></p>
<p>The name of the temporary directory: Under Unix, the value of the <b>TMPDIR</b> environment variable, or &quot;/tmp&quot; if the variable is not set.</p>
<p>Under Windows, the value returned by <b>GetTempPath2</b> (if available) or <b>GetTempPath</b> .</p>
<p>The temporary directory can be changed with <b>Filename.set_temp_dir_name</b> .</p>
<p>Under Windows, before OCaml 5.4, it would return the value of the <b>TEMP</b> environment variable, or &quot;.&quot; if the variable was not set.</p>

<p><b>Since</b> 4.00</p>

<p><i>val set_temp_dir_name</i> : <b>string -&gt; unit</b></p>
<p>Change the temporary directory returned by <b>Filename.get_temp_dir_name</b> and used by <b>Filename.temp_file</b> and <b>Filename.open_temp_file</b> . The temporary directory is a domain-local value which is inherited by child domains.</p>

<p><b>Since</b> 4.00</p>

<p><i>val quote</i> : <b>string -&gt; string</b></p>
<p>Return a quoted version of a file name, suitable for use as one argument in a command line, escaping all meta-characters. Warning: under Windows, the output is only suitable for use with programs that follow the standard Windows quoting conventions.</p>

<p><i>val quote_command</i> : <b>string -&gt;</b> <b>?stdin:string -&gt; ?stdout:string -&gt; ?stderr:string -&gt; string list -&gt; string</b></p>

<p><b>quote_command cmd args</b> returns a quoted command line, suitable for use as an argument to <b>Sys.command</b> , <b>Unix.system</b> , and the <b>Unix.open_process</b> functions.</p>
<p>The string <b>cmd</b> is the command to call. The list <b>args</b> is the list of arguments to pass to this command. It can be empty.</p>
<p>The optional arguments <b>?stdin</b> and <b>?stdout</b> and <b>?stderr</b> are file names used to redirect the standard input, the standard output, or the standard error of the command. If <b>~stdin:f</b> is given, a redirection <b>&lt; f</b> is performed and the standard input of the command reads from file <b>f</b> . If <b>~stdout:f</b> is given, a redirection <b>&gt; f</b> is performed and the standard output of the command is written to file <b>f</b> . If <b>~stderr:f</b> is given, a redirection <b>2&gt; f</b> is performed and the standard error of the command is written to file <b>f</b> . If both <b>~stdout:f</b> and <b>~stderr:f</b> are given, with the exact same file name <b>f</b> , a <b>2&gt;&amp;1</b> redirection is performed so that the standard output and the standard error of the command are interleaved and redirected to the same file <b>f</b> .</p>
<p>Under Unix and Cygwin, the command, the arguments, and the redirections if any are quoted using <b>Filename.quote</b> , then concatenated. Under Win32, additional quoting is performed as required by the <b>cmd.exe</b> shell that is called by <b>Sys.command</b> .</p>

<p><b>Since</b> 4.10</p>

<p><b>Raises Failure</b> if the command cannot be escaped on the current platform.</p>
