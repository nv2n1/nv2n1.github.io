---

title: "perldl(1)"
name: "perldl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perldl/"
description: "perldl – Simple shell for PDL"
---

<p>perldl – Simple shell for PDL</p> <h2>SYNOPSIS</h2>
<p>Use PDL interactively:</p><pre><code>  bash$ perldl
  pdl&gt; $x = sequence(10) # or any other perl or PDL command
  
  bash$ pdl
  pdl&gt; print "Hello, world!\n"; 
  pdl&gt; with_time { print +($A-&gt;matmult($B))-&gt;info, "\n" } for 1..5;
  pdl&gt; gv $A, 'output.png' # uses GraphViz2 to show connected transforms etc
  pdl&gt; 1+1 # no output
  pdl&gt; do_print 1 # or put this in your .perldlrc - as of 2.099
  pdl&gt; 1+1; # no output, like MATLAB
  pdl&gt; 1+1
  2</code></pre><p>Run a script:</p><pre><code>  bash$ cat &gt; pdlscript
  #!/usr/bin/pdl
  print "Hello, world!\n";
  ...</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>perldl</b> is a simple shell (written in perl) for interactive use of PDL. It consists of a command-line interface that supports immediate interpretation of perl commands and expressions. Perl expressions, including PDL constructs, can be entered directly at the keyboard and are compiled and executed immediately. The syntax is not exactly identical to Perl, in that under most circumstances ending a line causes immediate execution of the command entered so far (no trailing ';' is required).</p>
