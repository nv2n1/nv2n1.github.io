---

title: "texfot(1)"
name: "texfot"
section: "1"
letter: "t"
url: "/docs/linux/man/1-texfot/"
description: "texfot – run TeX, filtering online transcript for interesting messages"
---

<p>texfot – run TeX, filtering online transcript for interesting messages</p> <h2>SYNOPSIS</h2>
<pre><code>texfot [option]... texcmd [texarg...]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;texfot&quot; invokes <i>texcmd</i> with the given <i>texarg</i> arguments, filtering the online output for ``interesting'' messages. Its exit value is that of <i>texcmd</i>. Examples:</p>

<pre>  # Sample basic invocation:
  texfot pdflatex file.tex
  
  # Ordinarily the full output is copied to /tmp/fot.$UID before
  # filtering, but that can be omitted, or the filename changed:
  texfot --tee=/dev/null lualatex file.tex
  
  # Example of more complex engine invocation:
  texfot xelatex --recorder '\nonstopmode\input file'
</pre>
<p>Here is an example of what the output looks like (in its entirety) on an error-free run:</p>

<pre>  /path/to/texfot: invoking: pdflatex hello.ltx
  This is pdfTeX, Version 3.141592653-2.6-1.40.24 (TeX Live 2022) (preloaded format=pdflatex)
  Output written on hello.pdf (1 page, 94415 bytes).
</pre>
<p>Aside from its own options, described below, &quot;texfot&quot; just runs the given command with the given arguments (same approach to command line syntax as &quot;env&quot;, &quot;nice&quot;, &quot;timeout&quot;, etc.). Thus, &quot;texfot&quot; works with any engine and any command line options.</p>
<p>&quot;texfot&quot; does not look at the log file or any other possible output file(s); it only looks at the standard output and standard error from the command. stdout is processed first, then stderr. &quot;texfot&quot; writes all accepted lines to its stdout.</p>
<p>The messages shown are intended to be those which likely need action by the author: error messages, overfull and underfull boxes, undefined citations, missing characters from fonts, etc.</p> <h2>FLOW OF OPERATION</h2>
<p>Here is the order in which lines of output are checked:</p>
<dl> 
<dt>1.</dt> 
<dd>If the ``next line'' needs to be printed (see below), print it.</dd> 
<dt>2.</dt> 
<dd>Otherwise, if the line matches any user-supplied list of regexps to accept (given with &quot;--accept&quot;, see below), in that order, print it.</dd> 
<dt>3.</dt> 
<dd>Otherwise, if the line matches the built-in list of regexps to ignore, or any user-supplied list of regexps to ignore (given with &quot;--ignore&quot;, see below), in that order, ignore it.</dd> 
<dt>4.</dt> 
<dd>Otherwise, if the line matches the list of regexps for which the next line (two lines in all) should be shown, show this line and set the ``next line'' flag for the next time around the loop. Examples are the common &quot;!&quot; and &quot;filename:lineno:&quot; error messages, which are generally followed by a line with specific detail about the error.</dd> 
<dt>5.</dt> 
<dd>Otherwise, if the line matches the list of regexps to show, show it.</dd> 
<dt>6.</dt> 
<dd>Otherwise, the default: if the line came from stdout, ignore it; if the line came from stderr, print it (to stdout), with the prefix &quot;[stderr] &quot;. This distinction is made because TeX engines write relatively few messages to stderr, and it's likely that any such should be considered.</dd>
</dl>
<p>Once a particular check matches, the program moves on to process the next line.</p>
<p>&quot;texfot&quot; matches exclusively line-by-line; however, TeX itself folds output lines, typically at column 79. This means matches might fail because the text being matched was split over two lines. To work around this, you can effectively turn off TeX's folding by setting the &quot;max_print_line&quot; parameter to a large number, either in the environment or on the command:</p>

<pre>  # When errors are missed due to TeX's folding of lines:
  texfot pdftex --cnf-line max_print_line=999 file.tex
  
  # Equivalently:
  env max_print_line=999 texfot pdftex file.tex
</pre>
<p>Don't hesitate to peruse the source to the script, which is essentially a straightforward loop matching against the different lists as above. You can see the exact regexps being matched in the different categories in the source.</p>
<p>Incidentally, although nothing in this basic operation is specific to TeX engines, all the regular expressions included in the program are specific to TeX. So in practice the program isn't useful except with TeX engines, although it would be easy enough to adapt it (if there was anything else as verbose as TeX to make that useful).</p> <h2>OPTIONS</h2>
<p>The following are the options to &quot;texfot&quot; itself (not the TeX engine being invoked; consult the engine documentation or &quot;--help&quot; output for that).</p>
<p>The first non-option terminates &quot;texfot&quot;'s option parsing, and the remainder of the command line is invoked as the TeX command, without further parsing. For example, &quot;texfot --debug tex --debug&quot; will output debugging information from both &quot;texfot&quot; and &quot;tex&quot;. TeX engines, unlike many standard programs, require that options be specified before the input filename or text.</p>
<p>Options may start with either - or --, and may be unambiguously abbreviated. It is best to use the full option name in scripts, though, to avoid possible collisions with new options in the future.</p>
<dl> 
<dt>&quot;--accept&quot; <i>regexp</i></dt> 
<dd>Accept lines in the TeX output matching (Perl) <i>regexp</i>. Can be repeated. This list is checked first, so any and all matches will be shown, regardless of other options. These regexps are not automatically anchored (or otherwise altered), simply used as-is.</dd> 
<dt>&quot;--debug&quot;</dt> 
 
