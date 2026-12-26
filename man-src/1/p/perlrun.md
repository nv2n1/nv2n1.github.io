---

title: "perlrun(1)"
name: "perlrun"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlrun/"
description: "perlrun – how to execute the Perl interpreter"
---

<p>perlrun – how to execute the Perl interpreter</p> <h2>SYNOPSIS</h2>
<pre><code>perl [ -gsTtuUWX ] [ -h?v ] [ -V[:configvar] ] [ -cw ] [ -d[t][:debugger] ] [ -D[number/list] ] [ -pna ] [ -Fpattern ] [ -l[octal] ] [ -0[octal/hexadecimal] ] [ -Idir ] [ -m[-]module ] [ -M[-]'module...' ] [ -f ] [ -C [number/list] ] [ -S ] [ -x[dir] ] [ -i[extension] ] [ [-e|-E] 'command' ] [ -- ] [ programfile ] [ argument ]...</code></pre><h2>DESCRIPTION</h2>
<p>The normal way to run a Perl program is by making it directly executable, or else by passing the name of the source file as an argument on the command line. (An interactive Perl environment is also possible--see perldebug for details on how to do that.) Upon startup, Perl looks for your program in one of the following places:</p>
<dl> 
<dt>1.</dt> 
<dd>Specified line by line via -e or -E switches on the command line.</dd> 
<dt>2.</dt> 
<dd>Contained in the file specified by the first filename on the command line. (Note that systems supporting the &quot;#!&quot; notation invoke interpreters this way. See &quot;Location of Perl&quot;.)</dd> 
<dt>3.</dt> 
<dd>Passed in implicitly via standard input. This works only if there are no filename arguments--to pass arguments to a STDIN-read program you must explicitly specify a &quot;-&quot; for the program name.</dd>
</dl>
<p>With methods 2 and 3, Perl starts parsing the input file from the beginning, unless you've specified a &quot;-x&quot; switch, in which case it scans for the first line starting with &quot;#!&quot; and containing the word &quot;perl&quot;, and starts there instead. This is useful for running a program embedded in a larger message. (In this case you would indicate the end of the program using the &quot;__END__&quot; token.)</p>
<p>The &quot;#!&quot; line is always examined for switches as the line is being parsed. Thus, if you're on a machine that allows only one argument with the &quot;#!&quot; line, or worse, doesn't even recognize the &quot;#!&quot; line, you still can get consistent switch behaviour regardless of how Perl was invoked, even if &quot;-x&quot; was used to find the beginning of the program.</p>
<p>Because historically some operating systems silently chopped off kernel interpretation of the &quot;#!&quot; line after 32 characters, some switches may be passed in on the command line, and some may not; you could even get a &quot;-&quot; without its letter, if you're not careful. You probably want to make sure that all your switches fall either before or after that 32-character boundary. Most switches don't actually care if they're processed redundantly, but getting a &quot;-&quot; instead of a complete switch could cause Perl to try to execute standard input instead of your program. And a partial -I switch could also cause odd results.</p>
<p>Some switches do care if they are processed twice, for instance combinations of -l and -0. Either put all the switches after the 32-character boundary (if applicable), or replace the use of <b>-0</b><i>digits</i> by &quot;BEGIN{ $/ = &quot;\0digits&quot;; }&quot;.</p>
<p>Parsing of the &quot;#!&quot; switches starts wherever &quot;perl&quot; is mentioned in the line. The sequences &quot;-*&quot; and &quot;- &quot; are specifically ignored so that you could, if you were so inclined, say</p>

<pre>    #!/bin/sh
    #! -*- perl -*- -p
    eval 'exec perl -x -wS $0 ${1+&quot;$@&quot;}'
        if 0;
</pre>
<p>to let Perl see the &quot;-p&quot; switch.</p>
<p>A similar trick involves the <i>env</i> program, if you have it.</p>

<pre>    #!/usr/bin/env perl
</pre>
<p>The examples above use a relative path to the perl interpreter, getting whatever version is first in the user's path. If you want a specific version of Perl, say, perl5.14.1, you should place that directly in the &quot;#!&quot; line's path.</p>
<p>If the &quot;#!&quot; line does not contain the word &quot;perl&quot; nor the word &quot;indir&quot;, the program named after the &quot;#!&quot; is executed instead of the Perl interpreter. This is slightly bizarre, but it helps people on machines that don't do &quot;#!&quot;, because they can tell a program that their SHELL is <i>/usr/bin/perl</i>, and Perl will then dispatch the program to the correct interpreter for them.</p>
<p>After locating your program, Perl compiles the entire program to an internal form. If there are any compilation errors, execution of the program is not attempted. (This is unlike the typical shell script, which might run part-way through before finding a syntax error.)</p>
<p>If the program is syntactically correct, it is executed. If the program runs off the end without hitting an <b>exit()</b> or <b>die()</b> operator, an implicit exit(0) is provided to indicate successful completion.</p> <h3>#! and quoting on non-Unix systems</h3>
<p>Unix's &quot;#!&quot; technique can be simulated on other systems:</p>
<dl> 
<dt>OS/2</dt> 
<dd>Put  <pre>    extproc perl -S -your_switches
    </pre> <p>as the first line in &quot;*.cmd&quot; file (&quot;-S&quot; due to a bug in cmd.exe's `extproc' handling).</p> </dd> 
<dt>MS-DOS</dt> 
<dd>Create a batch file to run your program, and codify it in &quot;ALTERNATE_SHEBANG&quot; (see the <i>dosish.h</i> file in the source distribution for more information).</dd> 
<dt>Win95/NT</dt> 
<dd>The Win95/NT installation, when using the ActiveState installer for Perl, will modify the Registry to associate the <i>.pl</i> extension with the perl interpreter. If you install Perl by other means (including building from the sources), you may have to modify the Registry yourself. Note that this means you can no longer tell the difference between an executable Perl program and a Perl library file.</dd> 
<dt>VMS</dt> 
<dd>Put  <pre> $ perl -mysw 'f$env(&quot;procedure&quot;)' 'p1' 'p2' 'p3' 'p4' 'p5' 'p6' 'p7' 'p8' !
 $ exit++ + ++$status != 0 and $exit = $status = undef;
    </pre> <p>at the top of your program, where <b>-mysw</b> are any command line switches you want to pass to Perl. You can now invoke the program directly, by saying &quot;perl program&quot;, or as a DCL procedure, by saying @program (or implicitly via <i>DCL$PATH</i> by just using the name of the program).</p> <p>This incantation is a bit much to remember, but Perl will display it for you if you say &quot;perl &quot;-V:startperl&quot;&quot;.</p> </dd>
</dl>
<p>Command-interpreters on non-Unix systems have rather different ideas on quoting than Unix shells. You'll need to learn the special characters in your command-interpreter (&quot;*&quot;, &quot;\&quot; and &quot;&quot;&quot; are common) and how to protect whitespace and these characters to run one-liners (see -e below).</p>
<p>On some systems, you may have to change single-quotes to double ones, which you must <i>not</i> do on Unix or Plan 9 systems. You might also have to change a single % to a %%.</p>
<p>For example:</p>

<pre>    # Unix
    perl -e 'print &quot;Hello world\n&quot;'
    # MS-DOS, etc.
    perl -e &quot;print \&quot;Hello world\n\&quot;&quot;
    # VMS
    perl -e &quot;print &quot;&quot;Hello world\n&quot;&quot;&quot;
</pre>
<p>The problem is that none of this is reliable: it depends on the command and it is entirely possible neither works. If <i>4DOS</i> were the command shell, this would probably work better:</p>

<pre>    perl -e &quot;print &lt;Ctrl-x&gt;&quot;Hello world\n&lt;Ctrl-x&gt;&quot;&quot;
</pre>
<p><b>CMD.EXE</b> in Windows NT slipped a lot of standard Unix functionality in when nobody was looking, but just try to find documentation for its quoting rules.</p>
<p>There is no general solution to all of this. It's just a mess.</p> <h3>Location of Perl</h3>
<p>It may seem obvious to say, but Perl is useful only when users can easily find it. When possible, it's good for both <i>/usr/bin/perl</i> and <i>/usr/local/bin/perl</i> to be symlinks to the actual binary. If that can't be done, system administrators are strongly encouraged to put (symlinks to) perl and its accompanying utilities into a directory typically found along a user's PATH, or in some other obvious and convenient place.</p>
<p>In this documentation, &quot;#!/usr/bin/perl&quot; on the first line of the program will stand in for whatever method works on your system. You are advised to use a specific path if you care about a specific version.</p>

<pre>    #!/usr/local/bin/perl5.14
</pre>
<p>or if you just want to be running at least version, place a statement like this at the top of your program:</p>

<pre>    use v5.14;
</pre> <h3>Command Switches</h3>
<p>As with all standard commands, a single-character switch may be clustered with the following switch, if any.</p>

<pre>    #!/usr/bin/perl -spi.orig   # same as -s -p -i.orig
</pre>
<p>A &quot;--&quot; signals the end of options and disables further option processing. Any arguments after the &quot;--&quot; are treated as filenames and arguments.</p>
<p>Switches include:</p>
<dl> 
<dt><b>-0</b>[<i>octal/hexadecimal</i>]</dt> 
<dd>specifies the input record separator ($/) as an octal or hexadecimal number. If there are no digits, the null character is the separator. Other switches may precede or follow the digits. For example, if you have a version of <i>find</i> which can print filenames terminated by the null character, you can say this:  <pre>    find . -name '*.orig' -print0 | perl -n0e unlink
    </pre> <p>The special value 00 will cause Perl to slurp files in paragraph mode.</p> <p>Any value 0400 or above will cause Perl to slurp files whole, but by convention the value 0777 is the one normally used for this purpose. The &quot;-g&quot; flag is a simpler alias for it.</p> <p>You can also specify the separator character using hexadecimal notation: <b>-0x</b><b><i>HHH...</i></b>, where the &quot;<i>H</i>&quot; are valid hexadecimal digits. Unlike the octal form, this one may be used to specify any Unicode character, even those beyond 0xFF. So if you <i>really</i> want a record separator of 0777, specify it as <b>-0x1FF</b>. (This means that you cannot use the &quot;-x&quot; option with a directory name that consists of hexadecimal digits, or else Perl will think you have specified a hex number to <b>-0</b>.)</p> </dd> 
<dt><b>-a</b></dt> 
<dd>turns on autosplit mode when used with a &quot;-n&quot; or &quot;-p&quot;. An implicit split command to the @F array is done as the first thing inside the implicit while loop produced by the &quot;-n&quot; or &quot;-p&quot;.  <pre>    perl -ane 'print pop(@F), &quot;\n&quot;;'
    </pre> <p>is equivalent to</p>  <pre>    while (&lt;&gt;) {
        @F = split(' ');
        print pop(@F), &quot;\n&quot;;
    }
    </pre> <p>An alternate delimiter may be specified using -F.</p> <p><b>-a</b> implicitly sets &quot;-n&quot;.</p> </dd> 
<dt><b>-C [</b><b><i>number/list</i></b><b>]</b></dt> 
<dd>The <b>-C</b> flag controls some of the Perl Unicode features. <p>As of 5.8.1, the <b>-C</b> can be followed either by a number or a list of option letters. The letters, their numeric values, and effects are as follows; listing the letters is equal to summing the numbers.</p>  <pre>    I     1   STDIN is assumed to be in UTF-8
    O     2   STDOUT will be in UTF-8
    E     4   STDERR will be in UTF-8
    S     7   I + O + E
    i     8   UTF-8 is the default PerlIO layer for input streams
    o    16   UTF-8 is the default PerlIO layer for output streams
    D    24   i + o
    A    32   the @ARGV elements are expected to be strings encoded
              in UTF-8
    L    64   normally the &quot;IOEioA&quot; are unconditional, the L makes
              them conditional on the locale environment variables
              (the LC_ALL, LC_CTYPE, and LANG, in the order of
              decreasing precedence) -- if the variables indicate
              UTF-8, then the selected &quot;IOEioA&quot; are in effect
    a   256   Set ${^UTF8CACHE} to -1, to run the UTF-8 caching
              code in debugging mode.
    </pre> <p>For example, <b>-COE</b> and <b>-C6</b> will both turn on UTF-8-ness on both STDOUT and STDERR. Repeating letters is just redundant, not cumulative nor toggling.</p> <p>The &quot;io&quot; options mean that any subsequent <b>open()</b> (or similar I/O operations) in main program scope will have the &quot;:utf8&quot; PerlIO layer implicitly applied to them, in other words, UTF-8 is expected from any input stream, and UTF-8 is produced to any output stream. This is just the default set via &quot;${^OPEN}&quot;, with explicit layers in <b>open()</b> and with <b>binmode()</b> one can manipulate streams as usual. This has no effect on code run in modules.</p> <p><b>-C</b> on its own (not followed by any number or option list), or the empty string &quot;&quot; for the &quot;PERL_UNICODE&quot; environment variable, has the same effect as <b>-CSDL</b>. In other words, the standard I/O handles and the default open() layer are UTF-8-fied <i>but</i> only if the locale environment variables indicate a UTF-8 locale. This behaviour follows the <i>implicit</i> (and problematic) UTF-8 behaviour of Perl 5.8.0. (See &quot;UTF-8 no longer default under UTF-8 locales&quot; in perl581delta.)</p> <p>You can use <b>-C0</b> (or &quot;0&quot; for &quot;PERL_UNICODE&quot;) to explicitly disable all the above Unicode features.</p> <p>The read-only magic variable &quot;${^UNICODE}&quot; reflects the numeric value of this setting. This variable is set during Perl startup and is thereafter read-only. If you want runtime effects, use the three-arg <b>open()</b> (see &quot;open&quot; in perlfunc), the two-arg <b>binmode()</b> (see &quot;binmode&quot; in perlfunc), and the &quot;open&quot; pragma (see open).</p> <p>(In Perls earlier than 5.8.1 the <b>-C</b> switch was a Win32-only switch that enabled the use of Unicode-aware &quot;wide system call&quot; Win32 APIs. This feature was practically unused, however, and the command line switch was therefore &quot;recycled&quot;.)</p> <p><b>Note:</b> Since perl 5.10.1, if the <b>-C</b> option is used on the &quot;#!&quot; line, it must be specified on the command line as well, since the standard streams are already set up at this point in the execution of the perl interpreter. You can also use <b>binmode()</b> to set the encoding of an I/O stream.</p> </dd> 
<dt><b>-c</b></dt> 
<dd>causes Perl to check the syntax of the program and then exit without executing it. Actually, it <i>will</i> execute any &quot;BEGIN&quot;, &quot;UNITCHECK&quot;, or &quot;CHECK&quot; blocks and any &quot;use&quot; statements: these are considered as occurring outside the execution of your program. &quot;INIT&quot; and &quot;END&quot; blocks, however, will be skipped. <p>If the syntax check is successful perl will exit with a status of zero and report &quot;<i>yourprogram</i> syntax OK&quot;. On failure perl will print any detected errors and exit with a non-zero status.</p> </dd> 
<dt><b>-d</b></dt> 
 
<dt><b>-dt</b></dt> 
<dd>runs the program under the Perl debugger. See perldebug. If <b>t</b> is specified, &quot;PERL5DB_THREADED=1&quot; is set in the environment to indicate to the debugger that threads will be used in the code being debugged.</dd> 
<dt><b>-d:</b><i>MOD[=bar,baz]</i></dt> 
 
<dt><b>-dt:</b><i>MOD[=bar,baz]</i></dt> 
<dd>runs the program under the control of a debugging, profiling, or tracing module installed as &quot;Devel::<i>MOD</i>&quot;. E.g., <b>-d:DProf</b> executes the program using the &quot;Devel::DProf&quot; profiler. As with the -M flag, options may be passed to the &quot;Devel::<i>MOD</i>&quot; package where they will be received and interpreted by the &quot;Devel::<i>MOD</i>::import&quot; routine. Again, like <b>-M</b>, use -<b>-d:-</b><b><i>MOD</i></b> to call &quot;Devel::<i>MOD</i>::unimport&quot; instead of import. The comma-separated list of options must follow a &quot;=&quot; character. If <b>t</b> is specified, it indicates to the debugger that threads will be used in the code being debugged. See perldebug.</dd> 
<dt><b>-D</b><i>letters</i></dt> 
 
<dt><b>-D</b><i>number</i></dt> 
<dd>sets debugging flags. This switch is enabled only if your perl binary has been built with debugging enabled: normal production perls won't have been. <p>For example, to watch how perl executes your program, use <b>-Dtls</b>. Another nice value is <b>-Dx</b>, which lists your compiled syntax tree, and <b>-Dr</b> displays compiled regular expressions; the format of the output is explained in perldebguts.</p> <p>As an alternative, specify a number instead of list of letters (e.g., <b>-D14</b> is equivalent to <b>-Dtls</b>):</p>  <pre>         1  p  Tokenizing and parsing (with v, displays parse
               stack)
         2  s  Stack snapshots (with v, displays all stacks)
         4  l  Context (loop) stack processing
         8  t  Trace execution
        16  o  Method and overloading resolution
        32  c  String/numeric conversions
        64  P  Print profiling info, source file input state
       128  m  Memory and SV allocation
       256  f  Format processing
       512  r  Regular expression parsing and execution
      1024  x  Syntax tree dump
      2048  u  Tainting checks
      4096  U  Unofficial, User hacking (reserved for private,
               unreleased use)
      8192  h  Show hash randomization debug output (changes to
               PL_hash_rand_bits and their origin)
     16384  X  Scratchpad allocation
     32768  D  Cleaning up
     65536  S  Op slab allocation
    131072  T  Tokenizing
    262144  R  Include reference counts of dumped variables
               (eg when using -Ds)
    524288  J  show s,t,P-debug (don't Jump over) on opcodes within
               package DB
   1048576  v  Verbose: use in conjunction with other flags to
               increase the verbosity of the output.  Is a no-op on
               many of the other flags
   2097152  C  Copy On Write
   4194304  A  Consistency checks on internal structures
   8388608  q  quiet - currently only suppresses the &quot;EXECUTING&quot;
               message
  16777216  M  trace smart match resolution
  33554432  B  dump suBroutine definitions, including special
               Blocks like BEGIN
  67108864  L  trace Locale-related info; what gets output is very
               subject to change
 134217728  i  trace PerlIO layer processing.  Set PERLIO_DEBUG to
               the filename to trace to.
 268435456  y  trace y///, tr/// compilation and execution
    </pre> <p>All these flags require <b>-DDEBUGGING</b> when you compile the Perl executable (but see &quot;:opd&quot; in Devel::Peek or &quot;'debug' mode&quot; in re which may change this). See the <i>INSTALL</i> file in the Perl source distribution for how to do this.</p> <p>If you're just trying to get a print out of each line of Perl code as it executes, the way that &quot;sh -x&quot; provides for shell scripts, you can't use Perl's <b>-D</b> switch. Instead do this</p>  <pre>  # If you have &quot;env&quot; utility
  env PERLDB_OPTS=&quot;NonStop=1 AutoTrace=1 frame=2&quot; perl -dS program
  # Bourne shell syntax
  $ PERLDB_OPTS=&quot;NonStop=1 AutoTrace=1 frame=2&quot; perl -dS program
  # csh syntax
  % (setenv PERLDB_OPTS &quot;NonStop=1 AutoTrace=1 frame=2&quot;; perl -dS program)
    </pre> <p>See perldebug for details and variations.</p> </dd> 
<dt><b>-e</b> <i>commandline</i></dt> 
<dd>may be used to enter one line of program. If <b>-e</b> is given, Perl will not look for a filename in the argument list. Multiple <b>-e</b> commands may be given to build up a multi-line script. Make sure to use semicolons where you would in a normal program.</dd> 
<dt><b>-E</b> <i>commandline</i></dt> 
<dd>behaves just like -e, except that it implicitly enables all optional features and builtin functions (in the main compilation unit). See feature and builtin.</dd> 
<dt><b>-f</b></dt> 
<dd>Disable executing <i>$Config</i><i>{sitelib}/sitecustomize.pl</i> at startup. <p>Perl can be built so that it by default will try to execute <i>$Config</i><i>{sitelib}/sitecustomize.pl</i> at startup (in a BEGIN block). This is a hook that allows the sysadmin to customize how Perl behaves. It can for instance be used to add entries to the @INC array to make Perl find modules in non-standard locations.</p> <p>Perl actually inserts the following code:</p>  <pre>    BEGIN {
        do { local $!; -f &quot;$Config{sitelib}/sitecustomize.pl&quot;; }
            &amp;&amp; do &quot;$Config{sitelib}/sitecustomize.pl&quot;;
    }
    </pre> <p>Since it is an actual &quot;do&quot; (not a &quot;require&quot;), <i>sitecustomize.pl</i> doesn't need to return a true value. The code is run in package &quot;main&quot;, in its own lexical scope. However, if the script dies, $@ will not be set.</p> <p>The value of $Config{sitelib} is also determined in C code and not read from &quot;Config.pm&quot;, which is not loaded.</p> <p>The code is executed <i>very</i> early. For example, any changes made to @INC will show up in the output of `perl -V`. Of course, &quot;END&quot; blocks will be likewise executed very late.</p> <p>To determine at runtime if this capability has been compiled in your perl, you can check the value of $Config{usesitecustomize}.</p> </dd> 
<dt><b>-F</b><i>pattern</i></dt> 
<dd>specifies the pattern to split on for &quot;-a&quot;. The pattern may be surrounded by &quot;//&quot;, &quot;&quot;, or '', otherwise it will be put in single quotes. You can't use literal whitespace or NUL characters in the pattern. <p><b>-F</b> implicitly sets both &quot;-a&quot; and &quot;-n&quot;.</p> </dd> 
<dt><b>-g</b></dt> 
<dd>undefines the input record separator ($/) and thus enables the slurp mode. In other words, it causes Perl to read whole files at once, instead of line by line. <p>This flag is a simpler alias for -0777.</p> <p>Mnemonics: gobble, grab, gulp.</p> </dd> 
<dt><b>-h</b></dt> 
<dd>prints a summary of the options.</dd> 
<dt><b>-?</b></dt> 
<dd>synonym for <b>-h</b>: prints a summary of the options.</dd> 
<dt><b>-i</b>[<i>extension</i>]</dt> 
<dd>specifies that files processed by the &quot;&lt;&gt;&quot; construct are to be edited in-place. It does this by renaming the input file, opening the output file by the original name, and selecting that output file as the default for <b>print()</b> statements. The extension, if supplied, is used to modify the name of the old file to make a backup copy, following these rules: <p>If no extension is supplied, and your system supports it, the original <i>file</i> is kept open without a name while the output is redirected to a new file with the original <i>filename</i>. When perl exits, cleanly or not, the original <i>file</i> is unlinked.</p> <p>If the extension doesn't contain a &quot;*&quot;, then it is appended to the end of the current filename as a suffix. If the extension does contain one or more &quot;*&quot; characters, then each &quot;*&quot; is replaced with the current filename. In Perl terms, you could think of this as:</p>  <pre>    ($backup = $extension) =~ s/\*/$file_name/g;
    </pre> <p>This allows you to add a prefix to the backup file, instead of (or in addition to) a suffix:</p>  <pre> $ perl -pi'orig_*' -e 's/bar/baz/' fileA  # backup to
                                           # 'orig_fileA'
    </pre> <p>Or even to place backup copies of the original files into another directory (provided the directory already exists):</p>  <pre> $ perl -pi'old/*.orig' -e 's/bar/baz/' fileA  # backup to
                                               # 'old/fileA.orig'
    </pre> <p>These sets of one-liners are equivalent:</p>  <pre> $ perl -pi -e 's/bar/baz/' fileA          # overwrite current file
 $ perl -pi'*' -e 's/bar/baz/' fileA       # overwrite current file
 $ perl -pi'.orig' -e 's/bar/baz/' fileA   # backup to 'fileA.orig'
 $ perl -pi'*.orig' -e 's/bar/baz/' fileA  # backup to 'fileA.orig'
    </pre> <p>From the shell, saying</p>  <pre>    $ perl -p -i.orig -e &quot;s/foo/bar/; ... &quot;
    </pre> <p>is the same as using the program:</p>  <pre>    #!/usr/bin/perl -pi.orig
    s/foo/bar/;
    </pre> <p>which is equivalent to</p>  <pre>    #!/usr/bin/perl
    $extension = '.orig';
    LINE: while (&lt;&gt;) {
        if ($ARGV ne $oldargv) {
            if ($extension !~ /\*/) {
                $backup = $ARGV . $extension;
            }
            else {
                ($backup = $extension) =~ s/\*/$ARGV/g;
            }
            rename($ARGV, $backup);
            open(ARGVOUT, &quot;&gt;$ARGV&quot;);
            select(ARGVOUT);
            $oldargv = $ARGV;
        }
        s/foo/bar/;
    }
    continue {
        print;  # this prints to original filename
    }
    select(STDOUT);
    </pre> <p>except that the <b>-i</b> form doesn't need to compare $ARGV to $oldargv to know when the filename has changed. It does, however, use ARGVOUT for the selected filehandle. Note that STDOUT is restored as the default output filehandle after the loop.</p> <p>As shown above, Perl creates the backup file whether or not any output is actually changed. So this is just a fancy way to copy files:</p>  <pre>    $ perl -p -i'/some/file/path/*' -e 1 file1 file2 file3...
or
    $ perl -p -i'.orig' -e 1 file1 file2 file3...
    </pre> <p>You can use &quot;eof&quot; without parentheses to locate the end of each input file, in case you want to append to each file, or reset line numbering (see example in &quot;eof&quot; in perlfunc).</p> <p>If, for a given file, Perl is unable to create the backup file as specified in the extension then it will skip that file and continue on with the next one (if it exists).</p> <p>For a discussion of issues surrounding file permissions and <b>-i</b>, see &quot;Why does Perl let me delete read-only files? Why does -i clobber protected files? Isn't this a bug in Perl?&quot; in perlfaq5.</p> <p>You cannot use <b>-i</b> to create directories or to strip extensions from files.</p> <p>Perl does not expand &quot;~&quot; in filenames, which is good, since some folks use it for their backup files:</p>  <pre>    $ perl -pi~ -e 's/foo/bar/' file1 file2 file3...
    </pre> <p>Note that because <b>-i</b> renames or deletes the original file before creating a new file of the same name, Unix-style soft and hard links will not be preserved.</p> <p>Finally, the <b>-i</b> switch does not impede execution when no files are given on the command line. In this case, no backup is made (the original file cannot, of course, be determined) and processing proceeds from STDIN to STDOUT as might be expected.</p> </dd> 
<dt><b>-I</b><i>directory</i></dt> 
<dd>Directories specified by <b>-I</b> are prepended to the search path for modules (@INC).</dd> 
<dt><b>-l</b>[<i>octnum</i>]</dt> 
<dd>enables automatic line-ending processing. It has two separate effects. First, it automatically chomps $/ (the input record separator) when used with &quot;-n&quot; or &quot;-p&quot;. Second, it assigns &quot;$\&quot; (the output record separator) to have the value of <i>octnum</i> so that any print statements will have that separator added back on. If <i>octnum</i> is omitted, sets &quot;$\&quot; to the current value of $/. For instance, to trim lines to 80 columns:  <pre>    perl -lpe 'substr($_, 80) = &quot;&quot;'
    </pre> <p>Note that the assignment &quot;$\ = $/&quot; is done when the switch is processed, so the input record separator can be different than the output record separator if the <b>-l</b> switch is followed by a -0 switch:</p>  <pre>    gnufind / -print0 | perl -ln0e 'print &quot;found $_&quot; if -p'
    </pre> <p>This sets &quot;$\&quot; to newline and then sets $/ to the null character.</p> </dd> 
<dt><b>-m</b>[<b>-</b>]<i>module</i></dt> 
 
<dt><b>-M</b>[<b>-</b>]<i>module</i></dt> 
 
<dt><b>-M</b>[<b>-</b>]<i>'module ...'</i></dt> 
 
<dt><b>-[mM]</b>[<b>-</b>]<i>module=arg[,arg]...</i></dt> 
<dd><b>-m</b><i>module</i> executes &quot;use <i>module</i> ();&quot; before executing your program. This loads the module, but does not call its &quot;import&quot; method, so does not import subroutines and does not give effect to a pragma. <p><b>-M</b><i>module</i> executes &quot;use <i>module</i>;&quot; before executing your program. This loads the module and calls its &quot;import&quot; method, causing the module to have its default effect, typically importing subroutines or giving effect to a pragma. You can use quotes to add extra code after the module name, e.g., '-M<i>MODULE</i> qw(foo bar)'.</p> <p>If the first character after the <b>-M</b> or <b>-m</b> is a dash (<b>-</b>) then the 'use' is replaced with 'no'. This makes no difference for <b>-m</b>.</p> <p>Since Perl version 5.39.8, the &quot;-M&quot; switch and the module name can now be passed in separate command-line arguments:</p>  <pre>  perl -M MODULE ...            # like perl -MMODULE ...
  perl -M MODULE=arg1,arg2,...  # like perl -MMODULE=arg1,arg2,...
    </pre> <p>A little builtin syntactic sugar means you can also say <b>-m</b><b><i>MODULE</i></b><b>=foo,bar</b> or <b>-M</b><b><i>MODULE</i></b><b>=foo,bar</b> as a shortcut for <b>'-M</b><b><i>MODULE</i></b><b> qw(foo bar)'</b>. This avoids the need to use quotes when importing symbols. The actual code generated by <b>-M</b><b><i>MODULE</i></b><b>=foo,bar</b> is &quot;use module split(/,/,q{foo,bar})&quot;. Note that the &quot;=&quot; form removes the distinction between <b>-m</b> and <b>-M</b>; that is, <b>-m</b><b><i>MODULE</i></b><b>=foo,bar</b> is the same as <b>-M</b><b><i>MODULE</i></b><b>=foo,bar</b>.</p> <p>A consequence of the &quot;split&quot; formulation is that <b>-M</b><b><i>MODULE</i></b><b>=number</b> never does a version check, unless &quot;<i>MODULE</i>::import()&quot; itself is set up to do a version check, which could happen for example if <i>MODULE</i> inherits from Exporter.</p> </dd> 
<dt><b>-n</b></dt> 
<dd>causes Perl to assume the following loop around your program, which makes it iterate over filename arguments somewhat like <i>sed -n</i> or <i>awk</i>:  <pre>  LINE:
    while (&lt;&gt;) {
        ...             # your program goes here
    }
    </pre> <p>Note that the lines are not printed by default. See &quot;-p&quot; to have lines printed. If a file named by an argument cannot be opened for some reason, Perl warns you about it and moves on to the next file.</p> <p>Also note that &quot;&lt;&gt;&quot; passes command line arguments to &quot;open&quot; in perlfunc, which doesn't necessarily interpret them as file names. See perlop for possible security implications.</p> <p>Here is an efficient way to delete all files that haven't been modified for at least a week:</p>  <pre>    find . -mtime +7 -print | perl -nle unlink
    </pre> <p>This is faster than using the <b>-exec</b> switch of <i>find</i> because you don't have to start a process on every filename found (but it's not faster than using the <b>-delete</b> switch available in newer versions of <i>find</i>. It does suffer from the bug of mishandling newlines in pathnames, which you can fix if you follow the example under -0.</p> <p>&quot;BEGIN&quot; and &quot;END&quot; blocks may be used to capture control before or after the implicit program loop, just as in <i>awk</i>.</p> </dd> 
<dt><b>-p</b></dt> 
<dd>causes Perl to assume the following loop around your program, which makes it iterate over filename arguments somewhat like <i>sed</i>:  <pre>  LINE:
    while (&lt;&gt;) {
        ...             # your program goes here
    } continue {
        print or die &quot;-p destination: $!\n&quot;;
    }
    </pre> <p>If a file named by an argument cannot be opened for some reason, Perl warns you about it, and moves on to the next file. Note that the lines are printed automatically. An error occurring during printing is treated as fatal. To suppress printing use the &quot;-n&quot; switch. A <b>-p</b> overrides a <b>-n</b> switch.</p> <p>&quot;BEGIN&quot; and &quot;END&quot; blocks may be used to capture control before or after the implicit loop, just as in <i>awk</i>.</p> </dd> 
<dt><b>-s</b></dt> 
<dd>enables rudimentary switch parsing for switches on the command line after the program name but before any filename arguments (or before an argument of <b>--</b>). Any switch found there is removed from @ARGV and sets the corresponding variable in the Perl program, in the main package. The following program prints &quot;1&quot; if the program is invoked with a <b>-xyz</b> switch, and &quot;abc&quot; if it is invoked with <b>-xyz=abc</b>.  <pre>    #!/usr/bin/perl -s
    if ($xyz) { print &quot;$xyz\n&quot; }
    </pre> <p>Do note that a switch like <b>--help</b> creates the variable &quot;${-help}&quot;, which is not compliant with &quot;use strict &quot;refs&quot;&quot;. Also, when using this option on a script with warnings enabled you may get a lot of spurious &quot;used only once&quot; warnings. For these reasons, use of <b>-s</b> is discouraged. See Getopt::Long for much more flexible switch parsing.</p> </dd> 
<dt><b>-S</b></dt> 
<dd>makes Perl use the &quot;PATH&quot; environment variable to search for the program unless the name of the program contains path separators. <p>On some platforms, this also makes Perl append suffixes to the filename while searching for it. For example, on Win32 platforms, the &quot;.bat&quot; and &quot;.cmd&quot; suffixes are appended if a lookup for the original name fails, and if the name does not already end in one of those suffixes. If your Perl was compiled with &quot;DEBUGGING&quot; turned on, using the -Dp switch to Perl shows how the search progresses.</p> <p>Typically this is used to emulate &quot;#!&quot; startup on platforms that don't support &quot;#!&quot;. It's also convenient when debugging a script that uses &quot;#!&quot;, and is thus normally found by the shell's $PATH search mechanism.</p> <p>This example works on many platforms that have a shell compatible with Bourne shell:</p>  <pre>    #!/usr/bin/perl
    eval 'exec /usr/bin/perl -wS $0 ${1+&quot;$@&quot;}'
            if 0; # ^ Run only under a shell
    </pre> <p>The system ignores the first line and feeds the program to <i>/bin/sh</i>, which proceeds to try to execute the Perl program as a shell script. The shell executes the second line as a normal shell command, and thus starts up the Perl interpreter. On some systems $0 doesn't always contain the full pathname, so the &quot;-S&quot; tells Perl to search for the program if necessary. After Perl locates the program, it parses the lines and ignores them because the check 'if 0' is never true. If the program will be interpreted by csh, you will need to replace &quot;${1+&quot;$@&quot;}&quot; with $*, even though that doesn't understand embedded spaces (and such) in the argument list. To start up <i>sh</i> rather than <i>csh</i>, some systems may have to replace the &quot;#!&quot; line with a line containing just a colon, which will be politely ignored by Perl. Other systems can't control that, and need a totally devious construct that will work under any of <i>csh</i>, <i>sh</i>, or Perl, such as the following:</p>  <pre>        eval '(exit $?0)' &amp;&amp; eval 'exec perl -wS $0 ${1+&quot;$@&quot;}'
        &amp; eval 'exec /usr/bin/perl -wS $0 $argv:q'
                if 0; # ^ Run only under a shell
    </pre> <p>If the filename supplied contains directory separators (and so is an absolute or relative pathname), and if that file is not found, platforms that append file extensions will do so and try to look for the file with those extensions added, one by one.</p> <p>On DOS-like platforms, if the program does not contain directory separators, it will first be searched for in the current directory before being searched for on the PATH. On Unix platforms, the program will be searched for strictly on the PATH.</p> </dd> 
<dt><b>-t</b></dt> 
<dd>Like &quot;-T&quot;, but taint checks will issue warnings rather than fatal errors. These warnings can now be controlled normally with no warnings qw(taint). <p><b>Note: This is not a substitute for </b><b>&quot;-T&quot;</b><b>!</b> This is meant to be used <i>only</i> as a temporary development aid while securing legacy code: for real production code and for new secure code written from scratch, always use the real &quot;-T&quot;.</p> <p>This has no effect if your perl was built without taint support.</p> </dd> 
<dt><b>-T</b></dt> 
<dd>turns on &quot;taint&quot; so you can test them. Ordinarily these checks are done only when running setuid or setgid. It's a good idea to turn them on explicitly for programs that run on behalf of someone else whom you might not necessarily trust, such as CGI programs or any internet servers you might write in Perl. See perlsec for details. For security reasons, this option must be seen by Perl quite early; usually this means it must appear early on the command line or in the &quot;#!&quot; line for systems which support that construct.</dd> 
<dt><b>-u</b></dt> 
<dd>This switch causes Perl to dump core after compiling your program. You can then in theory take this core dump and turn it into an executable file by using the <i>undump</i> program (not supplied). This speeds startup at the expense of some disk space (which you can minimize by stripping the executable). (Still, a &quot;hello world&quot; executable comes out to about 200K on my machine.) If you want to execute a portion of your program before dumping, use the CORE::dump() function instead. Note: availability of <i>undump</i> is platform specific and may not be available for a specific port of Perl.</dd> 
<dt><b>-U</b></dt> 
<dd>allows Perl to do unsafe operations. Currently the only &quot;unsafe&quot; operations are attempting to unlink directories while running as superuser and running setuid programs with fatal taint checks turned into warnings. Note that warnings must be enabled along with this option to actually <i>generate</i> the taint-check warnings.</dd> 
<dt><b>-v</b></dt> 
<dd>prints the version and patchlevel of your perl executable.</dd> 
<dt><b>-V</b></dt> 
<dd>prints summary of the major perl configuration values and the current values of @INC.</dd> 
<dt><b>-V:</b><i>configvar</i></dt> 
<dd>Prints to STDOUT the value of the named configuration variable(s), with multiples when your &quot;<i>configvar</i>&quot; argument looks like a regex (has non-letters). For example:  <pre>    $ perl -V:libc
        libc='/lib/libc-2.2.4.so';
    $ perl -V:lib.
        libs='-lnsl -lgdbm -ldb -ldl -lm -lcrypt -lutil -lc';
        libc='/lib/libc-2.2.4.so';
    $ perl -V:lib.*
        libpth='/usr/local/lib /lib /usr/lib';
        libs='-lnsl -lgdbm -ldb -ldl -lm -lcrypt -lutil -lc';
        lib_ext='.a';
        libc='/lib/libc-2.2.4.so';
        libperl='libperl.a';
        ....
    </pre> <p>Additionally, extra colons can be used to control formatting. A trailing colon suppresses the linefeed and terminator &quot;;&quot;, allowing you to embed queries into shell commands. (mnemonic: PATH separator &quot;:&quot;.)</p>  <pre>    $ echo &quot;compression-vars: &quot; `perl -V:z.*: ` &quot; are here !&quot;
    compression-vars:  zcat='' zip='zip'  are here !
    </pre> <p>A leading colon removes the &quot;name=&quot; part of the response, this allows you to map to the name you need. (mnemonic: empty label)</p>  <pre>    $ echo &quot;goodvfork=&quot;`./perl -Ilib -V::usevfork`
    goodvfork=false;
    </pre> <p>Leading and trailing colons can be used together if you need positional parameter values without the names. Note that in the case below, the &quot;PERL_API&quot; params are returned in alphabetical order.</p>  <pre>    $ echo building_on `perl -V::osname: -V::PERL_API_.*:` now
    building_on 'linux' '5' '1' '9' now
    </pre> </dd> 
<dt><b>-w</b></dt> 
<dd>prints warnings about dubious constructs, such as variable names mentioned only once and scalar variables used before being set; redefined subroutines; references to undefined filehandles; filehandles opened read-only that you are attempting to write on; values used as a number that don't <i>look</i> like numbers; using an array as though it were a scalar; if your subroutines recurse more than 100 deep; and innumerable other things. <p>This switch really just enables the global $^W variable; normally, the lexically scoped &quot;use warnings&quot; pragma is preferred. You can disable or promote into fatal errors specific warnings using &quot;__WARN__&quot; hooks, as described in perlvar and &quot;warn&quot; in perlfunc. See also perldiag and perltrap. A fine-grained warning facility is also available if you want to manipulate entire classes of warnings; see warnings.</p> </dd> 
<dt><b>-W</b></dt> 
<dd>Enables all warnings regardless of &quot;no warnings&quot; or $^W. See warnings.</dd> 
<dt><b>-X</b></dt> 
<dd>Disables all warnings regardless of &quot;use warnings&quot; or $^W. See warnings. <p>Forbidden in &quot;PERL5OPT&quot;.</p> </dd> 
<dt><b>-x</b></dt> 
 
<dt><b>-x</b><i>directory</i></dt> 
<dd>tells Perl that the program is embedded in a larger chunk of unrelated text, such as in a mail message. Leading garbage will be discarded until the first line that starts with &quot;#!&quot; and contains the string &quot;perl&quot;. Any meaningful switches on that line will be applied. <p>All references to line numbers by the program (warnings, errors, ...) will treat the &quot;#!&quot; line as the first line. Thus a warning on the 2nd line of the program, which is on the 100th line in the file will be reported as line 2, not as line 100. This can be overridden by using the &quot;#line&quot; directive. (See &quot;Plain Old Comments (Not!)&quot; in perlsyn)</p> <p>If a directory name is specified, Perl will switch to that directory before running the program. The <b>-x</b> switch controls only the disposal of leading garbage. The program must be terminated with &quot;__END__&quot; if there is trailing garbage to be ignored; the program can process any or all of the trailing garbage via the &quot;DATA&quot; filehandle if desired.</p> <p>The directory, if specified, must appear immediately following the <b>-x</b> with no intervening whitespace.</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>HOME</dt> 
<dd>Used if &quot;chdir&quot; has no argument.</dd> 
<dt>LOGDIR</dt> 
<dd>Used if &quot;chdir&quot; has no argument and &quot;HOME&quot; is not set.</dd> 
<dt>PATH</dt> 
<dd>Used in executing subprocesses, and in finding the program if &quot;-S&quot; is used.</dd> 
<dt>PERL5LIB</dt> 
<dd>A list of directories in which to look for Perl library files before looking in the standard library. Any architecture-specific and version-specific directories, such as <i>version/archname/</i>, <i>version/</i>, or <i>archname/</i> under the specified locations are automatically included if they exist, with this lookup done at interpreter startup time. In addition, any directories matching the entries in $Config{inc_version_list} are added. (These typically would be for older compatible perl versions installed in the same directory tree.) <p>If PERL5LIB is not defined, &quot;PERLLIB&quot; is used. Directories are separated (like in PATH) by a colon on Unixish platforms and by a semicolon on Windows (the proper path separator being given by the command &quot;perl -V:<i>path_sep</i>&quot;).</p> <p>When running taint checks, either because the program was running setuid or setgid, or the &quot;-T&quot; or &quot;-t&quot; switch was specified, neither PERL5LIB nor &quot;PERLLIB&quot; is consulted. The program should instead say:</p>  <pre>    use lib &quot;/my/directory&quot;;
    </pre> </dd> 
<dt>PERL5OPT</dt> 
<dd>Command-line options (switches). Switches in this variable are treated as if they were on every Perl command line. Only the <b>-[CDIMTUWdmtw]</b> switches are allowed. When running taint checks (either because the program was running setuid or setgid, or because the &quot;-T&quot; or &quot;-t&quot; switch was used), this variable is ignored. If PERL5OPT begins with <b>-T</b>, tainting will be enabled and subsequent options ignored. If PERL5OPT begins with <b>-t</b>, tainting will be enabled, a writable dot removed from @INC, and subsequent options honored.</dd> 
<dt>PERLIO</dt> 
<dd>A space (or colon) separated list of PerlIO layers. If perl is built to use PerlIO system for IO (the default) these layers affect Perl's IO. <p>It is conventional to start layer names with a colon (for example, &quot;:perlio&quot;) to emphasize their similarity to variable &quot;attributes&quot;. But the code that parses layer specification strings, which is also used to decode the PERLIO environment variable, treats the colon as a separator.</p> <p>An unset or empty PERLIO is equivalent to the default set of layers for your platform; for example, &quot;:unix:perlio&quot; on Unix-like systems and &quot;:unix:crlf&quot; on Windows and other DOS-like systems.</p> <p>The list becomes the default for <i>all</i> Perl's IO. Consequently only built-in layers can appear in this list, as external layers (such as :encoding()) need IO in order to load them! See &quot;open pragma&quot; for how to add external encodings as defaults.</p> <p>Layers it makes sense to include in the PERLIO environment variable are briefly summarized below. For more details see PerlIO.</p> </dd>
</dl> <dl> 
<dt>:crlf</dt> 
<dd>A layer which does CRLF to &quot;\n&quot; translation distinguishing &quot;text&quot; and &quot;binary&quot; files in the manner of MS-DOS and similar operating systems, and also provides buffering similar to &quot;:perlio&quot; on these architectures.</dd> 
<dt>:perlio</dt> 
<dd>This is a re-implementation of stdio-like buffering written as a PerlIO layer. As such it will call whatever layer is below it for its operations, typically &quot;:unix&quot;.</dd> 
<dt>:stdio</dt> 
<dd>This layer provides a PerlIO interface by wrapping system's ANSI C &quot;stdio&quot; library calls. The layer provides both buffering and IO. Note that the &quot;:stdio&quot; layer does <i>not</i> do CRLF translation even if that is the platform's normal behaviour. You will need a &quot;:crlf&quot; layer above it to do that.</dd> 
<dt>:unix</dt> 
<dd>Low-level layer that calls &quot;read&quot;, &quot;write&quot;, &quot;lseek&quot;, etc.</dd>
</dl> <p>The default set of layers should give acceptable results on all platforms.</p>
<p>For Unix platforms that will be the equivalent of &quot;:unix:perlio&quot; or &quot;:stdio&quot;. Configure is set up to prefer the &quot;:stdio&quot; implementation if the system's library provides for fast access to the buffer (not common on modern architectures); otherwise, it uses the &quot;:unix:perlio&quot; implementation.</p>
<p>On Win32 the default in this release (5.30) is &quot;:unix:crlf&quot;. Win32's &quot;:stdio&quot; has a number of bugs/mis-features for Perl IO which are somewhat dependent on the version and vendor of the C compiler. Using our own &quot;:crlf&quot; layer as the buffer avoids those issues and makes things more uniform.</p>
<p>This release (5.30) uses &quot;:unix&quot; as the bottom layer on Win32, and so still uses the C compiler's numeric file descriptor routines.</p>
<p>The PERLIO environment variable is completely ignored when Perl is run in taint mode.</p> <dl> 
<dt>PERLIO_DEBUG</dt> 
<dd>If set to the name of a file or device when Perl is run with the -Di command-line switch, the logging of certain operations of the PerlIO subsystem will be redirected to the specified file rather than going to stderr, which is the default. The file is opened in append mode. Typical uses are in Unix:  <pre>   % env PERLIO_DEBUG=/tmp/perlio.log perl -Di script ...
    </pre> <p>and under Win32, the approximately equivalent:</p>  <pre>   &gt; set PERLIO_DEBUG=CON
   perl -Di script ...
    </pre> <p>This functionality is disabled for setuid scripts, for scripts run with &quot;-T&quot;, and for scripts run on a Perl built without &quot;-DDEBUGGING&quot; support.</p> </dd> 
<dt>PERLLIB</dt> 
<dd>A list of directories in which to look for Perl library files before looking in the standard library. If &quot;PERL5LIB&quot; is defined, PERLLIB is not used. <p>The PERLLIB environment variable is completely ignored when Perl is run in taint mode.</p> </dd> 
<dt>PERL5DB</dt> 
<dd>The command used to load the debugger code. The default is:  <pre>        BEGIN { require &quot;perl5db.pl&quot; }
    </pre> <p>The PERL5DB environment variable is only used when Perl is started with a bare &quot;-d&quot; switch.</p> </dd> 
<dt>PERL5DB_THREADED</dt> 
<dd>If set to a true value, indicates to the debugger that the code being debugged uses threads.</dd> 
<dt>PERL5SHELL (specific to the Win32 port)</dt> 
<dd>On Win32 ports only, may be set to an alternative shell that Perl must use internally for executing &quot;backtick&quot; commands or <b>system()</b>. Default is &quot;cmd.exe /x/d/c&quot; on WindowsNT and &quot;command.com /c&quot; on Windows95. The value is considered space-separated. Precede any character that needs to be protected, like a space or backslash, with another backslash. <p>Note that Perl doesn't use COMSPEC for this purpose because COMSPEC has a high degree of variability among users, leading to portability concerns. Besides, Perl can use a shell that may not be fit for interactive use, and setting COMSPEC to such a shell may interfere with the proper functioning of other programs (which usually look in COMSPEC to find a shell fit for interactive use).</p> <p>Before Perl 5.10.0 and 5.8.8, PERL5SHELL was not taint checked when running external commands. It is recommended that you explicitly set (or delete) $ENV{PERL5SHELL} when running in taint mode under Windows.</p> </dd> 
<dt>PERL_ALLOW_NON_IFS_LSP (specific to the Win32 port)</dt> 
<dd>Set to 1 to allow the use of non-IFS compatible LSPs (Layered Service Providers). Perl normally searches for an IFS-compatible LSP because this is required for its emulation of Windows sockets as real filehandles. However, this may cause problems if you have a firewall such as <i>McAfee Guardian</i>, which requires that all applications use its LSP but which is not IFS-compatible, because clearly Perl will normally avoid using such an LSP. <p>Setting this environment variable to 1 means that Perl will simply use the first suitable LSP enumerated in the catalog, which keeps <i>McAfee Guardian</i> happy--and in that particular case Perl still works too because <i>McAfee</i> <i>Guardian</i>'s LSP actually plays other games which allow applications requiring IFS compatibility to work.</p> </dd> 
<dt>PERL_DEBUG_MSTATS</dt> 
<dd>Relevant only if Perl is compiled with the &quot;malloc&quot; included with the Perl distribution; that is, if &quot;perl -V:d_mymalloc&quot; is &quot;define&quot;. <p>If set, this dumps out memory statistics after execution. If set to an integer greater than one, also dumps out memory statistics after compilation.</p> </dd> 
<dt>PERL_DESTRUCT_LEVEL</dt> 
<dd>Controls the behaviour of global destruction of objects and other references. See &quot;PERL_DESTRUCT_LEVEL&quot; in perlhacktips for more information.</dd> 
<dt>PERL_DL_NONLAZY</dt> 
<dd>Set to &quot;1&quot; to have Perl resolve <i>all</i> undefined symbols when it loads a dynamic library. The default behaviour is to resolve symbols when they are used. Setting this variable is useful during testing of extensions, as it ensures that you get an error on misspelled function names even if the test suite doesn't call them.</dd> 
<dt>PERL_ENCODING</dt> 
<dd>If using the &quot;use encoding&quot; pragma without an explicit encoding name, the PERL_ENCODING environment variable is consulted for an encoding name.</dd> 
<dt>PERL_HASH_SEED</dt> 
<dd>(Since Perl 5.8.1, new semantics in Perl 5.18.0) Used to override the randomization of Perl's internal hash function. The value is expressed in hexadecimal, and may include a leading 0x. Truncated patterns are treated as though they are suffixed with sufficient 0's as required. <p>If the option is provided, and &quot;PERL_PERTURB_KEYS&quot; is NOT set, then a value of '0' implies &quot;PERL_PERTURB_KEYS=0&quot;/&quot;PERL_PERTURB_KEYS=NO&quot; and any other value implies &quot;PERL_PERTURB_KEYS=2&quot;/&quot;PERL_PERTURB_KEYS=DETERMINISTIC&quot;. See the documentation for PERL_PERTURB_KEYS for important caveats regarding the &quot;DETERMINISTIC&quot; mode.</p> <p><b>PLEASE NOTE: The hash seed is sensitive information</b>. Hashes are randomized to protect against local and remote attacks against Perl code. By manually setting a seed, this protection may be partially or completely lost.</p> <p>See &quot;Algorithmic Complexity Attacks&quot; in perlsec, &quot;PERL_PERTURB_KEYS&quot;, and &quot;PERL_HASH_SEED_DEBUG&quot; for more information.</p> </dd> 
<dt>PERL_PERTURB_KEYS</dt> 
<dd>(Since Perl 5.18.0) Set to &quot;0&quot; or &quot;NO&quot; then traversing keys will be repeatable from run to run for the same &quot;PERL_HASH_SEED&quot;. Insertion into a hash will not change the order, except to provide for more space in the hash. When combined with setting PERL_HASH_SEED this mode is as close to pre 5.18 behavior as you can get. <p>When set to &quot;1&quot; or &quot;RANDOM&quot; then traversing keys will be randomized. Every time a hash is inserted into the key order will change in a random fashion. The order may not be repeatable in a following program run even if the PERL_HASH_SEED has been specified. This is the default mode for perl when no PERL_HASH_SEED has been explicitly provided.</p> <p>When set to &quot;2&quot; or &quot;DETERMINISTIC&quot; then inserting keys into a hash will cause the key order to change, but in a way that is repeatable from program run to program run, provided that the same hash seed is used, and that the code does not itself perform any non-deterministic operations and also provided exactly the same environment context. Adding or removing an environment variable may and likely will change the key order. If any part of the code builds a hash using non- deterministic keys, for instance a hash keyed by the stringified form of a reference, or the address of the objects it contains, then this may and likely will have a global effect on the key order of *every* hash in the process. To work properly this setting MUST be coupled with the PERL_HASH_SEED to produce deterministic results, and in fact, if you do set the &quot;PERL_HASH_SEED&quot; explicitly you do not need to set this as well, it will be automatically set to this mode.</p> <p><b>NOTE:</b> Use of this option is considered insecure, and is intended only for debugging non-deterministic behavior in Perl's hash function. Do not use it in production.</p> <p>See &quot;Algorithmic Complexity Attacks&quot; in perlsec and &quot;PERL_HASH_SEED&quot; and &quot;PERL_HASH_SEED_DEBUG&quot; for more information. You can get and set the key traversal mask for a specific hash by using the hash_traversal_mask() function from Hash::Util.</p> </dd> 
<dt>PERL_HASH_SEED_DEBUG</dt> 
<dd>(Since Perl 5.8.1.) Set to &quot;1&quot; to display (to STDERR) information about the hash function, seed, and what type of key traversal randomization is in effect at the beginning of execution. This, combined with &quot;PERL_HASH_SEED&quot; and &quot;PERL_PERTURB_KEYS&quot; is intended to aid in debugging nondeterministic behaviour caused by hash randomization. <p><b>Note</b> that any information about the hash function, especially the hash seed is <b>sensitive information</b>: by knowing it, one can craft a denial-of-service attack against Perl code, even remotely; see &quot;Algorithmic Complexity Attacks&quot; in perlsec for more information. <b>Do not disclose the hash seed</b> to people who don't need to know it. See also hash_seed() and hash_traversal_mask().</p> <p>An example output might be:</p>  <pre> HASH_FUNCTION = ONE_AT_A_TIME_HARD HASH_SEED = 0x652e9b9349a7a032 PERTURB_KEYS = 1 (RANDOM)
    </pre> </dd> 
<dt>PERL_MEM_LOG</dt> 
<dd>If your Perl was configured with <b>-Accflags=-DPERL_MEM_LOG</b>, setting the environment variable &quot;PERL_MEM_LOG&quot; enables logging debug messages. The value has the form &quot;&lt;<i>number</i>&gt;[m][s][t]&quot;, where &quot;<i>number</i>&quot; is the file descriptor number you want to write to (2 is default), and the combination of letters specifies that you want information about (m)emory and/or (s)v, optionally with (t)imestamps. For example, &quot;PERL_MEM_LOG=1mst&quot; logs all information to stdout. You can write to other opened file descriptors in a variety of ways:  <pre>  $ 3&gt;foo3 PERL_MEM_LOG=3m perl ...
    </pre> </dd> 
<dt>PERL_ROOT (specific to the VMS port)</dt> 
<dd>A translation-concealed rooted logical name that contains Perl and the logical device for the @INC path on VMS only. Other logical names that affect Perl on VMS include PERLSHR, PERL_ENV_TABLES, and SYS$TIMEZONE_DIFFERENTIAL, but are optional and discussed further in perlvms and in <i>README.vms</i> in the Perl source distribution.</dd> 
<dt>PERL_SIGNALS</dt> 
<dd>Available in Perls 5.8.1 and later. If set to &quot;unsafe&quot;, the pre-Perl-5.8.0 signal behaviour (which is immediate but unsafe) is restored. If set to &quot;safe&quot;, then safe (but deferred) signals are used. See &quot;Deferred Signals (Safe Signals)&quot; in perlipc.</dd> 
<dt>PERL_UNICODE</dt> 
<dd>Equivalent to the -C command-line switch. Note that this is not a boolean variable. Setting this to &quot;1&quot; is not the right way to &quot;enable Unicode&quot; (whatever that would mean). You can use &quot;0&quot; to &quot;disable Unicode&quot;, though (or alternatively unset PERL_UNICODE in your shell before starting Perl). See the description of the -C switch for more information.</dd> 
<dt>PERL_USE_UNSAFE_INC</dt> 
<dd>If perl has been configured to not have the current directory in @INC by default, this variable can be set to &quot;1&quot; to reinstate it. It's primarily intended for use while building and testing modules that have not been updated to deal with &quot;.&quot; not being in @INC and should not be set in the environment for day-to-day use.</dd> 
<dt>SYS$LOGIN (specific to the VMS port)</dt> 
<dd>Used if chdir has no argument and &quot;HOME&quot; and &quot;LOGDIR&quot; are not set.</dd> 
<dt>PERL_INTERNAL_RAND_SEED</dt> 
<dd>Set to a non-negative integer to seed the random number generator used internally by perl for a variety of purposes. <p>Ignored if perl is run setuid or setgid. Used only for some limited startup randomization (hash keys) if &quot;-T&quot; or &quot;-t&quot; perl is started with tainting enabled.</p> <p>Perl may be built to ignore this variable.</p> </dd> 
<dt>PERL_RAND_SEED</dt> 
<dd>When set to an integer value this value will be used to seed the perl internal random number generator used for rand() when it is used without an explicit srand() call or for when an explicit no-argument srand() call is made. <p>Normally calling rand() prior to calling srand() or calling srand() explicitly with no arguments should result in the random number generator using &quot;best efforts&quot; to seed the generator state with a relatively high quality random seed. When this environment variable is set then the seeds used will be deterministically computed from the value provided in the env var in such a way that the application process and any forks or threads should continue to have their own unique seed but that the program may be run twice with identical results as far as rand() goes (assuming all else is equal).</p> <p>PERL_RAND_SEED is intended for performance measurements and debugging and is explicitly NOT intended for stable testing. The only guarantee is that a specific perl executable will produce the same results twice in a row, there is no guarantee that the results will be the same between perl releases or on different architectures.</p> <p>Ignored if perl is run setuid or setgid.</p> </dd>
</dl>
<p>Perl also has environment variables that control how Perl handles data specific to particular natural languages; see perllocale.</p>
<p>Perl and its various modules and components, including its test frameworks, may sometimes make use of certain other environment variables. Some of these are specific to a particular platform. Please consult the appropriate module documentation and any documentation for your platform (like perlsolaris, perllinux, perlmacosx, perlwin32, etc) for variables peculiar to those specific situations.</p>
<p>Perl makes all environment variables available to the program being executed, and passes these along to any child processes it starts. However, programs running setuid would do well to execute the following lines before doing anything else, just to keep people honest:</p>

<pre>    $ENV{PATH}  = &quot;/bin:/usr/bin&quot;;    # or whatever you need
    $ENV{SHELL} = &quot;/bin/sh&quot; if exists $ENV{SHELL};
    delete @ENV{qw(IFS CDPATH ENV BASH_ENV)};
</pre> <h2>ORDER OF APPLICATION</h2>
<p>Some options, in particular &quot;-I&quot;, &quot;-M&quot;, &quot;PERL5LIB&quot; and &quot;PERL5OPT&quot; can interact, and the order in which they are applied is important.</p>
<p>Note that this section does not document what <i>actually</i> happens inside the perl interpreter, it documents what <i>effectively</i> happens.</p>
<dl> 
<dt>-I</dt> 
<dd>The effect of multiple &quot;-I&quot; options is to &quot;unshift&quot; them onto @INC from right to left. So for example:  <pre>    perl -I 1 -I 2 -I 3
    </pre> <p>will first prepend 3 onto the front of @INC, then prepend 2, and then prepend 1. The result is that @INC begins with:</p>  <pre>    qw(1 2 3)
    </pre> </dd> 
<dt>-M</dt> 
<dd>Multiple &quot;-M&quot; options are processed from left to right. So this:  <pre>    perl -Mlib=1 -Mlib=2 -Mlib=3
    </pre> <p>will first use the lib pragma to prepend 1 to @INC, then it will prepend 2, then it will prepend 3, resulting in an @INC that begins with:</p>  <pre>    qw(3 2 1)
    </pre> </dd> 
<dt>the PERL5LIB environment variable</dt> 
<dd>This contains a list of directories, separated by colons. The entire list is prepended to @INC in one go. This:  <pre>    PERL5LIB=1:2:3 perl
    </pre> <p>will result in an @INC that begins with:</p>  <pre>    qw(1 2 3)
    </pre> </dd> 
<dt>combinations of -I, -M and PERL5LIB</dt> 
<dd>&quot;PERL5LIB&quot; is applied first, then all the &quot;-I&quot; arguments, then all the &quot;-M&quot; arguments. This:  <pre>    PERL5LIB=e1:e2 perl -I i1 -Mlib=m1 -I i2 -Mlib=m2
    </pre> <p>will result in an @INC that begins with:</p>  <pre>    qw(m2 m1 i1 i2 e1 e2)
    </pre> </dd> 
<dt>the PERL5OPT environment variable</dt> 
<dd>This contains a space separated list of switches. We only consider the effects of &quot;-M&quot; and &quot;-I&quot; in this section. <p>After normal processing of &quot;-I&quot; switches from the command line, all the &quot;-I&quot; switches in &quot;PERL5OPT&quot; are extracted. They are processed from left to right instead of from right to left. Also note that while whitespace is allowed between a &quot;-I&quot; and its directory on the command line, it is not allowed in &quot;PERL5OPT&quot;.</p> <p>After normal processing of &quot;-M&quot; switches from the command line, all the &quot;-M&quot; switches in &quot;PERL5OPT&quot; are extracted. They are processed from left to right, <i>i.e.</i> the same as those on the command line.</p> <p>An example may make this clearer:</p>  <pre>    export PERL5OPT=&quot;-Mlib=optm1 -Iopti1 -Mlib=optm2 -Iopti2&quot;
    export PERL5LIB=e1:e2
    perl -I i1 -Mlib=m1 -I i2 -Mlib=m2
    </pre> <p>will result in an @INC that begins with:</p>  <pre>    qw(
        optm2
        optm1
        m2
        m1
        opti2
        opti1
        i1
        i2
        e1
        e2
    )
    </pre> </dd> 
<dt>Other complications</dt> 
<dd>There are some complications that are ignored in the examples above:</dd>
</dl> <dl> 
<dt>arch and version subdirs</dt> 
<dd>All of &quot;-I&quot;, &quot;PERL5LIB&quot; and &quot;use lib&quot; will also prepend arch and version subdirs if they are present</dd> 
<dt>sitecustomize.pl</dt> 

</dl>