<p>The synonym <b>pdl</b> is a compiled executable that is useful as a script interpreter using UNIX shebang (&quot;#!&quot;) syntax. This is useful for generating and re-executing command-journal files from <b>perldl</b>.</p>
<p>The <b>perldl</b> shell runs an initial startup file (&quot;~/.perldlrc&quot;) that can be used to pre-load perl modules or configure the global perl environment. It features a path mechanism for autoloading perl subroutines. There is a command-history mechanism, and several other useful features such as command preprocessing, shortcuts for commonly used commands such as &quot;print&quot;, and the ability to execute arbitrary code whenever a prompt is printed.</p>
<p>Depending on your configuration settings, <b>perldl</b> can be set to honor or ignore the ^D (end-of-file) character when sent from a terminal, or to attempt to do the Right Thing when a block construct spanning multiple lines is encountered.</p>
<p><b>perldl</b> and <b>pdl</b> support several command-line options, which are discussed near the end of this document.</p> <h3>Reference manual &amp; online help</h3>
<p>The PDL reference manual and online help are available from within <b>perldl</b>, using the <b>help</b> and <b>apropos</b> commands (which may also be abbreviated <b>?</b> and <b>??</b>.) The <b>help</b> command alone prints a summary of help syntax, and <b>help &lt;module-name&gt;</b> will print POD documentation from the module you mention (POD is the Perl format for embedding documentation in your perl code; see perlpod for details).</p>
<p>If you include POD documentation in your autoload subroutines (see <b>path mechanism</b> below), then both <b>help</b> and <b>apropos</b> will find it and be able to format and display it on demand.</p> <h3>History mechanism</h3>
<p>If you have the perl modules ReadLines and ReadKeys installed, then <b>perldl</b> supports a history and line-editing mechanism using editing keys similar to &quot;emacs&quot;. The last 500 commands are always stored in the file <i>.perldl_hist</i> in your home directory between sessions. Set $PERLDL::HISTFILESIZE to change the number of lines saved. The command &quot;l [number]&quot; shows you the last &quot;number&quot; commands you typed where &quot;number&quot; defaults to 20.</p>
<p>e.g.:</p>

<pre>   bash$ perldl
   ReadLines enabled
   pdl&gt; $x = rfits &quot;foo.fits&quot;
   BITPIX =  -32  size = 88504 pixels
   Reading  354016 bytes
   BSCALE =  &amp;&amp;  BZERO =
   pdl&gt; imag log($x+400)
   Displaying 299 x 296 image from 4.6939525604248 to 9.67116928100586 ...
</pre> <h3>Command execution</h3>
<p>If you enter a simple command at the <b>perldl</b> command line, it is immediately executed in a Perl eval(). The environment is almost identical to that within a perl script, with some important exceptions:</p>
<ul> <li>$_ is not preserved across lines <p>$_ is used to hold the command line for initial processing, so at the beginning of processing of each command line, $_ contains the command itself. Use variables other than $_ to store values across lines.</p> </li> <li>Scope is not preserved across lines <p>Each command line is executed in a separate &quot;eval&quot; block within perl, so scoping commands such as &quot;my&quot; and &quot;local&quot; may not perform exactly as expected -- in particular, if you declare a variable with &quot;my&quot;, it is local to the particular command line on which you typed the &quot;my&quot; command, which means that it will evaporate before the next prompt is printed. (You can use &quot;my&quot; variables in a multi-line block or to isolate values within a single command line, of course).</p> </li> <li>Execution is immediate <p>Under most circumstances, as soon as you end a line of input the line is parsed and executed. This breaks Perl's normal dependence on semicolons as command delimiters. For example, the two-line expression</p>  <pre>  print &quot;Hello &quot;,
     &quot;world&quot;;
    </pre> <p>prints the phrase &quot;Hello world&quot; in Perl, but (under most circumstances) &quot;Hello &quot; in <b>perldl</b>.</p> </li> <li>Multi-line execution <p>In multiline mode (which is enabled by default, see <b>Shell</b> <b>variables</b>, below), <b>perldl</b> searches for searches for block-like constructs with curly braces, parentheses, quotes, and related delimiters. If you leave such a construct open, <b>perldl</b> accepts more lines of input until you close the construct or explicitly end the multi-line expression with ^D. Following the example above, the phrase</p>  <pre>  { print &quot;Hello &quot;,
       &quot;world&quot;; }
    </pre> <p>will print &quot;Hello world&quot; from either Perl or (in multi-line mode) <b>perldl</b>.</p> <p><b>Warning</b>: The multi-line parsing uses Damian Conway's Text::Balanced module, which contains some flaws -- so it can be fooled by quote-like operators such as &quot;q/.../&quot;, included POD documentation, multi-line &quot;&lt;&lt;&quot; quotes, and some particularly bizarre-but-valid &quot;m/.../&quot; matches and &quot;s/.../.../&quot; substitutions. In such cases, use ^D to close out the multi-line construct and force compilation-and-execution.</p> </li>
</ul>
<p>If you want to preserve this behavior in a script (for example to replay a command journal file; see below on how to create one), you can use <b>pdl</b> instead of <b>perl</b> as the interpreter in the script's initial shebang line.</p> <h3>Terminating &quot;perldl&quot;</h3>
<p>A &quot;perldl&quot; session can be terminated with any of the commands &quot;quit&quot;, &quot;exit&quot; or the shorthands &quot;x&quot; or &quot;q&quot;. If EOF handling is switched on (the default) you can also type ^D at the command prompt.</p>
<p>If the command input is NOT a terminal (for example if you are running from a command journal file), then EOF will always terminate <b>perldl</b>.</p> <h3>Terminating commands (Ctrl-C handling)</h3>
<p>Commands executed within &quot;perldl&quot; can be terminated prematurely using &quot;Ctrl-C&quot; (or whichever key sequence sends an INT signal to the process on your terminal). Provided your PDL code does not ignore &quot;sigint&quot;s this should throw you back at the &quot;perldl&quot; command prompt:</p>

<pre>  pdl&gt; $result = start_lengthy_computation()
   &lt;Ctrl-C&gt;
  Ctrl-C detected
  pdl&gt;
</pre>
<p>As of 2.077, this requires Sys::SigAction to be installed (without that, and before 2.077, for Perl &gt;5.8 it didn't actually interrupt things).</p> <h3>Shortcuts and aliases</h3>
<ul> <li>The shell aliases &quot;p&quot; to be a convenient short form of &quot;print&quot;, e.g.  <pre>   pdl&gt; p ones 5,3
   [
    [1 1 1 1 1]
    [1 1 1 1 1]
    [1 1 1 1 1]
   ]
    </pre> </li> <li>&quot;q&quot; and &quot;x&quot; are short-hand for &quot;quit&quot;.</li> <li>&quot;l&quot; lists the history buffer  <pre>  pdl&gt; l # list last 20 commands
  pdl&gt; l 40 # list last 40 commands
    </pre> </li> <li>&quot;?&quot; is an alias for help  <pre>  pdl&gt; ? vars    # show information about ndarrays in current namespace
    </pre> </li> <li>&quot;??&quot; is an alias for apropos  <pre>  pdl&gt; ?? PDL::Doc
    </pre> </li> <li>help, apropos, usage and sig: all words after these commands are used verbatim and not evaluated by perl. So you can write, e.g.,  <pre>  pdl&gt; help help
    </pre> <p>instead of</p>  <pre>  pdl&gt; help 'help'
    </pre> </li> <li>&quot;with_time&quot; runs the following code-block, and tells you how long it took, in milliseconds. Requires Time::HiRes.  <pre>  pdl&gt; with_time { print +($A-&gt;matmult($B))-&gt;info, &quot;\n&quot; } for 1..5;
    </pre> </li> <li>&quot;gv&quot; uses &quot;pdumpgraph&quot; in PDL::Core etc to visualise the given ndarray, with all connected transformations, etc, into the given file. Requires Graph and GraphViz2.  <pre>  pdl&gt; gv $A, 'output.png'
    </pre> </li>
</ul> <h3>Command-line options</h3>
<p><b>perldl</b> and <b>pdl</b> support several command-line options to adjust the behavior of the session. Most of them are equivalent to commands that can be entered at the <b>pdl&gt;</b> prompt. They are:</p>
<dl> 
<dt>-glut</dt> 
<dd>Load OpenGL when starting the shell (the perl OpenGL module, which is available from CPAN must be installed). This enables readline event loop processing. Don't use with -tk.</dd> 
<dt>-tk</dt> 
<dd>Load Tk when starting the shell (the perl Tk module, which is available from CPAN must be installed). This enables readline event loop processing. Don't use with -glut.</dd> 
<dt>-f file</dt> 
<dd>Loads the file before processing any user input. Any errors during the execution of the file are fatal.</dd> 
<dt>-w</dt> 
<dd>Runs with warning messages (i.e. the normal perl &quot;-w&quot; warnings) turned-on.</dd> 
<dt>-M module</dt> 
<dd>Loads the module before processing any user input. Compare corresponding &quot;perl&quot; switch.</dd> 
<dt>-m module</dt> 
<dd>Unloads the module before processing any user input.</dd> 
<dt>-I directory</dt> 
<dd>Adds directory to the include path. (i.e. the @INC array) Compare corresponding &quot;perl&quot; switch.</dd> 
<dt>-V</dt> 
<dd>Prints a summary of PDL config. This information should be included with any PDL bug report. Compare corresponding &quot;perl&quot; switch.</dd>
</dl> <h3>The startup file <i>~/.perldlrc</i></h3>
<p>If the file <i>~/.perldlrc</i> is found it is sourced at start-up to load default modules, set shell variables, etc. If it is NOT found the distribution file <i>PDL/default.perldlrc</i> is read instead. This loads various modules considered useful by default, and which ensure compatibility with v1.11. If you don't like this and want a more streamlined set of your own favourite modules simple create your own <i>~/.perldlrc</i>. You may wish to start from the existing <i>PDL/default.perldlrc</i> as a template since it will not be sourced once you replace it with your own version.</p>
<p>To set even more local defaults the file <i>local.perldlrc</i> (in the current directory) is sourced if found. This lets you load modules and define subroutines for the project in the current directory.</p>
<p>The name is chosen specifically because it was found hidden files were NOT wanted in these circumstances.</p>
<p>The startup file should normally include &quot;use PDL::AutoLoader;&quot;, as many of the nicer interactive features won't work without it.</p> <h3>Shell variables</h3>
<p>Shell variables: (<i>Note</i>: if you don't like the defaults change them in <i>~/.perldlrc</i>)</p>
<ul> <li>$PERLDL::ESCAPE - default value '#' <p>Any line starting with this character is treated as a shell escape. The default value is chosen because it escapes the code from the standard perl interpreter.</p> </li> <li>$PERLDL::HISTFILESIZE - default value 500 <p>This is the number of lines of perldl shell command history to keep.</p> </li> <li>$PERLDL::PAGER - default value &quot;more&quot; <p>External program to filter the output of commands. Using &quot;more&quot; prints output one screenful at a time. On Unix, setting page(1) and $PERLDL::PAGER to &quot;tee -a outfile&quot; will keep a record of the output generated by subsequent perldl commands (without paging).</p> </li> <li>$PERLDL::PROMPT - default value 'pdl&gt; ' <p>Enough said But can also be set to a subroutine reference, e.g. $PERLDL::PROMPT = sub {join(':',(gmtime)[2,1,0]).'&gt; '} puts the current time into the prompt.</p> </li> <li>$PERLDL::MULTI - default value 1 <p>If this is set to a true value, then perldl will parse multi-line perl blocks: your input will not be executed until you finish a line with no outstanding group operators (such as quotes, blocks, parenthesis, or brackets) still active. Continuation lines have a different prompt that shows you what delimiters are still active.</p> <p>Note that this is not (yet!) a complete perl parser. In particular, Text::Balanced appears to be able to ignore quoting operatores like &quot;q/ ... /&quot; within a line, but not to be able to extend them across lines. Likewise, there is no support for the '&lt;&lt;' operator.</p> <p>Multiline conventional strings and {}, [], and () groupings are well supported.</p> </li> <li>$PERLDL::NO_EOF - default value 0 / 1 on MSWin32 <p>Protects against accidental use of &quot;^D&quot; from the terminal. If this is set to a true value, then you can't accidentally exit perldl by typing &quot;^D&quot;. If you set it to a value larger than 1 (and PERLDL::MULTI is set), then you can't use &quot;^D&quot; to exit multiline commands either. If you're piping commands in from a file or pipe, this variable has no effect.</p> </li> <li>$HOME <p>The user's home directory</p> </li> <li>$PERLDL::TERM <p>This is the Term::ReadLine object associated with the perldl shell. It can be used by routines called from perldl if your command is interactive.</p> </li> <li>$PDL::toolongtoprint <p>The maximal size pdls to print (defaults to 10,000 elements). This is not just a &quot;perldl&quot; variable but it is something that is usually needed in an interactive debugging session.</p> </li>
</ul> <h3>Executing scripts from the &quot;perldl&quot; prompt</h3>
<p>A useful idiom for developing perldl scripts or editing functions on-line is</p>

<pre>  pdl&gt; # emacs script &amp;
    -- add perldl code to script and save the file
  
  pdl&gt; do 'script'
</pre>
<p>-- substitute your favourite window-based editor for 'emacs' (you may also need to change the '&amp;' on non-Unix systems).</p>
<p>Running &quot;do 'script'&quot; again updates any variables and function definitions from the current version of 'script'.</p> <h3>Executing perldl scripts from the command line</h3>
<p>PDL scripts are just perl scripts that happen to use PDL (and possibly PDL::NiceSlice). But for the truly lazy, perldl can be invokes as a script interpreter. Because perldl is itself an interpreted perl script, most unices won't allow you to say &quot;#!/usr/bin/perldl&quot; at the top of your script.</p>
<p>Instead, say &quot;#!/usr/bin/pdl&quot; and your script will be executed exactly as if you typed it, line-by-line, into the perldl shell.</p> <h3>Command preprocessing</h3>
<p>NOTE: This feature is used by default by PDL::NiceSlice. See below for more about slicing at the &quot;perldl&quot; prompt</p>
<p>In some cases, it is convenient to process commands before they are sent to perl for execution. For example, this is the case where the shell is being presented to people unfamiliar with perl but who wish to take advantage of commands added locally (eg by automatically quoting arguments to certain commands).</p>
<p>*<i>NOTE</i>*: The preprocessing interface has changed from earlier versions! The old way using $PERLDL::PREPROCESS will still work but is strongly deprecated and might go away in the future.</p>
<p>You can enable preprocessing by registering a filter with the &quot;preproc_add&quot; function. &quot;preproc_add&quot; takes one argument which is the filter to be installed. A filter is a Perl code reference (usually set in a local configuration file) that will be called, with the current command string as argument, just prior to the string being executed by the shell. The modified string should be returned. Note that you can make &quot;perldl&quot; completely unusable if you fail to return the modified string; quitting is then your only option.</p>
<p>Filters can be removed from the preprocessing pipeline by calling &quot;preproc_del&quot; with the filter to be removed as argument. To find out if a filter is currently installed in the preprocessing pipeline use &quot;preproc_registered&quot;:</p>

<pre>  pdl&gt; preproc_add $myfilter unless preproc_registered $myfilter;
</pre>
<p>Previous versions of &quot;perldl&quot; used the variable $PERLDL::PREPROCESS. This will still work but should be avoided. Please change your scripts to use the &quot;preproc_add&quot; etc functions.</p>
<p>The following code would check for a call to function 'mysub' and bracket arguments with qw.</p>

<pre>  $filter = preproc_add sub {
     my $str = shift;
     $str =~ s/^\s+//;  # Strip leading space
     if ($str =~ /^mysub/) {
        my ($command, $arguments) = split(/\s+/,$str, 2);
        $str = &quot;$command qw( $arguments )&quot; 
        if (defined $arguments &amp;&amp; $arguments !~ /^qw/);
     };
     # Return the input string, modified as required
     return $str;
   };
</pre>
<p>This would convert:</p>

<pre>  pdl&gt; mysub arg1 arg2
</pre>
<p>to</p>

<pre>  pdl&gt; mysub qw( arg1 arg2 )
</pre>
<p>which Perl will understand as a list. Obviously, a little more effort is required to check for cases where the caller has supplied a normal list (and so does not require automatic quoting) or variable interpolation is required.</p>
<p>You can remove this preprocessor using the &quot;preproc_del&quot; function which takes one argument (the filter to be removed, it must be the same coderef that was returned from a previous &quot;preproc_add&quot; call):</p>

<pre>  pdl&gt; preproc_del $filter;
</pre>
<p>An example of actual usage can be found in the &quot;perldl&quot; script. Look at the function &quot;trans&quot; to see how the niceslicing preprocessor is enabled/disabled.</p> <h3>&quot;perldl&quot; and PDL::NiceSlice</h3>
<p>PDL::NiceSlice introduces a more convenient slicing syntax for ndarrays. In the current version of &quot;perldl&quot; niceslicing is enabled by default (if the required CPAN modules are installed on your machine).</p>
<p>At startup &quot;perldl&quot; will let you know if niceslicing is enabled. The startup message will contain info to this end, something like this:</p>

<pre>   perlDL shell v1.XX
    PDL comes with ABSOLUTELY NO WARRANTY. For details, see the file
    'COPYING' in the PDL distribution. This is free software and you
    are welcome to redistribute it under certain conditions, see
    the same file for details.
   ReadLines, NiceSlice  enabled
   Reading /home/csoelle/.perldlrc...
   Type 'demo' for online demos
   Loaded PDL v2.XX
</pre>
<p>When you get such a message that indicates &quot;NiceSlice&quot; is enabled you can use the enhanced slicing syntax:</p>

<pre>  pdl&gt; $x = sequence 10;
  pdl&gt; p $x(3:8:2)
</pre>
<p>For details consult PDL::NiceSlice.</p>
<p>PDL::NiceSlice installs a filter in the preprocessing pipeline (see above) to enable the enhanced slicing syntax. You can use a few commands in the &quot;perldl&quot; shell to switch this preprocessing on or off and also explicitly check the substitutions that the NiceSlice filter makes.</p>
<p>You can switch the PDL::NiceSlice filter on and off by typing</p>

<pre>  pdl&gt; trans # switch niceslicing on
</pre>
<p>and</p>

<pre>  pdl&gt; notrans # switch niceslicing off
</pre>
<p>respectively. The filter is on by default.</p>
<p>To see how your commands are translated switch reporting on:</p>

<pre>  pdl&gt; report 1;
  pdl&gt; p $x(3:8:2)
  processed p $x-&gt;slice([3,8,2])
  [3 5 7]
</pre>
<p>Similarly, switch reporting off as needed</p>

<pre>  pdl&gt; report 0;
  pdl&gt;  p $x(3:8:2)
  [3 5 7]
</pre>
<p>Reporting is off by default.</p> <h3>Automatically execute your own hooks</h3>
<p>The variable @PERLDL::AUTO is a simple list of perl code strings and/or code reference. It is used to define code to be executed automatically every time the user enters a new line.</p>
<p>A simple example would be to print the time of each command:</p>

<pre>  pdl&gt; push @PERLDL::AUTO,'print scalar(gmtime),&quot;\n&quot;'
  
  pdl&gt; print zeroes(3,3)
  Sun May  3 04:49:05 1998
  
  [
   [0 0 0]
   [0 0 0]
   [0 0 0]
  ]
  
  pdl&gt; print &quot;Boo&quot;
  Sun May  3 04:49:18 1998
  Boo
  pdl&gt;
</pre>
<p>Or to make sure any changes in the file 'local.perldlrc' are always picked up :-</p>

<pre>  pdl&gt; push @PERLDL::AUTO,&quot;do 'local.perldlrc'&quot;
</pre>
<p>This code can of course be put *in* 'local.perldlrc', but be careful :-) [Hint: add &quot;unless ($started++)&quot; to above to ensure it only gets done once!]</p>
<p>Another example application is as a hook for Autoloaders (e.g. PDL::AutoLoader) to add code too which allows them to automatically re-scan their files for changes. This is extremely convenient at the interactive command line. Since this hook is only in the shell it imposes no inefficiency on PDL scripts.</p>
<p>Finally note this is a very powerful facility - which means it should be used with caution!</p>