<dt>&quot;--no-debug&quot;</dt> 
<dd>Output (or not) what the program is doing to standard error; off by default.</dd> 
<dt>&quot;--ignore&quot; <i>regexp</i></dt> 
<dd>Ignore lines in the TeX output matching (Perl) <i>regexp</i>. Can be repeated. Adds to the default set of ignore regexps rather than replacing. Like the acceptance regexps, these are not automatically anchored (or otherwise altered).</dd> 
<dt>&quot;--interactive&quot;</dt> 
 
<dt>&quot;--no-interactive&quot;</dt> 
<dd>By default, standard input to the TeX process is closed so that TeX's interactive mode (waiting for input upon error, the &quot;*&quot; prompt, etc.) is never entered. Giving &quot;--interactive&quot; allows interaction to happen.</dd> 
<dt>&quot;--quiet&quot;</dt> 
 
<dt>&quot;--no-quiet&quot;</dt> 
<dd>By default, the TeX command being invoked is reported on standard output; &quot;--quiet&quot; omits that reporting. To get a completely silent run, redirect standard output: &quot;texfot ... &gt;/dev/null&quot;. (The only messages to standard error should be errors from &quot;texfot&quot; itself, so it shouldn't be necessary to redirect that, but of course that could be done as well.)</dd> 
<dt>&quot;--stderr&quot;</dt> 
 
<dt>&quot;--no-stderr&quot;</dt> 
<dd>The default is for &quot;texfot&quot; to report everything written to stderr by the TeX command (on stdout). &quot;--no-stderr&quot; omits that reporting. (Some programs, &quot;dvisvgm&quot; is one, can be rather verbose on stderr.)</dd> 
<dt>&quot;--tee&quot; <i>file</i></dt> 
<dd>By default, the output being filtered is &quot;tee&quot;-ed, before filtering, to make it easy to check the full output in case of problems. <p>The default <i>file</i> is &quot;$TMPDIR/fot.&quot;<i>uid</i>; if &quot;TMPDIR&quot; is not set, &quot;TMP&quot; is used if set; if neither is set, the default directory is &quot;/tmp&quot;. For example: &quot;/tmp/fot.1001&quot;. The <i>uid</i> suffix is the effective userid of the process, appended for basic avoidance of collisions between different users on the same system.</p> <p>This option allows specifying a different file. Use &quot;--tee /dev/null&quot; to discard the original output.</p> </dd> 
<dt>&quot;--version&quot;</dt> 
<dd>Output version information and exit successfully.</dd> 
<dt>&quot;--help&quot;</dt> 
<dd>Display this help and exit successfully.</dd>
</dl> <h2>RATIONALE</h2>
<p>I wrote this because, in my work as a TUGboat editor (&lt;https://tug.org/TUGboat&gt;, article submissions always welcome!), I run and rerun many documents, many times each. It was easy to lose warnings I needed to see in the mass of unvarying and uninteresting output from TeX, such as style files being read and fonts being used. I wanted to see all and only those messages which needed some action by me.</p>
<p>I found some other programs of a similar nature, the LaTeX package &quot;silence&quot;, and plenty of other (La)TeX wrappers, but it seemed none of them did what I wanted. Either they read the log file (I wanted to look at only the online output), or they output more, or less, than I wanted, or they required invoking TeX differently (I wanted to keep my build process exactly the same, most critically the TeX invocation, which can get complicated). Hence I wrote this little script.</p>
<p>Here are some keywords if you want to explore other options: texloganalyser, pydflatex, logfilter, latexmk, rubber, arara, and searching for &quot;log&quot; at &lt;https://ctan.org/search&gt;.</p>
<p>&quot;texfot&quot; is written in Perl, and runs on Unix. It may work on Windows if Perl and other software is installed, but I don't use Windows and don't support &quot;texfot&quot; there.</p>
<p>The name comes from the &quot;trip.fot&quot; and &quot;trap.fot&quot; files that are part of Knuth's trip and trap torture tests, which record the online output from the programs. I am not sure what &quot;fot&quot; stands for in trip and trap, but I can pretend that it stands for &quot;filter online transcript&quot; in the present case :).</p> <h2>AUTHORS AND COPYRIGHT</h2>
<p>This script and its documentation were written by Karl Berry and both are released to the public domain. Email &quot;karl@freefriends.org&quot; with bug reports. It has no home page beyond the package page on CTAN: &lt;https://ctan.org/pkg/texfot&gt;.</p>

<pre>  $Id: texfot,v 1.54 2026/01/05 17:14:08 karl Exp $
</pre>
