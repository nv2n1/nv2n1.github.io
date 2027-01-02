---
title: "tkcon(1)"
name: "tkcon"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tkcon/"
description: "tkcon – Tk console replacement"
---

<p>tkcon – Tk console replacement</p> <h2>SYNOPSIS</h2>
<p>tkcon [{option value | tcl_script} ...]</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>TkCon is a replacement for the standard console that comes with Tk (on Windows/Mac, but also works on Unix). The console itself provides many more features than the standard console. TkCon works on all platforms where Tcl/Tk is available. It is meant primarily to aid one when working with the little details inside Tcl and Tk, giving Unix users the GUI console provided by default in the Mac and Windows Tk.</p>
<dl> 
<dt><b>tkcon</b> [{<i>option</i> <i>value</i> | <i>tcl_script</i>} ...]</dt> 

</dl> <h2>OPTIONS</h2>
<p>Except for <b>-rcfile</b>, command line arguments are handled after the TkCon resource file is sourced, but before the slave interpreter or the TkCon user interface is initialized.</p>
<p><b>-rcfile</b> is handled right before it would be sourced, allowing you to specify any alternate file. Command line arguments are passed to each new console and will be evaluated by each. To prevent this from happening, you have to say</p> <pre>tkcon main set argv {}; tkcon main set argc 0
</pre> <p>For these options, any unique substring is allowed.</p>
<dl> 
<dt><b>-argv</b> (also <b>--</b>)</dt> 
<dd>Causes TkCon to stop evaluating arguments and set the remaining args to be argv/argc (with <b>--</b> prepended). This carries over for any further consoles. This is meant only for wrapping TkCon around programs that require their own arguments.</dd> 
<dt><b>-color-&lt;color&gt;</b> <i>color</i></dt> 
<dd>Sets the requested color type to the specified color for tkcon. See <b>tkconrc</b>(5) for the recognized <b>&lt;color&gt;</b> names.</dd> 
<dt><b>-eval</b> <i>tcl_script</i> (also <b>-main</b> or <b>-e</b>)</dt> 
<dd>A Tcl script to eval in each main interpreter. This is evaluated after the resource file is loaded and the slave interpreter is created. Multiple <b>-eval</b> switches will be recognized (in order).</dd> 
<dt><b>-exec</b> <i>slavename</i></dt> 
<dd>Sets the named slave that tkcon operates in. In general, this is only useful to set to <i>&quot;&quot;</i> (empty), indicating to tkcon to avoid the multi-interpreter model and operate in the main environment. When this is empty, any further arguments will be only used in the first tkcon console and not passed onto further new consoles. This is useful when using tkcon as a console for extended wish executables that don't load there commands into slave interpreters.</dd> 
<dt><b>-font</b> <i>font</i></dt> 
<dd>Sets the font that tkcon uses for its text windows. If this isn't a fixed width font, tkcon will override it.</dd> 
<dt><b>-nontcl</b> <i>TCL_BOOLEAN</i></dt> 
<dd>Sets <b>::tkcon::OPT(nontcl)</b> to <i>TCL_BOOLEAN</i> (see <b>tkconrc</b>(5)). Needed when attaching to non-Tcl interpreters.</dd> 
<dt><b>-package</b> <i>package_name</i> (also <b>-load</b>)</dt> 
<dd>Packages to automatically load into the slave interpreters (i.e. &quot;Tk&quot;).</dd> 
<dt><b>-rcfile</b> <i>filename</i></dt> 
<dd>Specify an alternate tkcon resource file name.</dd> 
<dt><b>-root</b> <i>widgetname</i></dt> 
<dd>Makes the named widget the root name of all consoles (i.e. .tkcon).</dd> 
<dt><b>-slave</b> <i>tcl_script</i></dt> 
<dd>A Tcl script to eval in each slave interpreter. This will append the one specified in the tkcon resource file, if any.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>Most of the bindings are the same as for the <b>text</b> widget. Some have been modified to make sure that the integrity of the console is maintained. Others have been added to enhance the usefulness of the console. Only the modified or new bindings are listed here.</p>
<dl> 
<dt><b>Control-x</b> or <b>Cut</b> (on Sparc5 keyboards)</dt> 
<dd>Cut.</dd> 
<dt><b>Control-c</b> or <b>Copy</b> (on Sparc5 keyboards)</dt> 
<dd>Copy.</dd> 
<dt><b>Control-v</b> or <b>Paste</b> (on Sparc5 keyboards)</dt> 
<dd>Paste.</dd> 
<dt><b>Insert</b></dt> 
<dd>Insert (duh).</dd> 
<dt><b>Up</b></dt> 
<dd>Goes up one level in the commands line history when cursor is on the prompt line, otherwise it moves through the buffer.</dd> 
<dt><b>Down</b></dt> 
<dd>Goes down one level in the commands line history when cursor is on the last line of the buffer, otherwise it moves through the buffer.</dd> 
<dt><b>Control-p</b></dt> 
<dd>Goes up one level in the commands line history.</dd> 
<dt><b>Control-n</b></dt> 
<dd>Goes down one level in the commands line history.</dd> 
<dt><b>Tab</b></dt> 
<dd>Tries to expand file path names, then variable names, then proc names.</dd> 
<dt><b>Escape</b></dt> 
<dd>Tries to expand file path names.</dd> 
<dt><b>Control-P</b></dt> 
<dd>Tries to expand procedure names. The procedure names will be those that are actually in the attached interpreter (unless nontcl is specified, in which case it always does the lookup in the default slave interpreter).</dd> 
<dt><b>Control-V</b></dt> 
<dd>Tries to expand variable names (those returned by [info vars]). It's search behavior is like that for procedure names.</dd> 
<dt><b>Return</b> or <b>Enter</b></dt> 
<dd>Evaluates the current command line if it is a complete command, otherwise it just goes to a new line.</dd> 
<dt><b>Control-a</b></dt> 
<dd>Go to the beginning of the current command line.</dd> 
<dt><b>Control-l</b></dt> 
<dd>Clear the entire console buffer.</dd> 
<dt><b>Control-r</b></dt> 
<dd>Searches backwards in the history for any command that contains the string in the current command line. Repeatable to search farther back. The matching substring off the found command will blink.</dd> 
<dt><b>Control-s</b></dt> 
<dd>As above, but searches forward (only useful if you searched too far back).</dd> 
<dt><b>Control-t</b></dt> 
<dd>Transposes characters.</dd> 
<dt><b>Control-u</b></dt> 
<dd>Clears the current command line.</dd> 
<dt><b>Control-z</b></dt> 
<dd>Saves current command line in a buffer that can be retrieved with another <b>Control-z</b>. If the current command line is empty, then any saved command is retrieved without being overwritten, otherwise the current contents get swapped with what's in the saved command buffer.</dd> 
<dt><b>Control-Key-1</b></dt> 
<dd>Attaches console to the console's slave interpreter.</dd> 
<dt><b>Control-Key-2</b></dt> 
<dd>Attaches console to the console's master interpreter.</dd> 
<dt><b>Control-Key-3</b></dt> 
<dd>Attaches console to main TkCon interpreter.</dd> 
<dt><b>Control-A</b></dt> 
<dd>Pops up the &quot;About&quot; dialog.</dd> 
<dt><b>Control-N</b></dt> 
<dd>Creates a new console. Each console has separate state, including it's own widget hierarchy (it's a slave interpreter).</dd> 
<dt><b>Control-q</b></dt> 
<dd>Close the current console OR Quit the program (depends on the value of <b>::tkcon::TKCON(slaveexit)</b>).</dd> 
<dt><b>Control-w</b></dt> 
<dd>Closes the current console. Closing the main console will exit the program (something has to control all the slaves...).</dd>
</dl>
<p>TkCon also has electric bracing (similar to that in emacs). It will highlight matching pairs of {}'s, []'s, ()'s and &quot;&quot;'s. For the first three, if there is no matching left element for the right, then it blinks the entire current command line. For the double quote, if there is no proper match then it just blinks the current double quote character. It does properly recognize most escaping (except escaped escapes), but does not look for commenting (why would you interactively put comments in?).</p> <h2>COMMANDS</h2>
<p>There are several new procedures introduced in TkCon to improve productivity and/or account for lost functionality in the Tcl environment that users are used to in native environments. There are also some redefined procedures. Here is a non-comprehensive list:</p>
<dl> 
<dt><b>alias</b> ?<i>sourceCmd</i> <i>targetCmd</i> ?<i>arg</i> <i>arg</i> ...??</dt> 
<dd>Simple alias mechanism. It will overwrite existing commands. When called without args, it returns current aliases. Note that TkCon makes some aliases for you (in slaves). Don't delete those.</dd> 
<dt><b>clear</b> ?<i>percentage</i>?</dt> 
<dd>Clears the text widget. Same as the &lt;<b>Control-l</b>&gt; binding, except this will accept a percentage of the buffer to clear (1-100, 100 default).</dd> 
<dt><b>dir</b> ?<i>-all</i>? ?<i>-full</i>? ?<i>-long</i>? ?<i>pattern</i> <i>pattern</i> ...?</dt> 
<dd>Cheap way to get directory listings. Uses glob style pattern matching.</dd> 
<dt><b>dump</b> <i>type</i> ?<i>-nocomplain</i>? ?<i>-filter pattern</i>? ?<b>--</b>? <i>pattern</i> ?<i>pattern</i> ...?</dt> 
<dd>The dump command provides a way for the user to spit out state information about the interpreter in a Tcl readable (and human readable) form. See <b>dump</b>(3tk) for details.</dd> 
<dt><b>echo</b> ?<i>arg</i> <i>arg</i> ...?</dt> 
<dd>Concatenates the args and spits the result to the console (stdout).</dd> 
<dt><b>edit</b> ?<i>-type type</i>? ?<i>-find str</i>? ?<i>-attach interp</i>? <i>arg</i></dt> 
<dd>Opens an editor with the data from arg. The optional type argument can be one of: <i>proc</i>, <i>var</i> or <i>file</i>. For proc or var, the arg may be a pattern.</dd> 
<dt><b>idebug</b> <i>command</i> ?<i>args</i>?</dt> 
<dd>Interactive debugging command. See <b>idebug</b>(3tk) for details.</dd> 
<dt><b>lremove</b> ?<i>-all</i>? ?<i>-regexp</i> <i>-glob</i>? <i>list</i> <i>items</i></dt> 
<dd>Removes one or more items from a list and returns the new list. If <i>-all</i> is specified, it removes all instances of each item in the list. If <i>-regexp</i> or <i>-glob</i> is specified, it interprets each item in the items list as a regexp or glob pattern to match against.</dd> 
<dt><b>less</b></dt> 
<dd>Aliased to <b>edit</b>.</dd> 
<dt><b>ls</b></dt> 
<dd>Aliased to <b>dir</b> <i>-full</i>.</dd> 
<dt><b>more</b></dt> 
<dd>Aliased to <b>edit</b>.</dd> 
<dt><b>observe</b> <i>type</i> ?<i>args</i>?</dt> 
<dd>This command provides passive runtime debugging output for variables and commands. See <b>observe</b>(3tk) for details.</dd> 
<dt><b>puts</b> (same options as always)</dt> 
<dd>Redefined to put the output into TkCon.</dd> 
<dt><b>tkcon</b> <i>method</i> ?<i>args</i>?</dt> 
<dd>Multi-purpose command. See <b>tkcon</b>(3tk) for details.</dd> 
<dt><b>tclindex</b> <i>?-extensions patternlist? ?-index TCL_BOOLEAN? ?-package TCL_BOOLEAN? ?dir1 dir2 ...?</i></dt> 
<dd>Convenience proc to update the &quot;<i>tclIndex</i>&quot; (controlled by <i>-index</i> switch) and/or &quot;<i>pkgIndex.tcl</i>&quot; (controlled by <i>-package</i> switch) file in the named directories based on the given pattern for files. It defaults to creating the &quot;<i>tclIndex</i>&quot; but not the &quot;<i>pkgIndex.tcl</i>&quot; file, with the directory defaulting to [pwd]. The extension defaults to *.tcl, with *.[info sharelibextension] added when <i>-package</i> is true.</dd> 
<dt><b>unalias</b> <i>cmd</i></dt> 
<dd>unaliases command.</dd> 
<dt><b>what</b> <i>string</i></dt> 
<dd>The what command will identify the word given in string in the Tcl environment and return a list of types that it was recognized as. Possible types are: alias, procedure, command, array variable, scalar variable, directory, file, widget, and executable. Used by procedures dump and which.</dd> 
<dt><b>which</b> <i>command</i></dt> 
<dd>Like the <b>which</b> command of Unix shells, this will tell you if a particular command is known, and if so, whether it is internal or external to the interpreter. If it is an internal command and there is a slot in <b>auto_index</b> for it, it tells you the file that <b>auto_index</b> would load. This does not necessarily mean that that is where the file came from, but if it were not in the interpreter previously, then that is where the command was found.</dd>
</dl>
<p>There are several procedures that I use as helpers that some may find helpful in there coding (i.e. expanding pathnames). Feel free to lift them from the code (but do assign proper attribution).</p> <h2>EXAMLPES</h2>
<p>Some examples of tkcon command line startup situations:</p> <pre><b>megawish</b> /usr/bin/tkcon <b>-exec</b> &quot;&quot; <b>-root</b> .tkcon <i>mainfile.tcl</i>
</pre><p>Use tkcon as a console for your <b>megawish</b> application. You can avoid starting the line with megawish if that is the default <b>wish</b> that TkCon would use. The <b>-root</b> ensures that tkcon will not conflict with the application root window.</p><pre><b>tkcon</b> <b>-font</b> &quot;Courier 12&quot; <b>-load</b> Tk
</pre><p>Use the courier font for TkCon and always load Tk in slave interpreters at startup.</p><pre><b>tkcon</b> <b>-rcfile</b> ~/.wishrc <b>-color-bg</b> white
</pre><p>Use the ~/.wishrc file as the resource file, and a white background for TkCon's text widgets.</p><h2>FILES</h2>
<p>TkCon will search for a resource file in &quot;<i>~/.tkconrc</i>&quot;. TkCon never sources the &quot;<i>~/.wishrc</i>&quot; file. The resource file is sourced by each new instance of the console. An example resource file is provided in <b>tkconrc</b>(5).</p> <h2>SEE ALSO</h2>
<p><b>dump</b>(3tk), <b>idebug</b>(3tk), <b>observe</b>(3tk), <b>text</b>(3tk), <b>tkcon</b>(3tk), <b>tkconrc</b>(5)</p> <h2>KEYWORDS</h2>
<p>Tk, console</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) Jeffrey Hobbs (jeff at hobbs.org)
</pre>
