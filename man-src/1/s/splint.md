---

title: "splint(1)"
name: "splint"
section: "1"
letter: "s"
url: "/docs/linux/man/1-splint/"
description: "splint – A tool for statically checking C programs"
---

<p>splint – A tool for statically checking C programs</p>
 <h2>SYNOPSIS</h2>
<pre><code>splint [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>splint</b> is a tool for statically checking C programs for security vulnerabilities and common programming mistakes. With minimal effort, splint can be used as a better lint. If additional effort is invested adding annotations to programs, splint can perform stronger checks than can be done by any standard lint. For full documentation, install the splint-doc-html Debian package. This man page only covers a few of the available options.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Shows help  </dd>
</dl>
<p><b>Initialization</b></p>
<p>These flags control directories and files used by splint. They may be used from the command line or in an options file, but may not be used as control comments in the source code. Except where noted. they have the same meaning preceded by - or +.</p>

<dl> 
<dt><b>-tmpdir</b><i> directory</i></dt> 
<dd>Set directory for writing temp files. Default is /tmp/.  </dd> 
<dt><b>-I</b><i> directory</i></dt> 
<dd>Add directory to path searched for C include files. Note there is no space after the I, to be consistent with C preprocessor flags.  </dd> 
<dt><b>-S</b><i> directory</i></dt> 
<dd>Add directory to path search for .lcl specification files.  </dd> 
<dt><b>-f</b><i> file</i></dt> 
<dd>Load options file &lt;file&gt;. If this flag is used from the command line, the default ~/.splintrc file is not loaded. This flag may be used in an options file to load in another options file.  </dd> 
<dt><b>-nof</b></dt> 
<dd>Prevents the default options files (./.splintrc and ~/.splintrc) from being loaded. (Setting -nof overrides +nof, causing the options files to be loaded normally.)  </dd> 
<dt><b>-systemdirs</b><i> directories</i></dt> 
<dd>Set directories for system files (default is &quot;/usr/include&quot;). Separate directories with colons (e.g., &quot;/usr/include:/usr/local/lib&quot;). Flag settings propagate to files in a system directory. If -systemdirerrors is set, no errors are reported for files in system directories.  </dd>
</dl>
<p><b>Pre-processor</b></p>
<p>These flags are used to define or undefine pre-processor constants. The -I&lt;directory&gt; flag is also passed to the C pre-processor.</p>

<dl> 
<dt><b>-D</b><i> initializer</i></dt> 
<dd>Passed to the C pre-processor.  </dd> 
<dt><b>-U</b><i> initializer</i></dt> 
<dd>Passed to the C pre-processor  </dd>
</dl>
<p><b>Libraries</b> These flags control the creation and use of libraries.</p>

<dl> 
<dt><b>-dump</b><i> file</i></dt> 
<dd>Save state in &lt;file&gt; for loading. The default extension .lcd is added if &lt;file&gt; has no extension.  </dd> 
<dt><b>-load</b><i> file</i></dt> 
<dd>Load state from &lt;file&gt; (created by -dump). The default extension .lcd is added if &lt;file&gt; has no extension. Only one library file may be loaded. <p>By default, the standard library is loaded if the -load flag is not used to load a user library. If no user library is loaded, one of the following flags may be used to select a different standard library. Precede the flag by + to load the described library (or prevent a library from being loaded using nolib). See Apppendix F for information on the provided libraries.</p>  </dd> 
<dt><b>-nolib</b></dt> 
<dd>Do not load any library. This prevents the standard library from being loaded.  </dd> 
<dt><b>-ansi-lib</b></dt> 
<dd>Use the ANSI standard library (selected by default).  </dd> 
<dt><b>-strict-lib</b></dt> 
<dd>Use strict version of the ANSI standard library.  </dd> 
<dt><b>-posix-lib</b></dt> 
<dd>Use the POSIX standard library.  </dd> 
<dt><b>-posix-strict-lib</b></dt> 
<dd>Use the strict version of the POSIX standard library.  </dd> 
<dt><b>-1-lib</b></dt> 
<dd>Use UNIX version of standard library.  </dd> 
<dt><b>-1-strict-lib</b></dt> 
<dd>Use the strict version of the UNIX standard library.  </dd>
</dl>
<p><b>Output</b></p>
<p>These flags control what additional information is printed by splint. Setting +&lt;flag&gt; causes the described information to be printed; setting -&lt;flag&gt; prevents it. By default, all these flags are off.</p>

<dl> 
<dt><b>-usestderr</b></dt> 
<dd>Send error messages to standard error (instead of standard out). This flag has been replaced by more precise flags for controlling the warning, status message and fatal error streams independently. See the output of splint +usestderr  </dd> 
<dt><b>-showsummary</b></dt> 
<dd>Show a summary of all errors reported and suppressed. Counts of suppressed errors are not necessarily correct since turning a flag off may prevent some checking from being done to save computation, and errors that are not reported may propagate differently from when they are reported.  </dd> 
<dt><b>-showscan</b></dt> 
<dd>Show file names as they are processed.  </dd> 
<dt><b>-showalluses</b></dt> 
<dd>Show list of uses of all external identifiers sorted by number of uses.  </dd> 
<dt><b>-stats</b></dt> 
<dd>Display number of lines processed and checking time.  </dd> 
<dt><b>-timedist</b></dt> 
<dd>Display distribution of where checking time is spent.  </dd> 
<dt><b>-quiet</b></dt> 
<dd>Suppress herald and error count. (If quiet is not set, splint prints out a herald with version information before checking begins, and a line summarizing the total number of errors reported.)  </dd> 
<dt><b>-whichlib</b></dt> 
<dd>Print out the standard library filename and creation information.  </dd> 
<dt><b>-limit</b><i> number</i></dt> 
<dd>At most &lt;number&gt; similar errors are reported consecutively. Further errors are suppressed, and a message showing the number of suppressed messages is printed.  </dd>
</dl>
<p><b>Expected Errors</b></p>
<p>Normally, splint will expect to report no errors. The exit status will be success (0) if no errors are reported, and failure if any errors are reported. Flags can be used to set the expected number of reported errors. Because of the provided error suppression mechanisms, these options should probably not be used for final checking real programs but may be useful in developing programs using make.</p>

<dl> 
<dt><b>-expect &lt;number&gt;</b></dt> 
<dd>Exactly &lt;number&gt; code errors are expected. splint will exit with failure exit status unless &lt;number&gt; code errors are detected.  </dd> 
<dt><b>-Message Format</b></dt> 
<dd>These flags control how messages are printed. They may be set at the command line, in options files, or locally in syntactic comments. The linelen and limit flags may be preceded by + or - with the same meaning; for the other flags, + turns on the describe printing and - turns it off. The box to the left of each flag gives its default value.  </dd> 
<dt><b>-showcolumn</b></dt> 
<dd>Show column number where error is found. Default: +  </dd> 
<dt><b>-showfunc</b></dt> 
<dd>Show name of function (or macro) definition containing error. The function name is printed once before the first message detected in that function. Default: +  </dd> 
<dt><b>-showallconjs</b></dt> 
<dd>Show all possible alternate types (see Section 8.2.2). Default: -  </dd> 
<dt><b>-paren-file-format</b></dt> 
<dd>Use file(line) format in messages.  </dd> 
<dt><b>-hints</b></dt> 
<dd>Provide hints describing an error and how a message may be suppressed for the first error reported in each error class. Default: +  </dd> 
<dt><b>-forcehints</b></dt> 
<dd>Provide hints for all errors reported, even if the hint has already been displayed for the same error class. Default: -  </dd> 
<dt><b>-linelen</b><i> number</i></dt> 
<dd>Set length of maximum message line to &lt;number&gt; characters. splint will split messages longer than &lt;number&gt; characters long into multiple lines. Default: 80  </dd>
</dl>
<p><b>Mode Selector Flags</b></p>
<p>Mode selects flags set the mode checking flags to predefined values. They provide a quick coarse-grain way of controlling what classes of errors are reported. Specific checking flags may be set after a mode flag to override the mode settings. Mode flags may be used locally, however the mode settings will override specific command line flag settings. A warning is produced if a mode flag is used after a mode checking flag has been set.</p>
<p>These are brief descriptions to give a general idea of what each mode does. To see the complete flag settings in each mode, use splint -help modes. A mode flag has the same effect when used with either + or -.</p>

<dl> 
<dt><b>-weak</b></dt> 
<dd>Weak checking, intended for typical unannotated C code. No modifies checking, macro checking, rep exposure, or clean interface checking is done. Return values of type int may be ignored. The types bool, int, char and user-defined enum types are all equivalent. Old style declarations are unreported.  </dd> 
<dt><b>-standard</b></dt> 
<dd>The default mode. All checking done by weak, plus modifies checking, global alias checking, use all parameters, using released storage, ignored return values or any type, macro checking, unreachable code, infinite loops, and fall-through cases. The types bool, int and char are distinct. Old style declarations are reported.  </dd> 
<dt><b>-checks</b></dt> 
<dd>Moderately strict checking. All checking done by standard, plus must modification checking, rep exposure, return alias, memory management and complete interfaces.  </dd> 
<dt><b>-strict</b></dt> 
<dd>Absurdly strict checking. All checking done by checks, plus modifications and global variables used in unspecified functions, strict standard library, and strict typing of C operators. A special reward will be presented to the first person to produce a real program that produces no errors with strict checking.  </dd>
</dl> <h2>AUTHOR</h2>
<p>If you need to get in contact with the authors send email to info@splint.org or visit &lt;http://www.splint.org&gt;.</p>
