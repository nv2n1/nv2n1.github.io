---

title: "perltoc(1)"
name: "perltoc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perltoc/"
description: "perltoc – perl documentation table of contents"
---

<p>perltoc – perl documentation table of contents</p> <h2>DESCRIPTION</h2>
<p>This page provides a brief table of contents for the rest of the Perl documentation set. It is meant to be scanned quickly or grepped through to locate the proper section you're looking for.</p> <h2>BASIC DOCUMENTATION</h2> <h3>perl - The Perl 5 language interpreter</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>GETTING HELP</dt> 

</dl> <dl> 
<dt>Overview</dt> 
 
<dt>Tutorials</dt> 
 
<dt>Reference Manual</dt> 
 
<dt>Internals and C Language Interface</dt> 
 
<dt>History</dt> 
 
<dt>Miscellaneous</dt> 
 
<dt>Language-Specific</dt> 
 
<dt>Platform-Specific</dt> 
 
<dt>Stubs for Deleted Documents</dt> 

</dl> 
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>AVAILABILITY</dt> 
 
<dt>ENVIRONMENT</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>FILES</dt> 
 
<dt>SEE ALSO</dt> 
<dd>&lt;https://www.perl.org/&gt;, &lt;https://www.perl.com/&gt;, &lt;https://www.cpan.org/&gt;, &lt;https://www.pm.org/&gt;</dd> 
<dt>DIAGNOSTICS</dt> 
 
<dt>BUGS</dt> 
 
<dt>NOTES</dt> 

</dl> <h3>perlintro - a brief introduction and overview of Perl</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>What is Perl?</dt> 
 
<dt>Running Perl programs</dt> 
 
<dt>Safety net</dt> 
 
<dt>Basic syntax overview</dt> 
 
<dt>Perl variable types</dt> 
<dd>Scalars, Arrays, Hashes</dd> 
<dt>Variable scoping</dt> 
 
<dt>Conditional and looping constructs</dt> 
<dd>if, while, for, foreach</dd> 
<dt>Builtin operators and functions</dt> 
<dd>Arithmetic, Numeric comparison, String comparison, Boolean logic, Miscellaneous</dd> 
<dt>Files and I/O</dt> 
 
<dt>Regular expressions</dt> 
<dd>Simple matching, Simple substitution, More complex regular expressions, Parentheses for capturing, Other regexp features</dd> 
<dt>Writing subroutines</dt> 
 
<dt>OO Perl</dt> 
 
<dt>Using Perl modules</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>perlrun - how to execute the Perl interpreter</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>#! and quoting on non-Unix systems</dt> 
<dd>OS/2, MS-DOS, Win95/NT, VMS</dd> 
<dt>Location of Perl</dt> 
 
<dt>Command Switches</dt> 
<dd><b>-0</b>[<i>octal/hexadecimal</i>] , <b>-a</b> , <b>-C</b> <b>[</b><b><i>number/list</i></b><b>]</b> , <b>-c</b> , <b>-d</b> , <b>-dt</b>, <b>-d:</b><i>MOD[=bar,baz]</i> , <b>-dt:</b><i>MOD[=bar,baz]</i>, <b>-D</b><i>letters</i> , <b>-D</b><i>number</i>, <b>-e</b> <i>commandline</i> , <b>-E</b> <i>commandline</i> , <b>-f</b> <br/> , <b>-F</b><i>pattern</i> , <b>-g</b> , <b>-h</b> , <b>-?</b> , <b>-i</b>[<i>extension</i>] , <b>-I</b><i>directory</i> , <b>-l</b>[<i>octnum</i>] , <b>-m</b>[<b>-</b>]<i>module</i> , <b>-M</b>[<b>-</b>]<i>module</i>, <b>-M</b>[<b>-</b>]<i>'module ...'</i>, <b>-[mM]</b>[<b>-</b>]<i>module=arg[,arg]...</i>, <b>-n</b> , <b>-p</b> , <b>-s</b> , <b>-S</b> , <b>-t</b> , <b>-T</b> , <b>-u</b> , <b>-U</b> , <b>-v</b> , <b>-V</b> , <b>-V:</b><i>configvar</i>, <b>-w</b> , <b>-W</b> , <b>-X</b> , <b>-x</b> , <b>-x</b><i>directory</i></dd>
</dl> 
<dl> 
<dt>ENVIRONMENT</dt> 
<dd>HOME , LOGDIR , PATH , PERL5LIB , PERL5OPT , PERLIO , :crlf , :perlio , :stdio , :unix , PERLIO_DEBUG , PERLLIB , PERL5DB , PERL5DB_THREADED , PERL5SHELL (specific to the Win32 port) , PERL_ALLOW_NON_IFS_LSP (specific to the Win32 port) , PERL_DEBUG_MSTATS , PERL_DESTRUCT_LEVEL , PERL_DL_NONLAZY , PERL_ENCODING , PERL_HASH_SEED , PERL_PERTURB_KEYS , PERL_HASH_SEED_DEBUG , PERL_MEM_LOG , PERL_ROOT (specific to the VMS port) , PERL_SIGNALS , PERL_UNICODE , PERL_USE_UNSAFE_INC , SYS$LOGIN (specific to the VMS port) , PERL_INTERNAL_RAND_SEED , PERL_RAND_SEED</dd> 
<dt>ORDER OF APPLICATION</dt> 
<dd>-I, -M, the PERL5LIB environment variable, combinations of -I, -M and PERL5LIB, the PERL5OPT environment variable, Other complications, arch and version subdirs, sitecustomize.pl</dd>
</dl> <h3>perlreftut - Mark's very short tutorial about references</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Who Needs Complicated Data Structures?</dt> 
 
<dt>The Solution</dt> 
 
<dt>Syntax</dt> 

</dl> <dl> 
<dt>Making References</dt> 
 
<dt>Using References</dt> 
 
<dt>An Example</dt> 
 
<dt>Arrow Rule</dt> 

</dl> 
<dl> 
<dt>Solution</dt> 
 
<dt>The Rest</dt> 
 
<dt>Summary</dt> 
 
<dt>Credits</dt> 

</dl> <dl> 
<dt>Distribution Conditions</dt> 

</dl>  <h3>perldsc - Perl Data Structures Cookbook</h3>
<dl> 
<dt>DESCRIPTION</dt> 
<dd>arrays of arrays, hashes of arrays, arrays of hashes, hashes of hashes, more elaborate constructs</dd> 
<dt>REFERENCES</dt> 
 
<dt>COMMON MISTAKES</dt> 
 
<dt>CAVEAT ON PRECEDENCE</dt> 
 
<dt>WHY YOU SHOULD ALWAYS &quot;use VERSION&quot;</dt> 
 
<dt>DEBUGGING</dt> 
 
<dt>CODE EXAMPLES</dt> 
 
<dt>ARRAYS OF ARRAYS</dt> 

</dl> <dl> 
<dt>Declaration of an ARRAY OF ARRAYS</dt> 
 
<dt>Generation of an ARRAY OF ARRAYS</dt> 
 
<dt>Access and Printing of an ARRAY OF ARRAYS</dt> 

</dl> 
<dl> 
<dt>HASHES OF ARRAYS</dt> 

</dl> <dl> 
<dt>Declaration of a HASH OF ARRAYS</dt> 
 
<dt>Generation of a HASH OF ARRAYS</dt> 
 
<dt>Access and Printing of a HASH OF ARRAYS</dt> 

</dl> 
<dl> 
<dt>ARRAYS OF HASHES</dt> 

</dl> <dl> 
<dt>Declaration of an ARRAY OF HASHES</dt> 
 
<dt>Generation of an ARRAY OF HASHES</dt> 
 
<dt>Access and Printing of an ARRAY OF HASHES</dt> 

</dl> 
<dl> 
<dt>HASHES OF HASHES</dt> 

</dl> <dl> 
<dt>Declaration of a HASH OF HASHES</dt> 
 
<dt>Generation of a HASH OF HASHES</dt> 
 
<dt>Access and Printing of a HASH OF HASHES</dt> 

</dl> 
<dl> 
<dt>MORE ELABORATE RECORDS</dt> 

</dl> <dl> 
<dt>Declaration of MORE ELABORATE RECORDS</dt> 
 
<dt>Declaration of a HASH OF COMPLEX RECORDS</dt> 
 
<dt>Generation of a HASH OF COMPLEX RECORDS</dt> 

</dl> 
<dl> 
<dt>Database Ties</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>perllol - Manipulating Arrays of Arrays in Perl</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Declaration and Access of Arrays of Arrays</dt> 
 
<dt>Growing Your Own</dt> 
 
<dt>Access and Printing</dt> 
 
<dt>Slices</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>perlrequick - Perl regular expressions quick start</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>The Guide</dt> 

</dl> <dl> 
<dt>Simple word matching</dt> 
 
<dt>Using character classes</dt> 
 
<dt>Matching this or that</dt> 
 
<dt>Grouping things and hierarchical matching</dt> 
 
<dt>Extracting matches</dt> 
 
<dt>Matching repetitions</dt> 
 
<dt>More matching</dt> 
 
<dt>Search and replace</dt> 
 
<dt>The split operator</dt> 
 
<dt>&quot;use re 'strict'&quot;</dt> 

</dl> 
<dl> 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR AND COPYRIGHT</dt> 

</dl> <dl> 
<dt>Acknowledgments</dt> 

</dl>  <h3>perlretut - Perl regular expressions tutorial</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Part 1: The basics</dt> 

</dl> <dl> 
<dt>Simple word matching</dt> 
 
<dt>Using character classes</dt> 
 
<dt>Matching this or that</dt> 
 
<dt>Grouping things and hierarchical matching</dt> 
 
<dt>Extracting matches</dt> 
 
<dt>Backreferences</dt> 
 
<dt>Relative backreferences</dt> 
 
<dt>Named backreferences</dt> 
 
<dt>Alternative capture group numbering</dt> 
 
<dt>Position information</dt> 
 
<dt>Non-capturing groupings</dt> 
 
<dt>Matching repetitions</dt> 
 
<dt>Possessive quantifiers</dt> 
 
<dt>Building a regexp</dt> 
 
<dt>Using regular expressions in Perl</dt> 

</dl> 
<dl> 
<dt>Part 2: Power tools</dt> 

</dl> <dl> 
<dt>More on characters, strings, and character classes</dt> 
 
<dt>Compiling and saving regular expressions</dt> 
 
<dt>Composing regular expressions at runtime</dt> 
 
<dt>Embedding comments and modifiers in a regular expression</dt> 
 
<dt>Looking ahead and looking behind</dt> 
 
<dt>Using independent subexpressions to prevent backtracking</dt> 
 
<dt>Conditional expressions</dt> 
 
<dt>Defining named patterns</dt> 
 
<dt>Recursive patterns</dt> 
 
<dt>A bit of magic: executing Perl code in a regular expression</dt> 
 
<dt>Backtracking control verbs</dt> 
 
<dt>Pragmas and debugging</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR AND COPYRIGHT</dt> 

</dl> <dl> 
<dt>Acknowledgments</dt> 

</dl>  <h3>perlootut - Object-Oriented Programming in Perl Tutorial</h3>
<dl> 
<dt>DATE</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>OBJECT-ORIENTED FUNDAMENTALS</dt> 

</dl> <dl> 
<dt>Object</dt> 
 
<dt>Class</dt> 
 
<dt>Methods</dt> 
 
<dt>Attributes</dt> 
 
<dt>Polymorphism</dt> 
 
<dt>Inheritance</dt> 
 
<dt>Encapsulation</dt> 
 
<dt>Composition</dt> 
 
<dt>Roles</dt> 
 
<dt>When to Use OO</dt> 

</dl> 
<dl> 
<dt>PERL OO SYSTEMS</dt> 

</dl> <dl> 
<dt>Moose</dt> 
<dd>Declarative sugar, Roles built-in, A miniature type system, Full introspection and manipulation, Self-hosted and extensible, Rich ecosystem, Many more features</dd> 
<dt>Class::Accessor</dt> 
 
<dt>Class::Tiny</dt> 
 
<dt>Role::Tiny</dt> 
 
<dt>OO System Summary</dt> 
<dd>Moose, Class::Accessor, Class::Tiny, Role::Tiny</dd> 
<dt>Other OO Systems</dt> 

</dl> 
<dl> 
<dt>CONCLUSION</dt> 

</dl> <h3>perlperf - Perl Performance and Optimization Techniques</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>OVERVIEW</dt> 

</dl> <dl> 
<dt>ONE STEP SIDEWAYS</dt> 
 
<dt>ONE STEP FORWARD</dt> 
 
<dt>ANOTHER STEP SIDEWAYS</dt> 

</dl> 
<dl> 
<dt>GENERAL GUIDELINES</dt> 
 
<dt>BENCHMARKS</dt> 

</dl> <dl> 
<dt>Assigning and Dereferencing Variables</dt> 
 
<dt>Search and replace or tr</dt> 

</dl> 
<dl> 
<dt>PROFILING TOOLS</dt> 

</dl> <dl> 
<dt>Devel::DProf</dt> 
 
<dt>Devel::Profiler</dt> 
 
<dt>Devel::SmallProf</dt> 
 
<dt>Devel::FastProf</dt> 
 
<dt>Devel::NYTProf</dt> 

</dl> 
<dl> 
<dt>SORTING</dt> 
<dd>Elapsed Real Time, User CPU Time, System CPU Time</dd> 
<dt>LOGGING</dt> 

</dl> <dl> 
<dt>Logging if DEBUG (constant)</dt> 

</dl> 
<dl> 
<dt>POSTSCRIPT</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <dl> 
<dt>PERLDOCS</dt> 
 
<dt>MAN PAGES</dt> 
 
<dt>MODULES</dt> 
 
<dt>URLS</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>perlstyle - Perl style guide</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <h3>perlcheat - Perl 5 Cheat Sheet</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>The sheet</dt> 

</dl> 
<dl> 
<dt>ACKNOWLEDGEMENTS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perltrap - Perl traps for the unwary</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Awk Traps</dt> 
 
<dt>C/C++ Traps</dt> 
 
<dt>JavaScript Traps</dt> 
 
<dt>Sed Traps</dt> 
 
<dt>Shell Traps</dt> 
 
<dt>Perl Traps</dt> 

</dl>  <h3>perldebtut - Perl debugging tutorial</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>use strict</dt> 
 
<dt>Looking at data and -w and v</dt> 
 
<dt>help</dt> 
 
<dt>Stepping through code</dt> 
 
<dt>Placeholder for a, w, t, T</dt> 
 
<dt>REGULAR EXPRESSIONS</dt> 
 
<dt>OUTPUT TIPS</dt> 
 
<dt>CGI</dt> 
 
<dt>GUIs</dt> 
 
<dt>SUMMARY</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>CONTRIBUTORS</dt> 

</dl> <h3>perlfaq - Frequently asked questions about Perl</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Where to find the perlfaq</dt> 
 
<dt>How to use the perlfaq</dt> 
 
<dt>How to contribute to the perlfaq</dt> 
 
<dt>What if my question isn't answered in the FAQ?</dt> 

</dl> 
<dl> 
<dt>TABLE OF CONTENTS</dt> 
<dd>perlfaq1 - General Questions About Perl, perlfaq2 - Obtaining and Learning about Perl, perlfaq3 - Programming Tools, perlfaq4 - Data Manipulation, perlfaq5 - Files and Formats, perlfaq6 - Regular Expressions, perlfaq7 - General Perl Language Issues, perlfaq8 - System Interaction, perlfaq9 - Web, Email and Networking</dd> 
<dt>THE QUESTIONS</dt> 

</dl> <dl> 
<dt>perlfaq1: General Questions About Perl</dt> 
 
<dt>perlfaq2: Obtaining and Learning about Perl</dt> 
 
<dt>perlfaq3: Programming Tools</dt> 
 
<dt>perlfaq4: Data Manipulation</dt> 
 
<dt>perlfaq5: Files and Formats</dt> 
 
<dt>perlfaq6: Regular Expressions</dt> 
 
<dt>perlfaq7: General Perl Language Issues</dt> 
 
<dt>perlfaq8: System Interaction</dt> 
 
<dt>perlfaq9: Web, Email and Networking</dt> 

</dl> 
<dl> 
<dt>CREDITS</dt> 
 
<dt>AUTHOR AND COPYRIGHT</dt> 

</dl> <h3>perlfaq1 - General Questions About Perl</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>What is Perl?</dt> 
 
<dt>Who supports Perl? Who develops it? Why is it free?</dt> 
 
<dt>Which version of Perl should I use?</dt> 
 
<dt>What is Raku (Perl 6)?</dt> 
 
<dt>How stable is Perl?</dt> 
 
<dt>How often are new versions of Perl released?</dt> 
 
<dt>Is Perl difficult to learn?</dt> 
 
<dt>How does Perl compare with other languages like Java, Python, REXX, Scheme, or Tcl?</dt> 
 
<dt>Can I do [task] in Perl?</dt> 
 
<dt>When shouldn't I program in Perl?</dt> 
 
<dt>What's the difference between &quot;perl&quot; and &quot;Perl&quot;?</dt> 
 
<dt>What is a JAPH?</dt> 
 
<dt>How can I convince others to use Perl?</dt> 
<dd>&lt;http://www.perl.org/about.html&gt;, &lt;http://perltraining.com.au/whyperl.html&gt;</dd>
</dl> 
<dl> 
<dt>AUTHOR AND COPYRIGHT</dt> 

</dl> <h3>perlfaq2 - Obtaining and Learning about Perl</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>What machines support Perl? Where do I get it?</dt> 
 
<dt>How can I get a binary version of Perl?</dt> 
 
<dt>I don't have a C compiler. How can I build my own Perl interpreter?</dt> 
 
<dt>I copied the Perl binary from one machine to another, but scripts don't work.</dt> 
 
<dt>I grabbed the sources and tried to compile but gdbm/dynamic loading/malloc/linking/... failed. How do I make it work?</dt> 
 
<dt>What modules and extensions are available for Perl? What is CPAN?</dt> 
 
<dt>Where can I get information on Perl?</dt> 
<dd>&lt;http://www.perl.org/&gt;, &lt;http://perldoc.perl.org/&gt;, &lt;http://learn.perl.org/&gt;</dd> 
<dt>What is perl.com? Perl Mongers? pm.org? perl.org? cpan.org?</dt> 
<dd>&lt;http://www.perl.org/&gt;, &lt;http://learn.perl.org/&gt;, &lt;http://jobs.perl.org/&gt;, &lt;http://lists.perl.org/&gt;</dd> 
<dt>Where can I post questions?</dt> 
 
<dt>Perl Books</dt> 
 
<dt>Which magazines have Perl content?</dt> 
 
<dt>Which Perl blogs should I read?</dt> 
 
<dt>What mailing lists are there for Perl?</dt> 
 
<dt>Where can I buy a commercial version of Perl?</dt> 
 
<dt>Where do I send bug reports?</dt> 

</dl> 
<dl> 
<dt>AUTHOR AND COPYRIGHT</dt> 

</dl> <h3>perlfaq3 - Programming Tools</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>How do I do (anything)?</dt> 
<dd>Basics, perldata - Perl data types, perlvar - Perl pre-defined variables, perlsyn - Perl syntax, perlop - Perl operators and precedence, perlsub - Perl subroutines, Execution, perlrun - how to execute the Perl interpreter, perldebug - Perl debugging, Functions, perlfunc - Perl builtin functions, Objects, perlref - Perl references and nested data structures, perlmod - Perl modules (packages and symbol tables), perlobj - Perl objects, perltie - how to hide an object class in a simple variable, Data Structures, perlref - Perl references and nested data structures, perllol - Manipulating arrays of arrays in Perl, perldsc - Perl Data Structures Cookbook, Modules, perlmod - Perl modules (packages and symbol tables), perlmodlib - constructing new Perl modules and finding existing ones, Regexes, perlre - Perl regular expressions, perlfunc - Perl builtin functions, perlop - Perl operators and precedence, perllocale - Perl locale handling (internationalization and localization), Moving to perl5, perltrap - Perl traps for the unwary, perl, Linking with C, perlxstut - Tutorial for writing XSUBs, perlxs - XS language reference manual, perlcall - Perl calling conventions from C, perlguts - Introduction to the Perl API, perlembed - how to embed perl in your C program, Various</dd> 
<dt>How can I use Perl interactively?</dt> 
 
<dt>How do I find which modules are installed on my system?</dt> 
 
<dt>How do I debug my Perl programs?</dt> 
 
<dt>How do I profile my Perl programs?</dt> 
 
<dt>How do I cross-reference my Perl programs?</dt> 
 
<dt>Is there a pretty-printer (formatter) for Perl?</dt> 
 
<dt>Is there an IDE or Windows Perl Editor?</dt> 
<dd>Eclipse, EngInSite, IntelliJ IDEA, Kephra, Komodo, Notepad++, Open Perl IDE, OptiPerl, Padre, PerlBuilder, visiPerl+, Visual Perl, Zeus, GNU Emacs, MicroEMACS, XEmacs, Jed, Vim, Vile, MultiEdit, SlickEdit, ConTEXT, bash, zsh, BBEdit and TextWrangler</dd> 
<dt>Where can I get Perl macros for vi?</dt> 
 
<dt>Where can I get perl-mode or cperl-mode for emacs?</dt> 
 
<dt>How can I use curses with Perl?</dt> 
 
<dt>How can I write a GUI (X, Tk, Gtk, etc.) in Perl?</dt> 
<dd>Tk, Wx, Gtk and Gtk2, Win32::GUI, CamelBones, Qt, Athena</dd> 
<dt>How can I make my Perl program run faster?</dt> 
 
<dt>How can I make my Perl program take less memory?</dt> 
<dd>Don't slurp!, Use map and grep selectively, Avoid unnecessary quotes and stringification, Pass by reference, Tie large variables to disk</dd> 
<dt>Is it safe to return a reference to local or lexical data?</dt> 
 
<dt>How can I free an array or hash so my program shrinks?</dt> 
 
<dt>How can I make my CGI script more efficient?</dt> 
 
<dt>How can I hide the source for my Perl program?</dt> 
 
<dt>How can I compile my Perl program into byte code or C?</dt> 
 
<dt>How can I get &quot;#!perl&quot; to work on [MS-DOS,NT,...]?</dt> 
 
<dt>Can I write useful Perl programs on the command line?</dt> 
 
<dt>Why don't Perl one-liners work on my DOS/Mac/VMS system?</dt> 
 
<dt>Where can I learn about CGI or Web programming in Perl?</dt> 
 
<dt>Where can I learn about object-oriented Perl programming?</dt> 
 
<dt>Where can I learn about linking C with Perl?</dt> 
 
<dt>I've read perlembed, perlguts, etc., but I can't embed perl in my C program; what am I doing wrong?</dt> 
 
<dt>When I tried to run my script, I got this message. What does it mean?</dt> 
 
<dt>What's MakeMaker?</dt> 

</dl> 
<dl> 
<dt>AUTHOR AND COPYRIGHT</dt> 

</dl> <h3>perlfaq4 - Data Manipulation</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Data: Numbers</dt> 

</dl> <dl> 
<dt>Why am I getting long decimals (eg, 19.9499999999999) instead of the numbers I should be getting (eg, 19.95)?</dt> 
 
<dt>Why is <b>int()</b> broken?</dt> 
 
<dt>Why isn't my octal data interpreted correctly?</dt> 
 
<dt>Does Perl have a <b>round()</b> function? What about <b>ceil()</b> and <b>floor()</b>? Trig functions?</dt> 
 
<dt>How do I convert between numeric representations/bases/radixes?</dt> 
<dd>How do I convert hexadecimal into decimal, How do I convert from decimal to hexadecimal, How do I convert from octal to decimal, How do I convert from decimal to octal, How do I convert from binary to decimal, How do I convert from decimal to binary</dd> 
<dt>Why doesn't &amp; work the way I want it to?</dt> 
 
<dt>How do I multiply matrices?</dt> 
 
<dt>How do I perform an operation on a series of integers?</dt> 
 
<dt>How can I output Roman numerals?</dt> 
 
<dt>Why aren't my random numbers random?</dt> 
 
<dt>How do I get a random number between X and Y?</dt> 

</dl> 
<dl> 
<dt>Data: Dates</dt> 

</dl> <dl> 
<dt>How do I find the day or week of the year?</dt> 
 
<dt>How do I find the current century or millennium?</dt> 
 
<dt>How can I compare two dates and find the difference?</dt> 
 
<dt>How can I take a string and turn it into epoch seconds?</dt> 
 
<dt>How can I find the Julian Day?</dt> 
 
<dt>How do I find yesterday's date?</dt> 
 
<dt>Does Perl have a Year 2000 or 2038 problem? Is Perl Y2K compliant?</dt> 

</dl> 
<dl> 
<dt>Data: Strings</dt> 

</dl> <dl> 
<dt>How do I validate input?</dt> 
 
<dt>How do I unescape a string?</dt> 
 
<dt>How do I remove consecutive pairs of characters?</dt> 
 
<dt>How do I expand function calls in a string?</dt> 
 
<dt>How do I find matching/nesting anything?</dt> 
 
<dt>How do I reverse a string?</dt> 
 
<dt>How do I expand tabs in a string?</dt> 
 
<dt>How do I reformat a paragraph?</dt> 
 
<dt>How can I access or change N characters of a string?</dt> 
 
<dt>How do I change the Nth occurrence of something?</dt> 
 
<dt>How can I count the number of occurrences of a substring within a string?</dt> 
 
<dt>How do I capitalize all the words on one line?</dt> 
 
<dt>How can I split a [character]-delimited string except when inside [character]?</dt> 
 
<dt>How do I strip blank space from the beginning/end of a string?</dt> 
 
<dt>How do I pad a string with blanks or pad a number with zeroes?</dt> 
 
<dt>How do I extract selected columns from a string?</dt> 
 
<dt>How do I find the soundex value of a string?</dt> 
 
<dt>How can I expand variables in text strings?</dt> 
 
<dt>Does Perl have anything like Ruby's #{} or Python's f string?</dt> 
 
<dt>What's wrong with always quoting &quot;$vars&quot;?</dt> 
 
<dt>Why don't my &lt;&lt;HERE documents work?</dt> 
<dd>There must be no space after the &lt;&lt; part, There (probably) should be a semicolon at the end of the opening token, You can't (easily) have any space in front of the tag, There needs to be at least a line separator after the end token</dd>
</dl> 
<dl> 
<dt>Data: Arrays</dt> 

</dl> <dl> 
<dt>What is the difference between a list and an array?</dt> 
 
<dt>What is the difference between $array[1] and @array[1]?</dt> 
 
<dt>How can I remove duplicate elements from a list or array?</dt> 
 
<dt>How can I tell whether a certain element is contained in a list or array?</dt> 
 
<dt>How do I compute the difference of two arrays? How do I compute the intersection of two arrays?</dt> 
 
<dt>How do I test whether two arrays or hashes are equal?</dt> 
 
<dt>How do I find the first array element for which a condition is true?</dt> 
 
<dt>How do I handle linked lists?</dt> 
 
<dt>How do I handle circular lists?</dt> 
 
<dt>How do I shuffle an array randomly?</dt> 
 
<dt>How do I process/modify each element of an array?</dt> 
 
<dt>How do I select a random element from an array?</dt> 
 
<dt>How do I permute N elements of a list?</dt> 
 
<dt>How do I sort an array by (anything)?</dt> 
 
<dt>How do I manipulate arrays of bits?</dt> 
 
<dt>Why does <b>defined()</b> return true on empty arrays and hashes?</dt> 

</dl> 
<dl> 
<dt>Data: Hashes (Associative Arrays)</dt> 

</dl> <dl> 
<dt>How do I process an entire hash?</dt> 
 
<dt>How do I merge two hashes?</dt> 
 
<dt>What happens if I add or remove keys from a hash while iterating over it?</dt> 
 
<dt>How do I look up a hash element by value?</dt> 
 
<dt>How can I know how many entries are in a hash?</dt> 
 
<dt>How do I sort a hash (optionally by value instead of key)?</dt> 
 
<dt>How can I always keep my hash sorted?</dt> 
 
<dt>What's the difference between &quot;delete&quot; and &quot;undef&quot; with hashes?</dt> 
 
<dt>Why don't my tied hashes make the defined/exists distinction?</dt> 
 
<dt>How do I reset an <b>each()</b> operation part-way through?</dt> 
 
<dt>How can I get the unique keys from two hashes?</dt> 
 
<dt>How can I store a multidimensional array in a DBM file?</dt> 
 
<dt>How can I make my hash remember the order I put elements into it?</dt> 
 
<dt>Why does passing a subroutine an undefined element in a hash create it?</dt> 
 
<dt>How can I make the Perl equivalent of a C structure/C++ class/hash or array of hashes or arrays?</dt> 
 
<dt>How can I use a reference as a hash key?</dt> 
 
<dt>How can I check if a key exists in a multilevel hash?</dt> 
 
<dt>How can I prevent addition of unwanted keys into a hash?</dt> 

</dl> 
<dl> 
<dt>Data: Misc</dt> 

</dl> <dl> 
<dt>How do I handle binary data correctly?</dt> 
 
<dt>How do I determine whether a scalar is a number/whole/integer/float?</dt> 
 
<dt>How do I keep persistent data across program calls?</dt> 
 
<dt>How do I print out or copy a recursive data structure?</dt> 
 
<dt>How do I define methods for every class/object?</dt> 
 
<dt>How do I verify a credit card checksum?</dt> 
 
<dt>How do I pack arrays of doubles or floats for XS code?</dt> 

</dl> 
<dl> 
<dt>AUTHOR AND COPYRIGHT</dt> 

</dl> <h3>perlfaq5 - Files and Formats</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>How do I flush/unbuffer an output filehandle? Why must I do this?</dt> 
 
<dt>How do I change, delete, or insert a line in a file, or append to the beginning of a file?</dt> 
 
<dt>How do I count the number of lines in a file?</dt> 
 
<dt>How do I delete the last N lines from a file?</dt> 
 
<dt>How can I use Perl's &quot;-i&quot; option from within a program?</dt> 
 
<dt>How can I copy a file?</dt> 
 
<dt>How do I make a temporary file name?</dt> 
 
<dt>How can I manipulate fixed-record-length files?</dt> 
 
<dt>How can I make a filehandle local to a subroutine? How do I pass filehandles between subroutines? How do I make an array of filehandles?</dt> 
 
<dt>How can I use a filehandle indirectly?</dt> 
 
<dt>How can I open a filehandle to a string?</dt> 
 
<dt>How can I set up a footer format to be used with <b>write()</b>?</dt> 
 
<dt>How can I <b>write()</b> into a string?</dt> 
 
<dt>How can I output my numbers with commas added?</dt> 
 
<dt>How can I translate tildes (~) in a filename?</dt> 
 
<dt>When I open a file read-write, why does it wipe it out?</dt> 
 
<dt>Why do I sometimes get an &quot;Argument list too long&quot; when I use &lt;*&gt;?</dt> 
 
<dt>How can I open a file named with a leading &quot;&gt;&quot; or trailing blanks?</dt> 
 
<dt>How can I reliably rename a file?</dt> 
 
<dt>How can I lock a file?</dt> 
 
<dt>Why can't I just open(FH, &quot;&gt;file.lock&quot;)?</dt> 
 
<dt>I still don't get locking. I just want to increment the number in the file. How can I do this?</dt> 
 
<dt>All I want to do is append a small amount of text to the end of a file. Do I still have to use locking?</dt> 
 
<dt>How do I randomly update a binary file?</dt> 
 
<dt>How do I get a file's timestamp in perl?</dt> 
 
<dt>How do I set a file's timestamp in perl?</dt> 
 
<dt>How do I print to more than one file at once?</dt> 
 
<dt>How can I read in an entire file all at once?</dt> 
 
<dt>How can I read in a file by paragraphs?</dt> 
 
<dt>How can I read a single character from a file? From the keyboard?</dt> 
 
<dt>How can I tell whether there's a character waiting on a filehandle?</dt> 
 
<dt>How do I do a &quot;tail -f&quot; in perl?</dt> 
 
<dt>How do I <b>dup()</b> a filehandle in Perl?</dt> 
 
<dt>How do I close a file descriptor by number?</dt> 
 
<dt>Why can't I use &quot;C:\temp\foo&quot; in DOS paths? Why doesn't `C:\temp\foo.exe` work?</dt> 
 
<dt>Why doesn't glob(&quot;*.*&quot;) get all the files?</dt> 
 
<dt>Why does Perl let me delete read-only files? Why does &quot;-i&quot; clobber protected files? Isn't this a bug in Perl?</dt> 
 
<dt>How do I select a random line from a file?</dt> 
 
<dt>Why do I get weird spaces when I print an array of lines?</dt> 
 
<dt>How do I traverse a directory tree?</dt> 
 
<dt>How do I delete a directory tree?</dt> 
 
<dt>How do I copy an entire directory?</dt> 

</dl> 
<dl> 
<dt>AUTHOR AND COPYRIGHT</dt> 

</dl> <h3>perlfaq6 - Regular Expressions</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>How can I hope to use regular expressions without creating illegible and unmaintainable code?</dt> 
<dd>Comments Outside the Regex, Comments Inside the Regex, Different Delimiters</dd> 
<dt>I'm having trouble matching over more than one line. What's wrong?</dt> 
 
<dt>How can I pull out lines between two patterns that are themselves on different lines?</dt> 
 
<dt>How do I match XML, HTML, or other nasty, ugly things with a regex?</dt> 
 
<dt>I put a regular expression into $/ but it didn't work. What's wrong?</dt> 
 
<dt>How do I substitute case-insensitively on the LHS while preserving case on the RHS?</dt> 
 
<dt>How can I make &quot;\w&quot; match national character sets?</dt> 
 
<dt>How can I match a locale-smart version of &quot;/[a-zA-Z]/&quot;?</dt> 
 
<dt>How can I quote a variable to use in a regex?</dt> 
 
<dt>What is &quot;/o&quot; really for?</dt> 
 
<dt>How do I use a regular expression to strip C-style comments from a file?</dt> 
 
<dt>Can I use Perl regular expressions to match balanced text?</dt> 
 
<dt>What does it mean that regexes are greedy? How can I get around it?</dt> 
 
<dt>How do I process each word on each line?</dt> 
 
<dt>How can I print out a word-frequency or line-frequency summary?</dt> 
 
<dt>How can I do approximate matching?</dt> 
 
<dt>How do I efficiently match many regular expressions at once?</dt> 
 
<dt>Why don't word-boundary searches with &quot;\b&quot; work for me?</dt> 
 
<dt>Why does using $&amp;, $`, or $' slow my program down?</dt> 
 
<dt>What good is &quot;\G&quot; in a regular expression?</dt> 
 
<dt>Are Perl regexes DFAs or NFAs? Are they POSIX compliant?</dt> 
 
<dt>What's wrong with using grep in a void context?</dt> 
 
<dt>How can I match strings with multibyte characters?</dt> 
 
<dt>How do I match a regular expression that's in a variable?</dt> 

</dl> 
<dl> 
<dt>AUTHOR AND COPYRIGHT</dt> 

</dl> <h3>perlfaq7 - General Perl Language Issues</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Can I get a BNF/yacc/RE for the Perl language?</dt> 
 
<dt>What are all these $@%&amp;* punctuation signs, and how do I know when to use them?</dt> 
 
<dt>Do I always/never have to quote my strings or use semicolons and commas?</dt> 
 
<dt>How do I skip some return values?</dt> 
 
<dt>How do I temporarily block warnings?</dt> 
 
<dt>What's an extension?</dt> 
 
<dt>Why do Perl operators have different precedence than C operators?</dt> 
 
<dt>How do I declare/create a structure?</dt> 
 
<dt>How do I create a module?</dt> 
 
<dt>How do I adopt or take over a module already on CPAN?</dt> 
 
<dt>How do I create a class?</dt> 
 
<dt>How can I tell if a variable is tainted?</dt> 
 
<dt>What's a closure?</dt> 
 
<dt>What is variable suicide and how can I prevent it?</dt> 
 
<dt>How can I pass/return a {Function, FileHandle, Array, Hash, Method, Regex}?</dt> 
<dd>Passing Variables and Functions, Passing Filehandles, Passing Regexes, Passing Methods</dd> 
<dt>How do I create a static variable?</dt> 
 
<dt>What's the difference between dynamic and lexical (static) scoping? Between <b>local()</b> and <b>my()</b>?</dt> 
 
<dt>How can I access a dynamic variable while a similarly named lexical is in scope?</dt> 
 
<dt>What's the difference between deep and shallow binding?</dt> 
 
<dt>Why doesn't &quot;my($foo) = &lt;$fh&gt;;&quot; work right?</dt> 
 
<dt>How do I redefine a builtin function, operator, or method?</dt> 
 
<dt>What's the difference between calling a function as &amp;foo and <b>foo()</b>?</dt> 
 
<dt>How do I create a switch or case statement?</dt> 
 
<dt>How can I catch accesses to undefined variables, functions, or methods?</dt> 
 
<dt>Why can't a method included in this same file be found?</dt> 
 
<dt>How can I find out my current or calling package?</dt> 
 
<dt>How can I comment out a large block of Perl code?</dt> 
 
<dt>How do I clear a package?</dt> 
 
<dt>How can I use a variable as a variable name?</dt> 
 
<dt>What does &quot;bad interpreter&quot; mean?</dt> 
 
<dt>Do I need to recompile XS modules when there is a change in the C library?</dt> 

</dl> 
<dl> 
<dt>AUTHOR AND COPYRIGHT</dt> 

</dl> <h3>perlfaq8 - System Interaction</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>How do I find out which operating system I'm running under?</dt> 
 
<dt>Why does <b>exec()</b> not return?</dt> 
 
<dt>How do I do fancy stuff with the keyboard/screen/mouse?</dt> 
<dd>Keyboard, Screen, Mouse</dd> 
<dt>How do I print something out in color?</dt> 
 
<dt>How do I read just one key without waiting for a return key?</dt> 
 
<dt>How do I check whether input is ready on the keyboard?</dt> 
 
<dt>How do I clear the screen?</dt> 
 
<dt>How do I get the screen size?</dt> 
 
<dt>How do I ask the user for a password?</dt> 
 
<dt>How do I read and write the serial port?</dt> 
<dd>lockfiles, open mode, end of line, flushing output, non-blocking input</dd> 
<dt>How do I decode encrypted password files?</dt> 
 
<dt>How do I start a process in the background?</dt> 
<dd>STDIN, STDOUT, and STDERR are shared, Signals, Zombies</dd> 
<dt>How do I trap control characters/signals?</dt> 
 
<dt>How do I modify the shadow password file on a Unix system?</dt> 
 
<dt>How do I set the time and date?</dt> 
 
<dt>How can I <b>sleep()</b> or <b>alarm()</b> for under a second?</dt> 
 
<dt>How can I measure time under a second?</dt> 
 
<dt>How can I do an <b>atexit()</b> or <b>setjmp()</b>/<b>longjmp()</b>? (Exception handling)</dt> 
 
<dt>Why doesn't my sockets program work under System V (Solaris)? What does the error message &quot;Protocol not supported&quot; mean?</dt> 
 
<dt>How can I call my system's unique C functions from Perl?</dt> 
 
<dt>Where do I get the include files to do <b>ioctl()</b> or <b>syscall()</b>?</dt> 
 
<dt>Why do setuid perl scripts complain about kernel problems?</dt> 
 
<dt>How can I open a pipe both to and from a command?</dt> 
 
<dt>Why can't I get the output of a command with <b>system()</b>?</dt> 
 
<dt>How can I capture STDERR from an external command?</dt> 
 
<dt>Why doesn't <b>open()</b> return an error when a pipe open fails?</dt> 
 
<dt>What's wrong with using backticks in a void context?</dt> 
 
<dt>How can I call backticks without shell processing?</dt> 
 
<dt>Why can't my script read from STDIN after I gave it EOF (^D on Unix, ^Z on MS-DOS)?</dt> 
 
<dt>How can I convert my shell script to perl?</dt> 
 
<dt>Can I use perl to run a telnet or ftp session?</dt> 
 
<dt>How can I write expect in Perl?</dt> 
 
<dt>Is there a way to hide perl's command line from programs such as &quot;ps&quot;?</dt> 
 
<dt>I {changed directory, modified my environment} in a perl script. How come the change disappeared when I exited the script? How do I get my changes to be visible?</dt> 
<dd>Unix</dd> 
<dt>How do I close a process's filehandle without waiting for it to complete?</dt> 
 
<dt>How do I fork a daemon process?</dt> 
 
<dt>How do I find out if I'm running interactively or not?</dt> 
 
<dt>How do I timeout a slow event?</dt> 
 
<dt>How do I set CPU limits?</dt> 
 
<dt>How do I avoid zombies on a Unix system?</dt> 
 
<dt>How do I use an SQL database?</dt> 
 
<dt>How do I make a <b>system()</b> exit on control-C?</dt> 
 
<dt>How do I open a file without blocking?</dt> 
 
<dt>How do I tell the difference between errors from the shell and perl?</dt> 
 
<dt>How do I install a module from CPAN?</dt> 
 
<dt>What's the difference between require and use?</dt> 
 
<dt>How do I keep my own module/library directory?</dt> 
 
<dt>How do I add the directory my program lives in to the module/library search path?</dt> 
 
<dt>How do I add a directory to my include path (@INC) at runtime?</dt> 
<dd>the &quot;PERLLIB&quot; environment variable, the &quot;PERL5LIB&quot; environment variable, the &quot;perl -Idir&quot; command line flag, the &quot;lib&quot; pragma:, the local::lib module:</dd> 
<dt>Where are modules installed?</dt> 
 
<dt>What is socket.ph and where do I get it?</dt> 

</dl> 
<dl> 
<dt>AUTHOR AND COPYRIGHT</dt> 

</dl> <h3>perlfaq9 - Web, Email and Networking</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Should I use a web framework?</dt> 
 
<dt>Which web framework should I use?</dt> 
<dd>Catalyst, Dancer2, Mojolicious, Web::Simple</dd> 
<dt>What is Plack and PSGI?</dt> 
 
<dt>How do I remove HTML from a string?</dt> 
 
<dt>How do I extract URLs?</dt> 
 
<dt>How do I fetch an HTML file?</dt> 
 
<dt>How do I automate an HTML form submission?</dt> 
 
<dt>How do I decode or create those %-encodings on the web?</dt> 
 
<dt>How do I redirect to another page?</dt> 
 
<dt>How do I put a password on my web pages?</dt> 
 
<dt>How do I make sure users can't enter values into a form that causes my CGI script to do bad things?</dt> 
 
<dt>How do I parse a mail header?</dt> 
 
<dt>How do I check a valid mail address?</dt> 
 
<dt>How do I decode a MIME/BASE64 string?</dt> 
 
<dt>How do I find the user's mail address?</dt> 
 
<dt>How do I send email?</dt> 
<dd>Email::Sender::Transport::Sendmail, Email::Sender::Transport::SMTP</dd> 
<dt>How do I use MIME to make an attachment to a mail message?</dt> 
 
<dt>How do I read email?</dt> 
 
<dt>How do I find out my hostname, domainname, or IP address?</dt> 
 
<dt>How do I fetch/put an (S)FTP file?</dt> 
 
<dt>How can I do RPC in Perl?</dt> 

</dl> 
<dl> 
<dt>AUTHOR AND COPYRIGHT</dt> 

</dl> <h3>perlsyn - Perl syntax: declarations, statements, comments</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Declarations</dt> 
 
<dt>Comments</dt> 
 
<dt>Simple Statements</dt> 
 
<dt>Statement Modifiers</dt> 
 
<dt>Compound Statements</dt> 
 
<dt>Loop Control</dt> 
 
<dt>For Loops</dt> 
 
<dt>Foreach Loops</dt> 
 
<dt>Try Catch Exception Handling</dt> 
 
<dt>Basic BLOCKs</dt> 
 
<dt>defer blocks</dt> 
 
<dt>Switch Statements</dt> 
 
<dt>Goto</dt> 
 
<dt>The Ellipsis Statement</dt> 
 
<dt>PODs: Embedded Documentation</dt> 
 
<dt>Plain Old Comments (Not!)</dt> 
 
<dt>Experimental Details on given and when</dt> 
<dd>1, 2, 3, 4, 5, 6, 7, 8, 9, 10</dd>
</dl>  <h3>perldata - Perl data types</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Variable names</dt> 
 
<dt>Identifier parsing</dt> 
 
<dt>Context</dt> 
 
<dt>Scalar values</dt> 
 
<dt>Scalar value constructors</dt> 
 
<dt>List value constructors</dt> 
 
<dt>Subscripts</dt> 
 
<dt>Multi-dimensional array emulation</dt> 
 
<dt>Slices</dt> 
 
<dt>Typeglobs and Filehandles</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>perlop - Perl expressions: operators, precedence, string literals</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Operator Precedence and Associativity</dt> 
 
<dt>Terms and List Operators (Leftward)</dt> 
 
<dt>The Arrow Operator</dt> 
 
<dt>Auto-increment and Auto-decrement</dt> 
 
<dt>Exponentiation</dt> 
 
<dt>Symbolic Unary Operators</dt> 
 
<dt>Binding Operators</dt> 
 
<dt>Multiplicative Operators</dt> 
 
<dt>Additive Operators</dt> 
 
<dt>Shift Operators</dt> 
 
<dt>Named Unary Operators</dt> 
 
<dt>Class Instance Operator</dt> 
 
<dt>Relational Operators</dt> 
 
<dt>Equality Operators</dt> 
<dd>1. Empty hashes or arrays match, 2. That is, each element smartmatches the element of the same index in the other array.[3], 3. If a circular reference is found, fall back to referential equality, 4. Either an actual number, or a string that looks like one</dd> 
<dt>Bitwise And</dt> 
 
<dt>Bitwise Or and Exclusive Or</dt> 
 
<dt>C-style Logical And</dt> 
 
<dt>C-style Logical Or, Xor, and Defined Or</dt> 
 
<dt>Range Operators</dt> 
 
<dt>Conditional Operator</dt> 
 
<dt>Assignment Operators</dt> 
 
<dt>Comma Operator</dt> 
 
<dt>List Operators (Rightward)</dt> 
 
<dt>Logical Not</dt> 
 
<dt>Logical And</dt> 
 
<dt>Logical or and Exclusive Or</dt> 
 
<dt>C Operators Missing From Perl</dt> 
<dd>unary &amp;, unary *, (TYPE)</dd> 
<dt>Quote and Quote-like Operators</dt> 
<dd>[1], [2], [3], [4], [5], [6], [7], [8], &quot;q/<i>STRING</i>/&quot; , '<i>STRING</i>', &quot;qq/<i>STRING</i>/&quot; <br/> , &quot;<i>STRING</i>&quot;, &quot;qx/<i>STRING</i>/&quot; , `<i>STRING</i>`, &quot;qw/<i>STRING</i>/&quot; , &quot;qr/<i>STRING</i>/msixpodualn&quot; , &quot;m/<i>PATTERN</i>/msixpodualngc&quot; <p> <br/> , &quot;/<i>PATTERN</i>/msixpodualngc&quot;, The empty pattern &quot;//&quot;, Matching in list context, &quot;\G <i>assertion</i>&quot;, &quot;m?<i>PATTERN</i>?msixpodualngc&quot; <br/> , &quot;s/<i>PATTERN</i>/<i>REPLACEMENT</i>/msixpodualngcer&quot;</p> <p> <br/> , &quot;tr/<i>SEARCHLIST</i>/<i>REPLACEMENTLIST</i>/cdsr&quot; <br/> , &quot;y/<i>SEARCHLIST</i>/<i>REPLACEMENTLIST</i>/cdsr&quot;, &quot;&lt;&lt;<i>EOT</i>&quot;, &quot;&lt;&lt;~<i>EOT</i>&quot;, Double Quotes, Single Quotes, Backticks, Finding the end, Interpolation , &quot;&lt;&lt;'EOF'&quot;, &quot;m''&quot;, the pattern of &quot;s'''&quot;, '', &quot;q//&quot;, &quot;tr'''&quot;, &quot;y'''&quot;, the replacement of &quot;s'''&quot;, &quot;tr///&quot;, &quot;y///&quot;, &quot;&quot;, ``, &quot;qq//&quot;, &quot;qx//&quot;, &quot;&lt;file*glob&gt;&quot;, &quot;&lt;&lt;&quot;EOF&quot;&quot;, The replacement of &quot;s///&quot;, &quot;RE&quot; in &quot;m?RE?&quot;, &quot;/RE/&quot;, &quot;m/RE/&quot;, &quot;s/RE/foo/&quot;,, Parsing regular expressions , Optimization of regular expressions</p> </dd> 
<dt>I/O Operators</dt> 
 
<dt>Constant Folding</dt> 
 
<dt>No-ops</dt> 
 
<dt>Bitwise String Operators</dt> 
 
<dt>Integer Arithmetic</dt> 
 
<dt>Floating-point Arithmetic</dt> 
 
<dt>Bigger Numbers</dt> 
 
<dt>C-style Logical Or</dt> 
 
<dt>C-style Logical Xor</dt> 
 
<dt>Logical Defined-Or</dt> 
 
<dt>Quote-Like Operators</dt> 
 
<dt>Indented Here-docs</dt> 

</dl> 
<dl> 
<dt>APPENDIX</dt> 

</dl> <dl> 
<dt>List of Extra Paired Delimiters</dt> 

</dl>  <h3>perlsub - Perl subroutines (user-defined functions)</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>documented later in this document, documented in perlmod, documented in perlobj, documented in perltie, documented in PerlIO::via, documented in perlfunc, documented in UNIVERSAL, documented in perldebguts, undocumented, used internally by the overload feature</dd>
</dl> <dl> 
<dt>Signatures</dt> 
 
<dt>Private Variables via <b>my()</b></dt> 
 
<dt>Persistent Private Variables</dt> 
 
<dt>Temporary Values via <b>local()</b></dt> 
 
<dt>Lvalue subroutines</dt> 
 
<dt>Lexical Subroutines</dt> 
 
<dt>Passing Symbol Table Entries (typeglobs)</dt> 
 
<dt>When to Still Use <b>local()</b></dt> 
 
<dt>Pass by Reference</dt> 
 
<dt>Prototypes</dt> 
 
<dt>Constant Functions</dt> 
 
<dt>Overriding Built-in Functions</dt> 
 
<dt>Autoloading</dt> 
 
<dt>Subroutine Attributes</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>perlfunc - Perl builtin functions</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Perl Functions by Category</dt> 
<dd>Functions for SCALARs or strings , Regular expressions and pattern matching , Numeric functions , Functions for real @ARRAYs , Functions for list data , Functions for real %HASHes , Input and output functions <br/> , Functions for fixed-length data or records, Functions for filehandles, files, or directories <br/> , Keywords related to the control flow of your Perl program , Keywords related to scoping, Miscellaneous functions, Functions for processes and process groups <br/> , Keywords related to Perl modules , Keywords related to classes and object-orientation <br/> , Low-level socket functions , System V interprocess communication functions <br/> , Fetching user and group info <br/> , Fetching network info , Time-related functions , Non-function keywords</dd> 
<dt>Portability</dt> 
 
<dt>Alphabetical Listing of Perl Functions</dt> 
<dd>-<i>X</i> FILEHANDLE <p>, -<i>X</i> EXPR, -<i>X</i> DIRHANDLE, -<i>X</i>, abs VALUE , abs, accept NEWSOCKET,GENERICSOCKET , alarm SECONDS , alarm, all BLOCK LIST, any BLOCK LIST, atan2 Y,X <br/> , bind SOCKET,NAME , binmode FILEHANDLE, LAYER , binmode FILEHANDLE, bless REF,CLASSNAME , bless REF, Bless the referred-to item into a specific package (recommended form):, Bless the referred-to item into package &quot;main&quot;:, Bless the referred-to item into the current package (not inheritable):, break, caller EXPR <br/> , caller, chdir EXPR , chdir FILEHANDLE, chdir DIRHANDLE, chdir, chmod LIST <br/> , chomp VARIABLE <br/> , chomp( LIST ), chomp, chop VARIABLE , chop( LIST ), chop, chown LIST , chr NUMBER <br/> , chr, chroot FILENAME , chroot, class NAMESPACE, class NAMESPACE VERSION, class NAMESPACE BLOCK, class NAMESPACE VERSION BLOCK, close FILEHANDLE , close, closedir DIRHANDLE , connect SOCKET,NAME , continue BLOCK , continue, cos EXPR , cos, crypt PLAINTEXT,SALT <br/> , dbmclose HASH , dbmopen HASH,DBNAME,MASK <br/> , defined EXPR , defined, delete EXPR , die LIST <br/> , do BLOCK , do EXPR , dump LABEL <br/> , dump EXPR, dump, each HASH , each ARRAY , eof FILEHANDLE , eof (), eof, eval EXPR <br/> , eval BLOCK, eval, String eval, Under the &quot;unicode_eval&quot; feature, Outside the &quot;unicode_eval&quot; feature, If upgraded, $v will be &quot;\xc4\x80&quot; (i.e., the &quot;use utf8&quot; has no effect.), If non-upgraded, $v will be &quot;\x{100}&quot;, Block eval, evalbytes EXPR , evalbytes, exec LIST <br/> , exec PROGRAM LIST, exists EXPR , exit EXPR , exit, exp EXPR , exp, fc EXPR <br/> , fc, fcntl FILEHANDLE,FUNCTION,SCALAR , __FILE__ , field VARNAME , fileno FILEHANDLE , fileno DIRHANDLE, flock FILEHANDLE,OPERATION , fork , format , formline PICTURE,LIST , getc FILEHANDLE , getc, getlogin <br/> , getpeername SOCKET , getpgrp PID , getppid , getpriority WHICH,WHO , getpwnam NAME</p>     <p> <br/> , getgrnam NAME, gethostbyname NAME, getnetbyname NAME, getprotobyname NAME, getpwuid UID, getgrgid GID, getservbyname NAME,PROTO, gethostbyaddr ADDR,ADDRTYPE, getnetbyaddr ADDR,ADDRTYPE, getprotobynumber NUMBER, getservbyport PORT,PROTO, getpwent, getgrent, gethostent, getnetent, getprotoent, getservent, setpwent, setgrent, sethostent STAYOPEN, setnetent STAYOPEN, setprotoent STAYOPEN, setservent STAYOPEN, endpwent, endgrent, endhostent, endnetent, endprotoent, endservent, getsockname SOCKET , getsockopt SOCKET,LEVEL,OPTNAME , glob EXPR <br/> , glob, gmtime EXPR <br/> , gmtime, goto LABEL , goto EXPR, goto &amp;NAME, grep BLOCK LIST , grep EXPR,LIST, hex EXPR <br/> , hex, import LIST , index STR,SUBSTR,POSITION , index STR,SUBSTR, int EXPR , int, ioctl FILEHANDLE,FUNCTION,SCALAR , join EXPR,LIST , keys HASH <br/> , keys ARRAY, kill SIGNAL, LIST, kill SIGNAL , last LABEL , last EXPR, last, lc EXPR , lc, If &quot;use bytes&quot; is in effect:, Otherwise, if &quot;use locale&quot; for &quot;LC_CTYPE&quot; is in effect:, Otherwise, If EXPR has the UTF8 flag set:, Otherwise, if &quot;use feature 'unicode_strings'&quot; or use locale ':not_characters' is in effect:, Otherwise:, lcfirst EXPR , lcfirst, length EXPR , length, __LINE__ , link OLDFILE,NEWFILE , listen SOCKET,QUEUESIZE , local EXPR , localtime EXPR , localtime, lock THING , log EXPR , log, lstat FILEHANDLE , lstat EXPR, lstat DIRHANDLE, lstat, m//, map BLOCK LIST , map EXPR,LIST, method NAME BLOCK , method NAME : ATTRS BLOCK, mkdir FILENAME,MODE , mkdir FILENAME, mkdir, msgctl ID,CMD,ARG , msgget KEY,FLAGS , msgrcv ID,VAR,SIZE,TYPE,FLAGS , msgsnd ID,MSG,FLAGS , my VARLIST , my TYPE VARLIST, my VARLIST : ATTRS, my TYPE VARLIST : ATTRS, next LABEL , next EXPR, next, no MODULE VERSION LIST , no MODULE VERSION, no MODULE LIST, no MODULE, no VERSION, oct EXPR <br/> , oct, open FILEHANDLE,MODE,EXPR <br/> , open FILEHANDLE,MODE,EXPR,LIST, open FILEHANDLE,MODE,REFERENCE, open FILEHANDLE,EXPR, open FILEHANDLE, Working with files, Simple examples, About filehandles, About modes, Checking the return value, Specifying I/O layers in MODE, Using &quot;undef&quot; for temporary files, Opening a filehandle into an in-memory scalar, Opening a filehandle into a command, Duping filehandles, Legacy usage, Specifying mode and filename as a single argument, Assigning a filehandle to a bareword, Calling &quot;open&quot; with one argument via global variables, Other considerations, Automatic filehandle closure, Automatic pipe flushing, Direct versus by-reference assignment of filehandles, Whitespace and special characters in the filename argument, Invoking C-style &quot;open&quot;, Portability issues, opendir DIRHANDLE,EXPR , ord EXPR , ord, our VARLIST , our TYPE VARLIST, our VARLIST : ATTRS, our TYPE VARLIST : ATTRS, pack TEMPLATE,LIST , package NAMESPACE, package NAMESPACE VERSION <br/> , package NAMESPACE BLOCK, package NAMESPACE VERSION BLOCK , __PACKAGE__ , __CLASS__ , pipe READHANDLE,WRITEHANDLE , pop ARRAY , pop, pos SCALAR , pos, print FILEHANDLE LIST , print FILEHANDLE, print LIST, print, printf FILEHANDLE FORMAT, LIST , printf FILEHANDLE, printf FORMAT, LIST, printf, prototype FUNCTION , prototype, push ARRAY,LIST , q/STRING/, qq/STRING/, qw/STRING/, qx/STRING/, qr/STRING/, quotemeta EXPR , quotemeta, rand EXPR , rand, <b>Security:</b>, Crypt::URandom, Crypt::PRNG, read FILEHANDLE,SCALAR,LENGTH,OFFSET <br/> , read FILEHANDLE,SCALAR,LENGTH, readdir DIRHANDLE , readline EXPR, readline , readlink EXPR , readlink, readpipe EXPR, readpipe , recv SOCKET,SCALAR,LENGTH,FLAGS , redo LABEL , redo EXPR, redo, ref EXPR , ref, rename OLDNAME,NEWNAME <br/> , require VERSION , require EXPR, require, reset EXPR , reset, return EXPR , return, reverse LIST <br/> , rewinddir DIRHANDLE , rindex STR,SUBSTR,POSITION , rindex STR,SUBSTR, rmdir FILENAME <br/> , rmdir, s///, say FILEHANDLE LIST , say FILEHANDLE, say LIST, say, scalar EXPR , seek FILEHANDLE,POSITION,WHENCE , seekdir DIRHANDLE,POS , select FILEHANDLE , select, select RBITS,WBITS,EBITS,TIMEOUT , semctl ID,SEMNUM,CMD,ARG , semget KEY,NSEMS,FLAGS , semop KEY,OPSTRING , send SOCKET,MSG,FLAGS,TO , send SOCKET,MSG,FLAGS, setpgrp PID,PGRP , setpriority WHICH,WHO,PRIORITY , setsockopt SOCKET,LEVEL,OPTNAME,OPTVAL , shift ARRAY , shift, shmctl ID,CMD,ARG , shmget KEY,SIZE,FLAGS , shmread ID,VAR,POS,SIZE , shmwrite ID,STRING,POS,SIZE, shutdown SOCKET,HOW , sin EXPR , sin, sleep EXPR , sleep, socket SOCKET,DOMAIN,TYPE,PROTOCOL , socketpair SOCKET1,SOCKET2,DOMAIN,TYPE,PROTOCOL , sort SUBNAME LIST , sort BLOCK LIST, sort LIST, splice ARRAY,OFFSET,LENGTH,LIST , splice ARRAY,OFFSET,LENGTH, splice ARRAY,OFFSET, splice ARRAY, split /PATTERN/,EXPR,LIMIT , split /PATTERN/,EXPR, split /PATTERN/, split, sprintf FORMAT, LIST , format parameter index, flags, vector flag, (minimum) width, precision, or maximum width , size, order of arguments, sqrt EXPR , sqrt, srand EXPR , srand, stat FILEHANDLE <br/> , stat EXPR, stat DIRHANDLE, stat, state VARLIST , state TYPE VARLIST, state VARLIST : ATTRS, state TYPE VARLIST : ATTRS, study SCALAR , study, sub NAME BLOCK , sub NAME (PROTO) BLOCK, sub NAME : ATTRS BLOCK, sub NAME (PROTO) : ATTRS BLOCK, __SUB__ , substr EXPR,OFFSET,LENGTH,REPLACEMENT <br/> , substr EXPR,OFFSET,LENGTH, substr EXPR,OFFSET, symlink OLDFILE,NEWFILE , syscall NUMBER, LIST , sysopen FILEHANDLE,FILENAME,MODE , sysopen FILEHANDLE,FILENAME,MODE,PERMS, sysread FILEHANDLE,SCALAR,LENGTH,OFFSET , sysread FILEHANDLE,SCALAR,LENGTH, sysseek FILEHANDLE,POSITION,WHENCE , system LIST , system PROGRAM LIST, syswrite FILEHANDLE,SCALAR,LENGTH,OFFSET , syswrite FILEHANDLE,SCALAR,LENGTH, syswrite FILEHANDLE,SCALAR, tell FILEHANDLE , tell, telldir DIRHANDLE , tie VARIABLE,CLASSNAME,LIST , tied VARIABLE , time , times , tr///, truncate FILEHANDLE,LENGTH , truncate EXPR,LENGTH, uc EXPR , uc, ucfirst EXPR , ucfirst, umask EXPR , umask, undef EXPR , undef, unlink LIST <br/> , unlink, unpack TEMPLATE,EXPR , unpack TEMPLATE, unshift ARRAY,LIST , untie VARIABLE , use Module VERSION LIST , use Module VERSION, use Module LIST, use Module, use VERSION, utime LIST , values HASH , values ARRAY, vec EXPR,OFFSET,BITS , wait , waitpid PID,FLAGS , wantarray , warn LIST <br/> , write FILEHANDLE , write EXPR, write, y///</p> </dd> 
<dt>Non-function Keywords by Cross-reference</dt> 
<dd>__DATA__, __END__, BEGIN, CHECK, END, INIT, UNITCHECK, DESTROY, and, cmp, eq, ge, gt, isa, le, lt, ne, not, or, x, xor, AUTOLOAD, else, elsif, for, foreach, if, unless, until, while, elseif, default, given, when, try, catch, finally, defer, ADJUST</dd>
</dl>  <h3>perlopentut - simple recipes for opening files and pipes in Perl</h3>
<dl> 
<dt>DESCRIPTION</dt> 
<dd><i>OK</i>, <i>HANDLE</i>, <i>MODE</i>, <i>PATHNAME</i></dd> 
<dt>Opening Text Files</dt> 

</dl> <dl> 
<dt>Opening Text Files for Reading</dt> 
 
<dt>Opening Text Files for Writing</dt> 

</dl> 
<dl> 
<dt>Opening Binary Files</dt> 
 
<dt>Opening Pipes</dt> 

</dl> <dl> 
<dt>Opening a pipe for reading</dt> 
 
<dt>Opening a pipe for writing</dt> 
 
<dt>Expressing the command as a list</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR and COPYRIGHT</dt> 

</dl> <h3>perlpacktut - tutorial on &quot;pack&quot; and &quot;unpack&quot;</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>The Basic Principle</dt> 
 
<dt>Packing Text</dt> 
 
<dt>Packing Numbers</dt> 

</dl> <dl> 
<dt>Integers</dt> 
 
<dt>Unpacking a Stack Frame</dt> 
 
<dt>How to Eat an Egg on a Net</dt> 
 
<dt>Byte-order modifiers</dt> 
 
<dt>Floating point Numbers</dt> 

</dl> 
<dl> 
<dt>Exotic Templates</dt> 

</dl> <dl> 
<dt>Bit Strings</dt> 
 
<dt>Uuencoding</dt> 
 
<dt>Doing Sums</dt> 
 
<dt>Unicode</dt> 
 
<dt>Another Portable Binary Encoding</dt> 

</dl> 
<dl> 
<dt>Template Grouping</dt> 
 
<dt>Lengths and Widths</dt> 

</dl> <dl> 
<dt>String Lengths</dt> 
 
<dt>Dynamic Templates</dt> 
 
<dt>Counting Repetitions</dt> 
 
<dt>Intel HEX</dt> 

</dl> 
<dl> 
<dt>Packing and Unpacking C Structures</dt> 

</dl> <dl> 
<dt>The Alignment Pit</dt> 
 
<dt>Dealing with Endian-ness</dt> 
 
<dt>Alignment, Take 2</dt> 
 
<dt>Alignment, Take 3</dt> 
 
<dt>Pointers for How to Use Them</dt> 

</dl> 
<dl> 
<dt>Pack Recipes</dt> 
 
<dt>Funnies Section</dt> 
 
<dt>Authors</dt> 

</dl> <h3>perlpod - the Plain Old Documentation format</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Ordinary Paragraph</dt> 
 
<dt>Verbatim Paragraph</dt> 
 
<dt>Command Paragraph</dt> 
<dd>&quot;=head1 <i>Heading Text</i>&quot; <br/> , &quot;=head2 <i>Heading Text</i>&quot;, &quot;=head3 <i>Heading Text</i>&quot;, &quot;=head4 <i>Heading Text</i>&quot;, &quot;=head5 <i>Heading Text</i>&quot;, &quot;=head6 <i>Heading Text</i>&quot;, &quot;=over <i>indentlevel</i>&quot; , &quot;=item <i>stuff...</i>&quot;, &quot;=back&quot;, &quot;=cut&quot; , &quot;=pod&quot; , &quot;=begin <i>formatname</i>&quot; , &quot;=end <i>formatname</i>&quot;, &quot;=for <i>formatname</i> <i>text...</i>&quot;, &quot;=encoding <i>encodingname</i>&quot;</dd> 
<dt>Formatting Codes</dt> 
<dd>&quot;I&lt;text&gt;&quot; -- italic text , &quot;B&lt;text&gt;&quot; -- bold text <br/> , &quot;U&lt;text&gt;&quot; -- underline text, &quot;C&lt;code&gt;&quot; -- code text , &quot;L&lt;name&gt;&quot; -- a hyperlink <br/> , &quot;E&lt;escape&gt;&quot; -- a character escape , &quot;F&lt;filename&gt;&quot; -- used for filenames <br/> , &quot;S&lt;text&gt;&quot; -- text contains non-breaking spaces , &quot;X&lt;topic name&gt;&quot; -- an index entry , &quot;Z&lt;&gt;&quot; -- a null (zero-effect) formatting code</dd> 
<dt>The Intent</dt> 
 
<dt>Embedding Pods in Perl Modules</dt> 
 
<dt>Hints for Writing Pod</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>perlpodspec - Plain Old Documentation: format specification and notes</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Pod Definitions</dt> 
 
<dt>Pod Commands</dt> 
<dd>&quot;=head1&quot;, &quot;=head2&quot;, &quot;=head3&quot;, &quot;=head4&quot;, &quot;=head5&quot;, &quot;=head6&quot;, &quot;=pod&quot;, &quot;=cut&quot;, &quot;=over&quot;, &quot;=item&quot;, &quot;=back&quot;, &quot;=begin formatname&quot;, &quot;=begin formatname parameter&quot;, &quot;=end formatname&quot;, &quot;=for formatname text...&quot;, &quot;=encoding encodingname&quot;</dd> 
<dt>Pod Formatting Codes</dt> 
<dd>&quot;I&lt;text&gt;&quot; -- italic text, &quot;B&lt;text&gt;&quot; -- bold text, &quot;U&lt;text&gt;&quot; -- underline text, &quot;C&lt;code&gt;&quot; -- code text, &quot;F&lt;filename&gt;&quot; -- style for filenames, &quot;X&lt;topic name&gt;&quot; -- an index entry, &quot;Z&lt;&gt;&quot; -- a null (zero-effect) formatting code, &quot;L&lt;name&gt;&quot; -- a hyperlink, &quot;E&lt;escape&gt;&quot; -- a character escape, &quot;S&lt;text&gt;&quot; -- text contains non-breaking spaces</dd> 
<dt>Notes on Implementing Pod Processors</dt> 
 
<dt>About L&lt;...&gt; Codes</dt> 
<dd>First:, Second:, Third:, Fourth:, Fifth:, Sixth:</dd> 
<dt>About =over...=back Regions</dt> 
 
<dt>About Data Paragraphs and &quot;=begin/=end&quot; Regions</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>perldocstyle - A style guide for writing Perl's documentation</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Purpose of this guide</dt> 
 
<dt>Intended audience</dt> 
 
<dt>Status of this document</dt> 

</dl> 
<dl> 
<dt>FUNDAMENTALS</dt> 

</dl> <dl> 
<dt>Choice of markup: Pod</dt> 
 
<dt>Choice of language: American English</dt> 
 
<dt>Choice of encoding: UTF-8</dt> 
 
<dt>Choice of underlying style guide: CMOS</dt> 
 
<dt>Contributing to Perl's documentation</dt> 

</dl> 
<dl> 
<dt>FORMATTING AND STRUCTURE</dt> 

</dl> <dl> 
<dt>Document structure</dt> 
 
<dt>Formatting rules</dt> 
 
<dt>Adding comments</dt> 
 
<dt>Perlfunc has special rules</dt> 

</dl> 
<dl> 
<dt>TONE AND STYLE</dt> 

</dl> <dl> 
<dt>Apply one of the four documentation modes</dt> 
 
<dt>Assume readers' intelligence, but not their knowledge</dt> 
 
<dt>Use meaningful variable and symbol names in examples</dt> 
 
<dt>Write in English, but not just for English-speakers</dt> 
 
<dt>Omit placeholder text or commentary</dt> 
 
<dt>Apply section-breaks and examples generously</dt> 
 
<dt>Lead with common cases and best practices</dt> 
 
<dt>Document Perl's present</dt> 
 
<dt>The documentation speaks with one voice</dt> 

</dl> 
<dl> 
<dt>INDEX OF PREFERRED TERMS</dt> 
<dd>built-in function, Darwin, macOS, man page, Perl; perl, Perl 5, Perl 6, Perl 5 Porters, the; porters, the; p5p, program, Raku, script, semicolon, Unix</dd> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>perlpodstyle - Perl POD style guide</h3>
<dl> 
<dt>DESCRIPTION</dt> 
<dd>NAME, SYNOPSIS, DESCRIPTION, OPTIONS, RETURN VALUE, ERRORS, DIAGNOSTICS, EXAMPLES, ENVIRONMENT, FILES, CAVEATS, BUGS, RESTRICTIONS, NOTES, AUTHOR, HISTORY, COPYRIGHT AND LICENSE, SEE ALSO</dd> 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perldiag - various Perl diagnostics</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perldeprecation - list Perl deprecations</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Unscheduled Deprecations</dt> 
 
<dt>Perl 5.44</dt> 
 
<dt>Perl 5.42</dt> 
 
<dt>Perl 5.40</dt> 
 
<dt>Perl 5.38</dt> 
 
<dt>Perl 5.34</dt> 
 
<dt>Perl 5.32</dt> 
 
<dt>Perl 5.30</dt> 
 
<dt>Perl 5.28</dt> 
 
<dt>Perl 5.26</dt> 
 
<dt>Perl 5.24</dt> 
 
<dt>Perl 5.16</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>perllexwarn - Perl Lexical Warnings</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <h3>perldebug - Perl debugging</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>The Perl Debugger</dt> 

</dl> <dl> 
<dt>Calling the Debugger</dt> 
<dd>perl -d program_name, perl -d -e 0, perl -d:ptkdb program_name, perl -dt threaded_program_name</dd> 
<dt>Debugger Commands</dt> 
<dd>h , h [command], h h, p expr , x [maxdepth] expr , V [pkg [vars]] , X [vars] , y [level [vars]] , T , s [expr] , n [expr] , r , &lt;CR&gt;, c [line|sub] , l , l min+incr, l min-max, l line, l subname, - , v [line] , . , f filename , /pattern/, ?pattern?, L [abw] , S [[!]regex] , t [n] , t [n] expr , b , b [line] [condition] , b [file]:[line] [condition] , b subname [condition] , b postpone subname [condition] , b load filename <br/> , b compile subname , B line , B * <br/> , disable [file]:[line] <br/> , disable [line] <br/> , enable [file]:[line] <br/> , enable [line] <br/> , a [line] command , A line , A * , w expr , W expr , W * , o , o booloption ... , o anyoption? ... , o option=value ... , &lt; ? , &lt; [ command ] , &lt; * , &lt;&lt; command , &gt; ? , &gt; command , &gt; * , &gt;&gt; command , { ? , { [ command ], { * , {{ command , ! number , ! -number , ! pattern , !! cmd , source file , H -number , q or ^D , R , |dbcmd , ||dbcmd , command, m expr , M , man [manpage]</dd> 
<dt>Configurable Options</dt> 
<dd>&quot;recallCommand&quot;, &quot;ShellBang&quot; , &quot;pager&quot; , &quot;tkRunning&quot; , &quot;signalLevel&quot;, &quot;warnLevel&quot;, &quot;dieLevel&quot; <br/> , &quot;AutoTrace&quot; , &quot;LineInfo&quot; , &quot;inhibit_exit&quot; , &quot;PrintRet&quot; , &quot;ornaments&quot; , &quot;frame&quot; , &quot;maxTraceLen&quot; , &quot;windowSize&quot; , &quot;arrayDepth&quot;, &quot;hashDepth&quot; , &quot;dumpDepth&quot; , &quot;compactDump&quot;, &quot;veryCompact&quot; , &quot;globPrint&quot; , &quot;DumpDBFiles&quot; , &quot;DumpPackages&quot; , &quot;DumpReused&quot; , &quot;quote&quot;, &quot;HighBit&quot;, &quot;undefPrint&quot; <br/> , &quot;UsageOnly&quot; , &quot;HistFile&quot; , &quot;HistSize&quot; , &quot;TTY&quot; , &quot;noTTY&quot; , &quot;ReadLine&quot; , &quot;NonStop&quot;</dd> 
<dt>Debugger Input/Output</dt> 
<dd>Prompt, Multiline commands, Stack backtrace , Line Listing Format, Frame listing</dd> 
<dt>Debugging Compile-Time Statements</dt> 
 
<dt>Debugger Customization</dt> 
 
<dt>Readline Support / History in the Debugger</dt> 
 
<dt>Editor Support for Debugging</dt> 
 
<dt>The Perl Profiler</dt> 

</dl> 
<dl> 
<dt>Debugging Regular Expressions</dt> 
 
<dt>Debugging Memory Usage</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>BUGS</dt> 

</dl> <h3>perlvar - Perl predefined variables</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>The Syntax of Variable Names</dt> 

</dl> 
<dl> 
<dt>SPECIAL VARIABLES</dt> 

</dl> <dl> 
<dt>General Variables</dt> 
<dd>$ARG, $_ , @ARG, @_ , $LIST_SEPARATOR, $&quot; , $PROCESS_ID, $PID, $$ , $PROGRAM_NAME, $0 , $REAL_GROUP_ID, $GID, $( <br/> , $EFFECTIVE_GROUP_ID, $EGID, $) , $REAL_USER_ID, $UID, $&lt; , $EFFECTIVE_USER_ID, $EUID, $&gt; , $SUBSCRIPT_SEPARATOR, $SUBSEP, $; , $a, $b , %ENV , $OLD_PERL_VERSION, $] , $SYSTEM_FD_MAX, $^F <br/> , @F , @INC , %INC , $INC , $INPLACE_EDIT, $^I , @ISA , $^M , ${^MAX_NESTED_EVAL_BEGIN_BLOCKS}, $OSNAME, $^O , %SIG , %{^HOOK} , require__before, require__after, $BASETIME, $^T , $PERL_VERSION, $^V , $EXECUTABLE_NAME, $^X</dd> 
<dt>Variables related to regular expressions</dt> 
<dd>$&lt;<i>digits</i>&gt; ($1, $2, ...) , @{^CAPTURE} <br/> , $MATCH, $&amp; , ${^MATCH} , $PREMATCH, $` , ${^PREMATCH} , $POSTMATCH, $' , ${^POSTMATCH} , $LAST_PAREN_MATCH, $+ , $LAST_SUBMATCH_RESULT, $^N , @LAST_MATCH_END, @+ , %{^CAPTURE}, %LAST_PAREN_MATCH, %+ , @LAST_MATCH_START, @- , &quot;$`&quot; is the same as &quot;substr($var, 0, $-[0])&quot;, $&amp; is the same as &quot;substr($var, $-[0], $+[0] - $-[0])&quot;, &quot;$'&quot; is the same as &quot;substr($var, $+[0])&quot;, $1 is the same as &quot;substr($var, $-[1], $+[1] - $-[1])&quot;, $2 is the same as &quot;substr($var, $-[2], $+[2] - $-[2])&quot;, $3 is the same as &quot;substr($var, $-[3], $+[3] - $-[3])&quot;, %{^CAPTURE_ALL} , %- , ${^LAST_SUCCESSFUL_PATTERN}, $LAST_REGEXP_CODE_RESULT, $^R , ${^RE_COMPILE_RECURSION_LIMIT} , ${^RE_DEBUG_FLAGS} , ${^RE_TRIE_MAXBUF}</dd> 
<dt>Variables related to filehandles</dt> 
<dd>$ARGV , @ARGV , ARGV , ARGVOUT , IO::Handle-&gt;output_field_separator( EXPR ), $OUTPUT_FIELD_SEPARATOR, $OFS, $, , HANDLE-&gt;input_line_number( EXPR ), $INPUT_LINE_NUMBER, $NR, $. , IO::Handle-&gt;input_record_separator( EXPR ), $INPUT_RECORD_SEPARATOR, $RS, $/ , IO::Handle-&gt;output_record_separator( EXPR ), $OUTPUT_RECORD_SEPARATOR, $ORS, $\ , HANDLE-&gt;autoflush( EXPR ), $OUTPUT_AUTOFLUSH, $| , ${^LAST_FH} , $ACCUMULATOR, $^A , IO::Handle-&gt;format_formfeed(EXPR), $FORMAT_FORMFEED, $^L , HANDLE-&gt;format_page_number(EXPR), $FORMAT_PAGE_NUMBER, $% , HANDLE-&gt;format_lines_left(EXPR), $FORMAT_LINES_LEFT, $- , IO::Handle-&gt;format_line_break_characters EXPR, $FORMAT_LINE_BREAK_CHARACTERS, $: , HANDLE-&gt;format_lines_per_page(EXPR), $FORMAT_LINES_PER_PAGE, $= , HANDLE-&gt;format_top_name(EXPR), $FORMAT_TOP_NAME, $^ , HANDLE-&gt;format_name(EXPR), $FORMAT_NAME, $~</dd> 
<dt>Error Variables</dt> 
<dd>${^CHILD_ERROR_NATIVE} , $EXTENDED_OS_ERROR, $^E <br/> , $EXCEPTIONS_BEING_CAUGHT, $^S , $WARNING, $^W , ${^WARNING_BITS} , $OS_ERROR, $ERRNO, $! , %OS_ERROR, %ERRNO, %! , $CHILD_ERROR, $? , $EVAL_ERROR, $@</dd> 
<dt>Variables related to the interpreter state</dt> 
<dd>$COMPILING, $^C , $DEBUGGING, $^D , ${^GLOBAL_PHASE} , CONSTRUCT, START, CHECK, INIT, RUN, END, DESTRUCT, $^H , %^H , ${^OPEN} , $PERLDB, $^P <br/> , 0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80, 0x100, 0x200, 0x400, 0x800, 0x1000, ${^TAINT} , ${^SAFE_LOCALES} , ${^UNICODE} , ${^UTF8CACHE} , ${^UTF8LOCALE}</dd> 
<dt>Deprecated and removed variables</dt> 
<dd>$# , $* , $[ , ${^ENCODING} , ${^WIN32_SLOPPY_STAT}</dd>
</dl>  <h3>perlre - Perl regular expressions</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>The Basics</dt> 
 
<dt>Modifiers</dt> 
<dd><b>&quot;m&quot;</b><b></b> , <b></b><b>&quot;s&quot;</b><b></b> , <b></b><b>&quot;i&quot;</b><b></b> , <b></b><b>&quot;x&quot;</b><b></b> and <b></b><b>&quot;xx&quot;</b><b></b> , <b></b><b>&quot;p&quot;</b><b></b> , <b></b><b>&quot;a&quot;</b><b></b>, <b></b><b>&quot;d&quot;</b><b></b>, <b></b><b>&quot;l&quot;</b><b></b>, and <b></b><b>&quot;u&quot;</b><b></b> <br/> , <b></b><b>&quot;n&quot;</b><b></b> , Other Modifiers</dd> 
<dt>Regular Expressions</dt> 
<dd>[1], [2], [3], [4], [5], [6], [7], [8]</dd> 
<dt>Quoting (escaping) metacharacters</dt> 
 
<dt>Extended Patterns</dt> 
<dd>&quot;(?#<i>text</i>)&quot; , &quot;(?adlupimnsx-imnsx)&quot;, &quot;(?^alupimnsx)&quot; , &quot;(?:<i>pattern</i>)&quot; , &quot;(?adluimnsx-imnsx:<i>pattern</i>)&quot;, &quot;(?^aluimnsx:<i>pattern</i>)&quot; , &quot;(?|<i>pattern</i>)&quot; , Lookaround Assertions , &quot;(?=<i>pattern</i>)&quot;, &quot;(*pla:<i>pattern</i>)&quot;, &quot;(*positive_lookahead:<i>pattern</i>)&quot; <br/> , &quot;(?!<i>pattern</i>)&quot;, &quot;(*nla:<i>pattern</i>)&quot;, &quot;(*negative_lookahead:<i>pattern</i>)&quot; <br/> , &quot;(?&lt;=<i>pattern</i>)&quot;, &quot;\K&quot;, &quot;(*plb:<i>pattern</i>)&quot;, &quot;(*positive_lookbehind:<i>pattern</i>)&quot; <p>, &quot;(?&lt;!<i>pattern</i>)&quot;, &quot;(*nlb:<i>pattern</i>)&quot;, &quot;(*negative_lookbehind:<i>pattern</i>)&quot; <br/> , &quot;(?&lt;<i>NAME</i>&gt;<i>pattern</i>)&quot;, &quot;(?'<i>NAME</i>'<i>pattern</i>)&quot; <br/> , &quot;\k&lt;<i>NAME</i>&gt;&quot;, &quot;\k'<i>NAME</i>'&quot;, &quot;\k{<i>NAME</i>}&quot;, &quot;(?{ <i>code</i> })&quot; , &quot;(*{ <i>code</i> })&quot; , &quot;(??{ <i>code</i> })&quot; <br/> , &quot;(?<i>PARNO</i>)&quot; &quot;(?-<i>PARNO</i>)&quot; &quot;(?+<i>PARNO</i>)&quot; &quot;(?R)&quot; &quot;(?0)&quot;</p>  <p> <br/> , &quot;(?&amp;<i>NAME</i>)&quot; , &quot;(?(<i>condition</i>)<i>yes-pattern</i>|<i>no-pattern</i>)&quot; , &quot;(?(<i>condition</i>)<i>yes-pattern</i>)&quot;, an integer in parentheses, a lookahead/lookbehind/evaluate zero-width assertion;, a name in angle brackets or single quotes, the special symbol &quot;(R)&quot;, &quot;(1)&quot; &quot;(2)&quot; .., &quot;(&lt;<i>NAME</i>&gt;)&quot; &quot;('<i>NAME</i>')&quot;, &quot;(?=...)&quot; &quot;(?!...)&quot; &quot;(?&lt;=...)&quot; &quot;(?&lt;!...)&quot;, &quot;(?{ <i>CODE</i> })&quot;, &quot;(*{ <i>CODE</i> })&quot;, &quot;(R)&quot;, &quot;(R1)&quot; &quot;(R2)&quot; .., &quot;(R&amp;<i>NAME</i>)&quot;, &quot;(DEFINE)&quot;, &quot;(?&gt;<i>pattern</i>)&quot;, &quot;(*atomic:<i>pattern</i>)&quot; <br/> , &quot;(?[ ])&quot;</p> </dd> 
<dt>Backtracking</dt> 
 
<dt>Script Runs</dt> 
 
<dt>Special Backtracking Control Verbs</dt> 
<dd>Verbs, &quot;(*PRUNE)&quot; &quot;(*PRUNE:<i>NAME</i>)&quot; , &quot;(*SKIP)&quot; &quot;(*SKIP:<i>NAME</i>)&quot; , &quot;(*MARK:<i>NAME</i>)&quot; &quot;(*:<i>NAME</i>)&quot; <br/> , &quot;(*THEN)&quot; &quot;(*THEN:<i>NAME</i>)&quot;, &quot;(*COMMIT)&quot; &quot;(*COMMIT:<i>arg</i>)&quot; , &quot;(*FAIL)&quot; &quot;(*F)&quot; &quot;(*FAIL:<i>arg</i>)&quot; , &quot;(*ACCEPT)&quot; &quot;(*ACCEPT:<i>arg</i>)&quot;</dd> 
<dt>Warning on &quot;\1&quot; Instead of $1</dt> 
 
<dt>Repeated Patterns Matching a Zero-length Substring</dt> 
 
<dt>Combining RE Pieces</dt> 
<dd>&quot;ST&quot;, &quot;S|T&quot;, &quot;S{REPEAT_COUNT}&quot;, &quot;S{min,max}&quot;, &quot;S{min,max}?&quot;, &quot;S?&quot;, &quot;S*&quot;, &quot;S+&quot;, &quot;S??&quot;, &quot;S*?&quot;, &quot;S+?&quot;, &quot;(?&gt;S)&quot;, &quot;(?=S)&quot;, &quot;(?&lt;=S)&quot;, &quot;(?!S)&quot;, &quot;(?&lt;!S)&quot;, &quot;(??{ <i>EXPR</i> })&quot;, &quot;(?<i>PARNO</i>)&quot;, &quot;(?(<i>condition</i>)<i>yes-pattern</i>|<i>no-pattern</i>)&quot;</dd> 
<dt>Creating Custom RE Engines</dt> 
 
<dt>Embedded Code Execution Frequency</dt> 
 
<dt>PCRE/Python Support</dt> 
<dd>&quot;(?P&lt;<i>NAME</i>&gt;<i>pattern</i>)&quot;, &quot;(?P=<i>NAME</i>)&quot;, &quot;(?P&gt;<i>NAME</i>)&quot;</dd> 
<dt>Quoting metacharacters</dt> 

</dl> 
<dl> 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perlrebackslash - Perl Regular Expression Backslash Sequences and Escapes</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>The backslash</dt> 
<dd>[1]</dd> 
<dt>All the sequences and escapes</dt> 
 
<dt>Character Escapes</dt> 
<dd>[1], [2]</dd> 
<dt>Modifiers</dt> 
 
<dt>Character classes</dt> 
 
<dt>Referencing</dt> 
 
<dt>Assertions</dt> 
<dd>\A, \z, \Z, \G, \b{}, \b, \B{}, \B, &quot;\b{gcb}&quot; or &quot;\b{g}&quot;, &quot;\b{lb}&quot;, &quot;\b{sb}&quot;, &quot;\b{wb}&quot;</dd> 
<dt>Misc</dt> 
<dd>\K, \N, \R , \X</dd>
</dl>  <h3>perlrecharclass - Perl Regular Expression Character Classes</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>The dot</dt> 
 
<dt>Backslash sequences</dt> 
<dd>If the &quot;/a&quot; modifier is in effect .., otherwise .., For code points above 255 .., For code points below 256 .., if locale rules are in effect .., if, instead, Unicode rules are in effect .., otherwise .., If the &quot;/a&quot; modifier is in effect .., otherwise .., For code points above 255 .., For code points below 256 .., if locale rules are in effect .., if, instead, Unicode rules are in effect .., otherwise .., [1], [2]</dd> 
<dt>Bracketed Character Classes</dt> 
<dd>[1], [2], [3], [4], [5], [6], [7], If the &quot;/a&quot; modifier, is in effect .., otherwise .., For code points above 255 .., For code points below 256 .., if locale rules are in effect .., &quot;word&quot;, &quot;ascii&quot;, &quot;blank&quot;, if, instead, Unicode rules are in effect .., otherwise ..</dd>
</dl>  <h3>perlreref - Perl Regular Expressions Reference</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>OPERATORS</dt> 
 
<dt>SYNTAX</dt> 
 
<dt>ESCAPE SEQUENCES</dt> 
 
<dt>CHARACTER CLASSES</dt> 
 
<dt>ANCHORS</dt> 
 
<dt>QUANTIFIERS</dt> 
 
<dt>EXTENDED CONSTRUCTS</dt> 
 
<dt>VARIABLES</dt> 
 
<dt>FUNCTIONS</dt> 
 
<dt>TERMINOLOGY</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>THANKS</dt> 

</dl> <h3>perlref - Perl references and nested data structures</h3>
<dl> 
<dt>NOTE</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Making References</dt> 
 
<dt>Using References</dt> 
 
<dt>Circular References</dt> 
 
<dt>Symbolic references</dt> 
 
<dt>Not-so-symbolic references</dt> 
 
<dt>Pseudo-hashes: Using an array as a hash</dt> 
 
<dt>Function Templates</dt> 
 
<dt>Postfix Dereference Syntax</dt> 
 
<dt>Postfix Reference Slicing</dt> 
 
<dt>Assigning to References</dt> 
 
<dt>Declaring a Reference to a Variable</dt> 

</dl> 
<dl> 
<dt>WARNING: Don't use references as hash keys</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perlform - Perl formats</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Text Fields</dt> 
 
<dt>Numeric Fields</dt> 
 
<dt>The Field @* for Variable-Width Multi-Line Text</dt> 
 
<dt>The Field ^* for Variable-Width One-line-at-a-time Text</dt> 
 
<dt>Specifying Values</dt> 
 
<dt>Using Fill Mode</dt> 
 
<dt>Suppressing Lines Where All Fields Are Void</dt> 
 
<dt>Repeating Format Lines</dt> 
 
<dt>Top of Form Processing</dt> 
 
<dt>Format Variables</dt> 

</dl> 
<dl> 
<dt>NOTES</dt> 

</dl> <dl> 
<dt>Footers</dt> 
 
<dt>Accessing Formatting Internals</dt> 

</dl> 
<dl> 
<dt>WARNINGS</dt> 

</dl> <h3>perlobj - Perl object reference</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>An Object is Simply a Data Structure</dt> 
 
<dt>A Class is Simply a Package</dt> 
 
<dt>A Method is Simply a Subroutine</dt> 
 
<dt>Method Invocation</dt> 
 
<dt>Inheritance</dt> 
 
<dt>Writing Constructors</dt> 
 
<dt>Attributes</dt> 
 
<dt>An Aside About Smarter and Safer Code</dt> 
 
<dt>Method Call Variations</dt> 
 
<dt>Invoking Class Methods</dt> 
 
<dt>&quot;bless&quot;, &quot;blessed&quot;, and &quot;ref&quot;</dt> 
 
<dt>The UNIVERSAL Class</dt> 
<dd>isa($class) , DOES($role) , can($method) , VERSION($need)</dd> 
<dt>AUTOLOAD</dt> 
 
<dt>Destructors</dt> 
 
<dt>Non-Hash Objects</dt> 
 
<dt>Inside-Out objects</dt> 
 
<dt>Pseudo-hashes</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>perltie - how to hide an object class in a simple variable</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Tying Scalars</dt> 
<dd>TIESCALAR classname, LIST , FETCH this , STORE this, value , UNTIE this , DESTROY this</dd> 
<dt>Tying Arrays</dt> 
<dd>TIEARRAY classname, LIST , FETCH this, index , STORE this, index, value , FETCHSIZE this , STORESIZE this, count , EXTEND this, count , EXISTS this, key , DELETE this, key , CLEAR this , PUSH this, LIST <br/> , POP this , SHIFT this , UNSHIFT this, LIST , SPLICE this, offset, length, LIST , UNTIE this , DESTROY this</dd> 
<dt>Tying Hashes</dt> 
<dd>USER, HOME, CLOBBER, LIST, TIEHASH classname, LIST , FETCH this, key , STORE this, key, value , DELETE this, key , CLEAR this , EXISTS this, key , FIRSTKEY this , NEXTKEY this, lastkey , SCALAR this , UNTIE this , DESTROY this</dd> 
<dt>Tying FileHandles</dt> 
<dd>TIEHANDLE classname, LIST , WRITE this, LIST , PRINT this, LIST , PRINTF this, LIST , READ this, LIST , READLINE this , GETC this , EOF this , CLOSE this , UNTIE this , DESTROY this</dd> 
<dt>UNTIE this</dt> 
 
<dt>The &quot;untie&quot; Gotcha</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>BUGS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>perldbmfilter - Perl DBM Filters</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd><b>filter_store_key</b>, <b>filter_store_value</b>, <b>filter_fetch_key</b>, <b>filter_fetch_value</b></dd>
</dl> <dl> 
<dt>The Filter</dt> 
 
<dt>An Example: the NULL termination problem</dt> 
 
<dt>Another Example: Key is a C int</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>perlclass - Perl class syntax reference</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>History</dt> 

</dl> 
<dl> 
<dt>KEYWORDS</dt> 

</dl> <dl> 
<dt>class</dt> 
 
<dt>field</dt> 
 
<dt>method</dt> 

</dl> 
<dl> 
<dt>ATTRIBUTES</dt> 

</dl> <dl> 
<dt>Class attributes</dt> 
 
<dt>Field attributes</dt> 
 
<dt>Method attributes</dt> 

</dl> 
<dl> 
<dt>OBJECT LIFECYCLE</dt> 

</dl> <dl> 
<dt>Construction</dt> 
 
<dt>Adjustment</dt> 
 
<dt>Lifetime</dt> 
 
<dt>Destruction</dt> 

</dl> 
<dl> 
<dt>TODO</dt> 
<dd>Roles, Parameters to ADJUST blocks, ADJUST blocks as true blocks, More accessor generator attributes, Metaprogramming, Extension Customisation</dd> 
<dt>KNOWN BUGS</dt> 
 
<dt>AUTHORS</dt> 

</dl> <h3>perlipc - Perl interprocess communication (signals, fifos, pipes, safe subprocesses, sockets, and semaphores)</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Signals</dt> 

</dl> <dl> 
<dt>Handling the SIGHUP Signal in Daemons</dt> 
 
<dt>Deferred Signals (Safe Signals)</dt> 
<dd>Long-running opcodes, Interrupting IO, Restartable system calls, Signals as &quot;faults&quot;, Signals triggered by operating system state</dd>
</dl> 
<dl> 
<dt>Named Pipes</dt> 
 
<dt>Using <b>open()</b> for IPC</dt> 

</dl> <dl> 
<dt>Filehandles</dt> 
 
<dt>Background Processes</dt> 
 
<dt>Complete Dissociation of Child from Parent</dt> 
 
<dt>Safe Pipe Opens</dt> 
 
<dt>Avoiding Pipe Deadlocks</dt> 
 
<dt>Bidirectional Communication with Another Process</dt> 
 
<dt>Bidirectional Communication with Yourself</dt> 

</dl> 
<dl> 
<dt>Sockets: Client/Server Communication</dt> 

</dl> <dl> 
<dt>Internet Line Terminators</dt> 
 
<dt>Internet TCP Clients and Servers</dt> 
 
<dt>Unix-Domain TCP Clients and Servers</dt> 

</dl> 
<dl> 
<dt>TCP Clients with IO::Socket</dt> 

</dl> <dl> 
<dt>A Simple Client</dt> 
<dd>&quot;Proto&quot;, &quot;PeerAddr&quot;, &quot;PeerPort&quot;</dd> 
<dt>A Webget Client</dt> 
 
<dt>Interactive Client with IO::Socket</dt> 

</dl> 
<dl> 
<dt>TCP Servers with IO::Socket</dt> 
<dd>Proto, LocalPort, Listen, Reuse</dd> 
<dt>UDP: Message Passing</dt> 
 
<dt>SysV IPC</dt> 
 
<dt>NOTES</dt> 
 
<dt>BUGS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perlfork - Perl's <b>fork()</b> emulation</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Behavior of other Perl features in forked pseudo-processes</dt> 
<dd>$$ or $PROCESS_ID, %ENV, <b>chdir()</b> and all other builtins that accept filenames, <b>wait()</b> and <b>waitpid()</b>, <b>kill()</b>, <b>exec()</b>, <b>exit()</b>, Open handles to files, directories and network sockets</dd> 
<dt>Resource limits</dt> 
 
<dt>Killing the parent process</dt> 
 
<dt>Lifetime of the parent process and pseudo-processes</dt> 

</dl> 
<dl> 
<dt>CAVEATS AND LIMITATIONS</dt> 
<dd>BEGIN blocks, Open filehandles, Open directory handles, Forking pipe <b>open()</b> not yet implemented, Global state maintained by XSUBs, Interpreter embedded in larger application, Thread-safety of extensions</dd> 
<dt>PORTABILITY CAVEATS</dt> 
 
<dt>BUGS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perlnumber - semantics of numbers and numeric operations in Perl</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Storing numbers</dt> 
 
<dt>Numeric operators and numeric conversions</dt> 
 
<dt>Flavors of Perl numeric operations</dt> 
<dd>Arithmetic operators, ++, Arithmetic operators during &quot;use integer&quot;, Other mathematical operators, Bitwise operators, Bitwise operators during &quot;use integer&quot;, Operators which expect an integer, Operators which expect a string</dd> 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perlthrtut - Tutorial on threads in Perl</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>What Is A Thread Anyway?</dt> 
 
<dt>Threaded Program Models</dt> 

</dl> <dl> 
<dt>Boss/Worker</dt> 
 
<dt>Work Crew</dt> 
 
<dt>Pipeline</dt> 

</dl> 
<dl> 
<dt>What kind of threads are Perl threads?</dt> 
 
<dt>Thread-Safe Modules</dt> 
 
<dt>Thread Basics</dt> 

</dl> <dl> 
<dt>Basic Thread Support</dt> 
 
<dt>A Note about the Examples</dt> 
 
<dt>Creating Threads</dt> 
 
<dt>Waiting For A Thread To Exit</dt> 
 
<dt>Ignoring A Thread</dt> 
 
<dt>Process and Thread Termination</dt> 

</dl> 
<dl> 
<dt>Threads And Data</dt> 

</dl> <dl> 
<dt>Shared And Unshared Data</dt> 
 
<dt>Thread Pitfalls: Races</dt> 

</dl> 
<dl> 
<dt>Synchronization and control</dt> 

</dl> <dl> 
<dt>Controlling access: <b>lock()</b></dt> 
 
<dt>A Thread Pitfall: Deadlocks</dt> 
 
<dt>Queues: Passing Data Around</dt> 
 
<dt>Semaphores: Synchronizing Data Access</dt> 
 
<dt>Basic semaphores</dt> 
 
<dt>Advanced Semaphores</dt> 
 
<dt>Waiting for a Condition</dt> 
 
<dt>Giving up control</dt> 

</dl> 
<dl> 
<dt>General Thread Utility Routines</dt> 

</dl> <dl> 
<dt>What Thread Am I In?</dt> 
 
<dt>Thread IDs</dt> 
 
<dt>Are These Threads The Same?</dt> 
 
<dt>What Threads Are Running?</dt> 

</dl> 
<dl> 
<dt>A Complete Example</dt> 
 
<dt>Different implementations of threads</dt> 
 
<dt>Performance considerations</dt> 
 
<dt>Process-scope Changes</dt> 
 
<dt>Thread-Safety of System Libraries</dt> 
 
<dt>Conclusion</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>Bibliography</dt> 

</dl> <dl> 
<dt>Introductory Texts</dt> 
 
<dt>OS-Related References</dt> 
 
<dt>Other References</dt> 

</dl> 
<dl> 
<dt>Acknowledgements</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>Copyrights</dt> 

</dl> <h3>perlport - Writing portable Perl</h3>
<dl> 
<dt>DESCRIPTION</dt> 
<dd>Not all Perl programs have to be portable, Nearly all of Perl already <i>is</i> portable</dd> 
<dt>ISSUES</dt> 

</dl> <dl> 
<dt>Newlines</dt> 
 
<dt>Numbers endianness and Width</dt> 
 
<dt>Files and Filesystems</dt> 
 
<dt>System Interaction</dt> 
 
<dt>Command names versus file pathnames</dt> 
 
<dt>Networking</dt> 
 
<dt>Interprocess Communication (IPC)</dt> 
 
<dt>External Subroutines (XS)</dt> 
 
<dt>Standard Modules</dt> 
 
<dt>Time and Date</dt> 
 
<dt>Character sets and character encoding</dt> 
 
<dt>Internationalisation</dt> 
 
<dt>System Resources</dt> 
 
<dt>Security</dt> 
 
<dt>Style</dt> 

</dl> 
<dl> 
<dt>CPAN Testers</dt> 
 
<dt>PLATFORMS</dt> 

</dl> <dl> 
<dt>Unix</dt> 
 
<dt>DOS and Derivatives</dt> 
 
<dt>VMS</dt> 
 
<dt>VOS</dt> 
 
<dt>EBCDIC Platforms</dt> 
 
<dt>Acorn RISC OS</dt> 
 
<dt>Other perls</dt> 

</dl> 
<dl> 
<dt>FUNCTION IMPLEMENTATIONS</dt> 

</dl> <dl> 
<dt>Alphabetical Listing of Perl Functions</dt> 
<dd>-<i>X</i>, alarm, atan2, binmode, chdir, chmod, chown, chroot, crypt, dbmclose, dbmopen, dump, exec, exit, fcntl, flock, fork, getlogin, getpgrp, getppid, getpriority, getpwnam, getgrnam, getnetbyname, getpwuid, getgrgid, getnetbyaddr, getprotobynumber, getpwent, getgrent, gethostbyname, gethostent, getnetent, getprotoent, getservent, seekdir, sethostent, setnetent, setprotoent, setservent, endpwent, endgrent, endhostent, endnetent, endprotoent, endservent, getsockopt, glob, gmtime, ioctl, kill, link, localtime, lstat, msgctl, msgget, msgsnd, msgrcv, open, readlink, rename, rewinddir, select, semctl, semget, semop, setgrent, setpgrp, setpriority, setpwent, setsockopt, shmctl, shmget, shmread, shmwrite, sleep, socketpair, stat, symlink, syscall, sysopen, system, telldir, times, truncate, umask, utime, wait, waitpid</dd>
</dl> 
<dl> 
<dt>Supported Platforms</dt> 
<dd>Linux (x86, ARM, IA64), HP-UX, AIX, Win32, Windows 2000, Windows XP, Windows Server 2003, Windows Vista, Windows Server 2008, Windows 7, Cygwin, Solaris (x86, SPARC), OpenVMS, Alpha (7.2 and later), I64 (8.2 and later), NetBSD, FreeBSD, Debian GNU/kFreeBSD, Haiku, Irix (6.5. What else?), OpenBSD, Dragonfly BSD, Midnight BSD, QNX Neutrino RTOS (6.5.0), MirOS BSD, Stratus OpenVOS (17.0 or later), time_t issues that may or may not be fixed, Stratus VOS / OpenVOS, AIX, Android, FreeMINT</dd> 
<dt>EOL Platforms</dt> 

</dl> <dl> 
<dt>(Perl 5.37.1)</dt> 
<dd>Ultrix</dd> 
<dt>(Perl 5.36)</dt> 
<dd>NetWare, DOS/DJGPP, AT&amp;T UWIN</dd> 
<dt>(Perl 5.20)</dt> 
<dd>AT&amp;T 3b1</dd> 
<dt>(Perl 5.14)</dt> 
<dd>Windows 95, Windows 98, Windows ME, Windows NT4</dd> 
<dt>(Perl 5.12)</dt> 
<dd>Atari MiNT, Apollo Domain/OS, Apple Mac OS 8/9, Tenon Machten</dd>
</dl> 
<dl> 
<dt>Supported Platforms (Perl 5.8)</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS / CONTRIBUTORS</dt> 

</dl> <h3>perllocale - Perl locale handling (internationalization and localization)</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>WHAT IS A LOCALE</dt> 
<dd>Category &quot;LC_NUMERIC&quot;: Numeric formatting, Category &quot;LC_MONETARY&quot;: Formatting of monetary amounts, Category &quot;LC_TIME&quot;: Date/Time formatting, Category &quot;LC_COLLATE&quot;: Collation, Category &quot;LC_CTYPE&quot;: Character Types, Category &quot;LC_MESSAGES&quot;: Error and other messages, Category &quot;LC_TIME&quot;: Date/Time formatting, Category &quot;LC_ALL&quot;, Other categories</dd> 
<dt>PREPARING TO USE LOCALES</dt> 
 
<dt>USING LOCALES</dt> 

</dl> <dl> 
<dt>The &quot;use locale&quot; pragma</dt> 
<dd><b>Not within the scope of </b><b>&quot;use locale&quot;</b>, <b>Lingering effects of </b><b>&quot;use locale&quot;</b><b></b>, <b>Under </b><b>&quot;&quot;use locale&quot;;&quot;</b><b></b></dd> 
<dt>The setlocale function</dt> 
 
<dt>Multi-threaded operation</dt> 
 
<dt>Finding locales</dt> 
 
<dt>LOCALE PROBLEMS</dt> 
 
<dt>The localeconv function</dt> 
 
<dt>I18N::Langinfo</dt> 

</dl> 
<dl> 
<dt>LOCALE CATEGORIES</dt> 

</dl> <dl> 
<dt>Category &quot;LC_COLLATE&quot;: Collation: Text Comparisons and Sorting</dt> 
 
<dt>Category &quot;LC_CTYPE&quot;: Character Types</dt> 
 
<dt>Category &quot;LC_NUMERIC&quot;: Numeric Formatting</dt> 
 
<dt>Category &quot;LC_MONETARY&quot;: Formatting of monetary amounts</dt> 
 
<dt>Category &quot;LC_TIME&quot;: Representation of time</dt> 
 
<dt>Category &quot;LC_MESSAGES&quot;: System messages</dt> 
 
<dt>Other categories</dt> 

</dl> 
<dl> 
<dt>SECURITY</dt> 
 
<dt>ENVIRONMENT</dt> 
<dd>PERL_SKIP_LOCALE_INIT, PERL_BADLANG, DPKG_RUNNING_VERSION, &quot;LC_ALL&quot;, &quot;LANGUAGE&quot;, &quot;LC_CTYPE&quot;, &quot;LC_COLLATE&quot;, &quot;LC_MONETARY&quot;, &quot;LC_NUMERIC&quot;, &quot;LC_TIME&quot;, &quot;LANG&quot;</dd>
</dl> <dl> 
<dt>Examples</dt> 

</dl> 
<dl> 
<dt>NOTES</dt> 

</dl> <dl> 
<dt>String &quot;eval&quot; and &quot;LC_NUMERIC&quot;</dt> 
 
<dt>Backward compatibility</dt> 
 
<dt>I18N:Collate obsolete</dt> 
 
<dt>Sort speed and memory use impacts</dt> 
 
<dt>Freely available locale definitions</dt> 
 
<dt>I18n and l10n</dt> 
 
<dt>An imperfect standard</dt> 

</dl> 
<dl> 
<dt>Unicode and UTF-8</dt> 
 
<dt>BUGS</dt> 

</dl> <dl> 
<dt>Collation of strings containing embedded &quot;NUL&quot; characters</dt> 
 
<dt>&quot;LANGUAGE&quot;</dt> 
 
<dt>Embedded perls and multi-threaded</dt> 
 
<dt>Broken systems</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>perluniintro - Perl Unicode introduction</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Unicode</dt> 
 
<dt>Perl's Unicode Support</dt> 
 
<dt>Perl's Unicode Model</dt> 
 
<dt>Unicode and EBCDIC</dt> 
 
<dt>Creating Unicode</dt> 
 
<dt>Handling Unicode</dt> 
 
<dt>Legacy Encodings</dt> 
 
<dt>Unicode I/O</dt> 
 
<dt>Displaying Unicode As Text</dt> 
 
<dt>Special Cases</dt> 
 
<dt>Advanced Topics</dt> 
 
<dt>Miscellaneous</dt> 
 
<dt>Questions With Answers</dt> 
 
<dt>Hexadecimal Notation</dt> 
 
<dt>Further Resources</dt> 

</dl> 
<dl> 
<dt>UNICODE IN OLDER PERLS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>ACKNOWLEDGMENTS</dt> 
 
<dt>AUTHOR, COPYRIGHT, AND LICENSE</dt> 

</dl> <h3>perlunicode - Unicode support in Perl</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Important Caveats</dt> 
<dd>Safest if you &quot;use feature 'unicode_strings'&quot;, Input and Output Layers, You must convert your non-ASCII, non-UTF-8 Perl scripts to be UTF-8, &quot;use utf8&quot; still needed to enable UTF-8 in scripts, UTF-16 scripts autodetected</dd> 
<dt>Byte and Character Semantics</dt> 
 
<dt>ASCII Rules versus Unicode Rules</dt> 
<dd>When the string has been upgraded to UTF-8, There are additional methods for regular expression patterns</dd> 
<dt>Extended Grapheme Clusters (Logical characters)</dt> 
 
<dt>Unicode Character Properties</dt> 
<dd><b>&quot;\p{All}&quot;</b><b></b>, <b></b><b>&quot;\p{Alnum}&quot;</b><b></b>, <b></b><b>&quot;\p{Any}&quot;</b><b></b>, <b></b><b>&quot;\p{ASCII}&quot;</b><b></b>, <b></b><b>&quot;\p{Assigned}&quot;</b><b></b>, <b></b><b>&quot;\p{Blank}&quot;</b><b></b>, <b></b><b>&quot;\p{Decomposition_Type:</b> <b>Non_Canonical}&quot;</b><b></b> (Short: &quot;\p{Dt=NonCanon}&quot;), <b></b><b>&quot;\p{Graph}&quot;</b><b></b>, <b></b><b>&quot;\p{HorizSpace}&quot;</b><b></b>, <b></b><b>&quot;\p{In=*}&quot;</b><b></b>, <b></b><b>&quot;\p{PerlSpace}&quot;</b><b></b>, <b></b><b>&quot;\p{PerlWord}&quot;</b><b></b>, <b></b><b>&quot;\p{Posix...}&quot;</b><b></b>, <b></b><b>&quot;\p{Present_In: *}&quot;</b><b></b> (Short: &quot;\p{In=*}&quot;), <b></b><b>&quot;\p{Print}&quot;</b><b></b>, <b></b><b>&quot;\p{SpacePerl}&quot;</b><b></b>, <b></b><b>&quot;\p{Title}&quot;</b><b></b> and <b></b><b>&quot;\p{Titlecase}&quot;</b><b></b>, <b></b><b>&quot;\p{Unicode}&quot;</b><b></b>, <b></b><b>&quot;\p{VertSpace}&quot;</b><b></b>, <b></b><b>&quot;\p{Word}&quot;</b><b></b>, <b></b><b>&quot;\p{XPosix...}&quot;</b><b></b></dd> 
<dt>Comparison of &quot;\N{...}&quot; and &quot;\p{name=...}&quot;</dt> 
<dd>[1], [2], [3], [4], [5]</dd> 
<dt>Wildcards in Property Values</dt> 
 
<dt>User-Defined Character Properties</dt> 
 
<dt>User-Defined Case Mappings (for serious hackers only)</dt> 
 
<dt>Character Encodings for Input and Output</dt> 
 
<dt>Unicode Regular Expression Support Level</dt> 
<dd>[1] &quot;\N{U+...}&quot; and &quot;\x{...}&quot;, [2] &quot;\p{...}&quot; &quot;\P{...}&quot;. This requirement is for a minimal list of properties. Perl supports these.	See R2.7 for other properties, [3], [4], [5] &quot;\b&quot; &quot;\B&quot; meet most, but not all, the details of this requirement, but &quot;\b{wb}&quot; and &quot;\B{wb}&quot; do, as well as the stricter R2.3, [6], [7], [8] UTF-8/UTF-EBDDIC used in Perl allows not only &quot;U+10000&quot; to &quot;U+10FFFF&quot; but also beyond &quot;U+10FFFF&quot;, [9] Unicode has rewritten this portion of UTS#18 to say that getting canonical equivalence (see UAX#15 &quot;Unicode Normalization Forms&quot; &lt;https://www.unicode.org/reports/tr15&gt;) is basically to be done at the programmer level. Use NFD to write both your regular expressions and text to match them against (you can use Unicode::Normalize), [10] Perl has &quot;\X&quot; and &quot;\b{gcb}&quot;. Unicode has retracted their &quot;Grapheme Cluster Mode&quot;, and recently added string properties, which Perl does not yet support, [11] see UAX#29 &quot;Unicode Text Segmentation&quot; &lt;https://www.unicode.org/reports/tr29&gt;,, [12] see &quot;Wildcards in Property Values&quot; in perlunicode above, [13] Perl supports all the properties in the Unicode Character Database (UCD). It does not yet support the listed properties that come from other Unicode sources, [14] The only optional property that Perl supports is Named Sequence. None of these properties are in the UCD</dd> 
<dt>Unicode Encodings</dt> 
 
<dt>Noncharacter code points</dt> 
 
<dt>Beyond Unicode code points</dt> 
 
<dt>Security Implications of Unicode</dt> 
 
<dt>Unicode in Perl on EBCDIC</dt> 
 
<dt>Locales</dt> 
 
<dt>When Unicode Does Not Happen</dt> 
 
<dt>The &quot;Unicode Bug&quot;</dt> 
 
<dt>Forcing Unicode in Perl (Or Unforcing Unicode in Perl)</dt> 
 
<dt>Using Unicode in XS</dt> 
 
<dt>Hacking Perl to work on earlier Unicode versions (for very serious hackers only)</dt> 
 
<dt>Porting code from perl-5.6.X</dt> 

</dl> 
<dl> 
<dt>BUGS</dt> 

</dl> <dl> 
<dt>Interaction with Extensions</dt> 
 
<dt>Speed</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>perlunicook - cookbookish examples of handling Unicode in Perl</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>℞ 0: Standard preamble</dt> 
 
<dt>℞ 1: Generic Unicode-savvy filter</dt> 
 
<dt>℞ 2: Fine-tuning Unicode warnings</dt> 
 
<dt>℞ 3: Declare source in utf8 for identifiers and literals</dt> 
 
<dt>℞ 4: Characters and their numbers</dt> 
 
<dt>℞ 5: Unicode literals by character number</dt> 
 
<dt>℞ 6: Get character name by number</dt> 
 
<dt>℞ 7: Get character number by name</dt> 
 
<dt>℞ 8: Unicode named characters</dt> 
 
<dt>℞ 9: Unicode named sequences</dt> 
 
<dt>℞ 10: Custom named characters</dt> 
 
<dt>℞ 11: Names of CJK codepoints</dt> 
 
<dt>℞ 12: Explicit encode/decode</dt> 
 
<dt>℞ 13: Decode program arguments as utf8</dt> 
 
<dt>℞ 14: Decode program arguments as locale encoding</dt> 
 
<dt>℞ 15: Declare STD{IN,OUT,ERR} to be utf8</dt> 
 
<dt>℞ 16: Declare STD{IN,OUT,ERR} to be in locale encoding</dt> 
 
<dt>℞ 17: Make file I/O default to utf8</dt> 
 
<dt>℞ 18: Make all I/O and args default to utf8</dt> 
 
<dt>℞ 19: Open file with specific encoding</dt> 
 
<dt>℞ 20: Unicode casing</dt> 
 
<dt>℞ 21: Unicode case-insensitive comparisons</dt> 
 
<dt>℞ 22: Match Unicode linebreak sequence in regex</dt> 
 
<dt>℞ 23: Get character category</dt> 
 
<dt>℞ 24: Disabling Unicode-awareness in builtin charclasses</dt> 
 
<dt>℞ 25: Match Unicode properties in regex with \p, \P</dt> 
 
<dt>℞ 26: Custom character properties</dt> 
 
<dt>℞ 27: Unicode normalization</dt> 
 
<dt>℞ 28: Convert non-ASCII Unicode numerics</dt> 
 
<dt>℞ 29: Match Unicode grapheme cluster in regex</dt> 
 
<dt>℞ 30: Extract by grapheme instead of by codepoint (regex)</dt> 
 
<dt>℞ 31: Extract by grapheme instead of by codepoint (substr)</dt> 
 
<dt>℞ 32: Reverse string by grapheme</dt> 
 
<dt>℞ 33: String length in graphemes</dt> 
 
<dt>℞ 34: Unicode column-width for printing</dt> 
 
<dt>℞ 35: Unicode collation</dt> 
 
<dt>℞ 36: Case- <i>and</i> accent-insensitive Unicode sort</dt> 
 
<dt>℞ 37: Unicode locale collation</dt> 
 
<dt>℞ 38: Making &quot;cmp&quot; work on text instead of codepoints</dt> 
 
<dt>℞ 39: Case- <i>and</i> accent-insensitive comparisons</dt> 
 
<dt>℞ 40: Case- <i>and</i> accent-insensitive locale comparisons</dt> 
 
<dt>℞ 41: Unicode linebreaking</dt> 
 
<dt>℞ 42: Unicode text in DBM hashes, the tedious way</dt> 
 
<dt>℞ 43: Unicode text in DBM hashes, the easy way</dt> 
 
<dt>℞ 44: PROGRAM: Demo of Unicode collation and printing</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
<dd>§3.13 Default Case Algorithms, page 113; §4.2 Case, pages 120–122; Case Mappings, page 166–172, especially Caseless Matching starting on page 170, UAX #44: Unicode Character Database, UTS #18: Unicode Regular Expressions, UAX #15: Unicode Normalization Forms, UTS #10: Unicode Collation Algorithm, UAX #29: Unicode Text Segmentation, UAX #14: Unicode Line Breaking Algorithm, UAX #11: East Asian Width</dd> 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENCE</dt> 
 
<dt>REVISION HISTORY</dt> 

</dl> <h3>perlunifaq - Perl Unicode FAQ</h3>
<dl> 
<dt>Q and A</dt> 

</dl> <dl> 
<dt>perlunitut isn't really a Unicode tutorial, is it?</dt> 
 
<dt>What character encodings does Perl support?</dt> 
 
<dt>Which version of perl should I use?</dt> 
 
<dt>What about binary data, like images?</dt> 
 
<dt>When should I decode or encode?</dt> 
 
<dt>What if I don't decode?</dt> 
 
<dt>What if I don't encode?</dt> 
<dd>If the string's characters are all code point 255 or lower, Perl outputs bytes that match those code points. This is what happens with encoded strings. It can also, though, happen with unencoded strings that happen to be all code point 255 or lower, Otherwise, Perl outputs the string encoded as UTF-8. This only happens with strings you neglected to encode. Since that should not happen, Perl also throws a &quot;wide character&quot; warning in this case</dd> 
<dt>Is there a way to automatically decode or encode?</dt> 
 
<dt>What if I don't know which encoding was used?</dt> 
 
<dt>Can I use Unicode in my Perl sources?</dt> 
 
<dt>Data::Dumper doesn't restore the UTF8 flag; is it broken?</dt> 
 
<dt>Why do regex character classes sometimes match only in the ASCII range?</dt> 
 
<dt>Why do some characters not uppercase or lowercase correctly?</dt> 
 
<dt>How can I determine if a string is a text string or a binary string?</dt> 
 
<dt>How do I convert from encoding FOO to encoding BAR?</dt> 
 
<dt>What are &quot;decode_utf8&quot; and &quot;encode_utf8&quot;?</dt> 
 
<dt>What is a &quot;wide character&quot;?</dt> 

</dl> 
<dl> 
<dt>INTERNALS</dt> 

</dl> <dl> 
<dt>What is &quot;the UTF8 flag&quot;?</dt> 
 
<dt>What about the &quot;use bytes&quot; pragma?</dt> 
 
<dt>What about the &quot;use encoding&quot; pragma?</dt> 
 
<dt>What is the difference between &quot;:encoding&quot; and &quot;:utf8&quot;?</dt> 
 
<dt>What's the difference between &quot;UTF-8&quot; and &quot;utf8&quot;?</dt> 
 
<dt>I lost track; what encoding is the internal format really?</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perluniprops - Index of Unicode Version 16.0.0 character properties in Perl</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Properties accessible through &quot;\p{}&quot; and &quot;\P{}&quot;</dt> 
<dd>Single form (&quot;\p{name}&quot;) tighter rules:, white space adjacent to a non-word character, underscores separating digits in numbers, Compound form (&quot;\p{name=value}&quot; or &quot;\p{name:value}&quot;) tighter rules:, Stabilized, Deprecated, Obsolete, Discouraged, <b>*</b> is a wild-card, <b>(\d+)</b> in the info column gives the number of Unicode code points matched by this property, <b>D</b> means this is deprecated, <b>O</b> means this is obsolete, <b>S</b> means this is stabilized, <b>T</b> means tighter (stricter) name matching applies, <b>X</b> means use of this form is discouraged, and may not be stable</dd>
</dl> <dl> 
<dt>Legal &quot;\p{}&quot; and &quot;\P{}&quot; constructs that match no characters</dt> 
<dd>\p{Canonical_Combining_Class=Attached_Below_Left}, \p{Canonical_Combining_Class=CCC133}, \p{Grapheme_Cluster_Break=E_Base}, \p{Grapheme_Cluster_Break=E_Base_GAZ}, \p{Grapheme_Cluster_Break=E_Modifier}, \p{Grapheme_Cluster_Break=Glue_After_Zwj}, \p{Word_Break=E_Base}, \p{Word_Break=E_Base_GAZ}, \p{Word_Break=E_Modifier}, \p{Word_Break=Glue_After_Zwj}</dd>
</dl> 
<dl> 
<dt>Properties accessible through Unicode::UCD</dt> 
 
<dt>Properties accessible through other means</dt> 
 
<dt>Unicode character properties that are NOT accepted by Perl</dt> 
<dd><i>Expands_On_NFC</i> (XO_NFC), <i>Expands_On_NFD</i> (XO_NFD), <i>Expands_On_NFKC</i> (XO_NFKC), <i>Expands_On_NFKD</i> (XO_NFKD), <i>Grapheme_Link</i> (Gr_Link), <i>Jamo_Short_Name</i> (JSN), <i>Other_Alphabetic</i> (OAlpha), <i>Other_Default_Ignorable_Code_Point</i> (ODI), <i>Other_Grapheme_Extend</i> (OGr_Ext), <i>Other_ID_Continue</i> (OIDC), <i>Other_ID_Start</i> (OIDS), <i>Other_Lowercase</i> (OLower), <i>Other_Math</i> (OMath), <i>Other_Uppercase</i> (OUpper), <i>Script=Katakana_Or_Hiragana</i> (sc=Hrkt), <i>Script_Extensions=Katakana_Or_Hiragana</i> (scx=Hrkt)</dd> 
<dt>Other information in the Unicode data base</dt> 
<dd><i>auxiliary/GraphemeBreakTest.html</i>, <i>auxiliary/LineBreakTest.html</i>, <i>auxiliary/SentenceBreakTest.html</i>, <i>auxiliary/WordBreakTest.html</i>, <i>BidiCharacterTest.txt</i>, <i>BidiTest.txt</i>, <i>CJKRadicals.txt</i>, <i>confusables.txt</i>, <i>confusablesSummary.txt</i>, <i>DoNotEmit.txt</i>, <i>intentional.txt</i>, <i>emoji/ReadMe.txt</i>, <i>ReadMe.txt</i>, <i>EmojiSources.txt</i>, <i>extracted/DName.txt</i>, <i>Index.txt</i>, <i>NamedSqProv.txt</i>, <i>NamesList.html</i>, <i>NamesList.txt</i>, <i>NormalizationCorrections.txt</i>, <i>NushuSources.txt</i>, <i>StandardizedVariants.html</i>, <i>StandardizedVariants.txt</i>, <i>TangutSources.txt</i>, <i>USourceData.txt</i>, <i>USourceGlyphs.pdf</i></dd> 
<dt>SEE ALSO</dt> 

</dl> <h3>perlunitut - Perl Unicode Tutorial</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Definitions</dt> 
 
<dt>Your new toolkit</dt> 
 
<dt>I/O flow (the actual 5 minute tutorial)</dt> 

</dl> 
<dl> 
<dt>SUMMARY</dt> 
 
<dt>Q and A (or FAQ)</dt> 
 
<dt>ACKNOWLEDGEMENTS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perlebcdic - Considerations for running Perl on EBCDIC platforms</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>COMMON CHARACTER CODE SETS</dt> 

</dl> <dl> 
<dt>ASCII</dt> 
 
<dt>ISO 8859</dt> 
 
<dt>Latin 1 (ISO 8859-1)</dt> 
 
<dt>EBCDIC</dt> 
<dd><b>0037</b>, <b>1047</b>, <b>POSIX-BC</b></dd> 
<dt>Unicode code points versus EBCDIC code points</dt> 
 
<dt>Unicode and UTF</dt> 
 
<dt>Using Encode</dt> 

</dl> 
<dl> 
<dt>SINGLE OCTET TABLES</dt> 
<dd>recipe 0, recipe 1, recipe 2, recipe 3, recipe 4, recipe 5, recipe 6</dd>
</dl> <dl> 
<dt>Table in hex, sorted in 1047 order</dt> 

</dl> 
<dl> 
<dt>IDENTIFYING CHARACTER CODE SETS</dt> 
 
<dt>CONVERSIONS</dt> 

</dl> <dl> 
<dt>utf8::unicode_to_native() and utf8::native_to_unicode()</dt> 
 
<dt>tr///</dt> 
 
<dt>iconv</dt> 
 
<dt>C RTL</dt> 

</dl> 
<dl> 
<dt>OPERATOR DIFFERENCES</dt> 
 
<dt>FUNCTION DIFFERENCES</dt> 
<dd>chr(), ord(), pack(), print(), printf(), sort(), sprintf(), unpack()</dd> 
<dt>REGULAR EXPRESSION DIFFERENCES</dt> 
 
<dt>SOCKETS</dt> 
 
<dt>SORTING</dt> 

</dl> <dl> 
<dt>Ignore ASCII vs. EBCDIC sort differences</dt> 
 
<dt>Use a sort helper function</dt> 
 
<dt>MONO CASE then sort data (for non-digits, non-underscore)</dt> 
 
<dt>Perform sorting on one type of platform only</dt> 

</dl> 
<dl> 
<dt>TRANSFORMATION FORMATS</dt> 

</dl> <dl> 
<dt>URL decoding and encoding</dt> 
 
<dt>uu encoding and decoding</dt> 
 
<dt>Quoted-Printable encoding and decoding</dt> 
 
<dt>Caesarean ciphers</dt> 

</dl> 
<dl> 
<dt>Hashing order and checksums</dt> 
 
<dt>I18N AND L10N</dt> 
 
<dt>MULTI-OCTET CHARACTER SETS</dt> 
 
<dt>OS ISSUES</dt> 

</dl> <dl> 
<dt>OS/400</dt> 
<dd>PASE, IFS access</dd> 
<dt>OS/390, z/OS</dt> 
<dd>&quot;sigaction&quot;, &quot;chcp&quot;, dataset access, &quot;iconv&quot;, locales</dd> 
<dt>POSIX-BC?</dt> 

</dl> 
<dl> 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>REFERENCES</dt> 
 
<dt>HISTORY</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>perlsec - Perl security</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SECURITY VULNERABILITY CONTACT INFORMATION</dt> 
 
<dt>SECURITY MECHANISMS AND CONCERNS</dt> 

</dl> <dl> 
<dt>Taint mode</dt> 
 
<dt>Laundering and Detecting Tainted Data</dt> 
 
<dt>Switches On the &quot;#!&quot; Line</dt> 
 
<dt>Taint mode and @INC</dt> 
 
<dt>Cleaning Up Your Path</dt> 
 
<dt>Shebang Race Condition</dt> 
 
<dt>Protecting Your Programs</dt> 
 
<dt>Unicode</dt> 
 
<dt>Algorithmic Complexity Attacks</dt> 
<dd>Hash Seed Randomization, Hash Traversal Randomization, Bucket Order Perturbance, New Default Hash Function, Alternative Hash Functions</dd> 
<dt>Using Sudo</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>perlsecpolicy - Perl security report handling policy</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>REPORTING SECURITY ISSUES IN PERL</dt> 
 
<dt>WHAT ARE SECURITY ISSUES</dt> 

</dl> <dl> 
<dt>Software covered by the Perl security team</dt> 
 
<dt>Bugs that may qualify as security issues in Perl</dt> 
 
<dt>Bugs that do not qualify as security issues in Perl</dt> 
 
<dt>Bugs that require special categorization</dt> 

</dl> 
<dl> 
<dt>HOW WE DEAL WITH SECURITY ISSUES</dt> 

</dl> <dl> 
<dt>Perl's vulnerability remediation workflow</dt> 
 
<dt>Publicly known and zero-day security issues</dt> 
 
<dt>Vulnerability credit and bounties</dt> 
 
<dt>Embargo Period</dt> 
 
<dt>Example Release Process</dt> 

</dl>  <h3>perlmod - Perl modules (packages and symbol tables)</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Is this the document you were after?</dt> 
<dd>This doc, perlnewmod, perlmodstyle</dd> 
<dt>Packages</dt> 
 
<dt>Symbol Tables</dt> 
 
<dt>BEGIN, UNITCHECK, CHECK, INIT and END</dt> 
 
<dt>Perl Classes</dt> 
 
<dt>Perl Modules</dt> 
 
<dt>Making your module threadsafe</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>perlmodlib - constructing new Perl modules and finding existing ones</h3>
<dl> 
<dt>THE PERL MODULE LIBRARY</dt> 

</dl> <dl> 
<dt>Pragmatic Modules</dt> 
<dd>attributes, autodie, autodie::exception, autodie::exception::system, autodie::hints, autodie::skip, autouse, base, bigfloat, bigint, bignum, bigrat, blib, builtin, bytes, charnames, constant, deprecate, diagnostics, encoding, encoding::warnings, experimental, feature, fields, filetest, if, integer, less, lib, locale, mro, ok, open, ops, overload, overloading, parent, re, sigtrap, sort, source::encoding, stable, strict, subs, threads, threads::shared, utf8, vars, version, vmsish, warnings, warnings::register</dd> 
<dt>Standard Modules</dt> 
<dd>Amiga::ARexx, Amiga::Exec, AnyDBM_File, App::Cpan, App::Prove, App::Prove::State, App::Prove::State::Result, App::Prove::State::Result::Test, Archive::Tar, Archive::Tar::File, Attribute::Handlers, AutoLoader, AutoSplit, B, B::Concise, B::Deparse, B::Op_private, B::Showlex, B::Terse, B::Xref, Benchmark, &quot;IO::Socket::IP&quot;, &quot;Socket&quot;, &quot;Test2::Tools::Refcount&quot;, CORE, CPAN, CPAN::API::HOWTO, CPAN::Debug, CPAN::Distroprefs, CPAN::FirstTime, CPAN::HandleConfig, CPAN::Kwalify, CPAN::Meta, CPAN::Meta::Converter, CPAN::Meta::Feature, CPAN::Meta::History, CPAN::Meta::History::Meta_1_0, CPAN::Meta::History::Meta_1_1, CPAN::Meta::History::Meta_1_2, CPAN::Meta::History::Meta_1_3, CPAN::Meta::History::Meta_1_4, CPAN::Meta::Merge, CPAN::Meta::Prereqs, CPAN::Meta::Requirements, CPAN::Meta::Requirements::Range, CPAN::Meta::Spec, CPAN::Meta::Validator, CPAN::Meta::YAML, CPAN::Nox, CPAN::Plugin, CPAN::Plugin::Specfile, CPAN::Queue, CPAN::Tarzip, CPAN::Version, Carp, Class::Struct, Compress::Raw::Bzip2, Compress::Raw::Zlib, Compress::Zlib, Config, Config::Extensions, Config::Perl::V, Cwd, DB, DBM_Filter, DBM_Filter::compress, DBM_Filter::encode, DBM_Filter::int32, DBM_Filter::null, DBM_Filter::utf8, DB_File, Data::Dumper, Devel::PPPort, Devel::Peek, Devel::SelfStubber, Digest, Digest::MD5, Digest::SHA, Digest::base, Digest::file, DirHandle, Dumpvalue, DynaLoader, Encode, Encode::Alias, Encode::Byte, Encode::CJKConstants, Encode::CN, Encode::CN::HZ, Encode::Config, Encode::EBCDIC, Encode::Encoder, Encode::Encoding, Encode::GSM0338, Encode::Guess, Encode::JP, Encode::JP::H2Z, Encode::JP::JIS7, Encode::KR, Encode::KR::2022_KR, Encode::MIME::Header, Encode::MIME::Name, Encode::PerlIO, Encode::Supported, Encode::Symbol, Encode::TW, Encode::Unicode, Encode::Unicode::UTF7, English, Env, Errno, Exporter, Exporter::Heavy, ExtUtils::CBuilder, ExtUtils::CBuilder::Platform::Windows, ExtUtils::Command, ExtUtils::Command::MM, ExtUtils::Constant, ExtUtils::Constant::Base, ExtUtils::Constant::Utils, ExtUtils::Constant::XS, ExtUtils::Embed, ExtUtils::Install, ExtUtils::Installed, ExtUtils::Liblist, ExtUtils::MM, ExtUtils::MM_AIX, ExtUtils::MM_Any, ExtUtils::MM_BeOS, ExtUtils::MM_Cygwin, ExtUtils::MM_DOS, ExtUtils::MM_Darwin, ExtUtils::MM_MacOS, ExtUtils::MM_NW5, ExtUtils::MM_OS2, ExtUtils::MM_OS390, ExtUtils::MM_QNX, ExtUtils::MM_UWIN, ExtUtils::MM_Unix, ExtUtils::MM_VMS, ExtUtils::MM_VOS, ExtUtils::MM_Win32, ExtUtils::MM_Win95, ExtUtils::MY, ExtUtils::MakeMaker, ExtUtils::MakeMaker::Config, ExtUtils::MakeMaker::FAQ, ExtUtils::MakeMaker::Locale, ExtUtils::MakeMaker::Tutorial, ExtUtils::Manifest, ExtUtils::Miniperl, ExtUtils::Mkbootstrap, ExtUtils::Mksymlists, ExtUtils::PL2Bat, ExtUtils::Packlist, ExtUtils::ParseXS, ExtUtils::ParseXS::Constants, ExtUtils::ParseXS::Eval, ExtUtils::ParseXS::Node, ExtUtils::ParseXS::Utilities, ExtUtils::Typemaps, ExtUtils::Typemaps::Cmd, ExtUtils::Typemaps::InputMap, ExtUtils::Typemaps::OutputMap, ExtUtils::Typemaps::Type, ExtUtils::XSSymSet, ExtUtils::testlib, Fatal, Fcntl, File::Basename, File::Compare, File::Copy, File::DosGlob, File::Fetch, File::Find, File::Glob, File::GlobMapper, File::Path, File::Spec, File::Spec::AmigaOS, File::Spec::Cygwin, File::Spec::Epoc, File::Spec::Functions, File::Spec::Mac, File::Spec::OS2, File::Spec::Unix, File::Spec::VMS, File::Spec::Win32, File::Temp, File::stat, FileCache, FileHandle, Filter::Simple, Filter::Util::Call, FindBin, GDBM_File, Getopt::Long, Getopt::Long::Parser, Getopt::Std, HTTP::Tiny, Hash::Util, Hash::Util::FieldHash, I18N::Collate, I18N::LangTags, I18N::LangTags::Detect, I18N::LangTags::List, I18N::Langinfo, IO, IO::Compress, IO::Compress::Base, IO::Compress::Bzip2, IO::Compress::Deflate, IO::Compress::FAQ, IO::Compress::Gzip, IO::Compress::RawDeflate, IO::Compress::Zip, IO::Dir, IO::File, IO::Handle, IO::Pipe, IO::Poll, IO::Seekable, IO::Select, IO::Socket, IO::Socket::INET, IO::Socket::UNIX, IO::Uncompress::AnyInflate, IO::Uncompress::AnyUncompress, IO::Uncompress::Base, IO::Uncompress::Bunzip2, IO::Uncompress::Gunzip, IO::Uncompress::Inflate, IO::Uncompress::RawInflate, IO::Uncompress::Unzip, IO::Zlib, IPC::Cmd, IPC::Msg, IPC::Open2, IPC::Open3, IPC::Semaphore, IPC::SharedMem, IPC::SysV, Internals, JSON::PP, JSON::PP::Boolean, List::Util, List::Util::XS, Locale::Maketext, Locale::Maketext::Cookbook, Locale::Maketext::Guts, Locale::Maketext::GutsLoader, Locale::Maketext::Simple, Locale::Maketext::TPJ13, MIME::Base64, MIME::QuotedPrint, Math::BigFloat, Math::BigInt, Math::BigInt::Calc, Math::BigInt::FastCalc, Math::BigInt::Lib, Math::BigRat, Math::Complex, Math::Trig, Memoize, Memoize::AnyDBM_File, Memoize::Expire, Memoize::NDBM_File, Memoize::SDBM_File, Memoize::Storable, Module::CoreList, Module::CoreList::Utils, Module::Load, Module::Load::Conditional, Module::Loaded, Module::Metadata, NDBM_File, NEXT, Net::Cmd, Net::Config, Net::Domain, Net::FTP, Net::FTP::dataconn, Net::NNTP, Net::Netrc, Net::POP3, Net::Ping, Net::SMTP, Net::Time, Net::hostent, Net::libnetFAQ, Net::netent, Net::protoent, Net::servent, O, ODBM_File, Opcode, POSIX, Params::Check, Parse::CPAN::Meta, Perl::OSType, PerlIO, PerlIO::encoding, PerlIO::mmap, PerlIO::scalar, PerlIO::via, PerlIO::via::QuotedPrint, Pod::Checker, Pod::Escapes, Pod::Functions, Pod::Html, Pod::Html::Util, Pod::Man, Pod::ParseLink, Pod::Perldoc, Pod::Perldoc::BaseTo, Pod::Perldoc::GetOptsOO, Pod::Perldoc::ToANSI, Pod::Perldoc::ToChecker, Pod::Perldoc::ToMan, Pod::Perldoc::ToNroff, Pod::Perldoc::ToPod, Pod::Perldoc::ToRtf, Pod::Perldoc::ToTerm, Pod::Perldoc::ToText, Pod::Perldoc::ToTk, Pod::Perldoc::ToXml, Pod::Simple, Pod::Simple::Checker, Pod::Simple::Debug, Pod::Simple::DumpAsText, Pod::Simple::DumpAsXML, Pod::Simple::HTML, Pod::Simple::HTMLBatch, Pod::Simple::JustPod, Pod::Simple::LinkSection, Pod::Simple::Methody, Pod::Simple::PullParser, Pod::Simple::PullParserEndToken, Pod::Simple::PullParserStartToken, Pod::Simple::PullParserTextToken, Pod::Simple::PullParserToken, Pod::Simple::RTF, Pod::Simple::Search, Pod::Simple::SimpleTree, Pod::Simple::Subclassing, Pod::Simple::Text, Pod::Simple::TextContent, Pod::Simple::XHTML, Pod::Simple::XMLOutStream, Pod::Text, Pod::Text::Color, Pod::Text::Overstrike, Pod::Text::Termcap, Pod::Usage, SDBM_File, Safe, Scalar::List::Utils, Scalar::Util, Search::Dict, SelectSaver, SelfLoader, Storable, Sub::Util, Symbol, Sys::Hostname, Sys::Syslog, Sys::Syslog::Win32, TAP::Base, TAP::Formatter::Base, TAP::Formatter::Color, TAP::Formatter::Console, TAP::Formatter::Console::ParallelSession, TAP::Formatter::Console::Session, TAP::Formatter::File, TAP::Formatter::File::Session, TAP::Formatter::Session, TAP::Harness, TAP::Harness::Env, TAP::Object, TAP::Parser, TAP::Parser::Aggregator, TAP::Parser::Grammar, TAP::Parser::Iterator, TAP::Parser::Iterator::Array, TAP::Parser::Iterator::Process, TAP::Parser::Iterator::Stream, TAP::Parser::IteratorFactory, TAP::Parser::Multiplexer, TAP::Parser::Result, TAP::Parser::Result::Bailout, TAP::Parser::Result::Comment, TAP::Parser::Result::Plan, TAP::Parser::Result::Pragma, TAP::Parser::Result::Test, TAP::Parser::Result::Unknown, TAP::Parser::Result::Version, TAP::Parser::Result::YAML, TAP::Parser::ResultFactory, TAP::Parser::Scheduler, TAP::Parser::Scheduler::Job, TAP::Parser::Scheduler::Spinner, TAP::Parser::Source, TAP::Parser::SourceHandler, TAP::Parser::SourceHandler::Executable, TAP::Parser::SourceHandler::File, TAP::Parser::SourceHandler::Handle, TAP::Parser::SourceHandler::Perl, TAP::Parser::SourceHandler::RawTAP, TAP::Parser::YAMLish::Reader, TAP::Parser::YAMLish::Writer, Term::ANSIColor, Term::Cap, Term::Complete, Term::ReadLine, Term::Table, Term::Table::Cell, Term::Table::CellStack, Term::Table::HashBase, Term::Table::LineBreak, Term::Table::Util, Test, Test2, Test2::API, Test2::API::Breakage, Test2::API::Context, Test2::API::Instance, Test2::API::InterceptResult, Test2::API::InterceptResult::Event, Test2::API::InterceptResult::Hub, Test2::API::InterceptResult::Squasher, Test2::API::Stack, Test2::AsyncSubtest, Test2::AsyncSubtest::Event::Attach, Test2::AsyncSubtest::Event::Detach, Test2::AsyncSubtest::Hub, Test2::Bundle, Test2::Bundle::Extended, Test2::Bundle::More, Test2::Bundle::Simple, Test2::Compare, Test2::Compare::Array, Test2::Compare::Bag, Test2::Compare::Base, Test2::Compare::Bool, Test2::Compare::Custom, Test2::Compare::DeepRef, Test2::Compare::Delta, Test2::Compare::Event, Test2::Compare::EventMeta, Test2::Compare::Float, Test2::Compare::Hash, Test2::Compare::Isa, Test2::Compare::Meta, Test2::Compare::Negatable, Test2::Compare::Number, Test2::Compare::Object, Test2::Compare::OrderedSubset, Test2::Compare::Pattern, Test2::Compare::Ref, Test2::Compare::Regex, Test2::Compare::Scalar, Test2::Compare::Set, Test2::Compare::String, Test2::Compare::Undef, Test2::Compare::Wildcard, Test2::Env, Test2::Event, Test2::Event::Bail, Test2::Event::Diag, Test2::Event::Encoding, Test2::Event::Exception, Test2::Event::Fail, Test2::Event::Generic, Test2::Event::Note, Test2::Event::Ok, Test2::Event::Pass, Test2::Event::Plan, Test2::Event::Skip, Test2::Event::Subtest, Test2::Event::TAP::Version, Test2::Event::V2, Test2::Event::Waiting, Test2::EventFacet, Test2::EventFacet::About, Test2::EventFacet::Amnesty, Test2::EventFacet::Assert, Test2::EventFacet::Control, Test2::EventFacet::Error, Test2::EventFacet::Hub, Test2::EventFacet::Info, Test2::EventFacet::Info::Table, Test2::EventFacet::Meta, Test2::EventFacet::Parent, Test2::EventFacet::Plan, Test2::EventFacet::Render, Test2::EventFacet::Trace, Test2::Formatter, Test2::Formatter::TAP, Test2::Hub, Test2::Hub::Interceptor, Test2::Hub::Interceptor::Terminator, Test2::Hub::Subtest, Test2::IPC, Test2::IPC::Driver, Test2::IPC::Driver::Files, Test2::Manual, Test2::Manual::Anatomy, Test2::Manual::Anatomy::API, Test2::Manual::Anatomy::Context, Test2::Manual::Anatomy::EndToEnd, Test2::Manual::Anatomy::Event, Test2::Manual::Anatomy::Hubs, Test2::Manual::Anatomy::IPC, Test2::Manual::Anatomy::Utilities, Test2::Manual::Concurrency, Test2::Manual::Contributing, Test2::Manual::Testing, Test2::Manual::Testing::Introduction, Test2::Manual::Testing::Migrating, Test2::Manual::Testing::Planning, Test2::Manual::Testing::Todo, Test2::Manual::Tooling, Test2::Manual::Tooling::FirstTool, Test2::Manual::Tooling::Formatter, Test2::Manual::Tooling::Nesting, Test2::Manual::Tooling::Plugin::TestExit, Test2::Manual::Tooling::Plugin::TestingDone, Test2::Manual::Tooling::Plugin::ToolCompletes, Test2::Manual::Tooling::Plugin::ToolStarts, Test2::Manual::Tooling::Subtest, Test2::Manual::Tooling::TestBuilder, Test2::Manual::Tooling::Testing, Test2::Mock, Test2::Plugin, Test2::Plugin::BailOnFail, Test2::Plugin::DieOnFail, Test2::Plugin::ExitSummary, Test2::Plugin::SRand, Test2::Plugin::Times, Test2::Plugin::UTF8, Test2::Require, Test2::Require::AuthorTesting, Test2::Require::AutomatedTesting, Test2::Require::EnvVar, Test2::Require::ExtendedTesting, Test2::Require::Fork, Test2::Require::Module, Test2::Require::NonInteractiveTesting, Test2::Require::Perl, Test2::Require::RealFork, Test2::Require::ReleaseTesting, Test2::Require::Threads, Test2::Suite, Test2::Todo, Test2::Tools, Test2::Tools::AsyncSubtest, Test2::Tools::Basic, Test2::Tools::Class, Test2::Tools::ClassicCompare, Test2::Tools::Compare, Test2::Tools::Defer, Test2::Tools::Encoding, Test2::Tools::Event, Test2::Tools::Exception, Test2::Tools::Exports, Test2::Tools::GenTemp, Test2::Tools::Grab, Test2::Tools::Mock, Test2::Tools::Ref, Test2::Tools::Spec, Test2::Tools::Subtest, Test2::Tools::Target, Test2::Tools::Tester, Test2::Tools::Tiny, Test2::Tools::Warnings, Test2::Transition, Test2::Util, Test2::Util::ExternalMeta, Test2::Util::Facets2Legacy, Test2::Util::Grabber, Test2::Util::Guard, Test2::Util::HashBase, Test2::Util::Importer, Test2::Util::Ref, Test2::Util::Sig, Test2::Util::Stash, Test2::Util::Sub, Test2::Util::Table, Test2::Util::Table::LineBreak, Test2::Util::Times, Test2::Util::Trace, Test2::V0, Test2::Workflow, Test2::Workflow::BlockBase, Test2::Workflow::Build, Test2::Workflow::Runner, Test2::Workflow::Task, Test2::Workflow::Task::Action, Test2::Workflow::Task::Group, Test::Builder, Test::Builder::Formatter, Test::Builder::Module, Test::Builder::Tester, Test::Builder::Tester::Color, Test::Builder::TodoDiag, Test::Harness, Test::Harness::Beyond, Test::More, Test::Simple, Test::Tester, Test::Tester::Capture, Test::Tester::CaptureRunner, Test::Tutorial, Test::use::ok, Text::Abbrev, Text::Balanced, Text::ParseWords, Text::Tabs, Text::Wrap, Thread, Thread::Queue, Thread::Semaphore, Tie::Array, Tie::File, Tie::Handle, Tie::Hash, Tie::Hash::NamedCapture, Tie::Memoize, Tie::RefHash, Tie::Scalar, Tie::StdHandle, Tie::SubstrHash, Time::HiRes, Time::Local, Time::Piece, Time::Seconds, Time::gmtime, Time::localtime, Time::tm, UNIVERSAL, Unicode::Collate, Unicode::Collate::CJK::Big5, Unicode::Collate::CJK::GB2312, Unicode::Collate::CJK::JISX0208, Unicode::Collate::CJK::Korean, Unicode::Collate::CJK::Pinyin, Unicode::Collate::CJK::Stroke, Unicode::Collate::CJK::Zhuyin, Unicode::Collate::Locale, Unicode::Normalize, Unicode::UCD, User::grent, User::pwent, VMS::DCLsym, VMS::Filespec, VMS::Stdio, Win32, Win32API::File, Win32CORE, XS::APItest, XS::Typemap, XSLoader, autodie::Scope::Guard, autodie::Scope::GuardStack, autodie::Util, version::Internals</dd> 
<dt>Extension Modules</dt> 

</dl> 
<dl> 
<dt>CPAN</dt> 
 
<dt>Modules: Creation, Use, and Abuse</dt> 

</dl> <dl> 
<dt>Guidelines for Module Creation</dt> 
 
<dt>Guidelines for Converting Perl 4 Library Scripts into Modules</dt> 
 
<dt>Guidelines for Reusing Application Code</dt> 

</dl> 
<dl> 
<dt>NOTE</dt> 

</dl> <h3>perlmodstyle - Perl module style guide</h3>
<dl> 
<dt>INTRODUCTION</dt> 
 
<dt>QUICK CHECKLIST</dt> 

</dl> <dl> 
<dt>Before you start</dt> 
 
<dt>The API</dt> 
 
<dt>Stability</dt> 
 
<dt>Documentation</dt> 
 
<dt>Release considerations</dt> 

</dl> 
<dl> 
<dt>BEFORE YOU START WRITING A MODULE</dt> 

</dl> <dl> 
<dt>Has it been done before?</dt> 
 
<dt>Do one thing and do it well</dt> 
 
<dt>What's in a name?</dt> 
 
<dt>Get feedback before publishing</dt> 

</dl> 
<dl> 
<dt>DESIGNING AND WRITING YOUR MODULE</dt> 

</dl> <dl> 
<dt>To OO or not to OO?</dt> 
 
<dt>Designing your API</dt> 
<dd>Write simple routines to do simple things, Separate functionality from output, Provide sensible shortcuts and defaults, Naming conventions, Parameter passing</dd> 
<dt>Strictness and warnings</dt> 
 
<dt>Backwards compatibility</dt> 
 
<dt>Error handling and messages</dt> 

</dl> 
<dl> 
<dt>DOCUMENTING YOUR MODULE</dt> 

</dl> <dl> 
<dt>POD</dt> 
 
<dt>README, INSTALL, release notes, changelogs</dt> 
<dd>perl Makefile.PL, make, make test, make install, perl Build.PL, perl Build, perl Build test, perl Build install</dd>
</dl> 
<dl> 
<dt>RELEASE CONSIDERATIONS</dt> 

</dl> <dl> 
<dt>Version numbering</dt> 
 
<dt>Pre-requisites</dt> 
 
<dt>Testing</dt> 
 
<dt>Packaging</dt> 
 
<dt>Licensing</dt> 

</dl> 
<dl> 
<dt>COMMON PITFALLS</dt> 

</dl> <dl> 
<dt>Reinventing the wheel</dt> 
 
<dt>Trying to do too much</dt> 
 
<dt>Inappropriate documentation</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
<dd>perlstyle, perlnewmod, perlpod, podchecker, Packaging Tools, Testing tools, &lt;https://pause.perl.org/&gt;, Any good book on software engineering</dd> 
<dt>AUTHOR</dt> 

</dl> <h3>perlmodinstall - Installing CPAN Modules</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>PREAMBLE</dt> 
<dd><b>DECOMPRESS</b> the file, <b>UNPACK</b> the file into a directory, <b>BUILD</b> the module (sometimes unnecessary), <b>INSTALL</b> the module</dd>
</dl> 
<dl> 
<dt>PORTABILITY</dt> 
 
<dt>HEY</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>perlnewmod - preparing a new module for distribution</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Warning</dt> 
 
<dt>What should I make into a module?</dt> 
 
<dt>Step-by-step: Preparing the ground</dt> 
<dd>Look around, Check it's new, Discuss the need, Choose a name, Check again</dd> 
<dt>Step-by-step: Making the module</dt> 
<dd>Start with <i>module-starter</i> or <i>h2xs</i>, Use strict and warnings, Use Carp, Use Exporter - wisely!, Use plain old documentation, Write tests, Write the <i>README</i>, Write <i>Changes</i></dd> 
<dt>Step-by-step: Distributing your module</dt> 
<dd>Get a CPAN user ID, Make the tarball, Upload the tarball, Fix bugs!</dd>
</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perlpragma - how to write a user pragma</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>A basic example</dt> 
 
<dt>Key naming</dt> 
 
<dt>Implementation details</dt> 

</dl> <h3>perlutil - utilities packaged with the Perl distribution</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>LIST OF UTILITIES</dt> 

</dl> <dl> 
<dt>Documentation</dt> 
<dd>perldoc, pod2man, pod2text, pod2html, pod2usage, podchecker, splain, <i>roffitall</i></dd> 
<dt>Converters</dt> 
<dd>pl2pm</dd> 
<dt>Administration</dt> 
<dd>libnetcfg, perlivp</dd> 
<dt>Development</dt> 
<dd>perlbug, perlthanks, h2ph, h2xs, enc2xs, xsubpp, prove, corelist</dd> 
<dt>General tools</dt> 
<dd>encguess, json_pp, piconv, ptar, ptardiff, ptargrep, shasum, streamzip, zipdetails</dd> 
<dt>Installation</dt> 
<dd>cpan, instmodsh</dd>
</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>perlfilter - Source Filters</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>CONCEPTS</dt> 
 
<dt>USING FILTERS</dt> 
 
<dt>WRITING A SOURCE FILTER</dt> 
 
<dt>WRITING A SOURCE FILTER IN C</dt> 
<dd><b>Decryption Filters</b></dd> 
<dt>CREATING A SOURCE FILTER AS A SEPARATE EXECUTABLE</dt> 
 
<dt>WRITING A SOURCE FILTER IN PERL</dt> 
 
<dt>USING CONTEXT: THE DEBUG FILTER</dt> 
 
<dt>CONCLUSION</dt> 
 
<dt>LIMITATIONS</dt> 
 
<dt>THINGS TO LOOK OUT FOR</dt> 
<dd>Some Filters Clobber the &quot;DATA&quot; Handle</dd> 
<dt>REQUIREMENTS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>Copyrights</dt> 

</dl> <h3>perldtrace - Perl's support for DTrace</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>HISTORY</dt> 
 
<dt>PROBES</dt> 
<dd>sub-entry(SUBNAME, FILE, LINE, PACKAGE), sub-return(SUBNAME, FILE, LINE, PACKAGE), phase-change(NEWPHASE, OLDPHASE), op-entry(OPNAME), loading-file(FILENAME), loaded-file(FILENAME)</dd> 
<dt>EXAMPLES</dt> 
<dd>Most frequently called functions, Trace function calls, Function calls during interpreter cleanup, System calls at compile time, Perl functions that execute the most opcodes</dd> 
<dt>REFERENCES</dt> 
<dd>DTrace Dynamic Tracing Guide, DTrace: Dynamic Tracing in Oracle Solaris, Mac OS X and FreeBSD</dd> 
<dt>SEE ALSO</dt> 
<dd>Devel::DTrace::Provider</dd> 
<dt>AUTHORS</dt> 

</dl> <h3>perlglossary - Perl Glossary</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>A</dt> 
<dd>accessor methods, actual arguments, address operator, algorithm, alias, alphabetic, alternatives, anonymous, application, architecture, argument, ARGV, arithmetical operator, array, array context, Artistic License, ASCII, assertion, assignment, assignment operator, associative array, associativity, asynchronous, atom, atomic operation, attribute, autogeneration, autoincrement, autoload, autosplit, autovivification, AV, awk</dd> 
<dt>B</dt> 
<dd>backreference, backtracking, backward compatibility, bareword, base class, big-endian, binary, binary operator, bind, bit, bit shift, bit string, bless, block, BLOCK, block buffering, Boolean, Boolean context, breakpoint, broadcast, BSD, bucket, buffer, built-in, bundle, byte, bytecode</dd> 
<dt>C</dt> 
<dd>C, cache, callback, call by reference, call by value, canonical, capture variables, capturing, cargo cult, case, casefolding, casemapping, character, character class, character property, circumfix operator, class, class method, client, closure, cluster, CODE, code generator, codepoint, code subpattern, collating sequence, co-maintainer, combining character, command, command buffering, command-line arguments, command name, comment, compilation unit, compile, compile phase, compiler, compile time, composer, concatenation, conditional, connection, construct, constructor, context, continuation, core dump, CPAN, C preprocessor, cracker, currently selected output channel, current package, current working directory, CV</dd> 
<dt>D</dt> 
<dd>dangling statement, datagram, data structure, data type, DBM, declaration, declarator, decrement, default, defined, delimiter, dereference, derived class, descriptor, destroy, destructor, device, directive, directory, directory handle, discipline, dispatch, distribution, dual-lived, dweomer, dwimmer, dynamic scoping</dd> 
<dt>E</dt> 
<dd>eclectic, element, embedding, empty subclass test, encapsulation, endian, en passant, environment, environment variable, EOF, errno, error, escape sequence, exception, exception handling, exec, executable file, execute, execute bit, exit status, exploit, export, expression, extension</dd> 
<dt>F</dt> 
<dd>false, FAQ, fatal error, feeping creaturism, field, FIFO, file, file descriptor, fileglob, filehandle, filename, filesystem, file test operator, filter, first-come, flag, floating point, flush, FMTEYEWTK, foldcase, fork, formal arguments, format, freely available, freely redistributable, freeware, function, funny character</dd> 
<dt>G</dt> 
<dd>garbage collection, GID, glob, global, global destruction, glue language, granularity, grapheme, greedy, grep, group, GV</dd> 
<dt>H</dt> 
<dd>hacker, handler, hard reference, hash, hash table, header file, here document, hexadecimal, home directory, host, hubris, HV</dd> 
<dt>I</dt> 
<dd>identifier, impatience, implementation, import, increment, indexing, indirect filehandle, indirection, indirect object, indirect object slot, infix, inheritance, instance, instance data, instance method, instance variable, integer, interface, interpolation, interpreter, invocant, invocation, I/O, IO, I/O layer, IPA, IP, IPC, is-a, iteration, iterator, IV</dd> 
<dt>J</dt> 
<dd>JAPH</dd> 
<dt>K</dt> 
<dd>key, keyword</dd> 
<dt>L</dt> 
<dd>label, laziness, leftmost longest, left shift, lexeme, lexer, lexical analysis, lexical scoping, lexical variable, library, LIFO, line, linebreak, line buffering, line number, link, LIST, list, list context, list operator, list value, literal, little-endian, local, logical operator, lookahead, lookbehind, loop, loop control statement, loop label, lowercase, lvaluable, lvalue, lvalue modifier</dd> 
<dt>M</dt> 
<dd>magic, magical increment, magical variables, Makefile, man, manpage, matching, member data, memory, metacharacter, metasymbol, method, method resolution order, minicpan, minimalism, mode, modifier, module, modulus, mojibake, monger, mortal, mro, multidimensional array, multiple inheritance</dd> 
<dt>N</dt> 
<dd>named pipe, namespace, NaN, network address, newline, NFS, normalization, null character, null list, null string, numeric context, numification, NV, nybble</dd> 
<dt>O</dt> 
<dd>object, octal, offset, one-liner, open source software, operand, operating system, operator, operator overloading, options, ordinal, overloading, overriding, owner</dd> 
<dt>P</dt> 
<dd>package, pad, parameter, parent class, parse tree, parsing, patch, PATH, pathname, pattern, pattern matching, PAUSE, Perl mongers, permission bits, Pern, phaser, pipe, pipeline, platform, pod, pod command, pointer, polymorphism, port, portable, porter, possessive, POSIX, postfix, pp, pragma, precedence, prefix, preprocessing, primary maintainer, procedure, process, program, program generator, progressive matching, property, protocol, prototype, pseudofunction, pseudohash, pseudoliteral, public domain, pumpkin, pumpking, PV</dd> 
<dt>Q</dt> 
<dd>qualified, quantifier</dd> 
<dt>R</dt> 
<dd>race condition, readable, reaping, record, recursion, reference, referent, regex, regular expression, regular expression modifier, regular file, relational operator, reserved words, return value, RFC, right shift, role, root, RTFM, run phase, runtime, runtime pattern, RV, rvalue</dd> 
<dt>S</dt> 
<dd>sandbox, scalar, scalar context, scalar literal, scalar value, scalar variable, scope, scratchpad, script, script kiddie, sed, semaphore, separator, serialization, server, service, setgid, setuid, shared memory, shebang, shell, side effects, sigil, signal, signal handler, single inheritance, slice, slurp, socket, soft reference, source filter, stack, standard, standard error, standard input, standard I/O, Standard Library, standard output, statement, statement modifier, static, static method, static scoping, static variable, stat structure, status, STDERR, STDIN, STDIO, STDOUT, stream, string, string context, stringification, struct, structure, subclass, subpattern, subroutine, subscript, substitution, substring, superclass, superuser, SV, switch, switch cluster, switch statement, symbol, symbolic debugger, symbolic link, symbolic reference, symbol table, synchronous, syntactic sugar, syntax, syntax tree, syscall</dd> 
<dt>T</dt> 
<dd>taint checks, tainted, taint mode, TCP, term, terminator, ternary, text, thread, tie, titlecase, TMTOWTDI, token, tokener, tokenizing, toolbox approach, topic, transliterate, trigger, trinary, troff, true, truncating, type, type casting, typedef, typed lexical, typeglob, typemap</dd> 
<dt>U</dt> 
<dd>UDP, UID, umask, unary operator, Unicode, Unix, uppercase, UTF-8 string</dd> 
<dt>V</dt> 
<dd>value, variable, variable interpolation, variadic, vector, virtual, void context, v-string</dd> 
<dt>W</dt> 
<dd>warning, watch expression, weak reference, whitespace, word, working directory, wrapper, WYSIWYG</dd> 
<dt>X</dt> 
<dd>XS, XSUB</dd> 
<dt>Y</dt> 
<dd>yacc</dd> 
<dt>Z</dt> 
<dd>zero width, zombie</dd>
</dl> 
<dl> 
<dt>AUTHOR AND COPYRIGHT</dt> 

</dl> <h3>perlembed - how to embed perl in your C program</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>PREAMBLE</dt> 
<dd><b>Use C from Perl?</b>, <b>Use a Unix program from Perl?</b>, <b>Use Perl from</b> <b>Perl?</b>, <b>Use C from C?</b>, <b>Use Perl from C?</b></dd> 
<dt>ROADMAP</dt> 
 
<dt>Compiling your C program</dt> 
 
<dt>Adding a Perl interpreter to your C program</dt> 
 
<dt>Calling a Perl subroutine from your C program</dt> 
 
<dt>Evaluating a Perl statement from your C program</dt> 
 
<dt>Performing Perl pattern matches and substitutions from your C program</dt> 
 
<dt>Fiddling with the Perl stack from your C program</dt> 
 
<dt>Maintaining a persistent interpreter</dt> 
 
<dt>Execution of END blocks</dt> 
 
<dt>$0 assignments</dt> 
 
<dt>Maintaining multiple interpreter instances</dt> 
 
<dt>Using Perl modules, which themselves use C libraries, from your C program</dt> 
 
<dt>Using embedded Perl with POSIX locales</dt> 

</dl> 
<dl> 
<dt>Hiding Perl_</dt> 
 
<dt>MORAL</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>perldebguts - Guts of Perl debugging</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Debugger Internals</dt> 

</dl> <dl> 
<dt>Writing Your Own Debugger</dt> 

</dl> 
<dl> 
<dt>Frame Listing Output Examples</dt> 
 
<dt>Debugging Regular Expressions</dt> 

</dl> <dl> 
<dt>Compile-time Output</dt> 
<dd>&quot;anchored&quot; <i>STRING</i> &quot;at&quot; <i>POS</i>, &quot;floating&quot; <i>STRING</i> &quot;at&quot; <i>POS1..POS2</i>, &quot;matching floating/anchored&quot;, &quot;minlen&quot;, &quot;stclass&quot; <i>TYPE</i>, &quot;noscan&quot;, &quot;isall&quot;, &quot;GPOS&quot;, &quot;plus&quot;, &quot;implicit&quot;, &quot;with eval&quot;, anchored(TYPE)</dd> 
<dt>Types of Nodes</dt> 
 
<dt>Run-time Output</dt> 

</dl> 
<dl> 
<dt>Debugging Perl Memory Usage</dt> 

</dl> <dl> 
<dt>Using $ENV{PERL_DEBUG_MSTATS}</dt> 
<dd>&quot;buckets SMALLEST(APPROX)..GREATEST(APPROX)&quot;, Free/Used, &quot;Total sbrk(): SBRKed/SBRKs:CONTINUOUS&quot;, &quot;pad: 0&quot;, &quot;heads: 2192&quot;, &quot;chain: 0&quot;, tail: 6144</dd>
</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>perlxstut - Tutorial for writing XSUBs</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SPECIAL NOTES</dt> 

</dl> <dl> 
<dt>make</dt> 
 
<dt>Version caveat</dt> 
 
<dt>Dynamic Loading versus Static Loading</dt> 
 
<dt>Threads and PERL_NO_GET_CONTEXT</dt> 

</dl> 
<dl> 
<dt>TUTORIAL</dt> 

</dl> <dl> 
<dt>EXAMPLE 1</dt> 
 
<dt>EXAMPLE 2</dt> 
 
<dt>What has gone on?</dt> 
 
<dt>Writing good test scripts</dt> 
 
<dt>EXAMPLE 3</dt> 
 
<dt>What's new here?</dt> 
 
<dt>Input and Output Parameters</dt> 
 
<dt>The XSUBPP Program</dt> 
 
<dt>The TYPEMAP file</dt> 
 
<dt>Warning about Output Arguments</dt> 
 
<dt>EXAMPLE 4</dt> 
 
<dt>What has happened here?</dt> 
 
<dt>Anatomy of .xs file</dt> 
 
<dt>Getting the fat out of XSUBs</dt> 
 
<dt>More about XSUB arguments</dt> 
 
<dt>The Argument Stack</dt> 
 
<dt>Extending your Extension</dt> 
 
<dt>Documenting your Extension</dt> 
 
<dt>Installing your Extension</dt> 
 
<dt>EXAMPLE 5</dt> 
 
<dt>New Things in this Example</dt> 
 
<dt>EXAMPLE 6</dt> 
 
<dt>New Things in this Example</dt> 
 
<dt>EXAMPLE 7 (Coming Soon)</dt> 
 
<dt>EXAMPLE 8 (Coming Soon)</dt> 
 
<dt>EXAMPLE 9 Passing open files to XSes</dt> 
 
<dt>Troubleshooting these Examples</dt> 

</dl> 
<dl> 
<dt>See also</dt> 
 
<dt>Author</dt> 

</dl> <dl> 
<dt>Last Changed</dt> 

</dl>  <h3>perlxs - XS language reference manual</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Introduction</dt> 
 
<dt>On The Road</dt> 
 
<dt>The Anatomy of an XSUB</dt> 
 
<dt>The Argument Stack</dt> 
 
<dt>The RETVAL Variable</dt> 
 
<dt>Returning SVs, AVs and HVs through RETVAL</dt> 
 
<dt>The MODULE Keyword</dt> 
 
<dt>The PACKAGE Keyword</dt> 
 
<dt>The PREFIX Keyword</dt> 
 
<dt>The OUTPUT: Keyword</dt> 
 
<dt>The NO_OUTPUT Keyword</dt> 
 
<dt>The CODE: Keyword</dt> 
 
<dt>The INIT: Keyword</dt> 
 
<dt>The NO_INIT Keyword</dt> 
 
<dt>The TYPEMAP: Keyword</dt> 
 
<dt>Initializing Function Parameters</dt> 
 
<dt>Default Parameter Values</dt> 
 
<dt>The PREINIT: Keyword</dt> 
 
<dt>The SCOPE: Keyword</dt> 
 
<dt>The INPUT: Keyword</dt> 
 
<dt>The IN/OUTLIST/IN_OUTLIST/OUT/IN_OUT Keywords</dt> 
 
<dt>The length(NAME) Keyword</dt> 
 
<dt>Variable-length Parameter Lists</dt> 
 
<dt>The C_ARGS: Keyword</dt> 
 
<dt>The PPCODE: Keyword</dt> 
 
<dt>Returning Undef And Empty Lists</dt> 
 
<dt>The REQUIRE: Keyword</dt> 
 
<dt>The CLEANUP: Keyword</dt> 
 
<dt>The POSTCALL: Keyword</dt> 
 
<dt>The BOOT: Keyword</dt> 
 
<dt>The VERSIONCHECK: Keyword</dt> 
 
<dt>The PROTOTYPES: Keyword</dt> 
 
<dt>The PROTOTYPE: Keyword</dt> 
 
<dt>The ALIAS: Keyword</dt> 
 
<dt>The OVERLOAD: Keyword</dt> 
 
<dt>The FALLBACK: Keyword</dt> 
 
<dt>The INTERFACE: Keyword</dt> 
 
<dt>The INTERFACE_MACRO: Keyword</dt> 
 
<dt>The INCLUDE: Keyword</dt> 
 
<dt>The INCLUDE_COMMAND: Keyword</dt> 
 
<dt>The CASE: Keyword</dt> 
 
<dt>The EXPORT_XSUB_SYMBOLS: Keyword</dt> 
 
<dt>The &amp; Unary Operator</dt> 
 
<dt>Inserting POD, Comments and C Preprocessor Directives</dt> 
 
<dt>Using XS With C++</dt> 
 
<dt>Interface Strategy</dt> 
 
<dt>Perl Objects And C Structures</dt> 
 
<dt>Safely Storing Static Data in XS</dt> 
<dd>MY_CXT_KEY, typedef my_cxt_t, START_MY_CXT, MY_CXT_INIT, dMY_CXT, MY_CXT, aMY_CXT/pMY_CXT, MY_CXT_CLONE, MY_CXT_INIT_INTERP(my_perl), dMY_CXT_INTERP(my_perl)</dd>
</dl> 
<dl> 
<dt>EXAMPLES</dt> 
 
<dt>CAVEATS</dt> 

</dl> <dl> 
<dt>Use of standard C library functions</dt> 
 
<dt>Event loops and control flow</dt> 

</dl> 
<dl> 
<dt>XS VERSION</dt> 
 
<dt>AUTHOR DIAGNOSTICS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>perlxstypemap - Perl XS C/Perl type mapping</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Anatomy of a typemap</dt> 
 
<dt>The Role of the typemap File in Your Distribution</dt> 
 
<dt>Sharing typemaps Between CPAN Distributions</dt> 
 
<dt>Writing typemap Entries</dt> 
 
<dt>Full Listing of Core Typemaps</dt> 
<dd>T_SV, T_SVREF, T_SVREF_FIXED, T_AVREF, T_AVREF_REFCOUNT_FIXED, T_HVREF, T_HVREF_REFCOUNT_FIXED, T_CVREF, T_CVREF_REFCOUNT_FIXED, T_SYSRET, T_UV, T_IV, T_INT, T_ENUM, T_BOOL, T_U_INT, T_SHORT, T_U_SHORT, T_LONG, T_U_LONG, T_CHAR, T_U_CHAR, T_FLOAT, T_NV, T_DOUBLE, T_PV, T_PTR, T_PTRREF, T_PTROBJ, T_REF_IV_REF, T_REF_IV_PTR, T_PTRDESC, T_REFREF, T_REFOBJ, T_OPAQUEPTR, T_OPAQUE, Implicit array, T_PACKED, T_PACKEDARRAY, T_DATAUNIT, T_CALLBACK, T_ARRAY, T_STDIO, T_INOUT, T_IN, T_OUT</dd>
</dl>  <h3>perlclib - Interacting with standard C library functions</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>libc functions to avoid</dt> 

</dl> <dl> 
<dt>Conventions</dt> 
<dd>&quot;~&quot;, &quot;t&quot;, &quot;p&quot;, &quot;n&quot;, &quot;s&quot;</dd> 
<dt>File Operations</dt> 
 
<dt>File Input and Output</dt> 
 
<dt>File Positioning</dt> 
 
<dt>Memory Management and String Handling</dt> 
 
<dt>Character Class Tests</dt> 
 
<dt><i>stdlib.h</i> functions</dt> 
 
<dt>Miscellaneous functions</dt> 

</dl> 
<dl> 
<dt>Dealing with locales</dt> 
 
<dt>Dealing with embedded perls and threads</dt> 

</dl> <dl> 
<dt>Functions always unsuitable for use under multi-threads</dt> 
 
<dt>Functions which must be called at least once before starting threads</dt> 
 
<dt>Functions that are thread-safe when called with appropriate arguments</dt> 
 
<dt>Functions vulnerable to signals</dt> 
 
<dt>General issues with thread-safety</dt> 
 
<dt>Reentrant equivalent functions</dt> 
<dd>For items marked &quot;*&quot;, For the remaining items, If you #define PERL_REENTRANT, If you don't enable automatic substitution</dd> 
<dt>Functions that need the environment to be constant</dt> 
 
<dt>Locale-specific issues</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>perlguts - Introduction to the Perl API</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Variables</dt> 

</dl> <dl> 
<dt>Datatypes</dt> 
 
<dt>What is an &quot;IV&quot;?</dt> 
 
<dt>Working with SVs</dt> 
<dd>SvIV(SV*) (&quot;IV&quot;) and SvUV(SV*) (&quot;UV&quot;), SvNV(SV*) (&quot;double&quot;), Strings are a bit complicated:, Byte string: &quot;SvPVbyte(SV*, STRLEN len)&quot; or SvPVbyte_nolen(SV*), UTF-8 string: &quot;SvPVutf8(SV*, STRLEN len)&quot; or SvPVutf8_nolen(SV*), You can also use &quot;SvPV(SV*, STRLEN len)&quot; or SvPV_nolen(SV*) to fetch the SV's raw internal buffer. This is tricky, though; if your Perl string is &quot;\xff\xff&quot;, then depending on the SV's internal encoding you might get back a 2-byte <b>OR</b> a 4-byte &quot;char*&quot;. Moreover, if it's the 4-byte string, that could come from either Perl &quot;\xff\xff&quot; stored UTF-8 encoded, or Perl &quot;\xc3\xbf\xc3\xbf&quot; stored as raw octets. To differentiate between these you <b>MUST</b> look up the SV's UTF8 bit (cf. &quot;SvUTF8&quot;) to know whether the source Perl string is 2 characters (&quot;SvUTF8&quot; would be on) or 4 characters (&quot;SvUTF8&quot; would be off)</dd> 
<dt>Offsets</dt> 
 
<dt>What's Really Stored in an SV?</dt> 
 
<dt>Read-Only Values</dt> 
 
<dt>Copy on Write</dt> 
 
<dt>THINKFIRST before writing to a string buffer</dt> 
<dd>Points to a COW buffer, Is READONLY, Contains a reference, Has some relevant magic assigned, SV_CHECK_THINKFIRST(sv) calls sv_force_normal(sv) to copy the string buffer, turning it into a mutable string, SV_CHECK_THINKFIRST_COW_DROP(sv) calls &quot;sv_force_normal_flags(sv, SV_COW_DROP_PV)&quot; which drops any string buffer pointed to by &quot;sv&quot;. This is usually used to avoid copying any COW string to a new buffer, prior to writing some completely new string to &quot;sv&quot;</dd> 
<dt>Working with AVs</dt> 
<dd>&quot;av_store_simple&quot;, &quot;av_fetch_simple&quot;, &quot;av_push_simple&quot;, are not magical, are not readonly, are &quot;real&quot; AVs (see next section), have an av_top_index value &gt; -2, Every accessible element in the array is either initialized but empty or contains a pointer to a live SV, When a SV* is assigned to an array element, the reference count on the SV is incremented. Conversely, when the element is unset, or assigned a different SV*, the reference count of the expelled SV is decremented</dd> 
<dt>Working with HVs</dt> 
 
<dt>Hash API Extensions</dt> 
 
<dt>AVs, HVs and undefined values</dt> 
 
<dt>References</dt> 
 
<dt>Blessed References and Class Objects</dt> 
 
<dt>Creating New Variables</dt> 
<dd>GV_ADDMULTI, GV_ADDWARN</dd> 
<dt>Reference Counts and Mortality</dt> 
 
<dt>Stashes and Globs</dt> 
 
<dt>I/O Handles</dt> 
 
<dt>Double-Typed SVs</dt> 
 
<dt>Magic Variables</dt> 
 
<dt>Assigning Magic</dt> 
 
<dt>Magic Virtual Tables</dt> 
 
<dt>Finding Magic</dt> 
 
<dt>Understanding the Magic of Tied Hashes and Arrays</dt> 
 
<dt>Localizing changes</dt> 
<dd>&quot;SAVEINT(int i)&quot;, &quot;SAVEIV(IV i)&quot;, &quot;SAVEI32(I32 i)&quot;, &quot;SAVEI8(I8 i)&quot;, &quot;SAVEI16(I16 i)&quot;, &quot;SAVEBOOL(int i)&quot;, &quot;SAVESTRLEN(STRLEN i)&quot;, SAVESPTR(s), SAVEPPTR(p), &quot;SAVERCPV(char **ppv)&quot;, &quot;SAVEGENERICSV(SV **psv)&quot;, &quot;SAVEFREESV(SV *sv)&quot;, &quot;SAVEMORTALIZESV(SV *sv)&quot;, &quot;SAVEFREEOP(OP *op)&quot;, SAVEFREEPV(p), &quot;SAVEFREERCPV(char *pv)&quot;, &quot;SAVECLEARSV(SV *sv)&quot;, &quot;SAVEDELETE(HV *hv, char *key, I32 length)&quot;, &quot;SAVEDESTRUCTOR(DESTRUCTORFUNC_NOCONTEXT_t f, void *p)&quot;, &quot;SAVEDESTRUCTOR_X(DESTRUCTORFUNC_t f, void *p)&quot;, &quot;MORTALSVFUNC_X(SVFUNC_t f, SV *sv)&quot;, &quot;MORTALDESTRUCTOR_SV(SV *coderef, SV *args)&quot;, SAVESTACK_POS(), &quot;SV* save_scalar(GV *gv)&quot;, &quot;AV* save_ary(GV *gv)&quot;, &quot;HV* save_hash(GV *gv)&quot;, &quot;void save_item(SV *item)&quot;, &quot;SV* save_svref(SV **sptr)&quot;, &quot;void save_aptr(AV **aptr)&quot;, &quot;void save_hptr(HV **hptr)&quot;</dd>
</dl> 
<dl> 
<dt>Subroutines</dt> 

</dl> <dl> 
<dt>XSUBs and the Argument Stack</dt> 
 
<dt>Autoloading with XSUBs</dt> 
 
<dt>Calling Perl Routines from within C Programs</dt> 
 
<dt>Putting a C value on Perl stack</dt> 
 
<dt>Scratchpads</dt> 
 
<dt>Scratchpads and recursion</dt> 

</dl> 
<dl> 
<dt>Memory Allocation</dt> 

</dl> <dl> 
<dt>Allocation</dt> 
 
<dt>Reallocation</dt> 
 
<dt>Moving</dt> 

</dl> 
<dl> 
<dt>PerlIO</dt> 
 
<dt>Compiled code</dt> 

</dl> <dl> 
<dt>Code tree</dt> 
 
<dt>Examining the tree</dt> 
 
<dt>Compile pass 1: check routines</dt> 
 
<dt>Compile pass 1a: constant folding</dt> 
 
<dt>Compile pass 2: context propagation</dt> 
 
<dt>Compile pass 3: peephole optimization</dt> 
 
<dt>Pluggable runops</dt> 
 
<dt>Compile-time scope hooks</dt> 
<dd>&quot;void bhk_start(pTHX_ int full)&quot;, &quot;void bhk_pre_end(pTHX_ OP **o)&quot;, &quot;void bhk_post_end(pTHX_ OP **o)&quot;, &quot;void bhk_eval(pTHX_ OP *const o)&quot;</dd>
</dl> 
<dl> 
<dt>Examining internal data structures with the &quot;dump&quot; functions</dt> 
 
<dt>How multiple interpreters and concurrency are supported</dt> 

</dl> <dl> 
<dt>Background and MULTIPLICITY</dt> 
 
<dt>So what happened to dTHR?</dt> 
 
<dt>How do I use all this in extensions?</dt> 
 
<dt>Should I do anything special if I call perl from multiple threads?</dt> 
 
<dt>Future Plans and PERL_IMPLICIT_SYS</dt> 

</dl> 
<dl> 
<dt>Internal Functions</dt> 

</dl> <dl> 
<dt>Formatted Printing of IVs, UVs, and NVs</dt> 
 
<dt>Formatted Printing of SVs</dt> 
 
<dt>Formatted Printing of Strings</dt> 

</dl> 
<dl> 
<dt>Formatted Printing of &quot;Size_t&quot; and &quot;SSize_t&quot;</dt> 
 
<dt>Formatted Printing of &quot;Ptrdiff_t&quot;, &quot;intmax_t&quot;, &quot;short&quot; and other special sizes</dt> 
 
<dt>Pointer-To-Integer and Integer-To-Pointer</dt> 
 
<dt>Exception Handling</dt> 
 
<dt>Source Documentation</dt> 
 
<dt>Backwards compatibility</dt> 
 
<dt>Unicode Support</dt> 

</dl> <dl> 
<dt>What <b>is</b> Unicode, anyway?</dt> 
 
<dt>How can I recognise a UTF-8 string?</dt> 
 
<dt>How does UTF-8 represent Unicode characters?</dt> 
 
<dt>How does Perl store UTF-8 strings?</dt> 
 
<dt>How do I pass a Perl string to a C library?</dt> 
<dd>bytes: 0x64 0x78 0x8c, UTF-8: 0x64 0x78 0xc2 0x8c</dd> 
<dt>How do I convert a string to UTF-8?</dt> 
 
<dt>How do I compare strings?</dt> 
 
<dt>Is there anything else I need to know?</dt> 

</dl> 
<dl> 
<dt>Custom Operators</dt> 
<dd>xop_name, xop_desc, xop_class, OA_BASEOP, OA_UNOP, OA_BINOP, OA_LOGOP, OA_LISTOP, OA_PMOP, OA_SVOP, OA_PADOP, OA_PVOP_OR_SVOP, OA_LOOP, OA_COP, xop_peep, xop_dump</dd> 
<dt>Stacks</dt> 

</dl> <dl> 
<dt>Value Stack</dt> 
 
<dt>Mark Stack</dt> 
 
<dt>Temporaries Stack</dt> 
 
<dt>Save Stack</dt> 
 
<dt>Scope Stack</dt> 

</dl> 
<dl> 
<dt>Dynamic Scope and the Context Stack</dt> 

</dl> <dl> 
<dt>Introduction to the context stack</dt> 
 
<dt>Pushing contexts</dt> 
 
<dt>Popping contexts</dt> 
 
<dt>Redoing contexts</dt> 

</dl> 
<dl> 
<dt>Reference-counted argument stack</dt> 

</dl> <dl> 
<dt>Introduction</dt> 
 
<dt>Reference counted stack states</dt> 
<dd>not reference-counted, fully reference-counted, partially reference-counted (split)</dd> 
<dt>Wrapping</dt> 
 
<dt>(Re)writing a PP function using the <b>rpp_()</b> API</dt> 

</dl> 
<dl> 
<dt>Slab-based operator allocation</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perlcall - Perl calling conventions from C</h3>
<dl> 
<dt>DESCRIPTION</dt> 
<dd>An Error Handler, An Event-Driven Program</dd> 
<dt>THE CALL_ FUNCTIONS</dt> 
<dd>call_sv, call_pv, call_method, call_argv</dd> 
<dt>FLAG VALUES</dt> 

</dl> <dl> 
<dt>G_VOID</dt> 
 
<dt>G_SCALAR</dt> 
 
<dt>G_LIST</dt> 
 
<dt>G_DISCARD</dt> 
 
<dt>G_NOARGS</dt> 
 
<dt>G_EVAL</dt> 
 
<dt>G_KEEPERR</dt> 
 
<dt>Determining the Context</dt> 

</dl> 
<dl> 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>No Parameters, Nothing Returned</dt> 
 
<dt>Passing Parameters</dt> 
 
<dt>Returning a Scalar</dt> 
 
<dt>Returning a List of Values</dt> 
 
<dt>Returning a List in Scalar Context</dt> 
 
<dt>Returning Data from Perl via the Parameter List</dt> 
 
<dt>Using G_EVAL</dt> 
 
<dt>Using G_KEEPERR</dt> 
 
<dt>Using call_sv</dt> 
 
<dt>Using call_argv</dt> 
 
<dt>Using call_method</dt> 
 
<dt>Using GIMME_V</dt> 
 
<dt>Using Perl to Dispose of Temporaries</dt> 
 
<dt>Strategies for Storing Callback Context Information</dt> 
<dd>1. Ignore the problem - Allow only 1 callback, 2. Create a sequence of callbacks - hard wired limit, 3. Use a parameter to map to the Perl callback</dd> 
<dt>Alternate Stack Manipulation</dt> 
 
<dt>Creating and Calling an Anonymous Subroutine in C</dt> 

</dl> 
<dl> 
<dt>LIGHTWEIGHT CALLBACKS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>DATE</dt> 

</dl> <h3>perlmroapi - Perl method resolution plugin interface</h3>
<dl> 
<dt>DESCRIPTION</dt> 
<dd>resolve, name, length, kflags, hash</dd> 
<dt>Callbacks</dt> 
 
<dt>Caching</dt> 
 
<dt>Examples</dt> 
 
<dt>AUTHORS</dt> 

</dl> <h3>perlreapi - Perl regular expression plugin interface</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Callbacks</dt> 

</dl> <dl> 
<dt>comp</dt> 
<dd>&quot;/m&quot; - RXf_PMf_MULTILINE, &quot;/s&quot; - RXf_PMf_SINGLELINE, &quot;/i&quot; - RXf_PMf_FOLD, &quot;/x&quot; - RXf_PMf_EXTENDED, &quot;/p&quot; - RXf_PMf_KEEPCOPY, Character set, RXf_SPLIT, RXf_SKIPWHITE, RXf_START_ONLY, RXf_WHITE, RXf_NULL, RXf_NO_INPLACE_SUBST</dd> 
<dt>exec</dt> 
<dd>rx, sv, strbeg, strend, stringarg, minend, data, flags</dd> 
<dt>intuit</dt> 
 
<dt>checkstr</dt> 
 
<dt>free</dt> 
 
<dt>Numbered capture callbacks</dt> 
 
<dt>Named capture callbacks</dt> 
 
<dt>qr_package</dt> 
 
<dt>dupe</dt> 
 
<dt>op_comp</dt> 

</dl> 
<dl> 
<dt>The REGEXP structure</dt> 

</dl> <dl> 
<dt>&quot;engine&quot;</dt> 
 
<dt>&quot;mother_re&quot;</dt> 
 
<dt>&quot;extflags&quot;</dt> 
 
<dt>&quot;minlen&quot; &quot;minlenret&quot;</dt> 
 
<dt>&quot;gofs&quot;</dt> 
 
<dt>&quot;substrs&quot;</dt> 
 
<dt>&quot;nparens&quot;, &quot;logical_nparens&quot;</dt> 
 
<dt>&quot;logical_to_parno&quot;, &quot;parno_to_logical&quot;, &quot;parno_to_logical_next&quot;</dt> 
 
<dt>&quot;lastparen&quot;, and &quot;lastcloseparen&quot;</dt> 
 
<dt>&quot;intflags&quot;</dt> 
 
<dt>&quot;pprivate&quot;</dt> 
 
<dt>&quot;offs&quot;</dt> 
 
<dt>&quot;RX_PRECOMP&quot; &quot;RX_PRELEN&quot;</dt> 
 
<dt>&quot;paren_names&quot;</dt> 
 
<dt>&quot;substrs&quot;</dt> 
 
<dt>&quot;subbeg&quot; &quot;sublen&quot; &quot;saved_copy&quot; &quot;suboffset&quot; &quot;subcoffset&quot;</dt> 
 
<dt>&quot;RX_WRAPPED&quot; &quot;RX_WRAPLEN&quot;</dt> 
 
<dt>RX_REFCNT()</dt> 

</dl> 
<dl> 
<dt>HISTORY</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>perlreguts - Description of the Perl regular expression engine.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>OVERVIEW</dt> 

</dl> <dl> 
<dt>A quick note on terms</dt> 
 
<dt>What is a regular expression engine?</dt> 
 
<dt>Structure of a Regexp Program</dt> 
<dd>&quot;regnode_1&quot;, &quot;regnode_2&quot;, &quot;regnode_string&quot;, &quot;regnode_charclass&quot;, &quot;regnode_charclass_posixl&quot;, &quot;REGNODE_AFTER&quot;, &quot;regnext&quot;</dd>
</dl> 
<dl> 
<dt>Process Overview</dt> 
<dd>A. Compilation, 1. Parsing, 2. Peep-hole optimisation and analysis, B. Execution, 3. Start position and no-match optimisations, 4. Program execution</dd>
</dl> <dl> 
<dt>Compilation</dt> 
<dd>anchored fixed strings, floating fixed strings, minimum and maximum length requirements, start class, Beginning/End of line positions</dd> 
<dt>Execution</dt> 

</dl> 
<dl> 
<dt>MISCELLANEOUS</dt> 

</dl> <dl> 
<dt>Unicode and Localisation Support</dt> 
 
<dt>Base Structures</dt> 
<dd>&quot;regstclass&quot;, &quot;data&quot;, &quot;code_blocks&quot;, &quot;proglen&quot;, &quot;name_list_idx&quot;, &quot;program&quot;</dd>
</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>LICENCE</dt> 
 
<dt>REFERENCES</dt> 

</dl> <h3>perlclassguts - Internals of how &quot;feature 'class'&quot; and class syntax works</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>DATA STORAGE</dt> 

</dl> <dl> 
<dt>Classes</dt> 
 
<dt>Fields</dt> 
 
<dt>Methods</dt> 
 
<dt>Instances</dt> 

</dl> 
<dl> 
<dt>API</dt> 

</dl> <dl> 
<dt>Class Manipulation</dt> 
 
<dt>Field Manipulation</dt> 
 
<dt>Method Manipulation</dt> 
 
<dt>Object Instances</dt> 

</dl> 
<dl> 
<dt>OPCODES</dt> 

</dl> <dl> 
<dt>OP_METHSTART</dt> 
 
<dt>OP_INITFIELD</dt> 

</dl> 
<dl> 
<dt>COMPILE-TIME BEHAVIOUR</dt> 

</dl> <dl> 
<dt>&quot;ADJUST&quot; Phasers</dt> 
 
<dt>Attributes</dt> 
 
<dt>Field Initializing Expressions</dt> 

</dl> 
<dl> 
<dt>RUNTIME BEHAVIOUR</dt> 

</dl> <dl> 
<dt>Constructor</dt> 
 
<dt>$self Access During Methods</dt> 

</dl> 
<dl> 
<dt>AUTHORS</dt> 

</dl> <h3>perlapi - autogenerated documentation for the perl public API</h3>
<dl> 
<dt>DESCRIPTION</dt> 
<dd>&quot;AV Handling&quot; in perlapi, &quot;Callback Functions&quot; in perlapi, &quot;Casting&quot; in perlapi, &quot;Character case changing&quot; in perlapi, &quot;Character classification&quot; in perlapi, &quot;Compiler and Preprocessor information&quot; in perlapi, &quot;Compiler directives&quot; in perlapi, &quot;Compile-time scope hooks&quot; in perlapi, &quot;Concurrency&quot; in perlapi, &quot;COPs and Hint Hashes&quot; in perlapi, &quot;Custom Operators&quot; in perlapi, &quot;CV Handling&quot; in perlapi, &quot;Debugging&quot; in perlapi, &quot;Display functions&quot; in perlapi, &quot;Embedding, Threads, and Interpreter Cloning&quot; in perlapi, &quot;Errno&quot; in perlapi, &quot;Exception Handling (simple) Macros&quot; in perlapi, &quot;Filesystem configuration values&quot; in perlapi, &quot;Floating point&quot; in perlapi, &quot;General Configuration&quot; in perlapi, &quot;Global Variables&quot; in perlapi, &quot;GV Handling and Stashes&quot; in perlapi, &quot;Hook manipulation&quot; in perlapi, &quot;HV Handling&quot; in perlapi, &quot;Input/Output&quot; in perlapi, &quot;Integer&quot; in perlapi, &quot;I/O Formats&quot; in perlapi, &quot;Lexer interface&quot; in perlapi, &quot;Locales&quot; in perlapi, &quot;Magic&quot; in perlapi, &quot;Memory Management&quot; in perlapi, &quot;MRO&quot; in perlapi, &quot;Multicall Functions&quot; in perlapi, &quot;Numeric Functions&quot; in perlapi, &quot;Optrees&quot; in perlapi, &quot;Pack and Unpack&quot; in perlapi, &quot;Pad Data Structures&quot; in perlapi, &quot;Password and Group access&quot; in perlapi, &quot;Paths to system commands&quot; in perlapi, &quot;Prototype information&quot; in perlapi, &quot;Reference-counted stack manipulation&quot; in perlapi, &quot;REGEXP Functions&quot; in perlapi, &quot;Reports and Formats&quot; in perlapi, &quot;Signals&quot; in perlapi, &quot;Site configuration&quot; in perlapi, &quot;Sockets configuration values&quot; in perlapi, &quot;Source Filters&quot; in perlapi, &quot;Stack Manipulation Macros&quot; in perlapi, &quot;String Handling&quot; in perlapi, &quot;SV Flags&quot; in perlapi, &quot;SV Handling&quot; in perlapi, &quot;Tainting&quot; in perlapi, &quot;Time&quot; in perlapi, &quot;Typedef names&quot; in perlapi, &quot;Unicode Support&quot; in perlapi, &quot;Utility Functions&quot; in perlapi, &quot;Versioning&quot; in perlapi, &quot;Warning and Dieing&quot; in perlapi, &quot;XS&quot; in perlapi, &quot;Undocumented elements&quot; in perlapi</dd> 
<dt>AV Handling</dt> 
<dd>&quot;AV&quot;, &quot;av_clear&quot; , &quot;av_count&quot; , &quot;av_create_and_push&quot; , &quot;av_create_and_unshift_one&quot; , &quot;av_delete&quot; , &quot;av_exists&quot; , &quot;av_extend&quot; , &quot;av_fetch&quot; , &quot;av_fill&quot; , &quot;av_len*&quot;, &quot;av_make&quot; , &quot;av_pop&quot; , &quot;av_push&quot;, &quot;av_push_simple&quot; , &quot;av_shift&quot; , &quot;av_store&quot; , &quot;av_top_index&quot;, &quot;av_tindex&quot;, &quot;AvFILL&quot;, &quot;av_len&quot; , &quot;av_undef&quot; , &quot;av_unshift&quot; , &quot;AvALLOC&quot;, &quot;AvARRAY&quot; , &quot;AvFILL*&quot;, &quot;AvREFCNT_inc&quot;, &quot;AvREFCNT_inc_simple&quot;, &quot;AvREFCNT_inc_simple_NN&quot; , &quot;get_av&quot; , &quot;newAV&quot;, &quot;newAV_mortal&quot;, &quot;newAV_alloc_x&quot;, &quot;newAV_alloc_xz&quot; , &quot;newAV&quot; form, &quot;newAV_mortal&quot; form, &quot;newAV_alloc_x&quot; form, &quot;newAV_alloc_xz&quot; form, &quot;newAVav&quot; , &quot;newAVhv&quot; , &quot;Nullav&quot;</dd> 
<dt>Callback Functions</dt> 
<dd>&quot;call_argv&quot; , &quot;call_method&quot; , &quot;call_pv&quot; , &quot;call_sv&quot; , &quot;DESTRUCTORFUNC_NOCONTEXT_t&quot;, &quot;DESTRUCTORFUNC_t&quot;, &quot;ENTER&quot; , &quot;ENTER_with_name&quot; , &quot;eval_pv&quot; , &quot;eval_sv&quot; , &quot;FREETMPS&quot; , &quot;G_DISCARD&quot;, &quot;G_EVAL&quot;, &quot;G_KEEPERR&quot;, &quot;G_LIST&quot;, &quot;G_NOARGS&quot;, &quot;G_SCALAR&quot;, &quot;G_VOID&quot;, &quot;GIMME&quot; , &quot;GIMME_V&quot; , &quot;is_lvalue_sub&quot; , &quot;LEAVE&quot; , &quot;LEAVE_with_name&quot; , &quot;mortal_destructor_sv&quot; , &quot;MORTALDESTRUCTOR_SV&quot;, &quot;MORTALSVFUNC_X&quot;, &quot;PL_errgv&quot;, &quot;save_aelem&quot;, &quot;save_aelem_flags&quot; , &quot;save_aptr&quot;, &quot;save_ary&quot;, &quot;save_hash&quot;, &quot;save_helem&quot;, &quot;save_helem_flags&quot; , &quot;save_hptr&quot;, &quot;save_item&quot;, &quot;save_scalar&quot;, &quot;save_svref&quot;, &quot;SAVEBOOL&quot;, &quot;SAVEDELETE&quot;, &quot;SAVEDESTRUCTOR&quot;, &quot;SAVEDESTRUCTOR_X&quot;, &quot;SAVEFREEOP&quot;, &quot;SAVEFREEPV&quot;, &quot;SAVEFREERCPV&quot;, &quot;SAVEFREESV&quot;, &quot;SAVEGENERICSV&quot;, &quot;SAVEINT&quot;, &quot;SAVEIV&quot;, &quot;SAVEI8&quot;, &quot;SAVEI16&quot;, &quot;SAVEI32&quot;, &quot;SAVEMORTALIZESV&quot;, &quot;SAVEPPTR&quot;, &quot;SAVERCPV&quot;, &quot;SAVESPTR&quot;, &quot;SAVESTACK_POS&quot;, &quot;SAVESTRLEN&quot;, &quot;SAVETMPS&quot;</dd> 
<dt>Casting</dt> 
<dd>&quot;cBOOL&quot; , &quot;I_V&quot; , &quot;I_32&quot; , &quot;INT2PTR&quot;, &quot;PTRV&quot;, &quot;PTR2IV&quot;, &quot;PTR2nat&quot;, &quot;PTR2NV&quot;, &quot;PTR2ul&quot;, &quot;PTR2UV&quot;, &quot;U_V&quot; , &quot;U_32&quot;</dd> 
<dt>Character case changing</dt> 
<dd>&quot;toFOLD&quot;, &quot;toFOLD_A&quot;, &quot;toFOLD_utf8&quot;, &quot;toFOLD_utf8_safe&quot;, &quot;toFOLD_uvchr&quot; , &quot;toLOWER&quot;, &quot;toLOWER_A&quot;, &quot;toLOWER_LATIN1&quot;, &quot;toLOWER_LC&quot;, &quot;toLOWER_L1&quot;, &quot;toLOWER_utf8&quot;, &quot;toLOWER_utf8_safe&quot;, &quot;toLOWER_uvchr&quot; <p>, &quot;toTITLE&quot;, &quot;toTITLE_A&quot;, &quot;toTITLE_utf8&quot;, &quot;toTITLE_utf8_safe&quot;, &quot;toTITLE_uvchr&quot; , &quot;toUPPER&quot;, &quot;toUPPER_A&quot;, &quot;toUPPER_utf8&quot;, &quot;toUPPER_utf8_safe&quot;, &quot;toUPPER_uvchr&quot;</p> </dd> 
<dt>Character classification</dt> 
<dd>&quot;isALNUM&quot;, &quot;isALNUM_A&quot;, &quot;isALNUM_LC&quot;, &quot;isALNUM_LC_uvchr&quot; , &quot;isALNUMC&quot;, &quot;isALNUMC_A&quot;, &quot;isALNUMC_LC&quot;, &quot;isALNUMC_LC_uvchr&quot;, &quot;isALNUMC_L1&quot; , &quot;isALPHA&quot;, &quot;isALPHA_A&quot;, &quot;isALPHA_LC&quot;, &quot;isALPHA_LC_utf8_safe&quot;, &quot;isALPHA_LC_uvchr&quot;, &quot;isALPHA_L1&quot;, &quot;isALPHA_utf8&quot;, &quot;isALPHA_utf8_safe&quot;, &quot;isALPHA_uvchr&quot; <p>, &quot;isALPHANUMERIC&quot;, &quot;isALPHANUMERIC_A&quot;, &quot;isALPHANUMERIC_LC&quot;, &quot;isALPHANUMERIC_LC_utf8_safe&quot;, &quot;isALPHANUMERIC_LC_uvchr&quot;, &quot;isALPHANUMERIC_L1&quot;, &quot;isALPHANUMERIC_utf8&quot;, &quot;isALPHANUMERIC_utf8_safe&quot;, &quot;isALPHANUMERIC_uvchr&quot;</p>   <p>, &quot;isASCII&quot;, &quot;isASCII_A&quot;, &quot;isASCII_LC&quot;, &quot;isASCII_LC_utf8_safe&quot;, &quot;isASCII_LC_uvchr&quot;, &quot;isASCII_L1&quot;, &quot;isASCII_utf8&quot;, &quot;isASCII_utf8_safe&quot;, &quot;isASCII_uvchr&quot;</p>  <p>, &quot;isBLANK&quot;, &quot;isBLANK_A&quot;, &quot;isBLANK_LC&quot;, &quot;isBLANK_LC_utf8_safe&quot;, &quot;isBLANK_LC_uvchr&quot;, &quot;isBLANK_L1&quot;, &quot;isBLANK_utf8&quot;, &quot;isBLANK_utf8_safe&quot;, &quot;isBLANK_uvchr&quot;</p>  <p>, &quot;isCNTRL&quot;, &quot;isCNTRL_A&quot;, &quot;isCNTRL_LC&quot;, &quot;isCNTRL_LC_utf8_safe&quot;, &quot;isCNTRL_LC_uvchr&quot;, &quot;isCNTRL_L1&quot;, &quot;isCNTRL_utf8&quot;, &quot;isCNTRL_utf8_safe&quot;, &quot;isCNTRL_uvchr&quot;</p>  <p>, &quot;isDIGIT&quot;, &quot;isDIGIT_A&quot;, &quot;isDIGIT_LC&quot;, &quot;isDIGIT_LC_utf8_safe&quot;, &quot;isDIGIT_LC_uvchr&quot;, &quot;isDIGIT_L1&quot;, &quot;isDIGIT_utf8&quot;, &quot;isDIGIT_utf8_safe&quot;, &quot;isDIGIT_uvchr&quot;</p>  <p>, &quot;isGRAPH&quot;, &quot;isGRAPH_A&quot;, &quot;isGRAPH_LC&quot;, &quot;isGRAPH_LC_utf8_safe&quot;, &quot;isGRAPH_LC_uvchr&quot;, &quot;isGRAPH_L1&quot;, &quot;isGRAPH_utf8&quot;, &quot;isGRAPH_utf8_safe&quot;, &quot;isGRAPH_uvchr&quot;</p>  <p>, &quot;isIDCONT&quot;, &quot;isIDCONT_A&quot;, &quot;isIDCONT_LC&quot;, &quot;isIDCONT_LC_utf8_safe&quot;, &quot;isIDCONT_LC_uvchr&quot;, &quot;isIDCONT_L1&quot;, &quot;isIDCONT_utf8&quot;, &quot;isIDCONT_utf8_safe&quot;, &quot;isIDCONT_uvchr&quot;</p>  <p>, &quot;isIDFIRST&quot;, &quot;isIDFIRST_A&quot;, &quot;isIDFIRST_LC&quot;, &quot;isIDFIRST_LC_utf8_safe&quot;, &quot;isIDFIRST_LC_uvchr&quot;, &quot;isIDFIRST_L1&quot;, &quot;isIDFIRST_utf8&quot;, &quot;isIDFIRST_utf8_safe&quot;, &quot;isIDFIRST_uvchr&quot;</p>  <p>, &quot;isLOWER&quot;, &quot;isLOWER_A&quot;, &quot;isLOWER_LC&quot;, &quot;isLOWER_LC_utf8_safe&quot;, &quot;isLOWER_LC_uvchr&quot;, &quot;isLOWER_L1&quot;, &quot;isLOWER_utf8&quot;, &quot;isLOWER_utf8_safe&quot;, &quot;isLOWER_uvchr&quot;</p>  <p>, &quot;isOCTAL&quot;, &quot;isOCTAL_A&quot;, &quot;isOCTAL_L1&quot; , &quot;isPRINT&quot;, &quot;isPRINT_A&quot;, &quot;isPRINT_LC&quot;, &quot;isPRINT_LC_utf8_safe&quot;, &quot;isPRINT_LC_uvchr&quot;, &quot;isPRINT_L1&quot;, &quot;isPRINT_utf8&quot;, &quot;isPRINT_utf8_safe&quot;, &quot;isPRINT_uvchr&quot;</p>  <p>, &quot;isPSXSPC&quot;, &quot;isPSXSPC_A&quot;, &quot;isPSXSPC_LC&quot;, &quot;isPSXSPC_LC_utf8_safe&quot;, &quot;isPSXSPC_LC_uvchr&quot;, &quot;isPSXSPC_L1&quot;, &quot;isPSXSPC_utf8&quot;, &quot;isPSXSPC_utf8_safe&quot;, &quot;isPSXSPC_uvchr&quot;</p>  <p>, &quot;isPUNCT&quot;, &quot;isPUNCT_A&quot;, &quot;isPUNCT_LC&quot;, &quot;isPUNCT_LC_utf8_safe&quot;, &quot;isPUNCT_LC_uvchr&quot;, &quot;isPUNCT_L1&quot;, &quot;isPUNCT_utf8&quot;, &quot;isPUNCT_utf8_safe&quot;, &quot;isPUNCT_uvchr&quot;</p>  <p>, &quot;isSPACE&quot;, &quot;isSPACE_A&quot;, &quot;isSPACE_LC&quot;, &quot;isSPACE_LC_utf8_safe&quot;, &quot;isSPACE_LC_uvchr&quot;, &quot;isSPACE_L1&quot;, &quot;isSPACE_utf8&quot;, &quot;isSPACE_utf8_safe&quot;, &quot;isSPACE_uvchr&quot;</p>  <p>, &quot;isUPPER&quot;, &quot;isUPPER_A&quot;, &quot;isUPPER_LC&quot;, &quot;isUPPER_LC_utf8_safe&quot;, &quot;isUPPER_LC_uvchr&quot;, &quot;isUPPER_L1&quot;, &quot;isUPPER_utf8&quot;, &quot;isUPPER_utf8_safe&quot;, &quot;isUPPER_uvchr&quot;</p>  <p>, &quot;isWORDCHAR&quot;, &quot;isWORDCHAR_A&quot;, &quot;isWORDCHAR_LC&quot;, &quot;isWORDCHAR_LC_utf8_safe&quot;, &quot;isWORDCHAR_LC_uvchr&quot;, &quot;isWORDCHAR_L1&quot;, &quot;isWORDCHAR_utf8&quot;, &quot;isWORDCHAR_utf8_safe&quot;, &quot;isWORDCHAR_uvchr&quot;</p>  <p>, &quot;isXDIGIT&quot;, &quot;isXDIGIT_A&quot;, &quot;isXDIGIT_LC&quot;, &quot;isXDIGIT_LC_utf8_safe&quot;, &quot;isXDIGIT_LC_uvchr&quot;, &quot;isXDIGIT_L1&quot;, &quot;isXDIGIT_utf8&quot;, &quot;isXDIGIT_utf8_safe&quot;, &quot;isXDIGIT_uvchr&quot;</p> </dd> 
<dt>Compiler and Preprocessor information</dt> 
<dd>&quot;CPPLAST&quot; , &quot;CPPMINUS&quot; , &quot;CPPRUN&quot; , &quot;CPPSTDIN&quot; , &quot;HAS_BUILTIN_ADD_OVERFLOW&quot; , &quot;HAS_BUILTIN_CHOOSE_EXPR&quot; , &quot;HAS_BUILTIN_EXPECT&quot; , &quot;HAS_BUILTIN_MUL_OVERFLOW&quot; , &quot;HAS_BUILTIN_SUB_OVERFLOW&quot; , &quot;HAS_C99_VARIADIC_MACROS&quot; , &quot;HAS_STATIC_INLINE&quot; , &quot;HASATTRIBUTE_ALWAYS_INLINE&quot; , &quot;HASATTRIBUTE_DEPRECATED&quot; , &quot;HASATTRIBUTE_FORMAT&quot; , &quot;HASATTRIBUTE_NONNULL&quot; , &quot;HASATTRIBUTE_NORETURN&quot; , &quot;HASATTRIBUTE_PURE&quot; , &quot;HASATTRIBUTE_UNUSED&quot; , &quot;HASATTRIBUTE_VISIBILITY&quot; , &quot;HASATTRIBUTE_WARN_UNUSED_RESULT&quot; , &quot;MEM_ALIGNBYTES&quot; , &quot;PERL_STATIC_INLINE&quot; , &quot;PERL_THREAD_LOCAL&quot; , &quot;U32_ALIGNMENT_REQUIRED&quot;</dd> 
<dt>Compiler directives</dt> 
<dd>&quot;__ASSERT_&quot; , &quot;ASSUME&quot; , &quot;dNOOP&quot; , &quot;END_EXTERN_C&quot; , &quot;EXTERN_C&quot; , &quot;LIKELY&quot; , &quot;NOOP&quot; , &quot;PERL_UNUSED_ARG&quot; , &quot;PERL_UNUSED_CONTEXT&quot; , &quot;PERL_UNUSED_DECL&quot; , &quot;PERL_UNUSED_RESULT&quot; , &quot;PERL_UNUSED_VAR&quot; , &quot;START_EXTERN_C&quot; , &quot;STATIC&quot;, &quot;STMT_START&quot;, &quot;STMT_END&quot; , &quot;UNLIKELY&quot;</dd> 
<dt>Compile-time scope hooks</dt> 
<dd>&quot;BhkDISABLE&quot; , &quot;BhkENABLE&quot; , &quot;BhkENTRY_set&quot; , &quot;blockhook_register&quot;</dd> 
<dt>Concurrency</dt> 
<dd>&quot;aTHX&quot;, &quot;aTHX_&quot;, &quot;CPERLscope&quot; , &quot;dTHR&quot;, &quot;dTHX&quot;, &quot;dTHXa&quot; , &quot;dTHXoa&quot; , &quot;dVAR&quot; , &quot;GETENV_PRESERVES_OTHER_THREAD&quot; , &quot;HAS_PTHREAD_ATFORK&quot; , &quot;HAS_PTHREAD_ATTR_SETSCOPE&quot; , &quot;HAS_PTHREAD_YIELD&quot; , &quot;HAS_SCHED_YIELD&quot; , &quot;I_MACH_CTHREADS&quot; , &quot;I_PTHREAD&quot; , &quot;MULTIPLICITY&quot;, &quot;OLD_PTHREAD_CREATE_JOINABLE&quot; , &quot;OLD_PTHREADS_API&quot; , &quot;PERL_IMPLICIT_CONTEXT&quot;, &quot;PERL_NO_GET_CONTEXT&quot;, &quot;pTHX&quot;, &quot;pTHX_&quot;, &quot;SCHED_YIELD&quot;</dd> 
<dt>COPs and Hint Hashes</dt> 
<dd>&quot;cop_fetch_label&quot; , &quot;cop_hints_exists_pv&quot;, &quot;cop_hints_exists_pvn&quot;, &quot;cop_hints_exists_pvs&quot;, &quot;cop_hints_exists_sv&quot; <p>, &quot;cop_hints_fetch_pv&quot;, &quot;cop_hints_fetch_pvn&quot;, &quot;cop_hints_fetch_pvs&quot;, &quot;cop_hints_fetch_sv&quot;</p> <p>, &quot;cop_hints_2hv&quot; , &quot;cop_store_label&quot; , &quot;CopFILE&quot; , &quot;CopFILE_copy&quot; , &quot;CopFILE_free&quot; , &quot;CopFILE_LEN&quot; , &quot;CopFILE_set&quot;, &quot;CopFILE_setn&quot; , &quot;CopFILEAV&quot; , &quot;CopFILEAVn&quot; , &quot;CopFILEGV&quot; , &quot;CopFILEGV_set&quot; , &quot;CopFILESV&quot; , &quot;cophh_copy&quot; , &quot;cophh_delete_pv&quot;, &quot;cophh_delete_pvn&quot;, &quot;cophh_delete_pvs&quot;, &quot;cophh_delete_sv&quot; , &quot;cophh_exists_pvn&quot; , &quot;cophh_fetch_pv&quot;, &quot;cophh_fetch_pvn&quot;, &quot;cophh_fetch_pvs&quot;, &quot;cophh_fetch_sv&quot; , &quot;cophh_free&quot; , &quot;cophh_new_empty&quot; , &quot;cophh_store_pv&quot;, &quot;cophh_store_pvn&quot;, &quot;cophh_store_pvs&quot;, &quot;cophh_store_sv&quot; , &quot;cophh_2hv&quot; , &quot;CopLABEL&quot;, &quot;CopLABEL_len&quot;, &quot;CopLABEL_len_flags&quot; , &quot;CopLINE&quot; , &quot;CopSTASH&quot; , &quot;CopSTASH_eq&quot; , &quot;CopSTASH_set&quot; , &quot;CopSTASHPV&quot; , &quot;CopSTASHPV_set&quot; , &quot;PERL_SI&quot; , &quot;PL_curcop&quot; , &quot;RCPV_LEN&quot; , &quot;RCPV_REFCNT_dec&quot; , &quot;RCPV_REFCNT_inc&quot; , &quot;RCPV_REFCOUNT&quot; , &quot;RCPVx&quot;</p> </dd> 
<dt>Custom Operators</dt> 
<dd>&quot;custom_op_register&quot; , &quot;Perl_custom_op_xop&quot; , &quot;XopDISABLE&quot; , &quot;XopENABLE&quot; , &quot;XopENTRY&quot; , &quot;XopENTRY_set&quot; , &quot;XopENTRYCUSTOM&quot; , &quot;XopFLAGS&quot;</dd> 
<dt>CV Handling</dt> 
<dd>&quot;caller_cx&quot; , &quot;CvDEPTH&quot; , &quot;CvGV&quot; , &quot;CvREFCNT_inc&quot;, &quot;CvREFCNT_inc_simple&quot;, &quot;CvREFCNT_inc_simple_NN&quot; , &quot;CvSTASH&quot; , &quot;find_runcv&quot; , &quot;get_cv&quot;, &quot;get_cvn_flags&quot;, &quot;get_cvs&quot; , &quot;Nullcv&quot;</dd> 
<dt>Debugging</dt> 
<dd>&quot;av_dump&quot; , &quot;deb&quot;, &quot;deb_nocontext&quot;, &quot;vdeb&quot; , &quot;debstack&quot; , &quot;dump_all&quot; , &quot;dump_c_backtrace&quot; , &quot;dump_eval&quot;, &quot;dump_form&quot; , &quot;dump_packsubs&quot; , &quot;dump_sub&quot;, &quot;get_c_backtrace_dump&quot; , &quot;gv_dump&quot; , &quot;HAS_BACKTRACE&quot; , &quot;hv_dump&quot; , &quot;magic_dump&quot; , &quot;op_class&quot; , &quot;op_dump&quot; , &quot;opdump_printf&quot; , &quot;PL_op&quot;, &quot;PL_runops&quot;, &quot;PL_sv_serial&quot;, &quot;pmop_dump&quot; , &quot;sv_dump&quot;, &quot;sv_dump_depth&quot; , &quot;vdeb*&quot;</dd> 
<dt>Display functions</dt> 
<dd>&quot;form&quot;, &quot;form_nocontext&quot;, &quot;vform&quot; , &quot;mess&quot;, &quot;mess_nocontext&quot;, &quot;vmess&quot; , &quot;mess_sv&quot; , &quot;pv_display&quot; , &quot;pv_escape&quot; , &quot;pv_pretty&quot; , &quot;vform*&quot;, &quot;vmess*&quot;</dd> 
<dt>Embedding, Threads, and Interpreter Cloning</dt> 
<dd>&quot;call_atexit&quot; , &quot;cv_clone&quot; , &quot;cv_name&quot; , &quot;cv_undef&quot; , &quot;find_rundefsv&quot; , &quot;get_op_descs&quot; , &quot;get_op_names&quot; , &quot;HAS_SKIP_LOCALE_INIT&quot;, &quot;intro_my&quot; , &quot;load_module&quot;, &quot;load_module_nocontext&quot; , &quot;my_exit&quot; , &quot;my_failure_exit&quot; , &quot;newPADNAMELIST&quot; , &quot;newPADNAMEouter&quot; , &quot;newPADNAMEpvn&quot; , &quot;nothreadhook&quot; , &quot;pad_add_anon&quot; , &quot;pad_add_name_pv&quot;, &quot;pad_add_name_pvn&quot;, &quot;pad_add_name_sv&quot; , &quot;pad_alloc&quot; , &quot;pad_findmy_pv&quot;, &quot;pad_findmy_pvn&quot;, &quot;pad_findmy_pvs&quot;, &quot;pad_findmy_sv&quot; , &quot;pad_tidy&quot; , &quot;padnamelist_fetch&quot; , &quot;padnamelist_store&quot; , &quot;perl_alloc&quot; , &quot;PERL_ASYNC_CHECK&quot;, &quot;perl_clone&quot; , &quot;perl_construct&quot; , &quot;perl_destruct&quot; , &quot;perl_free&quot; , &quot;PERL_GET_CONTEXT&quot;, &quot;perl_parse&quot; , &quot;perl_run&quot; , &quot;PERL_SET_CONTEXT&quot;, &quot;PERL_SYS_INIT&quot;, &quot;PERL_SYS_INIT3&quot; , &quot;PERL_SYS_TERM&quot; , &quot;PerlInterpreter&quot;, &quot;PL_exit_flags&quot; , &quot;PERL_EXIT_DESTRUCT_END&quot;, &quot;PERL_EXIT_ABORT&quot;, &quot;PERL_EXIT_WARN&quot;, &quot;PERL_EXIT_EXPECTED&quot;, &quot;PL_origalen&quot;, &quot;PL_perl_destruct_level&quot; , 0 - none, 1 - full, 2 or greater - full with checks, &quot;ptr_table_fetch&quot; , &quot;ptr_table_free&quot; , &quot;ptr_table_new&quot; , &quot;ptr_table_split&quot; , &quot;ptr_table_store&quot; , &quot;require_pv&quot; , &quot;vload_module&quot;</dd> 
<dt>Errno</dt> 
<dd>&quot;sv_string_from_errnum&quot;</dd> 
<dt>Exception Handling (simple) Macros</dt> 
<dd>&quot;dXCPT&quot; , &quot;JMPENV_JUMP&quot;, &quot;JMPENV_PUSH&quot;, &quot;PL_restartop&quot;, &quot;XCPT_CATCH&quot; , &quot;XCPT_RETHROW&quot; , &quot;XCPT_TRY_END&quot; , &quot;XCPT_TRY_START&quot;</dd> 
<dt>Filesystem configuration values</dt> 
<dd>&quot;DIRNAMLEN&quot; , &quot;DOSUID&quot; , &quot;EOF_NONBLOCK&quot; , &quot;FCNTL_CAN_LOCK&quot; , &quot;FFLUSH_ALL&quot; , &quot;FFLUSH_NULL&quot; , &quot;FILE_base&quot; , &quot;FILE_bufsiz&quot; , &quot;FILE_cnt&quot; , &quot;FILE_ptr&quot; , &quot;FLEXFILENAMES&quot; , &quot;HAS_DIR_DD_FD&quot; , &quot;HAS_DUP2&quot; , &quot;HAS_DUP3&quot; , &quot;HAS_FAST_STDIO&quot; , &quot;HAS_FCHDIR&quot; , &quot;HAS_FCNTL&quot; , &quot;HAS_FDCLOSE&quot; , &quot;HAS_FDOPENDIR&quot; , &quot;HAS_FPATHCONF&quot; , &quot;HAS_FPOS64_T&quot; , &quot;HAS_FSTATFS&quot; , &quot;HAS_FSTATVFS&quot; , &quot;HAS_GETFSSTAT&quot; , &quot;HAS_GETMNT&quot; , &quot;HAS_GETMNTENT&quot; , &quot;HAS_HASMNTOPT&quot; , &quot;HAS_LSEEK_PROTO&quot; , &quot;HAS_MKDIR&quot; , &quot;HAS_OFF64_T&quot; , &quot;HAS_OPENAT&quot; , &quot;HAS_OPEN3&quot; , &quot;HAS_POLL&quot; , &quot;HAS_READDIR&quot; , &quot;HAS_READDIR64_R&quot; , &quot;HAS_REWINDDIR&quot; , &quot;HAS_RMDIR&quot; , &quot;HAS_SEEKDIR&quot; , &quot;HAS_SELECT&quot; , &quot;HAS_SETVBUF&quot; , &quot;HAS_STDIO_STREAM_ARRAY&quot; , &quot;HAS_STRUCT_FS_DATA&quot; , &quot;HAS_STRUCT_STATFS&quot; , &quot;HAS_STRUCT_STATFS_F_FLAGS&quot; , &quot;HAS_TELLDIR&quot; , &quot;HAS_USTAT&quot; , &quot;I_FCNTL&quot; , &quot;I_SYS_DIR&quot; , &quot;I_SYS_FILE&quot; , &quot;I_SYS_NDIR&quot; , &quot;I_SYS_STATFS&quot; , &quot;LSEEKSIZE&quot; , &quot;RD_NODATA&quot; , &quot;READDIR64_R_PROTO&quot; , &quot;ST_INO_SIGN&quot; , &quot;ST_INO_SIZE&quot; , &quot;STDCHAR&quot; , &quot;STDIO_CNT_LVALUE&quot; , &quot;STDIO_PTR_LVAL_NOCHANGE_CNT&quot; , &quot;STDIO_PTR_LVAL_SETS_CNT&quot; , &quot;STDIO_PTR_LVALUE&quot; , &quot;STDIO_STREAM_ARRAY&quot; , &quot;VAL_EAGAIN&quot; , &quot;VAL_O_NONBLOCK&quot; , &quot;VOID_CLOSEDIR&quot;</dd> 
<dt>Floating point</dt> 
<dd>&quot;CASTFLAGS&quot; , &quot;CASTNEGFLOAT&quot; , &quot;DOUBLE_HAS_INF&quot; , &quot;DOUBLE_HAS_NAN&quot; , &quot;DOUBLE_HAS_NEGATIVE_ZERO&quot; , &quot;DOUBLE_HAS_SUBNORMALS&quot; , &quot;DOUBLE_STYLE_CRAY&quot; , &quot;DOUBLE_STYLE_IBM&quot; , &quot;DOUBLE_STYLE_IEEE&quot; , &quot;DOUBLE_STYLE_VAX&quot; , &quot;DOUBLEINFBYTES&quot; , &quot;DOUBLEKIND&quot; , &quot;DOUBLEMANTBITS&quot; , &quot;DOUBLENANBYTES&quot; , &quot;DOUBLESIZE&quot; , &quot;Gconvert&quot; , &quot;HAS_ATOLF&quot; , &quot;HAS_CLASS&quot; , &quot;HAS_FINITE&quot; , &quot;HAS_FINITEL&quot; , &quot;HAS_FP_CLASS&quot; , &quot;HAS_FP_CLASSIFY&quot; , &quot;HAS_FP_CLASSL&quot; , &quot;HAS_FPCLASS&quot; , &quot;HAS_FPCLASSIFY&quot; , &quot;HAS_FPCLASSL&quot; , &quot;HAS_FPGETROUND&quot; , &quot;HAS_FREXPL&quot; , &quot;HAS_ILOGB&quot; , &quot;HAS_ISFINITE&quot; , &quot;HAS_ISFINITEL&quot; , &quot;HAS_ISINF&quot; , &quot;HAS_ISINFL&quot; , &quot;HAS_ISNAN&quot; , &quot;HAS_ISNANL&quot; , &quot;HAS_ISNORMAL&quot; , &quot;HAS_J0&quot; , &quot;HAS_J0L&quot; , &quot;HAS_LDBL_DIG&quot; , &quot;HAS_LDEXPL&quot; , &quot;HAS_LLRINT&quot; , &quot;HAS_LLRINTL&quot; , &quot;HAS_LLROUNDL&quot; , &quot;HAS_LONG_DOUBLE&quot; , &quot;HAS_LRINT&quot; , &quot;HAS_LRINTL&quot; , &quot;HAS_LROUNDL&quot; , &quot;HAS_MODFL&quot; , &quot;HAS_NAN&quot; , &quot;HAS_NEXTTOWARD&quot; , &quot;HAS_REMAINDER&quot; , &quot;HAS_SCALBN&quot; , &quot;HAS_SIGNBIT&quot; , &quot;HAS_SQRTL&quot; , &quot;HAS_STRTOD_L&quot; , &quot;HAS_STRTOLD&quot; , &quot;HAS_STRTOLD_L&quot; , &quot;HAS_TRUNC&quot; , &quot;HAS_UNORDERED&quot; , &quot;I_FENV&quot; , &quot;I_QUADMATH&quot; , &quot;LONG_DOUBLE_STYLE_IEEE&quot; , &quot;LONG_DOUBLE_STYLE_IEEE_DOUBLEDOUBLE&quot; , &quot;LONG_DOUBLE_STYLE_IEEE_EXTENDED&quot; , &quot;LONG_DOUBLE_STYLE_IEEE_STD&quot; , &quot;LONG_DOUBLE_STYLE_VAX&quot; , &quot;LONG_DOUBLEKIND&quot; , &quot;LONG_DOUBLESIZE&quot; , &quot;LONGDBLINFBYTES&quot; , &quot;LONGDBLMANTBITS&quot; , &quot;LONGDBLNANBYTES&quot; , &quot;NV&quot;, &quot;NV_OVERFLOWS_INTEGERS_AT&quot; , &quot;NV_PRESERVES_UV&quot; , &quot;NV_PRESERVES_UV_BITS&quot; , &quot;NV_ZERO_IS_ALLBITS_ZERO&quot; , &quot;NVMANTBITS&quot; , &quot;NVSIZE&quot; , &quot;NVTYPE&quot;</dd> 
<dt>General Configuration</dt> 
<dd>&quot;ASCIIish&quot; , &quot;BYTEORDER&quot; , &quot;CAT2&quot; , &quot;CHARBITS&quot; , &quot;DB_VERSION_MAJOR_CFG&quot; , &quot;DB_VERSION_MINOR_CFG&quot; , &quot;DB_VERSION_PATCH_CFG&quot; , &quot;DEFAULT_INC_EXCLUDES_DOT&quot; , &quot;DLSYM_NEEDS_UNDERSCORE&quot; , &quot;Drand01&quot; , &quot;EBCDIC&quot; , &quot;HAS_CSH&quot; , &quot;HAS_GETHOSTNAME&quot; , &quot;HAS_GNULIBC&quot; , &quot;HAS_LGAMMA&quot; , &quot;HAS_LGAMMA_R&quot; , &quot;HAS_NON_INT_BITFIELDS&quot; , &quot;HAS_PRCTL_SET_NAME&quot; , &quot;HAS_PROCSELFEXE&quot; , &quot;HAS_PSEUDOFORK&quot; , &quot;HAS_REGCOMP&quot; , &quot;HAS_SETPGID&quot; , &quot;HAS_SIGSETJMP&quot; , &quot;HAS_STRUCT_CMSGHDR&quot; , &quot;HAS_STRUCT_MSGHDR&quot; , &quot;HAS_TGAMMA&quot; , &quot;HAS_UNAME&quot; , &quot;HAS_UNION_SEMUN&quot; , &quot;I_DIRENT&quot; , &quot;I_POLL&quot; , &quot;I_SYS_RESOURCE&quot; , &quot;LIBM_LIB_VERSION&quot; , &quot;NEED_VA_COPY&quot;, &quot;OSNAME&quot; , &quot;OSVERS&quot; , &quot;PERL_USE_GCC_BRACE_GROUPS&quot; , &quot;PHOSTNAME&quot; , &quot;PROCSELFEXE_PATH&quot; , &quot;PTRSIZE&quot; , &quot;RANDBITS&quot; , &quot;seedDrand01&quot; , &quot;SELECT_MIN_BITS&quot; , &quot;SETUID_SCRIPTS_ARE_SECURE_NOW&quot; , &quot;ST_DEV_SIGN&quot; , &quot;ST_DEV_SIZE&quot; , &quot;STRINGIFY&quot;</dd>
</dl> <dl> 
<dt>List of capability &quot;HAS_<i>foo</i>&quot; symbols</dt> 
 
<dt>List of &quot;#include&quot; needed symbols</dt> 

</dl> 
<dl> 
<dt>Global Variables</dt> 
<dd>&quot;PL_check&quot; , &quot;PL_infix_plugin&quot; , &quot;PL_keyword_plugin&quot; , &quot;PL_phase&quot;</dd> 
<dt>GV Handling and Stashes</dt> 
<dd>&quot;amagic_call&quot; , &quot;AMGf_noleft&quot;, &quot;AMGf_noright&quot;, &quot;AMGf_unary&quot;, &quot;AMGf_assign&quot;, &quot;amagic_deref_call&quot; , &quot;gv_add_by_type&quot; , &quot;Gv_AMupdate&quot; , 1 on success and there is some overload, 0 if there is no overload, -1 if some error occurred and it couldn't croak (because &quot;destructing&quot; is true), &quot;gv_autoload_pv&quot;, &quot;gv_autoload_pvn&quot;, &quot;gv_autoload_sv&quot;, &quot;gv_autoload4&quot; , &quot;gv_AVadd&quot;, &quot;gv_HVadd&quot;, &quot;gv_IOadd&quot;, &quot;gv_SVadd&quot; , &quot;gv_const_sv&quot; , &quot;gv_efullname3&quot;, &quot;gv_efullname4&quot;, &quot;gv_fullname3&quot;, &quot;gv_fullname4&quot; , &quot;gv_fetchfile&quot;, &quot;gv_fetchfile_flags&quot; , &quot;gv_fetchmeth&quot;, &quot;gv_fetchmeth_autoload&quot;, &quot;gv_fetchmeth_pv&quot;, &quot;gv_fetchmeth_pv_autoload&quot;, &quot;gv_fetchmeth_pvn&quot;, &quot;gv_fetchmeth_pvn_autoload&quot;, &quot;gv_fetchmeth_sv&quot;, &quot;gv_fetchmeth_sv_autoload&quot;  <p>, If -1, If 0, &quot;gv_fetchmethod&quot;, &quot;gv_fetchmethod_autoload&quot; , &quot;gv_fetchpv&quot;, &quot;gv_fetchpvn&quot;, &quot;gv_fetchpvn_flags&quot;, &quot;gv_fetchpvs&quot;, &quot;gv_fetchsv&quot;, &quot;gv_fetchsv_nomg&quot;</p> <p>, &quot;gv_fullname3*&quot;, &quot;gv_fullname4*&quot;, &quot;gv_HVadd*&quot;, &quot;gv_init&quot;, &quot;gv_init_pv&quot;, &quot;gv_init_pvn&quot;, &quot;gv_init_sv&quot; , &quot;gv_IOadd*&quot;, &quot;gv_name_set&quot; , &quot;gv_stashpv&quot;, &quot;gv_stashpvn&quot;, &quot;gv_stashpvs&quot;, &quot;gv_stashsv&quot; , &quot;gv_SVadd*&quot;, &quot;GvAV&quot; , &quot;GvCV&quot; , &quot;GvHV&quot; , &quot;GvREFCNT_inc&quot;, &quot;GvREFCNT_inc_simple&quot;, &quot;GvREFCNT_inc_simple_NN&quot; , &quot;GvSV&quot; , &quot;GvSVn&quot; , &quot;newGVgen&quot;, &quot;newGVgen_flags&quot; , &quot;PL_curstash&quot; , &quot;PL_defgv&quot; , &quot;PL_defoutgv&quot; , &quot;PL_defstash&quot;, &quot;save_gp&quot; , &quot;setdefout&quot;</p> </dd> 
<dt>Hook manipulation</dt> 
<dd>&quot;rcpv_copy&quot; , &quot;rcpv_free&quot; , &quot;rcpv_new&quot; , &quot;wrap_op_checker&quot;</dd> 
<dt>HV Handling</dt> 
<dd>&quot;get_hv&quot; , &quot;HE&quot;, &quot;HEf_SVKEY&quot; , &quot;HeHASH&quot; , &quot;HeKEY&quot; , &quot;HeKLEN&quot; , &quot;HePV&quot; , &quot;HeSVKEY&quot; , &quot;HeSVKEY_force&quot; , &quot;HeSVKEY_set&quot; , &quot;HeUTF8&quot; , &quot;HeVAL&quot; , &quot;HV&quot;, &quot;hv_assert&quot; , &quot;hv_bucket_ratio&quot; , &quot;hv_clear&quot; , &quot;hv_clear_placeholders&quot; , &quot;hv_copy_hints_hv&quot; , &quot;hv_delete&quot;, &quot;hv_deletes&quot;, &quot;hv_delete_ent&quot; , &quot;hv_exists&quot;, &quot;hv_existss&quot;, &quot;hv_exists_ent&quot; , &quot;hv_fetch&quot;, &quot;hv_fetchs&quot; , &quot;hv_fetch_ent&quot; , &quot;hv_fetchs*&quot;, &quot;hv_iterinit&quot; , &quot;hv_iterkey&quot; , &quot;hv_iterkeysv&quot; , &quot;hv_iternext&quot; , &quot;hv_iternext_flags&quot; , &quot;hv_iternextsv&quot; , &quot;hv_iterval&quot; , &quot;hv_ksplit&quot; , &quot;hv_magic&quot; , &quot;hv_name_set&quot;, &quot;hv_name_sets&quot; , &quot;hv_scalar&quot; , &quot;hv_store&quot;, &quot;hv_stores&quot; , &quot;hv_store_ent&quot; , &quot;hv_stores*&quot;, &quot;hv_undef&quot; , &quot;HvENAME&quot; , &quot;HvENAMELEN&quot; , &quot;HvENAMEUTF8&quot; , &quot;HvFILL&quot; , &quot;HvHasAUX&quot; , &quot;HvNAME&quot; , &quot;HvNAMELEN&quot; , &quot;HvNAMEUTF8&quot; , &quot;HvREFCNT_inc&quot;, &quot;HvREFCNT_inc_simple&quot;, &quot;HvREFCNT_inc_simple_NN&quot; , &quot;newHV&quot; , &quot;newHVhv&quot; , &quot;Nullhv&quot; , &quot;PERL_HASH&quot;, &quot;PL_modglobal&quot;</dd> 
<dt>Input/Output</dt> 
<dd>&quot;do_close&quot; , &quot;IoDIRP&quot;, &quot;IOf_FLUSH&quot;, &quot;IOf_UNTAINT&quot;, &quot;IoFLAGS&quot;, &quot;IoIFP&quot;, &quot;IoOFP&quot;, &quot;IoTYPE&quot;, &quot;my_chsize&quot; , &quot;my_dirfd&quot; , &quot;my_pclose&quot; , &quot;my_popen&quot; , &quot;newIO&quot; , &quot;PERL_FLUSHALL_FOR_CHILD&quot; , &quot;PerlIO_apply_layers&quot;, &quot;PerlIO_binmode&quot;, &quot;PerlIO_canset_cnt&quot;, &quot;PerlIO_clearerr&quot;, &quot;PerlIO_close&quot;, &quot;PerlIO_debug&quot;, &quot;PerlIO_eof&quot;, &quot;PerlIO_error&quot;, &quot;PerlIO_exportFILE&quot;, &quot;PerlIO_fast_gets&quot;, &quot;PerlIO_fdopen&quot;, &quot;PerlIO_fileno&quot;, &quot;PerlIO_fill&quot;, &quot;PerlIO_findFILE&quot;, &quot;PerlIO_flush&quot;, &quot;PerlIO_get_base&quot;, &quot;PerlIO_get_bufsiz&quot;, &quot;PerlIO_get_cnt&quot;, &quot;PerlIO_get_ptr&quot;, &quot;PerlIO_getc&quot;, &quot;PerlIO_getpos&quot;, &quot;PerlIO_has_base&quot;, &quot;PerlIO_has_cntptr&quot;, &quot;PerlIO_importFILE&quot;, &quot;PerlIO_open&quot;, &quot;PerlIO_printf&quot;, &quot;PerlIO_putc&quot;, &quot;PerlIO_puts&quot;, &quot;PerlIO_read&quot;, &quot;PerlIO_releaseFILE&quot;, &quot;PerlIO_reopen&quot;, &quot;PerlIO_rewind&quot;, &quot;PerlIO_seek&quot;, &quot;PerlIO_set_cnt&quot;, &quot;PerlIO_set_ptrcnt&quot;, &quot;PerlIO_setlinebuf&quot;, &quot;PerlIO_setpos&quot;, &quot;PerlIO_stderr&quot;, &quot;PerlIO_stdin&quot;, &quot;PerlIO_stdout&quot;, &quot;PerlIO_stdoutf&quot;, &quot;PerlIO_tell&quot;, &quot;PerlIO_ungetc&quot;, &quot;PerlIO_unread&quot;, &quot;PerlIO_vprintf&quot;, &quot;PerlIO_write&quot; , &quot;PERLIO_F_APPEND&quot;, &quot;PERLIO_F_CANREAD&quot;, &quot;PERLIO_F_CANWRITE&quot;, &quot;PERLIO_F_CRLF&quot;, &quot;PERLIO_F_EOF&quot;, &quot;PERLIO_F_ERROR&quot;, &quot;PERLIO_F_FASTGETS&quot;, &quot;PERLIO_F_LINEBUF&quot;, &quot;PERLIO_F_OPEN&quot;, &quot;PERLIO_F_RDBUF&quot;, &quot;PERLIO_F_TEMP&quot;, &quot;PERLIO_F_TRUNCATE&quot;, &quot;PERLIO_F_UNBUF&quot;, &quot;PERLIO_F_UTF8&quot;, &quot;PERLIO_F_WRBUF&quot;, &quot;PerlIO_fast_gets*&quot;, &quot;PerlIO_fdopen*&quot;, &quot;PerlIO_fileno*&quot;, &quot;PerlIO_fill*&quot;, &quot;PerlIO_findFILE*&quot;, &quot;PerlIO_flush*&quot;, &quot;PERLIO_FUNCS_CAST&quot; , &quot;PERLIO_FUNCS_DECL&quot; , &quot;PerlIO_get_base*&quot;, &quot;PerlIO_get_bufsiz*&quot;, &quot;PerlIO_get_cnt*&quot;, &quot;PerlIO_get_ptr*&quot;, &quot;PerlIO_getc*&quot;, &quot;PerlIO_getpos*&quot;, &quot;PerlIO_has_base*&quot;, &quot;PerlIO_has_cntptr*&quot;, &quot;PerlIO_importFILE*&quot;, &quot;PERLIO_K_BUFFERED&quot;, &quot;PERLIO_K_CANCRLF&quot;, &quot;PERLIO_K_FASTGETS&quot;, &quot;PERLIO_K_MULTIARG&quot;, &quot;PERLIO_K_RAW&quot;, &quot;PERLIO_NOT_STDIO&quot;, &quot;PerlIO_open*&quot;, &quot;PerlIO_printf*&quot;, &quot;PerlIO_putc*&quot;, &quot;PerlIO_puts*&quot;, &quot;PerlIO_read*&quot;, &quot;PerlIO_releaseFILE*&quot;, &quot;PerlIO_reopen*&quot;, &quot;PerlIO_rewind*&quot;, &quot;PerlIO_seek*&quot;, &quot;PerlIO_set_cnt*&quot;, &quot;PerlIO_set_ptrcnt*&quot;, &quot;PerlIO_setlinebuf*&quot;, &quot;PerlIO_setpos*&quot;, &quot;PerlIO_stderr*&quot;, &quot;PerlIO_stdin*&quot;, &quot;PerlIO_stdout*&quot;, &quot;PerlIO_stdoutf*&quot;, &quot;PerlIO_tell*&quot;, &quot;PerlIO_ungetc*&quot;, &quot;PerlIO_unread*&quot;, &quot;PerlIO_vprintf*&quot;, &quot;PerlIO_write*&quot;, &quot;PL_maxsysfd&quot;, &quot;repeatcpy&quot; , &quot;SvVSTRING&quot; , &quot;USE_STDIO&quot;</dd> 
<dt>Integer</dt> 
<dd>&quot;CASTI32&quot; , &quot;HAS_INT64_T&quot; , &quot;HAS_LONG_LONG&quot; , &quot;HAS_QUAD&quot; , &quot;INTMAX_C&quot; , &quot;INTSIZE&quot; , &quot;INT16_C&quot;, &quot;INT32_C&quot;, &quot;INT64_C&quot; , &quot;IV&quot;, &quot;I8&quot;, &quot;I16&quot;, &quot;I32&quot;, &quot;I64&quot;, &quot;IV_MAX&quot; , &quot;IV_MIN&quot; , &quot;IVSIZE&quot; , &quot;IVTYPE&quot; , &quot;I8*&quot;, &quot;I8SIZE&quot; , &quot;I8TYPE&quot; , &quot;I16*&quot;, &quot;I16SIZE&quot; , &quot;I16TYPE&quot; , &quot;I32*&quot;, &quot;I32df&quot; , &quot;I32SIZE&quot; , &quot;I32TYPE&quot; , &quot;I64*&quot;, &quot;I64SIZE&quot; , &quot;I64TYPE&quot; , &quot;line_t&quot; , &quot;LONGLONGSIZE&quot; , &quot;LONGSIZE&quot; , &quot;memzero&quot; , &quot;PERL_INT_FAST8_T&quot;, &quot;PERL_INT_FAST16_T&quot;, &quot;PERL_UINT_FAST8_T&quot;, &quot;PERL_UINT_FAST16_T&quot; <p>, &quot;PERL_INT_MAX&quot;, &quot;PERL_INT_MIN&quot;, &quot;PERL_LONG_MAX&quot;, &quot;PERL_LONG_MIN&quot;, &quot;PERL_QUAD_MAX&quot;, &quot;PERL_QUAD_MIN&quot;, &quot;PERL_SHORT_MAX&quot;, &quot;PERL_SHORT_MIN&quot;, &quot;PERL_UCHAR_MAX&quot;, &quot;PERL_UCHAR_MIN&quot;, &quot;PERL_UINT_MAX&quot;, &quot;PERL_UINT_MIN&quot;, &quot;PERL_ULONG_MAX&quot;, &quot;PERL_ULONG_MIN&quot;, &quot;PERL_UQUAD_MAX&quot;, &quot;PERL_UQUAD_MIN&quot;, &quot;PERL_USHORT_MAX&quot;, &quot;PERL_USHORT_MIN&quot;</p>    <p>, &quot;PERL_UINT_FAST8_T*&quot;, &quot;PERL_UINT_FAST16_T*&quot;, &quot;SHORTSIZE&quot; , &quot;UINTMAX_C&quot; , &quot;UINT16_C&quot;, &quot;UINT32_C&quot;, &quot;UINT64_C&quot; , &quot;UV&quot;, &quot;U8&quot;, &quot;U16&quot;, &quot;U32&quot;, &quot;U64&quot;, &quot;UV_MAX&quot; , &quot;UV_MIN&quot; , &quot;UVSIZE&quot; , &quot;UVTYPE&quot; , &quot;U8*&quot;, &quot;U8SIZE&quot; , &quot;U8TYPE&quot; , &quot;U16*&quot;, &quot;U16SIZE&quot; , &quot;U16TYPE&quot; , &quot;U32*&quot;, &quot;U32of&quot; , &quot;U32SIZE&quot; , &quot;U32TYPE&quot; , &quot;U32uf&quot; , &quot;U32Xf&quot; , &quot;U32xf&quot; , &quot;U64*&quot;, &quot;U64SIZE&quot; , &quot;U64TYPE&quot; , &quot;WIDEST_UTYPE&quot;</p> </dd> 
<dt>I/O Formats</dt> 
<dd>&quot;HvNAMEf&quot;, &quot;HvNAMEf_QUOTEDPREFIX&quot;, &quot;IVdf&quot; , &quot;NVef&quot; , &quot;NVff&quot; , &quot;NVgf&quot; , &quot;PERL_PRIeldbl&quot; , &quot;PERL_PRIfldbl&quot; , &quot;PERL_PRIgldbl&quot; , &quot;PERL_SCNfldbl&quot; , &quot;PRINTF_FORMAT_NULL_OK&quot; , &quot;SVf&quot;, &quot;SVf_QUOTEDPREFIX&quot;, &quot;SVfARG&quot;, &quot;UTF8f&quot;, &quot;UTF8f_QUOTEDPREFIX&quot;, &quot;UTF8fARG&quot;, &quot;UVf&quot; , &quot;UVof&quot; , &quot;UVuf&quot; , &quot;UVXf&quot; , &quot;UVxf&quot;</dd> 
<dt>Lexer interface</dt> 
<dd>&quot;BHK&quot;, &quot;lex_bufutf8&quot; , &quot;lex_discard_to&quot; , &quot;lex_grow_linestr&quot; , &quot;lex_next_chunk&quot; , &quot;lex_peek_unichar&quot; , &quot;lex_read_space&quot; , &quot;lex_read_to&quot; , &quot;lex_read_unichar&quot; , &quot;lex_start&quot; , &quot;lex_stuff_pv&quot;, &quot;lex_stuff_pvn&quot;, &quot;lex_stuff_pvs&quot;, &quot;lex_stuff_sv&quot; , &quot;lex_unstuff&quot; , &quot;parse_arithexpr&quot; , &quot;parse_barestmt&quot; , &quot;parse_block&quot; , &quot;parse_fullexpr&quot; , &quot;parse_fullstmt&quot; , &quot;parse_label&quot; , &quot;parse_listexpr&quot; , &quot;parse_stmtseq&quot; , &quot;parse_subsignature&quot; , &quot;parse_termexpr&quot; , &quot;PL_parser&quot; , &quot;PL_parser-&gt;bufend&quot; , &quot;PL_parser-&gt;bufptr&quot; , &quot;PL_parser-&gt;linestart&quot; , &quot;PL_parser-&gt;linestr&quot; , &quot;resume_compcv_and_save&quot; , &quot;resume_compcv_final&quot; , &quot;suspend_compcv&quot; , &quot;valid_identifier_pve&quot; , &quot;valid_identifier_pvn&quot; , &quot;valid_identifier_sv&quot; , &quot;wrap_infix_plugin&quot; , &quot;wrap_keyword_plugin&quot;</dd> 
<dt>Locales</dt> 
<dd>&quot;DECLARATION_FOR_LC_NUMERIC_MANIPULATION&quot; , &quot;HAS_DUPLOCALE&quot; , &quot;HAS_FREELOCALE&quot; , &quot;HAS_LC_MONETARY_2008&quot; , &quot;HAS_LOCALECONV&quot; , &quot;HAS_LOCALECONV_L&quot; , &quot;HAS_NEWLOCALE&quot; , &quot;HAS_NL_LANGINFO&quot; , &quot;HAS_NL_LANGINFO_L&quot; , &quot;HAS_QUERYLOCALE&quot; , &quot;HAS_SETLOCALE&quot; , &quot;HAS_SETLOCALE_R&quot; , &quot;HAS_USELOCALE&quot; , &quot;I_LANGINFO&quot; , &quot;I_LOCALE&quot; , &quot;I_XLOCALE&quot; , &quot;IN_LOCALE&quot; , &quot;IN_LOCALE_COMPILETIME&quot; , &quot;IN_LOCALE_RUNTIME&quot; , &quot;NEED_XLOCALE_H&quot; , &quot;Perl_langinfo*&quot;, &quot;Perl_langinfo8*&quot;, &quot;PERL_LC_ALL_CATEGORY_POSITIONS_INIT&quot; , &quot;PERL_LC_ALL_SEPARATOR&quot; , &quot;PERL_LC_ALL_USES_NAME_VALUE_PAIRS&quot; , &quot;Perl_localeconv&quot; , &quot;Perl_setlocale&quot; , &quot;RESTORE_LC_NUMERIC&quot; , &quot;SETLOCALE_ACCEPTS_ANY_LOCALE_NAME&quot; , &quot;STORE_LC_NUMERIC_FORCE_TO_UNDERLYING&quot; , &quot;STORE_LC_NUMERIC_SET_TO_NEEDED&quot; , &quot;STORE_LC_NUMERIC_SET_TO_NEEDED_IN&quot; , &quot;sv_langinfo&quot;, &quot;Perl_langinfo&quot;, &quot;Perl_langinfo8&quot; , a, b, c, d, e, &quot;switch_to_global_locale&quot; , POSIX::localeconv, I18N::Langinfo, items &quot;CRNCYSTR&quot; and &quot;THOUSEP&quot;, &quot;sv_langinfo&quot; in perlapi, items &quot;CRNCYSTR&quot; and &quot;THOUSEP&quot;, &quot;sync_locale&quot; , &quot;WITH_LC_NUMERIC_SET_TO_NEEDED&quot; , &quot;WITH_LC_NUMERIC_SET_TO_NEEDED_IN&quot;</dd> 
<dt>Magic</dt> 
<dd>&quot;mg_clear&quot; , &quot;mg_copy&quot; , &quot;mg_find&quot; , &quot;mg_findext&quot; , &quot;mg_free&quot; , &quot;mg_free_type&quot; , &quot;mg_freeext&quot; , &quot;mg_get&quot; , &quot;mg_magical&quot; , &quot;mg_set&quot; , &quot;MGf_COPY&quot;, &quot;MGf_DUP&quot;, &quot;MGf_LOCAL&quot;, &quot;MGVTBL&quot;, &quot;PERL_MAGIC_arylen&quot;, &quot;PERL_MAGIC_arylen_p&quot;, &quot;PERL_MAGIC_backref&quot;, &quot;PERL_MAGIC_bm&quot;, &quot;PERL_MAGIC_checkcall&quot;, &quot;PERL_MAGIC_collxfrm&quot;, &quot;PERL_MAGIC_dbfile&quot;, &quot;PERL_MAGIC_dbline&quot;, &quot;PERL_MAGIC_debugvar&quot;, &quot;PERL_MAGIC_defelem&quot;, &quot;PERL_MAGIC_destruct&quot;, &quot;PERL_MAGIC_env&quot;, &quot;PERL_MAGIC_envelem&quot;, &quot;PERL_MAGIC_ext&quot;, &quot;PERL_MAGIC_extvalue&quot;, &quot;PERL_MAGIC_fm&quot;, &quot;PERL_MAGIC_hints&quot;, &quot;PERL_MAGIC_hintselem&quot;, &quot;PERL_MAGIC_hook&quot;, &quot;PERL_MAGIC_hookelem&quot;, &quot;PERL_MAGIC_isa&quot;, &quot;PERL_MAGIC_isaelem&quot;, &quot;PERL_MAGIC_lvref&quot;, &quot;PERL_MAGIC_nkeys&quot;, &quot;PERL_MAGIC_nonelem&quot;, &quot;PERL_MAGIC_overload_table&quot;, &quot;PERL_MAGIC_pos&quot;, &quot;PERL_MAGIC_qr&quot;, &quot;PERL_MAGIC_regdata&quot;, &quot;PERL_MAGIC_regdatum&quot;, &quot;PERL_MAGIC_regex_global&quot;, &quot;PERL_MAGIC_rhash&quot;, &quot;PERL_MAGIC_shared&quot;, &quot;PERL_MAGIC_shared_scalar&quot;, &quot;PERL_MAGIC_sig&quot;, &quot;PERL_MAGIC_sigelem&quot;, &quot;PERL_MAGIC_substr&quot;, &quot;PERL_MAGIC_sv&quot;, &quot;PERL_MAGIC_symtab&quot;, &quot;PERL_MAGIC_taint&quot;, &quot;PERL_MAGIC_tied&quot;, &quot;PERL_MAGIC_tiedelem&quot;, &quot;PERL_MAGIC_tiedscalar&quot;, &quot;PERL_MAGIC_utf8&quot;, &quot;PERL_MAGIC_uvar&quot;, &quot;PERL_MAGIC_uvar_elem&quot;, &quot;PERL_MAGIC_vec&quot;, &quot;PERL_MAGIC_vstring&quot;, &quot;SvTIED_obj&quot;</dd> 
<dt>Memory Management</dt> 
<dd>&quot;dump_mstats&quot; , &quot;HAS_MALLOC_GOOD_SIZE&quot; , &quot;HAS_MALLOC_SIZE&quot; , &quot;HASATTRIBUTE_MALLOC&quot; , &quot;I_MALLOCMALLOC&quot; , &quot;MYMALLOC&quot; , &quot;Newx&quot;, &quot;safemalloc&quot; , &quot;Newxc&quot; , &quot;Newxz&quot;, &quot;safecalloc&quot; , &quot;PERL_MALLOC_WRAP&quot; , &quot;Renew&quot;, &quot;saferealloc&quot; , &quot;Renewc&quot; , &quot;safecalloc*&quot;, &quot;Safefree&quot; , &quot;safemalloc*&quot;, &quot;saferealloc*&quot;, &quot;safesyscalloc&quot; , &quot;safesysfree&quot; , &quot;safesysmalloc&quot; , &quot;safesysrealloc&quot;</dd> 
<dt>MRO</dt> 
<dd>&quot;HvMROMETA&quot;, &quot;mro_get_from_name&quot; , &quot;mro_get_linear_isa&quot; , &quot;MRO_GET_PRIVATE_DATA&quot;, &quot;mro_method_changed_in&quot; , &quot;mro_register&quot; , &quot;mro_set_mro&quot; , &quot;mro_set_private_data&quot;</dd> 
<dt>Multicall Functions</dt> 
<dd>&quot;dMULTICALL&quot; , &quot;MULTICALL&quot; , &quot;POP_MULTICALL&quot; , &quot;PUSH_MULTICALL&quot;</dd> 
<dt>Numeric Functions</dt> 
<dd>&quot;Atof*&quot;, &quot;grok_atoUV&quot; , &quot;grok_bin&quot; , &quot;grok_hex&quot; , &quot;grok_infnan&quot; , &quot;grok_number&quot;, &quot;grok_number_flags&quot; , &quot;grok_numeric_radix&quot;, &quot;GROK_NUMERIC_RADIX&quot; , &quot;grok_oct&quot; , &quot;isinfnan&quot; , &quot;my_atof&quot;, &quot;Atof&quot; , &quot;my_strtod&quot;, &quot;Strtod&quot; , &quot;PERL_ABS&quot; , &quot;Perl_acos&quot;, &quot;Perl_asin&quot;, &quot;Perl_atan&quot;, &quot;Perl_atan2&quot;, &quot;Perl_ceil&quot;, &quot;Perl_cos&quot;, &quot;Perl_cosh&quot;, &quot;Perl_exp&quot;, &quot;Perl_floor&quot;, &quot;Perl_fmod&quot;, &quot;Perl_frexp&quot;, &quot;Perl_isfinite&quot;, &quot;Perl_isinf&quot;, &quot;Perl_isnan&quot;, &quot;Perl_ldexp&quot;, &quot;Perl_log&quot;, &quot;Perl_log10&quot;, &quot;Perl_modf&quot;, &quot;Perl_pow&quot;, &quot;Perl_sin&quot;, &quot;Perl_sinh&quot;, &quot;Perl_sqrt&quot;, &quot;Perl_tan&quot;, &quot;Perl_tanh&quot;    <p>, &quot;Perl_signbit&quot; , &quot;Perl_sin*&quot;, &quot;Perl_sinh*&quot;, &quot;Perl_sqrt*&quot;, &quot;Perl_tan*&quot;, &quot;Perl_tanh*&quot;, &quot;PL_hexdigit&quot; , &quot;READ_XDIGIT&quot; , &quot;scan_bin&quot; , &quot;scan_hex&quot; , &quot;scan_oct&quot; , &quot;Strtod*&quot;, &quot;Strtol&quot; , &quot;Strtoul&quot;</p> </dd> 
<dt>Optrees</dt> 
<dd>&quot;alloccopstash&quot; , &quot;BINOP&quot;, &quot;block_end&quot; , &quot;block_start&quot; , &quot;ck_entersub_args_list&quot; , &quot;ck_entersub_args_proto&quot; , &quot;ck_entersub_args_proto_or_list&quot; , &quot;cv_const_sv&quot; , &quot;cv_get_call_checker&quot; , &quot;cv_get_call_checker_flags&quot; , &quot;cv_set_call_checker&quot; , &quot;cv_set_call_checker_flags&quot; , &quot;finalize_optree&quot; , &quot;forbid_outofblock_ops&quot; , &quot;LINKLIST&quot; , &quot;LISTOP&quot;, &quot;LOGOP&quot;, &quot;LOOP&quot;, &quot;newANONATTRSUB&quot; , &quot;newANONHASH&quot; , &quot;newANONLIST&quot; , &quot;newANONSUB&quot; , &quot;newARGDEFELEMOP&quot; , &quot;newASSIGNOP&quot; , &quot;newATTRSUB&quot; , &quot;newAVREF&quot; , &quot;newBINOP&quot; , &quot;newCONDOP&quot; , &quot;newCONSTSUB&quot;, &quot;newCONSTSUB_flags&quot; , &quot;newCVREF&quot; , &quot;newDEFEROP&quot; , &quot;newDEFSVOP&quot; , &quot;newFOROP&quot; , &quot;newGIVENOP&quot; , &quot;newGVOP&quot; , &quot;newGVREF&quot; , &quot;newHVREF&quot; , &quot;newLISTOP&quot; , &quot;newLISTOPn&quot; , &quot;newLOGOP&quot; , &quot;newLOOPEX&quot; , &quot;newLOOPOP&quot; , &quot;newMETHOP&quot; , &quot;newMETHOP_named&quot; , &quot;newNULLLIST&quot; , &quot;newOP&quot; , &quot;newPADOP&quot; , &quot;newPMOP&quot; , &quot;newPVOP&quot; , &quot;newRANGE&quot; , &quot;newSLICEOP&quot; , &quot;newSTATEOP&quot; , &quot;newSUB&quot; , &quot;newSVOP&quot; , &quot;newSVREF&quot; , &quot;newTRYCATCHOP&quot; , &quot;newUNOP&quot; , &quot;newUNOP_AUX&quot; , &quot;newWHENOP&quot; , &quot;newWHILEOP&quot; , &quot;newXS&quot; , &quot;OA_BASEOP&quot;, &quot;OA_BINOP&quot;, &quot;OA_COP&quot;, &quot;OA_LISTOP&quot;, &quot;OA_LOGOP&quot;, &quot;OA_LOOP&quot;, &quot;OA_PADOP&quot;, &quot;OA_PMOP&quot;, &quot;OA_PVOP_OR_SVOP&quot;, &quot;OA_SVOP&quot;, &quot;OA_UNOP&quot;, &quot;OP&quot;, &quot;op_append_elem&quot; , &quot;op_append_list&quot; , &quot;OP_CLASS&quot; , &quot;op_contextualize&quot; , &quot;op_convert_list&quot; , &quot;OP_DESC&quot; , &quot;op_force_list&quot; , &quot;op_free&quot; , &quot;op_linklist&quot; , &quot;op_lvalue&quot; , &quot;OP_NAME&quot; , &quot;op_null&quot; , &quot;op_parent&quot; , &quot;op_prepend_elem&quot; , &quot;op_scope&quot; , &quot;op_sibling_splice&quot; , &quot;OP_TYPE_IS&quot; , &quot;OP_TYPE_IS_OR_WAS&quot; , &quot;op_wrap_finally&quot; , &quot;opcode&quot; , &quot;OpHAS_SIBLING&quot; , &quot;OpLASTSIB_set&quot; , &quot;OpMAYBESIB_set&quot; , &quot;OpMORESIB_set&quot; , &quot;OpSIBLING&quot; , &quot;optimize_optree&quot; , &quot;peep_t&quot;, &quot;Perl_cpeep_t&quot;, &quot;PL_opfreehook&quot; , &quot;PL_peepp&quot; , &quot;PL_rpeepp&quot; , &quot;PMOP&quot;, &quot;rv2cv_op_cv&quot; , &quot;UNOP&quot;, &quot;XOP&quot;</dd> 
<dt>Pack and Unpack</dt> 
<dd>&quot;packlist&quot; , &quot;unpackstring&quot;</dd> 
<dt>Pad Data Structures</dt> 
<dd>&quot;CvPADLIST&quot; , &quot;pad_add_name_pvs&quot; , &quot;pad_new&quot; , &quot;PadARRAY&quot; , &quot;PadlistARRAY&quot; , &quot;PadlistMAX&quot; , &quot;PadlistNAMES&quot; , &quot;PadlistNAMESARRAY&quot; , &quot;PadlistNAMESMAX&quot; , &quot;PadlistREFCNT&quot; , &quot;PadMAX&quot; , &quot;PadnameLEN&quot; , &quot;PadnamelistARRAY&quot; , &quot;PadnamelistMAX&quot; , &quot;PadnamelistREFCNT&quot; , &quot;PadnamelistREFCNT_dec&quot; , &quot;PadnamePV&quot; , &quot;PadnameREFCNT&quot; , &quot;PadnameREFCNT_dec&quot; , &quot;PadnameREFCNT_inc&quot; , &quot;PadnameSV&quot; , &quot;PadnameUTF8&quot; , &quot;PL_comppad&quot; , &quot;PL_comppad_name&quot; , &quot;PL_curpad&quot; , &quot;SVs_PADMY&quot;, &quot;SVs_PADTMP&quot;</dd> 
<dt>Password and Group access</dt> 
<dd>&quot;GRPASSWD&quot; , &quot;HAS_ENDGRENT&quot; , &quot;HAS_ENDGRENT_R&quot; , &quot;HAS_ENDPWENT&quot; , &quot;HAS_ENDPWENT_R&quot; , &quot;HAS_GETGRENT&quot; , &quot;HAS_GETGRENT_R&quot; , &quot;HAS_GETPWENT&quot; , &quot;HAS_GETPWENT_R&quot; , &quot;HAS_SETGRENT&quot; , &quot;HAS_SETGRENT_R&quot; , &quot;HAS_SETPWENT&quot; , &quot;HAS_SETPWENT_R&quot; , &quot;PWAGE&quot; , &quot;PWCHANGE&quot; , &quot;PWCLASS&quot; , &quot;PWCOMMENT&quot; , &quot;PWEXPIRE&quot; , &quot;PWGECOS&quot; , &quot;PWPASSWD&quot; , &quot;PWQUOTA&quot;</dd> 
<dt>Paths to system commands</dt> 
<dd>&quot;CSH&quot; , &quot;LOC_SED&quot; , &quot;SH_PATH&quot;</dd> 
<dt>Prototype information</dt> 
<dd>&quot;CRYPT_R_PROTO&quot; , &quot;CTERMID_R_PROTO&quot; , &quot;DRAND48_R_PROTO&quot; , &quot;ENDGRENT_R_PROTO&quot; , &quot;ENDHOSTENT_R_PROTO&quot; , &quot;ENDNETENT_R_PROTO&quot; , &quot;ENDPROTOENT_R_PROTO&quot; , &quot;ENDPWENT_R_PROTO&quot; , &quot;ENDSERVENT_R_PROTO&quot; , &quot;GDBM_NDBM_H_USES_PROTOTYPES&quot; , &quot;GDBMNDBM_H_USES_PROTOTYPES&quot; , &quot;GETGRENT_R_PROTO&quot; , &quot;GETGRGID_R_PROTO&quot; , &quot;GETGRNAM_R_PROTO&quot; , &quot;GETHOSTBYADDR_R_PROTO&quot; , &quot;GETHOSTBYNAME_R_PROTO&quot; , &quot;GETHOSTENT_R_PROTO&quot; , &quot;GETLOGIN_R_PROTO&quot; , &quot;GETNETBYADDR_R_PROTO&quot; , &quot;GETNETBYNAME_R_PROTO&quot; , &quot;GETNETENT_R_PROTO&quot; , &quot;GETPROTOBYNAME_R_PROTO&quot; , &quot;GETPROTOBYNUMBER_R_PROTO&quot; , &quot;GETPROTOENT_R_PROTO&quot; , &quot;GETPWENT_R_PROTO&quot; , &quot;GETPWNAM_R_PROTO&quot; , &quot;GETPWUID_R_PROTO&quot; , &quot;GETSERVBYNAME_R_PROTO&quot; , &quot;GETSERVBYPORT_R_PROTO&quot; , &quot;GETSERVENT_R_PROTO&quot; , &quot;GETSPNAM_R_PROTO&quot; , &quot;HAS_DBMINIT_PROTO&quot; , &quot;HAS_DRAND48_PROTO&quot; , &quot;HAS_FLOCK_PROTO&quot; , &quot;HAS_GETHOST_PROTOS&quot; , &quot;HAS_GETNET_PROTOS&quot; , &quot;HAS_GETPROTO_PROTOS&quot; , &quot;HAS_GETSERV_PROTOS&quot; , &quot;HAS_MODFL_PROTO&quot; , &quot;HAS_SBRK_PROTO&quot; , &quot;HAS_SETRESGID_PROTO&quot; , &quot;HAS_SETRESUID_PROTO&quot; , &quot;HAS_SHMAT_PROTOTYPE&quot; , &quot;HAS_SOCKATMARK_PROTO&quot; , &quot;HAS_SYSCALL_PROTO&quot; , &quot;HAS_TELLDIR_PROTO&quot; , &quot;NDBM_H_USES_PROTOTYPES&quot; , &quot;RANDOM_R_PROTO&quot; , &quot;READDIR_R_PROTO&quot; , &quot;SETGRENT_R_PROTO&quot; , &quot;SETHOSTENT_R_PROTO&quot; , &quot;SETLOCALE_R_PROTO&quot; , &quot;SETNETENT_R_PROTO&quot; , &quot;SETPROTOENT_R_PROTO&quot; , &quot;SETPWENT_R_PROTO&quot; , &quot;SETSERVENT_R_PROTO&quot; , &quot;SRANDOM_R_PROTO&quot; , &quot;SRAND48_R_PROTO&quot; , &quot;STRERROR_R_PROTO&quot; , &quot;TMPNAM_R_PROTO&quot; , &quot;TTYNAME_R_PROTO&quot;</dd> 
<dt>Reference-counted stack manipulation</dt> 
<dd>&quot;rpp_context&quot; , &quot;rpp_extend&quot; , &quot;rpp_invoke_xs&quot; , &quot;rpp_is_lone&quot; , &quot;rpp_pop_1_norc&quot; , &quot;rpp_popfree_to&quot; , &quot;rpp_popfree_to_NN&quot; , &quot;rpp_popfree_1&quot; , &quot;rpp_popfree_1_NN&quot; , &quot;rpp_popfree_2&quot; , &quot;rpp_popfree_2_NN&quot; , &quot;rpp_push_1&quot;, &quot;rpp_push_IMM&quot;, &quot;rpp_push_2&quot;, &quot;rpp_xpush_1&quot;, &quot;rpp_xpush_IMM&quot;, &quot;rpp_xpush_2&quot; <p>, &quot;rpp_push_1_norc&quot; , &quot;rpp_push_2*&quot;, &quot;rpp_replace_at&quot; , &quot;rpp_replace_at_NN&quot; , &quot;rpp_replace_at_norc&quot; , &quot;rpp_replace_at_norc_NN&quot; , &quot;rpp_replace_1_1&quot;, &quot;rpp_replace_1_1_NN&quot;, &quot;rpp_replace_1_IMM_NN&quot; , &quot;rpp_replace_2_1&quot;, &quot;rpp_replace_2_1_NN&quot;, &quot;rpp_replace_2_IMM_NN&quot; , &quot;rpp_stack_is_rc&quot; , &quot;rpp_try_AMAGIC_1&quot;, &quot;rpp_try_AMAGIC_2&quot; , &quot;rpp_xpush_IMM*&quot;, &quot;rpp_xpush_1*&quot;, &quot;rpp_xpush_2*&quot;, &quot;XSPP_wrapped&quot;</p> </dd> 
<dt>REGEXP Functions</dt> 
<dd>&quot;pregcomp&quot;, &quot;pregexec&quot;, &quot;re_compile&quot; , &quot;re_dup_guts&quot; , &quot;REGEX_LOCALE_CHARSET&quot;, &quot;REGEXP&quot;, &quot;regexp&quot; , &quot;regexp_engine&quot; , &quot;regexp_paren_pair&quot;, &quot;regmatch_info&quot; , &quot;REXEC_COPY_SKIP_POST&quot;, &quot;REXEC_COPY_SKIP_PRE&quot;, &quot;REXEC_COPY_STR&quot;, &quot;RX_BUFF_IDX_CARET_FULLMATCH&quot;, &quot;RX_BUFF_IDX_CARET_POSTMATCH&quot;, &quot;RX_BUFF_IDX_CARET_PREMATCH&quot;, &quot;RX_BUFF_IDX_FULLMATCH&quot;, &quot;RX_BUFF_IDX_POSTMATCH&quot;, &quot;RX_BUFF_IDX_PREMATCH&quot;, &quot;RX_MATCH_COPIED&quot;, &quot;RXapif_ALL&quot;, &quot;RXapif_CLEAR&quot;, &quot;RXapif_DELETE&quot;, &quot;RXapif_EXISTS&quot;, &quot;RXapif_FETCH&quot;, &quot;RXapif_FIRSTKEY&quot;, &quot;RXapif_NEXTKEY&quot;, &quot;RXapif_ONE&quot;, &quot;RXapif_REGNAME&quot;, &quot;RXapif_REGNAMES&quot;, &quot;RXapif_REGNAMES_COUNT&quot;, &quot;RXapif_SCALAR&quot;, &quot;RXapif_STORE&quot;, &quot;RXf_NO_INPLACE_SUBST&quot;, &quot;RXf_NULL&quot;, &quot;RXf_SKIPWHITE&quot;, &quot;RXf_SPLIT&quot;, &quot;RXf_START_ONLY&quot;, &quot;RXf_WHITE&quot;, &quot;RXf_PMf_EXTENDED&quot;, &quot;RXf_PMf_FOLD&quot;, &quot;RXf_PMf_KEEPCOPY&quot;, &quot;RXf_PMf_MULTILINE&quot;, &quot;RXf_PMf_SINGLELINE&quot;, &quot;RXf_SKIPWHITE*&quot;, &quot;RXf_SPLIT*&quot;, &quot;RXf_START_ONLY*&quot;, &quot;RXf_WHITE*&quot;, &quot;struct regexp&quot;, &quot;SV_SAVED_COPY&quot;, &quot;SvRX&quot; , &quot;SvRXOK&quot;</dd> 
<dt>Reports and Formats</dt> 
<dd>&quot;IoBOTTOM_GV&quot;, &quot;IoBOTTOM_NAME&quot;, &quot;IoFMT_GV&quot;, &quot;IoFMT_NAME&quot;, &quot;IoLINES&quot;, &quot;IoLINES_LEFT&quot;, &quot;IoPAGE&quot;, &quot;IoPAGE_LEN&quot;, &quot;IoTOP_GV&quot;, &quot;IoTOP_NAME&quot;</dd> 
<dt>Signals</dt> 
<dd>&quot;HAS_SIGINFO_SI_ADDR&quot; , &quot;HAS_SIGINFO_SI_BAND&quot; , &quot;HAS_SIGINFO_SI_ERRNO&quot; , &quot;HAS_SIGINFO_SI_PID&quot; , &quot;HAS_SIGINFO_SI_STATUS&quot; , &quot;HAS_SIGINFO_SI_UID&quot; , &quot;HAS_SIGINFO_SI_VALUE&quot; , &quot;PERL_SIGNALS_UNSAFE_FLAG&quot; , &quot;rsignal&quot; , &quot;rsignal_state&quot; , &quot;SIG_NAME&quot; , &quot;SIG_NUM&quot; , &quot;SIG_SIZE&quot; , &quot;Sigjmp_buf&quot; , &quot;Siglongjmp&quot; , &quot;Sigsetjmp&quot; , &quot;whichsig&quot;, &quot;whichsig_pv&quot;, &quot;whichsig_pvn&quot;, &quot;whichsig_sv&quot;</dd> 
<dt>Site configuration</dt> 
<dd>&quot;ARCHLIB&quot; , &quot;ARCHLIB_EXP&quot; , &quot;ARCHNAME&quot; , &quot;BIN&quot; , &quot;BIN_EXP&quot; , &quot;INSTALL_USR_BIN_PERL&quot; , &quot;MULTIARCH&quot; , &quot;PERL_INC_VERSION_LIST&quot; , &quot;PERL_OTHERLIBDIRS&quot; , &quot;PERL_RELOCATABLE_INC&quot; , &quot;PERL_TARGETARCH&quot; , &quot;PERL_USE_DEVEL&quot; , &quot;PERL_VENDORARCH&quot; , &quot;PERL_VENDORARCH_EXP&quot; , &quot;PERL_VENDORLIB_EXP&quot; , &quot;PERL_VENDORLIB_STEM&quot; , &quot;PRIVLIB&quot; , &quot;PRIVLIB_EXP&quot; , &quot;SITEARCH&quot; , &quot;SITEARCH_EXP&quot; , &quot;SITELIB&quot; , &quot;SITELIB_EXP&quot; , &quot;SITELIB_STEM&quot; , &quot;STARTPERL&quot; , &quot;USE_BSD_GETPGRP&quot; , &quot;USE_BSD_SETPGRP&quot; , &quot;USE_C_BACKTRACE&quot; , &quot;USE_CPLUSPLUS&quot; , &quot;USE_CROSS_COMPILE&quot; , &quot;USE_DTRACE&quot; , &quot;USE_DYNAMIC_LOADING&quot; , &quot;USE_FAST_STDIO&quot; , &quot;USE_ITHREADS&quot; , &quot;USE_KERN_PROC_PATHNAME&quot; , &quot;USE_LARGE_FILES&quot; , &quot;USE_LONG_DOUBLE&quot; , &quot;USE_MORE_BITS&quot; , &quot;USE_NSGETEXECUTABLEPATH&quot; , &quot;USE_PERLIO&quot; , &quot;USE_QUADMATH&quot; , &quot;USE_REENTRANT_API&quot; , &quot;USE_SEMCTL_SEMID_DS&quot; , &quot;USE_SEMCTL_SEMUN&quot; , &quot;USE_SITECUSTOMIZE&quot; , &quot;USE_SOCKS&quot; , &quot;USE_STAT_BLOCKS&quot; , &quot;USE_STDIO_BASE&quot; , &quot;USE_STDIO_PTR&quot; , &quot;USE_STRICT_BY_DEFAULT&quot; , &quot;USE_THREADS&quot; , &quot;USE_64_BIT_ALL&quot; , &quot;USE_64_BIT_INT&quot;</dd> 
<dt>Sockets configuration values</dt> 
<dd>&quot;HAS_SOCKADDR_IN6&quot; , &quot;HAS_SOCKADDR_SA_LEN&quot; , &quot;HAS_SOCKADDR_STORAGE&quot; , &quot;HAS_SOCKATMARK&quot; , &quot;HAS_SOCKET&quot; , &quot;HAS_SOCKETPAIR&quot; , &quot;HAS_SOCKS5_INIT&quot; , &quot;I_SOCKS&quot; , &quot;I_SYS_SOCKIO&quot;</dd> 
<dt>Source Filters</dt> 
<dd>&quot;apply_builtin_cv_attributes&quot; , &quot;filter_add&quot;, &quot;filter_del&quot; , &quot;filter_read&quot;, &quot;scan_vstring&quot; , &quot;start_subparse&quot;</dd> 
<dt>Stack Manipulation Macros</dt> 
<dd>&quot;dMARK&quot; , &quot;dORIGMARK&quot; , &quot;dSP&quot; , &quot;dTARGET&quot; , &quot;EXTEND&quot; , &quot;MARK&quot; , &quot;mPUSHi&quot; , &quot;mPUSHn&quot; , &quot;mPUSHp&quot; , &quot;mPUSHpvs&quot; , &quot;mPUSHs&quot; , &quot;mPUSHu&quot; , &quot;mXPUSHi&quot; , &quot;mXPUSHn&quot; , &quot;mXPUSHp&quot; , &quot;mXPUSHpvs&quot; , &quot;mXPUSHs&quot; , &quot;mXPUSHu&quot; , &quot;newXSproto&quot; , &quot;ORIGMARK&quot; , &quot;PL_markstack&quot;, &quot;PL_markstack_ptr&quot;, &quot;PL_savestack&quot;, &quot;PL_savestack_ix&quot;, &quot;PL_scopestack&quot;, &quot;PL_scopestack_ix&quot;, &quot;PL_scopestack_name&quot;, &quot;PL_stack_base&quot;, &quot;PL_stack_sp&quot;, &quot;PL_tmps_floor&quot;, &quot;PL_tmps_ix&quot;, &quot;PL_tmps_stack&quot;, &quot;POPi&quot; , &quot;POPl&quot; , &quot;POPn&quot; , &quot;POPp&quot;, &quot;POPpx&quot; , &quot;POPpbytex&quot; , &quot;POPpx*&quot;, &quot;POPs&quot; , &quot;POPu&quot; , &quot;POPul&quot; , &quot;PUSHi&quot; , &quot;PUSHMARK&quot; , &quot;PUSHmortal&quot; , &quot;PUSHn&quot; , &quot;PUSHp&quot; , &quot;PUSHpvs&quot; , &quot;PUSHs&quot; , &quot;PUSHu&quot; , &quot;PUTBACK&quot; , &quot;SAVEt_INT&quot;, &quot;SP&quot; , &quot;SPAGAIN&quot; , &quot;SSNEW&quot;, &quot;SSNEWa&quot;, &quot;SSNEWat&quot;, &quot;SSNEWt&quot; , &quot;SSPTR&quot;, &quot;SSPTRt&quot; , &quot;TARG&quot; , &quot;TOPs&quot;, &quot;XPUSHi&quot; , &quot;XPUSHmortal&quot; , &quot;XPUSHn&quot; , &quot;XPUSHp&quot; , &quot;XPUSHpvs&quot; , &quot;XPUSHs&quot; , &quot;XPUSHu&quot; , &quot;XS_APIVERSION_BOOTCHECK&quot; , &quot;XS_VERSION&quot; , &quot;XS_VERSION_BOOTCHECK&quot; , &quot;XSRETURN&quot; , &quot;XSRETURN_EMPTY&quot; , &quot;XSRETURN_IV&quot; , &quot;XSRETURN_NO&quot; , &quot;XSRETURN_NV&quot; , &quot;XSRETURN_PV&quot; , &quot;XSRETURN_UNDEF&quot; , &quot;XSRETURN_UV&quot; , &quot;XSRETURN_YES&quot; , &quot;XST_mIV&quot; , &quot;XST_mNO&quot; , &quot;XST_mNV&quot; , &quot;XST_mPV&quot; , &quot;XST_mUNDEF&quot; , &quot;XST_mUV&quot; , &quot;XST_mYES&quot;</dd> 
<dt>String Handling</dt> 
<dd>&quot;Copy&quot;, &quot;CopyD&quot; , &quot;delimcpy&quot; , &quot;do_join&quot; , &quot;do_sprintf&quot; , &quot;fbm_compile&quot; , &quot;fbm_instr&quot; , &quot;foldEQ&quot;, &quot;foldEQ_locale&quot; , &quot;ibcmp&quot;, &quot;ibcmp_locale&quot;, &quot;ibcmp_utf8&quot; , &quot;instr&quot; , &quot;memCHRs&quot; , &quot;memEQ&quot; , &quot;memEQs&quot; , &quot;memNE&quot; , &quot;memNEs&quot; , &quot;Move&quot;, &quot;MoveD&quot; , &quot;my_snprintf&quot; , &quot;my_sprintf&quot; , &quot;my_strlcat&quot; , &quot;my_strlcpy&quot; , &quot;my_strnlen&quot; , &quot;my_vsnprintf&quot; , &quot;NewCopy&quot; , &quot;ninstr&quot; , &quot;Nullch&quot; , &quot;PL_na&quot; , &quot;rninstr&quot; , &quot;savepv&quot;, &quot;savepvn&quot;, &quot;savepvs&quot;, &quot;savesvpv&quot;, &quot;savesharedpv&quot;, &quot;savesharedpvn&quot;, &quot;savesharedpvs&quot;, &quot;savesharedsvpv&quot; <p>, &quot;STR_WITH_LEN&quot; , &quot;strEQ&quot; , &quot;strGE&quot; , &quot;strGT&quot; , &quot;strLE&quot; , &quot;STRLEN&quot;, &quot;strLT&quot; , &quot;strNE&quot; , &quot;strnEQ&quot; , &quot;strnNE&quot; , &quot;Zero&quot;, &quot;ZeroD&quot;</p> </dd> 
<dt>SV Flags</dt> 
<dd>&quot;SVt_IV&quot;, &quot;SVt_NULL&quot;, &quot;SVt_NV&quot;, &quot;SVt_PV&quot; , &quot;SVt_PVAV&quot; , &quot;SVt_PVCV&quot; , &quot;SVt_PVFM&quot; , &quot;SVt_PVGV&quot; , &quot;SVt_PVHV&quot; , &quot;SVt_PVIO&quot; , &quot;SVt_PVIV&quot;, &quot;SVt_PVLV&quot;, &quot;SVt_PVMG&quot;, &quot;SVt_PVNV&quot; , &quot;SVt_PVOBJ&quot; , &quot;SVt_REGEXP&quot; , &quot;svtype&quot;</dd> 
<dt>SV Handling</dt> 
<dd>&quot;AV_FROM_REF&quot;, &quot;CV_FROM_REF&quot;, &quot;GV_FROM_REF&quot;, &quot;HV_FROM_REF&quot; , &quot;BOOL_INTERNALS_sv_isbool&quot; , &quot;BOOL_INTERNALS_sv_isbool_false&quot; , &quot;BOOL_INTERNALS_sv_isbool_true&quot; , &quot;boolSV&quot; , &quot;croak_xs_usage&quot; , &quot;CV_FROM_REF*&quot;, &quot;DEFSV&quot; , &quot;DEFSV_set&quot; , &quot;get_sv&quot; , &quot;GV_FROM_REF*&quot;, &quot;HV_FROM_REF*&quot;, &quot;isGV_with_GP&quot; , &quot;looks_like_number&quot; , &quot;MUTABLE_AV&quot;, &quot;MUTABLE_CV&quot;, &quot;MUTABLE_GV&quot;, &quot;MUTABLE_HV&quot;, &quot;MUTABLE_IO&quot;, &quot;MUTABLE_PTR&quot;, &quot;MUTABLE_SV&quot; <p>, &quot;newRV&quot;, &quot;newRV_inc&quot; , &quot;newRV_noinc&quot; , &quot;newSV&quot; , &quot;newSV_false&quot; , &quot;newSV_true&quot; , &quot;newSV_type&quot; , &quot;newSV_type_mortal&quot; , &quot;newSVbool&quot; , &quot;newSVhek&quot; , &quot;newSVhek_mortal&quot; , &quot;newSViv&quot; , &quot;newSVnv&quot; , &quot;newSVpadname&quot; , &quot;newSVpv&quot; , &quot;newSVpv_share&quot; , &quot;newSVpvf&quot; , &quot;newSVpvf_nocontext&quot; , &quot;newSVpvn&quot; , &quot;newSVpvn_flags&quot; , &quot;newSVpvn_share&quot; , &quot;newSVpvn_utf8&quot; , &quot;newSVpvs&quot; , &quot;newSVpvs_flags&quot; , &quot;newSVpvs_share&quot; , &quot;newSVpvz&quot; , &quot;newSVrv&quot; , &quot;newSVsv&quot;, &quot;newSVsv_flags&quot;, &quot;newSVsv_nomg&quot; , &quot;newSVuv&quot; , &quot;Nullsv&quot; , &quot;PL_sv_no&quot; , &quot;PL_sv_undef&quot; , &quot;PL_sv_yes&quot; , &quot;PL_sv_zero&quot; , &quot;SAVE_DEFSV&quot; , &quot;sortsv&quot; , &quot;sortsv_flags&quot; , &quot;SV&quot;, &quot;sv_backoff&quot; , &quot;sv_bless&quot; , &quot;sv_catpv&quot;, &quot;sv_catpv_flags&quot;, &quot;sv_catpv_mg&quot;, &quot;sv_catpv_nomg&quot;, &quot;sv_catpvn&quot;, &quot;sv_catpvn_flags&quot;, &quot;sv_catpvn_mg&quot;, &quot;sv_catpvn_nomg&quot;, &quot;sv_catpvn_nomg_maybeutf8&quot;, &quot;sv_catpvs&quot;, &quot;sv_catpvs_flags&quot;, &quot;sv_catpvs_mg&quot;, &quot;sv_catpvs_nomg&quot;</p>   <p>, &quot;sv_catpvf&quot;, &quot;sv_catpvf_nocontext&quot;, &quot;sv_catpvf_mg&quot;, &quot;sv_catpvf_mg_nocontext&quot;, &quot;sv_vcatpvf&quot;, &quot;sv_vcatpvf_mg&quot;, &quot;sv_vcatpvfn&quot;, &quot;sv_vcatpvfn_flags&quot;</p> <p>, &quot;sv_catpvn*&quot;, &quot;sv_catpvn_flags*&quot;, &quot;sv_catpvn_mg*&quot;, &quot;sv_catpvn_nomg*&quot;, &quot;sv_catpvn_nomg_maybeutf8*&quot;, &quot;sv_catpvs*&quot;, &quot;sv_catpvs_flags*&quot;, &quot;sv_catpvs_mg*&quot;, &quot;sv_catpvs_nomg*&quot;, &quot;sv_catsv&quot;, &quot;sv_catsv_flags&quot;, &quot;sv_catsv_mg&quot;, &quot;sv_catsv_nomg&quot; , &quot;SV_CHECK_THINKFIRST&quot; , &quot;SV_CHECK_THINKFIRST_COW_DROP&quot; , &quot;sv_chop&quot; , &quot;sv_clear&quot; , &quot;sv_cmp&quot;, &quot;sv_cmp_flags&quot; , &quot;sv_cmp_locale&quot;, &quot;sv_cmp_locale_flags&quot; , &quot;sv_collxfrm&quot;, &quot;sv_collxfrm_flags&quot; , &quot;sv_copypv&quot;, &quot;sv_copypv_flags&quot;, &quot;sv_copypv_nomg&quot; , &quot;sv_dec&quot;, &quot;sv_dec_nomg&quot; , &quot;sv_derived_from&quot;, &quot;sv_derived_from_hv&quot;, &quot;sv_derived_from_pv&quot;, &quot;sv_derived_from_pvn&quot;, &quot;sv_derived_from_sv&quot;</p> <p>, &quot;sv_does&quot; , &quot;sv_does_pv&quot; , &quot;sv_does_pvn&quot; , &quot;sv_does_sv&quot; , &quot;sv_eq&quot;, &quot;sv_eq_flags&quot; , &quot;sv_force_normal&quot;, &quot;sv_force_normal_flags&quot; , if the PV is a shared string, if we're a ref, if we're a glob, if we're a copy-on-write scalar, if this is a vstring, in &quot;sv_force_normal_flags&quot; if &quot;SV_COW_DROP_PV&quot; is set in &quot;flags&quot;, &quot;sv_free&quot; , &quot;sv_get_backrefs&quot; , &quot;sv_gets&quot; , &quot;sv_inc&quot;, &quot;sv_inc_nomg&quot; , &quot;sv_insert&quot;, &quot;sv_insert_flags&quot; , &quot;sv_isa&quot; , &quot;sv_isa_sv&quot; , &quot;sv_isobject&quot; , &quot;sv_len&quot; , &quot;sv_len_utf8&quot;, &quot;sv_len_utf8_nomg&quot; , &quot;sv_magic&quot; , &quot;sv_magicext&quot; , &quot;sv_mortalcopy&quot;, &quot;sv_mortalcopy_flags&quot; , &quot;sv_newmortal&quot; , &quot;sv_nolocking&quot; , &quot;sv_nounlocking&quot; , &quot;sv_numeq&quot;, &quot;sv_numeq_flags&quot; , &quot;sv_pos_b2u&quot;, &quot;sv_pos_b2u_flags&quot; , &quot;sv_pos_u2b&quot;, &quot;sv_pos_u2b_flags&quot; , &quot;sv_pvn_force_flags&quot; , &quot;sv_ref&quot; , &quot;sv_reftype&quot; , &quot;sv_replace&quot; , &quot;sv_report_used&quot; , &quot;sv_reset&quot; , &quot;sv_rvunweaken&quot; , &quot;sv_rvweaken&quot; , &quot;sv_set_bool&quot; , &quot;sv_set_false&quot; , &quot;sv_set_true&quot; , &quot;sv_set_undef&quot; , &quot;sv_setbool&quot;, &quot;sv_setbool_mg&quot; , &quot;sv_setiv&quot;, &quot;sv_setiv_mg&quot; , &quot;sv_setnv&quot;, &quot;sv_setnv_mg&quot; , &quot;sv_setpv&quot;, &quot;sv_setpv_mg&quot;, &quot;sv_setpvn&quot;, &quot;sv_setpvn_fresh&quot;, &quot;sv_setpvn_mg&quot;, &quot;sv_setpvs&quot;, &quot;sv_setpvs_mg&quot;</p> <p>, &quot;sv_setpv_bufsize&quot; , &quot;sv_setpv_mg*&quot;, &quot;sv_setpvf&quot;, &quot;sv_setpvf_mg&quot;, &quot;sv_setpvf_mg_nocontext&quot;, &quot;sv_setpvf_nocontext&quot; , &quot;sv_setpvn*&quot;, &quot;sv_setpvn_fresh*&quot;, &quot;sv_setpvn_mg*&quot;, &quot;sv_setpvs*&quot;, &quot;sv_setpvs_mg*&quot;, &quot;sv_setref_iv&quot; , &quot;sv_setref_nv&quot; , &quot;sv_setref_pv&quot; , &quot;sv_setref_pvn&quot; , &quot;sv_setref_pvs&quot; , &quot;sv_setref_uv&quot; , &quot;sv_setrv_inc&quot;, &quot;sv_setrv_inc_mg&quot; , &quot;sv_setrv_noinc&quot;, &quot;sv_setrv_noinc_mg&quot; , &quot;sv_setsv&quot;, &quot;sv_setsv_flags&quot;, &quot;sv_setsv_mg&quot;, &quot;sv_setsv_nomg&quot; , &quot;sv_setuv&quot;, &quot;sv_setuv_mg&quot; , &quot;sv_streq&quot;, &quot;sv_streq_flags&quot; , &quot;sv_unmagic&quot; , &quot;sv_unmagicext&quot; , &quot;sv_unref&quot;, &quot;sv_unref_flags&quot; , &quot;sv_upgrade&quot; , &quot;sv_usepvn&quot;, &quot;sv_usepvn_flags&quot;, &quot;sv_usepvn_mg&quot; , &quot;sv_utf8_decode&quot; , &quot;sv_utf8_downgrade&quot;, &quot;sv_utf8_downgrade_flags&quot;, &quot;sv_utf8_downgrade_nomg&quot; , &quot;sv_utf8_encode&quot; , &quot;sv_utf8_upgrade&quot;, &quot;sv_utf8_upgrade_flags&quot;, &quot;sv_utf8_upgrade_flags_grow&quot;, &quot;sv_utf8_upgrade_nomg&quot;</p> <p>, &quot;sv_vcatpvf*&quot;, &quot;sv_vcatpvf_mg*&quot;, &quot;sv_vcatpvfn*&quot;, &quot;sv_vcatpvfn_flags*&quot;, &quot;sv_vsetpvf&quot;, &quot;sv_vsetpvf_mg&quot; , &quot;sv_vsetpvfn&quot; , &quot;sv_2cv&quot; , &quot;sv_2io&quot; , &quot;sv_2iv_flags&quot; , &quot;sv_2mortal&quot; , &quot;sv_2nv_flags&quot; , &quot;sv_2pv&quot;, &quot;sv_2pv_flags&quot; , &quot;sv_2pvbyte&quot;, &quot;sv_2pvbyte_flags&quot; , &quot;sv_2pvutf8&quot;, &quot;sv_2pvutf8_flags&quot; , &quot;sv_2uv_flags&quot; , &quot;SvAMAGIC&quot; , &quot;SvAMAGIC_off&quot; , &quot;SvAMAGIC_on&quot; , &quot;SvBoolFlagsOK&quot; , &quot;SvCUR&quot; , &quot;SvCUR_set&quot; , &quot;SvEND&quot; , &quot;SvGAMAGIC&quot; , &quot;SvGETMAGIC&quot; , &quot;SvGROW&quot; , &quot;SvIandPOK&quot; , &quot;SvIandPOK_off&quot; , &quot;SvIandPOK_on&quot; , &quot;SvIOK&quot; , &quot;SvIOK_notUV&quot; , &quot;SvIOK_off&quot; , &quot;SvIOK_on&quot; , &quot;SvIOK_only&quot; , &quot;SvIOK_only_UV&quot; , &quot;SvIOK_UV&quot; , &quot;SvIOKp&quot; , &quot;SvIsBOOL&quot; , &quot;SvIsCOW&quot; , &quot;SvIsCOW_shared_hash&quot; , &quot;SvIV&quot;, &quot;SvIV_nomg&quot;, &quot;SvIVx&quot; , &quot;SvIV_set&quot; , &quot;SvIVX&quot; , &quot;SvIVx*&quot;, &quot;SvLEN&quot; , &quot;SvLEN_set&quot; , &quot;SvLOCK&quot; , &quot;SvMAGIC_set&quot; , &quot;SvNIOK&quot; , &quot;SvNIOK_off&quot; , &quot;SvNIOKp&quot; , &quot;SvNOK&quot; , &quot;SvNOK_off&quot; , &quot;SvNOK_on&quot; , &quot;SvNOK_only&quot; , &quot;SvNOKp&quot; , &quot;SvNV&quot;, &quot;SvNV_nomg&quot;, &quot;SvNVx&quot; , &quot;SvNV_set&quot; , &quot;SvNVX&quot; , &quot;SvNVx*&quot;, &quot;SvOK&quot; , &quot;SvOOK&quot; , &quot;SvOOK_off&quot; , &quot;SvOOK_offset&quot; , &quot;SvPOK&quot; , &quot;SvPOK_off&quot; , &quot;SvPOK_on&quot; , &quot;SvPOK_only&quot; , &quot;SvPOK_only_UTF8&quot; , &quot;SvPOKp&quot; , &quot;SvPV&quot;, &quot;SvPV_const&quot;, &quot;SvPV_flags&quot;, &quot;SvPV_flags_const&quot;, &quot;SvPV_flags_mutable&quot;, &quot;SvPV_mutable&quot;, &quot;SvPV_nolen&quot;, &quot;SvPV_nolen_const&quot;, &quot;SvPV_nomg&quot;, &quot;SvPV_nomg_const&quot;, &quot;SvPV_nomg_const_nolen&quot;, &quot;SvPV_nomg_nolen&quot;, &quot;SvPVbyte&quot;, &quot;SvPVbyte_nolen&quot;, &quot;SvPVbyte_nomg&quot;, &quot;SvPVbyte_or_null&quot;, &quot;SvPVbyte_or_null_nomg&quot;, &quot;SvPVbytex&quot;, &quot;SvPVbytex_nolen&quot;, &quot;SvPVutf8&quot;, &quot;SvPVutf8_nolen&quot;, &quot;SvPVutf8_nomg&quot;, &quot;SvPVutf8_or_null&quot;, &quot;SvPVutf8_or_null_nomg&quot;, &quot;SvPVutf8x&quot;, &quot;SvPVx&quot;, &quot;SvPVx_const&quot;, &quot;SvPVx_nolen&quot;, &quot;SvPVx_nolen_const&quot;</p>       <p>, &quot;SvPV_force&quot;, &quot;SvPV_force_flags&quot;, &quot;SvPV_force_flags_mutable&quot;, &quot;SvPV_force_flags_nolen&quot;, &quot;SvPV_force_mutable&quot;, &quot;SvPV_force_nolen&quot;, &quot;SvPV_force_nomg&quot;, &quot;SvPV_force_nomg_nolen&quot;, &quot;SvPVbyte_force&quot;, &quot;SvPVbytex_force&quot;, &quot;SvPVutf8_force&quot;, &quot;SvPVutf8x_force&quot;, &quot;SvPVx_force&quot;</p>   <p>, &quot;SvPV_free&quot; , &quot;SvPV_mutable*&quot;, &quot;SvPV_nolen*&quot;, &quot;SvPV_nolen_const*&quot;, &quot;SvPV_nomg*&quot;, &quot;SvPV_nomg_const*&quot;, &quot;SvPV_nomg_const_nolen*&quot;, &quot;SvPV_nomg_nolen*&quot;, &quot;SvPV_renew&quot; , &quot;SvPV_set&quot; , &quot;SvPV_shrink_to_cur&quot; , &quot;SvPVbyte*&quot;, &quot;SvPVbyte_force*&quot;, &quot;SvPVbyte_nolen*&quot;, &quot;SvPVbyte_nomg*&quot;, &quot;SvPVbyte_or_null*&quot;, &quot;SvPVbyte_or_null_nomg*&quot;, &quot;SvPVbytex*&quot;, &quot;SvPVbytex_force*&quot;, &quot;SvPVbytex_nolen*&quot;, &quot;SvPVCLEAR&quot; , &quot;SvPVCLEAR_FRESH&quot; , &quot;SvPVutf8*&quot;, &quot;SvPVutf8_force*&quot;, &quot;SvPVutf8_nolen*&quot;, &quot;SvPVutf8_nomg*&quot;, &quot;SvPVutf8_or_null*&quot;, &quot;SvPVutf8_or_null_nomg*&quot;, &quot;SvPVutf8x*&quot;, &quot;SvPVutf8x_force*&quot;, &quot;SvPVX&quot;, &quot;SvPVX_const&quot;, &quot;SvPVX_mutable&quot;, &quot;SvPVXx&quot; , &quot;SvPVx*&quot;, &quot;SvPVx_const*&quot;, &quot;SvPVx_force*&quot;, &quot;SvPVx_nolen*&quot;, &quot;SvPVx_nolen_const*&quot;, &quot;SvPVXtrue&quot; , &quot;SvPVXx*&quot;, &quot;SvREADONLY&quot; , &quot;SvREADONLY_off&quot; , &quot;SvREADONLY_on&quot; , &quot;SvREFCNT&quot; , &quot;SvREFCNT_dec&quot;, &quot;SvREFCNT_dec_set_NULL&quot;, &quot;SvREFCNT_dec_ret_NULL&quot;, &quot;SvREFCNT_dec_NN&quot;</p> <p>, &quot;SvREFCNT_inc&quot;, &quot;SvREFCNT_inc_NN&quot;, &quot;SvREFCNT_inc_simple&quot;, &quot;SvREFCNT_inc_simple_NN&quot;, &quot;SvREFCNT_inc_simple_void&quot;, &quot;SvREFCNT_inc_simple_void_NN&quot;, &quot;SvREFCNT_inc_void&quot;, &quot;SvREFCNT_inc_void_NN&quot;</p>  <p>, &quot;SvROK&quot; , &quot;SvROK_off&quot; , &quot;SvROK_on&quot; , &quot;SvRV&quot; , &quot;SvRV_set&quot; , &quot;SvSETMAGIC&quot; , &quot;SvSetMagicSV&quot;, &quot;SvSetMagicSV_nosteal&quot;, &quot;SvSetSV&quot;, &quot;SvSetSV_nosteal&quot; , &quot;SvSHARE&quot; , &quot;SvSHARED_HASH&quot; , &quot;SvSTASH&quot; , &quot;SvSTASH_set&quot; , &quot;SvTRUE&quot;, &quot;SvTRUE_NN&quot;, &quot;SvTRUE_nomg&quot;, &quot;SvTRUE_nomg_NN&quot;, &quot;SvTRUEx&quot; , &quot;SvTYPE&quot; , &quot;SvUNLOCK&quot; , &quot;SvUOK&quot; , &quot;SvUPGRADE&quot; , &quot;SvUTF8&quot; , &quot;SvUTF8_off&quot; , &quot;SvUTF8_on&quot; , &quot;SvUV&quot;, &quot;SvUV_nomg&quot;, &quot;SvUVx&quot; , &quot;SvUV_set&quot; , &quot;SvUVX&quot; , &quot;SvUVx*&quot;, &quot;SvUVXx&quot; , &quot;SvVOK&quot; , &quot;SvVSTRING_mg&quot; , &quot;uiv_2buf&quot; , &quot;vnewSVpvf&quot;</p> </dd> 
<dt>Tainting</dt> 
<dd>&quot;SvTAINT&quot; , &quot;SvTAINTED&quot; , &quot;SvTAINTED_off&quot; , &quot;SvTAINTED_on&quot;</dd> 
<dt>Time</dt> 
<dd>&quot;ASCTIME_R_PROTO&quot; , &quot;CTIME_R_PROTO&quot; , &quot;GMTIME_MAX&quot; , &quot;GMTIME_MIN&quot; , &quot;GMTIME_R_PROTO&quot; , &quot;HAS_ASCTIME_R&quot; , &quot;HAS_ASCTIME64&quot; , &quot;HAS_CTIME_R&quot; , &quot;HAS_CTIME64&quot; , &quot;HAS_DIFFTIME&quot; , &quot;HAS_DIFFTIME64&quot; , &quot;HAS_FUTIMES&quot; , &quot;HAS_GETITIMER&quot; , &quot;HAS_GETTIMEOFDAY&quot; , &quot;HAS_GMTIME_R&quot; , &quot;HAS_GMTIME64&quot; , &quot;HAS_LOCALTIME_R&quot; , &quot;HAS_LOCALTIME64&quot; , &quot;HAS_MKTIME&quot; , &quot;HAS_MKTIME64&quot; , &quot;HAS_NANOSLEEP&quot; , &quot;HAS_SETITIMER&quot; , &quot;HAS_STRFTIME&quot; , &quot;HAS_TIME&quot; , &quot;HAS_TIMEGM&quot; , &quot;HAS_TIMES&quot; , &quot;HAS_TM_TM_GMTOFF&quot; , &quot;HAS_TM_TM_ZONE&quot; , &quot;HAS_TZNAME&quot; , &quot;HAS_USLEEP&quot; , &quot;HAS_USLEEP_PROTO&quot; , &quot;I_TIME&quot; , &quot;I_UTIME&quot; , &quot;L_R_TZSET&quot; , &quot;LOCALTIME_MAX&quot; , &quot;LOCALTIME_MIN&quot; , &quot;LOCALTIME_R_NEEDS_TZSET&quot; , &quot;LOCALTIME_R_PROTO&quot; , &quot;mini_mktime&quot; , &quot;sv_strftime_ints&quot;, &quot;sv_strftime_tm&quot;, &quot;my_strftime&quot; , &quot;is_dist&quot; is 0, &quot;is_dist&quot; is &gt;0, &quot;is_dist&quot; is &lt;0</dd> 
<dt>Typedef names</dt> 
<dd>&quot;DB_Hash_t&quot; , &quot;DB_Prefix_t&quot; , &quot;Direntry_t&quot; , &quot;Fpos_t&quot; , &quot;Free_t&quot; , &quot;Gid_t&quot; , &quot;Gid_t_f&quot; , &quot;Gid_t_sign&quot; , &quot;Gid_t_size&quot; , &quot;Groups_t&quot; , &quot;Malloc_t&quot; , &quot;Mmap_t&quot; , &quot;Mode_t&quot; , &quot;Netdb_hlen_t&quot; , &quot;Netdb_host_t&quot; , &quot;Netdb_name_t&quot; , &quot;Netdb_net_t&quot; , &quot;Off_t&quot; , &quot;Off_t_size&quot; , &quot;Pid_t&quot; , &quot;Rand_seed_t&quot; , &quot;Select_fd_set_t&quot; , &quot;Shmat_t&quot; , &quot;Signal_t&quot; , &quot;Size_t&quot; , &quot;Size_t_size&quot; , &quot;Sock_size_t&quot; , &quot;SSize_t&quot; , &quot;Time_t&quot; , &quot;Uid_t&quot; , &quot;Uid_t_f&quot; , &quot;Uid_t_sign&quot; , &quot;Uid_t_size&quot;</dd> 
<dt>Unicode Support</dt> 
<dd>&quot;BOM_UTF8&quot; , &quot;bytes_cmp_utf8&quot; , &quot;bytes_from_utf8*&quot;, &quot;bytes_to_utf8&quot;, &quot;bytes_to_utf8_free_me&quot;, &quot;bytes_to_utf8_temp_pv&quot; , &quot;c9strict_utf8_to_uv*&quot;, &quot;DO_UTF8&quot; , &quot;extended_utf8_to_uv*&quot;, &quot;foldEQ_utf8&quot; , &quot;is_ascii_string*&quot;, &quot;is_c9strict_utf8_string*&quot;, &quot;is_c9strict_utf8_string_loc*&quot;, &quot;is_c9strict_utf8_string_loclen*&quot;, &quot;is_invariant_string*&quot;, &quot;is_strict_utf8_string*&quot;, &quot;is_strict_utf8_string_loc*&quot;, &quot;is_strict_utf8_string_loclen*&quot;, &quot;is_utf8_char_buf*&quot;, &quot;is_utf8_fixed_width_buf_flags&quot;, &quot;is_utf8_fixed_width_buf_loc_flags&quot;, &quot;is_utf8_fixed_width_buf_loclen_flags&quot; <p>, &quot;is_utf8_invariant_string&quot;, &quot;is_utf8_invariant_string_loc&quot;, &quot;is_ascii_string&quot;, &quot;is_invariant_string&quot;</p> <p>, &quot;is_utf8_string&quot;, &quot;is_utf8_string_loc&quot;, &quot;is_utf8_string_loclen&quot;, &quot;is_strict_utf8_string&quot;, &quot;is_strict_utf8_string_loc&quot;, &quot;is_strict_utf8_string_loclen&quot;, &quot;is_c9strict_utf8_string&quot;, &quot;is_c9strict_utf8_string_loc&quot;, &quot;is_c9strict_utf8_string_loclen&quot;, &quot;is_utf8_string_flags&quot;, &quot;is_utf8_string_loc_flags&quot;, &quot;is_utf8_string_loclen_flags&quot;</p>     <p>, &quot;is_utf8_valid_partial_char&quot;, &quot;is_utf8_valid_partial_char_flags&quot; , &quot;isUTF8_CHAR&quot;, &quot;isSTRICT_UTF8_CHAR&quot;, &quot;isC9_STRICT_UTF8_CHAR&quot;, &quot;isUTF8_CHAR_flags&quot;, &quot;is_utf8_char_buf&quot;</p> <p>, &quot;LATIN1_TO_NATIVE&quot; , &quot;NATIVE_TO_LATIN1&quot; , &quot;NATIVE_TO_UNI&quot; , &quot;pv_uni_display&quot; , &quot;UNI_DISPLAY_ISPRINT&quot;, &quot;UNI_DISPLAY_BACKSLASH&quot;, &quot;UNI_DISPLAY_BACKSPACE&quot;, &quot;UNI_DISPLAY_REGEX&quot;, &quot;UNI_DISPLAY_QQ&quot;, &quot;REPLACEMENT_CHARACTER_UTF8&quot; , &quot;strict_utf8_to_uv*&quot;, &quot;sv_cat_decode&quot; , &quot;sv_recode_to_utf8&quot; , &quot;sv_uni_display&quot; , &quot;UNI_TO_NATIVE&quot; , &quot;UNICODE_IS_NONCHAR&quot; , &quot;UNICODE_IS_REPLACEMENT&quot; , &quot;UNICODE_IS_SUPER&quot; , &quot;UNICODE_IS_SURROGATE&quot; , &quot;UNICODE_REPLACEMENT&quot; , &quot;UTF8_CHK_SKIP*&quot;, &quot;utf8_distance&quot; , &quot;utf8_hop&quot; , &quot;utf8_hop_back&quot;, &quot;utf8_hop_back_overshoot&quot; , &quot;utf8_hop_forward&quot;, &quot;utf8_hop_forward_overshoot&quot; , &quot;utf8_hop_safe&quot;, &quot;utf8_hop_overshoot&quot; , &quot;UTF8_IS_INVARIANT&quot; , &quot;UTF8_IS_NONCHAR&quot; , &quot;UTF8_IS_REPLACEMENT&quot; , &quot;UTF8_IS_SUPER&quot; , &quot;UTF8_IS_SURROGATE&quot; , &quot;utf8_length&quot; , &quot;UTF8_MAXBYTES&quot; , &quot;UTF8_MAXBYTES_CASE&quot; , &quot;UTF8_SAFE_SKIP*&quot;, &quot;UTF8_SKIP*&quot;, &quot;utf8_to_bytes_overwrite&quot;, &quot;utf8_to_bytes_new_pv&quot;, &quot;utf8_to_bytes_temp_pv&quot;, &quot;utf8_to_bytes&quot;, &quot;bytes_from_utf8&quot;</p> <p>, &quot;utf8_to_bytes_overwrite&quot;, &quot;utf8_to_bytes_new_pv&quot;, &quot;utf8_to_bytes_temp_pv&quot;, The input turned out to already be in bytes form, The input was successfully converted, For &quot;utf8_to_bytes_overwrite&quot;, For &quot;utf8_to_bytes_new_pv&quot; and &quot;utf8_to_bytes_temp_pv&quot;, &quot;utf8_to_bytes&quot;, If the conversion was a noop, If the conversion was successful, If the conversion failed, &quot;bytes_from_utf8&quot;, &quot;utf8_to_uv&quot;, &quot;extended_utf8_to_uv&quot;, &quot;strict_utf8_to_uv&quot;, &quot;c9strict_utf8_to_uv&quot;, &quot;utf8_to_uv_or_die&quot;, &quot;utf8_to_uvchr_buf&quot;, &quot;utf8_to_uvchr&quot;</p> <p>, &quot;utf8_to_uv&quot; forms, &quot;strict_utf8_to_uv&quot;, &quot;c9strict_utf8_to_uv&quot;, &quot;utf8_to_uv&quot;, &quot;utf8_to_uv_or die&quot;, &quot;utf8_to_uvchr&quot; forms, If 'utf8' warnings are disabled, If 'utf8' warnings are enabled, &quot;utf8_to_uv_errors*&quot;, &quot;utf8_to_uv_flags&quot;, &quot;utf8n_to_uvchr&quot; , &quot;UTF8_CHECK_ONLY&quot;, &quot;UTF8_FORCE_WARN_IF_MALFORMED&quot;, &quot;UTF8_DISALLOW_SURROGATE&quot;, &quot;UTF8_WARN_SURROGATE&quot;, &quot;UTF8_DISALLOW_NONCHAR&quot;, &quot;UTF8_WARN_NONCHAR&quot;, &quot;UTF8_DISALLOW_SUPER&quot;, &quot;UTF8_WARN_SUPER&quot;, &quot;UTF8_DISALLOW_ILLEGAL_INTERCHANGE&quot;, &quot;UTF8_WARN_ILLEGAL_INTERCHANGE&quot;, &quot;UTF8_DISALLOW_ILLEGAL_C9_INTERCHANGE&quot;, &quot;UTF8_WARN_ILLEGAL_C9_INTERCHANGE&quot;, &quot;UTF8_DISALLOW_PERL_EXTENDED&quot;, &quot;UTF8_WARN_PERL_EXTENDED&quot;, &quot;UTF8_ALLOW_ANY&quot; and kin, &quot;UTF8_DIE_IF_MALFORMED&quot;, &quot;utf8_to_uv_msgs&quot;, &quot;utf8n_to_uvchr_msgs&quot;, &quot;utf8_to_uv_errors&quot;, &quot;utf8n_to_uvchr_error&quot;</p> <p>, &quot;UTF8_GOT_CONTINUATION&quot;, &quot;UTF8_GOT_EMPTY&quot;, &quot;UTF8_GOT_LONG&quot;, &quot;UTF8_GOT_NONCHAR&quot;, &quot;UTF8_GOT_NON_CONTINUATION&quot;, &quot;UTF8_GOT_OVERFLOW&quot;, &quot;UTF8_GOT_PERL_EXTENDED&quot;, &quot;UTF8_GOT_SHORT&quot;, &quot;UTF8_GOT_SUPER&quot;, &quot;UTF8_GOT_SURROGATE&quot;, &quot;text&quot;, &quot;warn_categories&quot;, &quot;flag&quot;, &quot;utf8_to_uv_or_die*&quot;, &quot;utf8_to_uvchr*&quot;, &quot;utf8_to_uvchr_buf*&quot;, &quot;utf8n_to_uvchr*&quot;, &quot;utf8ness_t&quot; , &quot;UTF8NESS_YES&quot;, &quot;UTF8NESS_NO&quot;, &quot;UTF8NESS_IMMATERIAL&quot;, &quot;UTF8NESS_UNKNOWN&quot;, &quot;0 &lt;= <i>enum value</i> &lt;= UTF8NESS_IMMATERIAL&quot;, &quot;UTF8NESS_IMMATERIAL &lt;= &lt;<i>enum value</i>&quot;, &quot;UTF8SKIP&quot;, &quot;UTF8_SKIP&quot;, &quot;UTF8_CHK_SKIP&quot;, &quot;UTF8_SAFE_SKIP&quot; , &quot;&quot;UTF8_SAFE_SKIP&quot; in perlapi&quot; if you know the maximum ending pointer in the buffer pointed to by &quot;s&quot;, &quot;&quot;UTF8_CHK_SKIP&quot; in perlapi&quot; if you don't know the maximum ending pointer, &quot;uv_to_utf8&quot;, &quot;uv_to_utf8_flags&quot;, &quot;uvchr_to_utf8&quot;, &quot;uvchr_to_utf8_flags&quot; , &quot;uv_to_utf8_msgs&quot;, &quot;uvchr_to_utf8_flags_msgs&quot; , &quot;text&quot;, &quot;warn_categories&quot;, &quot;flag_bit&quot;, &quot;UNICODE_GOT_SURROGATE&quot;, &quot;UNICODE_GOT_NONCHAR&quot;, &quot;UNICODE_GOT_SUPER&quot;, &quot;UNICODE_GOT_PERL_EXTENDED&quot;, &quot;UVCHR_IS_INVARIANT&quot; , &quot;UVCHR_SKIP&quot; , &quot;uvchr_to_utf8*&quot;, &quot;uvchr_to_utf8_flags*&quot;, &quot;uvchr_to_utf8_flags_msgs*&quot;</p> </dd> 
<dt>Utility Functions</dt> 
<dd>&quot;C_ARRAY_END&quot; , &quot;C_ARRAY_LENGTH&quot; , &quot;getcwd_sv&quot; , &quot;IN_PERL_COMPILETIME&quot; , &quot;IN_PERL_RUNTIME&quot; , &quot;IS_SAFE_SYSCALL&quot; , &quot;is_safe_syscall&quot; , &quot;my_setenv&quot; , &quot;newPADxVOP&quot; , &quot;phase_name&quot; , &quot;PoisonFree&quot;, &quot;Poison&quot; , &quot;PoisonNew&quot; , &quot;PoisonWith&quot; , &quot;StructCopy&quot; , &quot;sv_destroyable&quot; , &quot;sv_nosharing&quot;</dd> 
<dt>Versioning</dt> 
<dd>&quot;new_version&quot; , &quot;PERL_REVISION&quot; , &quot;PERL_SUBVERSION&quot; , &quot;PERL_VERSION&quot; , &quot;PERL_VERSION_EQ&quot;, &quot;PERL_VERSION_GE&quot;, &quot;PERL_VERSION_GT&quot;, &quot;PERL_VERSION_LE&quot;, &quot;PERL_VERSION_LT&quot;, &quot;PERL_VERSION_NE&quot; <p>, &quot;prescan_version&quot; , &quot;scan_version&quot; , &quot;upg_version&quot; , &quot;vcmp&quot; , &quot;vnormal&quot; , &quot;vnumify&quot; , &quot;vstringify&quot; , &quot;vverify&quot; , The SV is an HV or a reference to an HV, The hash contains a &quot;version&quot; key, The &quot;version&quot; key has a reference to an AV as its value</p> </dd> 
<dt>Warning and Dieing</dt> 
<dd>&quot;ck_warner&quot;, &quot;ck_warner_d&quot; , &quot;ckWARN&quot;, &quot;ckWARN2&quot;, &quot;ckWARN3&quot;, &quot;ckWARN4&quot; , &quot;ckWARN_d&quot;, &quot;ckWARN2_d&quot;, &quot;ckWARN3_d&quot;, &quot;ckWARN4_d&quot; , &quot;ckWARN2*&quot;, &quot;ckWARN3*&quot;, &quot;ckWARN4*&quot;, &quot;CLEAR_ERRSV&quot; , &quot;croak&quot;, &quot;croak_nocontext&quot; , &quot;croak_no_modify&quot; , &quot;croak_nocontext*&quot;, &quot;croak_sv&quot; , &quot;die&quot;, &quot;die_nocontext&quot; , &quot;die_sv&quot; , &quot;ERRSV&quot; , &quot;fatal_warner&quot; , &quot;packWARN&quot;, &quot;packWARN2&quot;, &quot;packWARN3&quot;, &quot;packWARN4&quot; , &quot;SANE_ERRSV&quot; , &quot;sv_regex_global_pos_clear&quot; , &quot;sv_regex_global_pos_get&quot; , &quot;sv_regex_global_pos_set&quot; , &quot;sv_vstring_get&quot; , &quot;vcroak&quot; , &quot;vfatal_warner&quot; , &quot;vwarn&quot; , &quot;vwarner&quot; , &quot;warn&quot;, &quot;warn_nocontext&quot; , &quot;warn_sv&quot; , &quot;warner&quot;, &quot;warner_nocontext&quot;</dd> 
<dt>XS</dt> 
<dd>&quot;aMY_CXT&quot;, &quot;aMY_CXT_&quot;, &quot;_aMY_CXT&quot;, &quot;ax&quot; , &quot;CLASS&quot; , &quot;dAX&quot; , &quot;dAXMARK&quot; , &quot;dITEMS&quot; , &quot;dMY_CXT&quot;, &quot;dMY_CXT_SV&quot; , &quot;dUNDERBAR&quot; , &quot;dXSARGS&quot; , &quot;dXSI32&quot; , &quot;items&quot; , &quot;ix&quot; , &quot;MY_CXT&quot;, &quot;MY_CXT_CLONE&quot;, &quot;MY_CXT_INIT&quot;, &quot;pMY_CXT&quot;, &quot;pMY_CXT_&quot;, &quot;_pMY_CXT&quot;, &quot;RETVAL&quot; , &quot;ST&quot; , &quot;START_MY_CXT&quot;, &quot;THIS&quot; , &quot;UNDERBAR&quot; , &quot;XS&quot; , &quot;XS_EXTERNAL&quot; , &quot;XS_INTERNAL&quot; , &quot;XSPROTO&quot;</dd> 
<dt>Undocumented elements</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perlintern - autogenerated documentation of purely <b>internal</b> Perl functions</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>AV Handling</dt> 
<dd>&quot;av_fetch_simple&quot; , &quot;av_new_alloc&quot; , &quot;av_store_simple&quot; , &quot;AvFILLp&quot;</dd> 
<dt>Callback Functions</dt> 
<dd>&quot;dowantarray&quot; , &quot;leave_scope&quot; , &quot;magic_freedestruct&quot; , &quot;mortal_svfunc_x&quot; , &quot;pop_scope&quot; , &quot;push_scope&quot; , &quot;save_adelete&quot; , &quot;save_freercpv&quot; , &quot;save_generic_pvref&quot; , &quot;save_generic_svref&quot; , &quot;save_hdelete&quot; , &quot;save_hints&quot; , &quot;save_op&quot; , &quot;save_padsv_and_mortalize&quot; , &quot;save_pushptr&quot; , &quot;save_rcpv&quot; , &quot;save_scalar_at&quot; , &quot;save_set_svflags&quot; , &quot;save_shared_pvref&quot; , &quot;save_vptr&quot;</dd> 
<dt>Casting</dt> 
 
<dt>Character case changing</dt> 
 
<dt>Character classification</dt> 
 
<dt>Compiler and Preprocessor information</dt> 
 
<dt>Compiler directives</dt> 
 
<dt>Compile-time scope hooks</dt> 
<dd>&quot;BhkENTRY&quot; , &quot;BhkFLAGS&quot; , &quot;CALL_BLOCK_HOOKS&quot;</dd> 
<dt>Concurrency</dt> 
<dd>&quot;CVf_SLABBED&quot;, &quot;CvROOT&quot;, &quot;CvSTART&quot;, &quot;CX_CUR&quot;, &quot;CX_LEAVE_SCOPE&quot;, &quot;CX_POP&quot;, &quot;cx_type&quot;, &quot;CXINC&quot;, &quot;cxstack&quot;, &quot;cxstack_ix&quot;, &quot;CXt_BLOCK&quot;, &quot;CXt_EVAL&quot;, &quot;CXt_FORMAT&quot;, &quot;CXt_GIVEN&quot;, &quot;CXt_LOOP_ARY&quot;, &quot;CXt_LOOP_LAZYIV&quot;, &quot;CXt_LOOP_LAZYSV&quot;, &quot;CXt_LOOP_LIST&quot;, &quot;CXt_LOOP_PLAIN&quot;, &quot;CXt_NULL&quot;, &quot;CXt_SUB&quot;, &quot;CXt_SUBST&quot;, &quot;CXt_WHEN&quot;, &quot;dounwind&quot;, &quot;my_fork&quot; , &quot;PERL_CONTEXT&quot;</dd> 
<dt>COPs and Hint Hashes</dt> 
 
<dt>Custom Operators</dt> 
<dd>&quot;core_prototype&quot;</dd> 
<dt>CV Handling</dt> 
<dd>&quot;CvREFCOUNTED_ANYSV&quot; , &quot;CvREFCOUNTED_ANYSV_off&quot; , &quot;CvREFCOUNTED_ANYSV_on&quot; , &quot;CvWEAKOUTSIDE&quot; , &quot;docatch&quot;</dd> 
<dt>Debugging</dt> 
<dd>&quot;comma_aDEPTH&quot; , &quot;comma_pDEPTH&quot; , &quot;debop&quot; , &quot;debprof&quot; , &quot;debprofdump&quot; , &quot;debug_aDEPTH&quot; , &quot;debug_pDEPTH&quot; , &quot;free_c_backtrace&quot; , &quot;get_c_backtrace&quot; , &quot;PL_DBsingle&quot; , &quot;PL_DBsub&quot; , &quot;PL_DBtrace&quot; , &quot;runops_debug&quot;, &quot;runops_standard&quot;</dd> 
<dt>Display functions</dt> 
<dd>&quot;sv_peek&quot;</dd> 
<dt>Embedding, Threads, and Interpreter Cloning</dt> 
<dd>&quot;cv_dump&quot; , &quot;cv_forget_slab&quot; , &quot;do_dump_pad&quot; , &quot;get_context&quot; , &quot;noshutdownhook&quot; , &quot;pad_alloc_name&quot; , &quot;pad_block_start&quot; , &quot;pad_check_dup&quot; , &quot;pad_findlex&quot; , &quot;pad_fixup_inner_anons&quot; , &quot;pad_free&quot; , &quot;pad_leavemy&quot; , &quot;pad_push&quot; , &quot;pad_reset&quot; , &quot;pad_setsv&quot; , &quot;pad_sv&quot; , &quot;pad_swipe&quot; , &quot;padlist_dup&quot; , &quot;padname_dup&quot; , &quot;padnamelist_dup&quot; , &quot;set_context&quot; , &quot;si_dup&quot; , &quot;ss_dup&quot;</dd> 
<dt>Errno</dt> 
<dd>&quot;dSAVE_ERRNO&quot; , &quot;dSAVEDERRNO&quot; , &quot;RESTORE_ERRNO&quot; , &quot;SAVE_ERRNO&quot; , &quot;SETERRNO&quot;</dd> 
<dt>Exception Handling (simple) Macros</dt> 
 
<dt>Filesystem configuration values</dt> 
 
<dt>Floating point</dt> 
 
<dt>General Configuration</dt> 
 
<dt>Global Variables</dt> 
 
<dt>GV Handling and Stashes</dt> 
<dd>&quot;amagic_applies&quot; , &quot;gp_dup&quot; , &quot;gv_handler&quot; , &quot;gv_stashsvpvn_cached&quot; , &quot;gv_try_downgrade&quot;</dd> 
<dt>Hook manipulation</dt> 
 
<dt>HV Handling</dt> 
<dd>&quot;hv_eiter_p&quot; , &quot;hv_eiter_set&quot; , &quot;hv_ename_add&quot; , &quot;hv_ename_delete&quot; , &quot;hv_fill&quot; , &quot;hv_placeholders_get&quot; , &quot;hv_placeholders_set&quot; , &quot;hv_riter_p&quot; , &quot;hv_riter_set&quot; , &quot;refcounted_he_chain_2hv&quot; , &quot;refcounted_he_fetch_pv&quot; , &quot;refcounted_he_fetch_pvn&quot; , &quot;refcounted_he_fetch_pvs&quot; , &quot;refcounted_he_fetch_sv&quot; , &quot;refcounted_he_free&quot; , &quot;refcounted_he_inc&quot; , &quot;refcounted_he_new_pv&quot; , &quot;refcounted_he_new_pvn&quot; , &quot;refcounted_he_new_pvs&quot; , &quot;refcounted_he_new_sv&quot; , &quot;unsharepvn&quot;</dd> 
<dt>Input/Output</dt> 
<dd>&quot;dirp_dup&quot; , &quot;fp_dup&quot; , &quot;my_fflush_all&quot; , &quot;my_mkostemp&quot; , &quot;my_mkstemp&quot; , &quot;PL_last_in_gv&quot; , &quot;PL_ofsgv&quot; , &quot;PL_rs&quot; , &quot;start_glob&quot;</dd> 
<dt>Integer</dt> 
<dd>&quot;ABS_IV_MIN&quot; , &quot;NEGATE_2IV&quot; , &quot;NEGATE_2UV&quot;</dd> 
<dt>I/O Formats</dt> 
 
<dt>Lexer interface</dt> 
<dd>&quot;validate_proto&quot;</dd> 
<dt>Locales</dt> 
 
<dt>Magic</dt> 
<dd>&quot;magic_clearhint&quot; , &quot;magic_clearhints&quot; , &quot;magic_methcall&quot; , &quot;magic_sethint&quot; , &quot;mg_dup&quot; , &quot;mg_localize&quot;</dd> 
<dt>Memory Management</dt> 
<dd>&quot;calloc&quot; , &quot;malloc&quot; , &quot;mfree&quot; , &quot;realloc&quot;</dd> 
<dt>MRO</dt> 
<dd>&quot;mro_get_linear_isa_dfs&quot; , &quot;mro_isa_changed_in&quot; , &quot;mro_package_moved&quot;</dd> 
<dt>Multicall Functions</dt> 
 
<dt>Numeric Functions</dt> 
<dd>&quot;isinfnansv&quot; , &quot;S_perl_hash_siphash_1_3&quot; , &quot;S_perl_hash_siphash_1_3_with_state&quot; , &quot;S_perl_hash_siphash_1_3_with_state_64&quot; , &quot;S_perl_hash_siphash_1_3_64&quot; , &quot;S_perl_hash_siphash_2_4&quot; , &quot;S_perl_hash_siphash_2_4_with_state&quot; , &quot;S_perl_hash_siphash_2_4_with_state_64&quot; , &quot;S_perl_hash_siphash_2_4_64&quot; , &quot;S_perl_siphash_seed_state&quot;</dd> 
<dt>Optrees</dt> 
<dd>&quot;newATTRSUB_x&quot; , &quot;newMYSUB&quot; , &quot;newXS_len_flags&quot; , &quot;op_refcnt_lock&quot; , &quot;op_refcnt_unlock&quot; , &quot;traverse_op_tree&quot;</dd> 
<dt>Pack and Unpack</dt> 
 
<dt>Pad Data Structures</dt> 
<dd>&quot;CX_CURPAD_SAVE&quot; , &quot;CX_CURPAD_SV&quot; , &quot;PAD_BASE_SV&quot; , &quot;PAD_CLONE_VARS&quot; , &quot;PAD_COMPNAME_FLAGS&quot; , &quot;PAD_COMPNAME_GEN&quot; , &quot;PAD_COMPNAME_GEN_set&quot; , &quot;PAD_COMPNAME_OURSTASH&quot; , &quot;PAD_COMPNAME_PV&quot; , &quot;PAD_COMPNAME_TYPE&quot; , &quot;PAD_RESTORE_LOCAL&quot; , &quot;PAD_SAVE_LOCAL&quot; , &quot;PAD_SAVE_SETNULLPAD&quot; , &quot;PAD_SET_CUR&quot; , &quot;PAD_SET_CUR_NOSAVE&quot; , &quot;PAD_SETSV&quot; , &quot;PAD_SV&quot; , &quot;PAD_SVl&quot; , &quot;PadnameIsFIELD&quot; , &quot;PadnameIsOUR&quot; , &quot;PadnameIsSTATE&quot; , &quot;PadnameOURSTASH&quot; , &quot;PadnameOUTER&quot; , &quot;PadnameTYPE&quot; , &quot;SAVECLEARSV&quot; , &quot;SAVECOMPPAD&quot; , &quot;SAVEPADSV&quot;</dd> 
<dt>Password and Group access</dt> 
 
<dt>Paths to system commands</dt> 
 
<dt>Prototype information</dt> 
 
<dt>Reference-counted stack manipulation</dt> 
 
<dt>REGEXP Functions</dt> 
<dd>&quot;regnode&quot;</dd> 
<dt>Reports and Formats</dt> 
 
<dt>Signals</dt> 
 
<dt>Site configuration</dt> 
 
<dt>Sockets configuration values</dt> 
 
<dt>Source Filters</dt> 
 
<dt>Stack Manipulation Macros</dt> 
<dd>&quot;djSP&quot; , &quot;LVRET&quot; , &quot;save_alloc&quot;</dd> 
<dt>String Handling</dt> 
<dd>&quot;delimcpy_no_escape&quot; , &quot;quadmath_format_needed&quot; , &quot;quadmath_format_valid&quot;</dd> 
<dt>SV Flags</dt> 
<dd>&quot;SVt_INVLIST&quot;</dd> 
<dt>SV Handling</dt> 
<dd>&quot;PL_Sv&quot; , &quot;sv_add_arena&quot; , &quot;sv_clean_all&quot; , &quot;sv_clean_objs&quot; , &quot;sv_free_arenas&quot; , &quot;sv_grow&quot; , &quot;sv_grow_fresh&quot; , &quot;sv_newref&quot; , &quot;sv_pv&quot; , &quot;sv_pvbyte&quot; , &quot;sv_pvbyten_force&quot; , &quot;sv_pvn_force&quot; , &quot;sv_pvutf8&quot; , &quot;sv_pvutf8n_force&quot; , &quot;sv_tainted&quot; , &quot;sv_true&quot; , &quot;sv_untaint&quot; , &quot;sv_2bool&quot; , &quot;sv_2bool_flags&quot; , &quot;sv_2num&quot; , &quot;sv_2pv_nolen&quot; , &quot;sv_2pvbyte_nolen&quot; , &quot;sv_2pvutf8_nolen&quot; , &quot;SvTHINKFIRST&quot;</dd> 
<dt>Tainting</dt> 
<dd>&quot;sv_taint&quot; , &quot;TAINT&quot; , &quot;TAINT_ENV&quot; , &quot;taint_env&quot; , &quot;TAINT_get&quot; , &quot;TAINT_IF&quot; , &quot;TAINT_NOT&quot; , &quot;TAINT_PROPER&quot; , &quot;taint_proper&quot; , &quot;TAINT_set&quot; , &quot;TAINT_WARN_get&quot; , &quot;TAINT_WARN_set&quot; , &quot;TAINTING_get&quot; , &quot;TAINTING_set&quot;</dd> 
<dt>Time</dt> 
 
<dt>Typedef names</dt> 
 
<dt>Unicode Support</dt> 
<dd>&quot;is_utf8_non_invariant_string&quot; , &quot;isSCRIPT_RUN&quot; , &quot;utf8_to_uvuni&quot; , &quot;utf8n_to_uvuni&quot; , &quot;uvoffuni_to_utf8_flags&quot; , &quot;valid_utf8_to_uvchr&quot; , &quot;variant_under_utf8_count&quot;</dd> 
<dt>Utility Functions</dt> 
<dd>&quot;my_popen_list&quot; , &quot;my_socketpair&quot;</dd> 
<dt>Versioning</dt> 
 
<dt>Warning and Dieing</dt> 
<dd>&quot;deprecate&quot; , &quot;deprecate_disappears_in&quot; , &quot;deprecate_fatal_in&quot; , &quot;find_uninit_var&quot; , &quot;PL_dowarn&quot; , &quot;report_uninit&quot;</dd> 
<dt>XS</dt> 
<dd>&quot;my_cxt_init&quot;</dd> 
<dt>Undocumented elements</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perliol - C API for Perl's implementation of IO in Layers.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>History and Background</dt> 
 
<dt>Basic Structure</dt> 
 
<dt>Layers vs Disciplines</dt> 
 
<dt>Data Structures</dt> 
 
<dt>Functions and Attributes</dt> 
 
<dt>Per-instance Data</dt> 
 
<dt>Layers in action</dt> 
 
<dt>Per-instance flag bits</dt> 
<dd>PERLIO_F_EOF, PERLIO_F_CANWRITE, PERLIO_F_CANREAD, PERLIO_F_ERROR, PERLIO_F_TRUNCATE, PERLIO_F_APPEND, PERLIO_F_CRLF, PERLIO_F_UTF8, PERLIO_F_UNBUF, PERLIO_F_WRBUF, PERLIO_F_RDBUF, PERLIO_F_LINEBUF, PERLIO_F_TEMP, PERLIO_F_OPEN, PERLIO_F_FASTGETS</dd> 
<dt>Methods in Detail</dt> 
<dd>fsize, name, size, kind, PERLIO_K_BUFFERED, PERLIO_K_RAW, PERLIO_K_CANCRLF, PERLIO_K_FASTGETS, PERLIO_K_MULTIARG, Pushed, Popped, Open, Binmode, Getarg, Fileno, Dup, Read, Write, Seek, Tell, Close, Flush, Fill, Eof, Error,	Clearerr, Setlinebuf, Get_base, Get_bufsiz, Get_ptr, Get_cnt, Set_ptrcnt</dd> 
<dt>Utilities</dt> 
 
<dt>Implementing PerlIO Layers</dt> 
<dd>C implementations, Perl implementations</dd> 
<dt>Core Layers</dt> 
<dd>&quot;unix&quot;, &quot;perlio&quot;, &quot;stdio&quot;, &quot;crlf&quot;, &quot;mmap&quot;, &quot;pending&quot;, &quot;raw&quot;, &quot;utf8&quot;</dd> 
<dt>Extension Layers</dt> 
<dd>&quot;:encoding&quot;, &quot;:scalar&quot;, &quot;:via&quot;</dd>
</dl> 
<dl> 
<dt>TODO</dt> 

</dl> <h3>perlapio - perl's IO abstraction interface.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>1. USE_STDIO, 2. USE_PERLIO, <b>PerlIO_stdin()</b>, <b>PerlIO_stdout()</b>, <b>PerlIO_stderr()</b>, <b>PerlIO_open(path, mode)</b>, <b>PerlIO_fdopen(fd,mode)</b>, <b>PerlIO_reopen(path,mode,f)</b>, <b>PerlIO_printf(f,fmt,...)</b>, <b>PerlIO_vprintf(f,fmt,a)</b>, <b>PerlIO_stdoutf(fmt,...)</b>, <b>PerlIO_read(f,buf,count)</b>, <b>PerlIO_write(f,buf,count)</b>, <b>PerlIO_fill(f)</b>, <b>PerlIO_close(f)</b>, <b>PerlIO_puts(f,s)</b>, <b>PerlIO_putc(f,c)</b>, <b>PerlIO_ungetc(f,c)</b>, <b>PerlIO_unread(f,buf,count)</b>, <b>PerlIO_getc(f)</b>, <b>PerlIO_eof(f)</b>, <b>PerlIO_error(f)</b>, <b>PerlIO_fileno(f)</b>, <b>PerlIO_clearerr(f)</b>, <b>PerlIO_flush(f)</b>, <b>PerlIO_seek(f,offset,whence)</b>, <b>PerlIO_tell(f)</b>, <b>PerlIO_getpos(f,p)</b>, <b>PerlIO_setpos(f,p)</b>, <b>PerlIO_rewind(f)</b>, <b>PerlIO_tmpfile()</b>, <b>PerlIO_setlinebuf(f)</b></dd>
</dl> <dl> 
<dt>Co-existence with stdio</dt> 
<dd><b>PerlIO_importFILE(f,mode)</b>, <b>PerlIO_exportFILE(f,mode)</b>, <b>PerlIO_releaseFILE(p,f)</b>, <b>PerlIO_findFILE(f)</b></dd> 
<dt>&quot;Fast gets&quot; Functions</dt> 
<dd><b>PerlIO_fast_gets(f)</b>, <b>PerlIO_has_cntptr(f)</b>, <b>PerlIO_get_cnt(f)</b>, <b>PerlIO_get_ptr(f)</b>, <b>PerlIO_set_ptrcnt(f,p,c)</b>, <b>PerlIO_canset_cnt(f)</b>, <b>PerlIO_set_cnt(f,c)</b>, <b>PerlIO_has_base(f)</b>, <b>PerlIO_get_base(f)</b>, <b>PerlIO_get_bufsiz(f)</b></dd> 
<dt>Other Functions</dt> 
<dd>PerlIO_apply_layers(aTHX_ f,mode,layers), PerlIO_binmode(aTHX_ f,ptype,imode,layers), '&lt;' read, '&gt;' write, '+' read/write, PerlIO_debug(fmt,...)</dd>
</dl>  <h3>perlhack - How to hack on Perl</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SUPER QUICK PATCH GUIDE</dt> 
<dd>Check out the source repository, Ensure you're following the latest advice, Create a branch for your change, Make your change, Test your change, Commit your change, Send your change to the Perl issue tracker, Thank you, Acknowledgement, Next time</dd> 
<dt>BUG REPORTING</dt> 
 
<dt>PERL 5 PORTERS</dt> 

</dl> <dl> 
<dt>perl-changes mailing list</dt> 
 
<dt>#p5p on IRC</dt> 

</dl> 
<dl> 
<dt>GETTING THE PERL SOURCE</dt> 

</dl> <dl> 
<dt>Read access via Git</dt> 
 
<dt>Read access via the web</dt> 
 
<dt>Write access via git</dt> 

</dl> 
<dl> 
<dt>PATCHING PERL</dt> 

</dl> <dl> 
<dt>Submitting patches</dt> 
 
<dt>Getting your patch accepted</dt> 
<dd>Why, What, How</dd> 
<dt>Patching a core module</dt> 
 
<dt>Updating perldelta</dt> 
 
<dt>What makes for a good patch?</dt> 

</dl> 
<dl> 
<dt>TESTING</dt> 
<dd><i>t/base</i>, <i>t/comp</i> and <i>t/opbasic</i>, All other subdirectories of <i>t/</i>, Test files not found under <i>t/</i></dd>
</dl> <dl> 
<dt>Special &quot;make test&quot; targets</dt> 
<dd>test_porting, minitest, test.valgrind check.valgrind, test_harness, test-notty test_notty</dd> 
<dt>Parallel tests</dt> 
 
<dt>Running tests by hand</dt> 
 
<dt>Using <i>t/harness</i> for testing</dt> 
<dd>-v, -torture, -re=PATTERN, -re LIST OF PATTERNS, PERL_CORE=1, PERL_DESTRUCT_LEVEL=2, PERL, PERL_SKIP_TTY_TEST, PERL_TEST_Net_Ping, PERL_TEST_NOVREXX, PERL_TEST_NUMCONVERTS, PERL_TEST_MEMORY</dd> 
<dt>Performance testing</dt> 
 
<dt>Building perl at older commits</dt> 

</dl> 
<dl> 
<dt>MORE READING FOR GUTS HACKERS</dt> 
<dd>perlsource, perlinterp, perlhacktut, perlhacktips, perlguts, perlxstut and perlxs, perlapi, <i>Porting/pumpkin.pod</i></dd> 
<dt>CPAN TESTERS AND PERL SMOKERS</dt> 
 
<dt>WHAT NEXT?</dt> 

</dl> <dl> 
<dt>&quot;The Road goes ever on and on, down from the door where it began.&quot;</dt> 
 
<dt>Metaphoric Quotations</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>perlsource - A guide to the Perl source tree</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>FINDING YOUR WAY AROUND</dt> 

</dl> <dl> 
<dt>C code</dt> 
 
<dt>Core modules</dt> 
<dd><i>lib/</i>, <i>ext/</i>, <i>dist/</i>, <i>cpan/</i></dd> 
<dt>Tests</dt> 
<dd>Module tests, <i>t/base/</i>, <i>t/cmd/</i>, <i>t/comp/</i>, <i>t/io/</i>, <i>t/mro/</i>, <i>t/op/</i>, <i>t/opbasic/</i>, <i>t/re/</i>, <i>t/run/</i>, <i>t/uni/</i>, <i>t/win32/</i>, <i>t/porting/</i>, <i>t/lib/</i></dd> 
<dt>Documentation</dt> 
 
<dt>Hacking tools and documentation</dt> 
<dd><i>check*</i>, <i>Maintainers</i>, <i>Maintainers.pl</i>, and <i>Maintainers.pm</i>, <i>podtidy</i></dd> 
<dt>Build system</dt> 
 
<dt><i>AUTHORS</i></dt> 
 
<dt><i>MANIFEST</i></dt> 

</dl>  <h3>perlinterp - An overview of the Perl interpreter</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>ELEMENTS OF THE INTERPRETER</dt> 

</dl> <dl> 
<dt>Startup</dt> 
 
<dt>Parsing</dt> 
 
<dt>Optimization</dt> 
 
<dt>Running</dt> 
 
<dt>Exception handing</dt> 
<dd>level 2: perl-level <b>exit()</b> and internals <b>my_exit()</b>, level 3: perl-level <b>die()</b> and internals <b>croak()</b>, level 1: unused, level 0: normal return</dd> 
<dt>INTERNAL VARIABLE TYPES</dt> 

</dl> 
<dl> 
<dt>OP TREES</dt> 
 
<dt>STACKS</dt> 

</dl> <dl> 
<dt>Argument stack</dt> 
 
<dt>Mark stack</dt> 
 
<dt>Save stack</dt> 

</dl> 
<dl> 
<dt>MILLIONS OF MACROS</dt> 
 
<dt>FURTHER READING</dt> 

</dl> <h3>perlhacktut - Walk through the creation of a simple C code patch</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>EXAMPLE OF A SIMPLE PATCH</dt> 

</dl> <dl> 
<dt>Writing the patch</dt> 
 
<dt>Testing the patch</dt> 
 
<dt>Documenting the patch</dt> 
 
<dt>Submit</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>perlhacktips - Tips for Perl core C code hacking</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>COMMON PROBLEMS</dt> 

</dl> <dl> 
<dt>Perl environment problems</dt> 
 
<dt>C99</dt> 
<dd>AIX, HP/UX, Solaris</dd> 
<dt>Symbol Names and Namespace Pollution</dt> 
<dd><b>Don't begin a file-level symbol name with an underscore</b>; (<i>e.g.</i>, don't use: &quot;_FOOBAR&quot;), <b>Don't use two consecutive underscores in a symbol</b> <b>name</b>; (<i>e.g.</i>, don't use &quot;FOO__BAR&quot;)</dd> 
<dt>Writing safer macros</dt> 
 
<dt>Portability problems</dt> 
 
<dt>Problematic System Interfaces</dt> 

</dl> 
<dl> 
<dt>DEBUGGING</dt> 

</dl> <dl> 
<dt>Poking at Perl</dt> 
 
<dt>Using a source-level debugger</dt> 
<dd>run [args], break function_name, break source.c:xxx, step, next, continue, finish, 'enter', ptype, print</dd> 
<dt>gdb macro support</dt> 
 
<dt>Dumping Perl Data Structures</dt> 
 
<dt>Using gdb to look at specific parts of a program</dt> 
 
<dt>Using gdb to look at what the parser/lexer are doing</dt> 

</dl> 
<dl> 
<dt>SOURCE CODE STATIC ANALYSIS</dt> 

</dl> <dl> 
<dt>lint</dt> 
 
<dt>Coverity</dt> 
 
<dt>HP-UX cadvise (Code Advisor)</dt> 
 
<dt>cpd (cut-and-paste detector)</dt> 
 
<dt>gcc warnings</dt> 
 
<dt>Warnings of other C compilers</dt> 

</dl> 
<dl> 
<dt>MEMORY DEBUGGERS</dt> 

</dl> <dl> 
<dt>valgrind</dt> 
 
<dt>AddressSanitizer</dt> 
<dd>-Dcc=clang, -Accflags=-fsanitize=address, -Aldflags=-fsanitize=address, -Alddlflags=-shared\ -fsanitize=address, -fsanitize-blacklist=`pwd`/asan_ignore</dd> 
<dt>Dr Memory</dt> 

</dl> 
<dl> 
<dt>PROFILING</dt> 

</dl> <dl> 
<dt>Gprof Profiling</dt> 
<dd>-a, -b, -e routine, -f routine, -s, -z</dd> 
<dt>GCC gcov Profiling</dt> 
 
<dt>callgrind profiling</dt> 
<dd>--threshold, --auto</dd> 
<dt>&quot;profiler&quot; profiling (Cygwin)</dt> 
 
<dt>Visual Studio Profiling</dt> 

</dl> 
<dl> 
<dt>MISCELLANEOUS TRICKS</dt> 

</dl> <dl> 
<dt>PERL_DESTRUCT_LEVEL</dt> 
 
<dt>Leaked SV spotting: <b>sv_mark_arenas()</b> and <b>sv_sweep_arenas()</b></dt> 
 
<dt>PERL_MEM_LOG</dt> 
 
<dt>DDD over gdb</dt> 
 
<dt>C backtrace</dt> 
<dd>Linux, OS X, get_c_backtrace, free_c_backtrace, get_c_backtrace_dump, dump_c_backtrace</dd> 
<dt>Poison</dt> 
 
<dt>Read-only optrees</dt> 
 
<dt>When is a bool not a bool?</dt> 
 
<dt>Finding unsafe truncations</dt> 
 
<dt>The .i Targets</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>perlpolicy - Various and sundry policies and commitments related to the Perl core</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>GOVERNANCE</dt> 

</dl> <dl> 
<dt>Perl 5 Porters</dt> 

</dl> 
<dl> 
<dt>MAINTENANCE AND SUPPORT</dt> 
 
<dt>BACKWARD COMPATIBILITY AND DEPRECATION</dt> 

</dl> <dl> 
<dt>Terminology</dt> 
<dd>experimental, deprecated, discouraged, removed</dd>
</dl> 
<dl> 
<dt>MAINTENANCE BRANCHES</dt> 

</dl> <dl> 
<dt>Getting changes into a maint branch</dt> 

</dl> 
<dl> 
<dt>CONTRIBUTED MODULES</dt> 

</dl> <dl> 
<dt>A Social Contract about Artistic Control</dt> 

</dl> 
<dl> 
<dt>DOCUMENTATION</dt> 
 
<dt>STANDARDS OF CONDUCT</dt> 
 
<dt>CREDITS</dt> 

</dl> <h3>perlgov - Perl Rules of Governance</h3>
<dl> 
<dt>PREAMBLE</dt> 
 
<dt>Mandate</dt> 
 
<dt>Definitions</dt> 
<dd>&quot;Core Team&quot;, &quot;Steering Council&quot;, &quot;Vote Administrator&quot;</dd>
</dl> <dl> 
<dt>The Core Team</dt> 
 
<dt>The Steering Council</dt> 
 
<dt>The Vote Administrator</dt> 

</dl> 
<dl> 
<dt>Steering Council and Core Team Members</dt> 
 
<dt>Steering Council Members</dt> 
<dd>Aristotle Pagaltzis, Graham Knop, Philippe Bruhat</dd> 
<dt>Core Team Members</dt> 

</dl> <dl> 
<dt>Active Members</dt> 
<dd>Aristotle Pagaltzis &lt;pagaltzis@gmx.de&gt;, Chad Granum &lt;exodist7@gmail.com&gt;, Chris 'BinGOs' Williams &lt;chris@bingosnet.co.uk&gt;, Craig Berry &lt;craigberry@mac.com&gt;, Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;, David Mitchell &lt;davem@iabyn.com&gt;, Graham Knop &lt;haarg@haarg.org&gt;, H. Merijn Brand &lt;perl5@tux.freedom.nl&gt;, Hugo van der Sanden &lt;hv@crypt.org&gt;, James E Keenan &lt;jkeenan@cpan.org&gt;, Karen Etheridge &lt;ether@cpan.org&gt;, Karl Williamson &lt;khw@cpan.org&gt;, Leon Timmermans &lt;fawaka@gmail.com&gt;, Matthew Horsfall &lt;wolfsage@gmail.com&gt;, Max Maischein &lt;cpan@corion.net&gt;, Neil Bowers &lt;neilb@neilb.org&gt;, Nicholas Clark &lt;nick@ccl4.org&gt;, Nicolas R &lt;atoomic@cpan.org&gt;, Paul &quot;LeoNerd&quot; Evans &lt;leonerd@leonerd.org.uk&gt;, Philippe &quot;BooK&quot; Bruhat &lt;book@cpan.org&gt;, Ricardo Signes &lt;rjbs@semiotic.systems&gt;, Steve Hay &lt;steve.m.hay@googlemail.com&gt;, Stuart Mackintosh &lt;stuart@perlfoundation.org&gt;, Todd Rinaldo &lt;toddr@cpanel.net&gt;, Tony Cook &lt;tony@develop-help.com&gt;, Yves Orton &lt;demerphq@gmail.com&gt;</dd> 
<dt>Inactive Members</dt> 
<dd>Abhijit Menon-Sen &lt;ams@toroid.org&gt;, Andy Dougherty &lt;doughera@lafayette.edu&gt;, David Golden &lt;xdg@xdg.me&gt;, Jan Dubois &lt;jan@jandubois.com&gt;, Jason McIntosh &lt;jmac@jmac.org&gt;, Jesse Vincent &lt;jesse@fsck.com&gt;</dd>
</dl>  <h3>perlgit - Detailed information about git and the Perl repository</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>CLONING THE REPOSITORY</dt> 
 
<dt>WORKING WITH THE REPOSITORY</dt> 

</dl> <dl> 
<dt>Finding out your status</dt> 
 
<dt>Patch workflow</dt> 
 
<dt>A note on derived files</dt> 
 
<dt>Cleaning a working directory</dt> 
 
<dt>Bisecting</dt> 
 
<dt>Topic branches and rewriting history</dt> 
 
<dt>Grafts</dt> 

</dl> 
<dl> 
<dt>WRITE ACCESS TO THE GIT REPOSITORY</dt> 

</dl> <dl> 
<dt>Working with GitHub pull requests</dt> 
 
<dt>Accepting a patch</dt> 
 
<dt>Committing to blead</dt> 
 
<dt>On merging and rebasing</dt> 
 
<dt>Committing to maintenance versions</dt> 
 
<dt>Using a smoke-me branch to test changes</dt> 

</dl>  <h3>perlhist - the Perl history records</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>INTRODUCTION</dt> 
 
<dt>THE KEEPERS OF THE PUMPKIN</dt> 

</dl> <dl> 
<dt>PUMPKIN?</dt> 

</dl> 
<dl> 
<dt>THE RECORDS</dt> 

</dl> <dl> 
<dt>SELECTED RELEASE SIZES</dt> 
 
<dt>SELECTED PATCH SIZES</dt> 

</dl> 
<dl> 
<dt>THE KEEPERS OF THE RECORDS</dt> 

</dl> <h3>perldelta - what is new for perl v5.42.3</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>CVE-2026-8376 - Buffer overflow in Perl_study_chunk</dt> 
 
<dt>CVE-2026-57432 - Buffer overflow in S_measure_struct</dt> 
 
<dt>CVE-2026-13221 - Regex trie 16-bit field overflow</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>New Diagnostics</dt> 

</dl> 
<dl> 
<dt>Testing</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5423delta, perldelta - what is new for perl v5.42.3</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>CVE-2026-8376 - Buffer overflow in Perl_study_chunk</dt> 
 
<dt>CVE-2026-57432 - Buffer overflow in S_measure_struct</dt> 
 
<dt>CVE-2026-13221 - Regex trie 16-bit field overflow</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>New Diagnostics</dt> 

</dl> 
<dl> 
<dt>Testing</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5422delta - what is new for perl v5.42.2</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>[CVE-2026-4176] Vulnerability in Compress::Raw::Zlib</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Testing</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5421delta - what is new for perl v5.42.1</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
 
<dt>Testing</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 
<dd>AIX, Win32</dd>
</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5420delta - what is new for perl v5.42.0</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>More CORE:: subs</dt> 
 
<dt>New pragma &quot;source::encoding&quot;</dt> 
 
<dt>New &quot;:writer&quot; attribute on field variables</dt> 
 
<dt>New &quot;any&quot; and &quot;all&quot; operators</dt> 
 
<dt>Apostrophe as a global name separator can be disabled</dt> 
 
<dt>Lexical method declaration using &quot;my method&quot;</dt> 
 
<dt>Lexical method invocation operator &quot;-&gt;&amp;&quot;</dt> 
 
<dt>Switch and Smart Match operator kept, behind a feature</dt> 
 
<dt>Unicode 16.0 supported</dt> 
 
<dt>Assigning logical xor &quot;^^=&quot; operator</dt> 

</dl> 
<dl> 
<dt>Security</dt> 

</dl> <dl> 
<dt>[CVE-2024-56406] Heap buffer overflow vulnerability with tr//</dt> 
 
<dt>[CVE-2025-40909] Perl threads have a working directory race condition where file operations may target unintended paths</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>Removed containing function references for functions without eval</dt> 

</dl> 
<dl> 
<dt>Performance Enhancements</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>New Diagnostics</dt> 
 
<dt>Changes to Existing Diagnostics</dt> 

</dl> 
<dl> 
<dt>Utility Changes</dt> 

</dl> <dl> 
<dt><i>Porting/test-dist-modules.pl</i></dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
 
<dt>Testing</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 
<dd>arm64 Darwin, Android, Cygwin, MacOS (Darwin)</dd>
</dl> 
<dl> 
<dt>Internal Changes</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>Obituaries</dt> 

</dl> <dl> 
<dt>Abe Timmerman</dt> 
 
<dt>Andrew Main</dt> 

</dl> 
<dl> 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5404delta - what is new for perl v5.40.4</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>[CVE-2026-4176] Vulnerability in Compress::Raw::Zlib</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Testing</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5403delta - what is new for perl v5.40.3</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>[CVE-2025-40909] Perl threads have a working directory race condition where file operations may target unintended paths</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Testing</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5402delta - what is new for perl v5.40.2</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>[CVE-2024-56406] Heap buffer overflow vulnerability with tr//</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5401delta - what is new for perl v5.40.1</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
 
<dt>Testing</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5400delta - what is new for perl v5.40.0</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>New &quot;__CLASS__&quot; Keyword</dt> 
 
<dt>&quot;:reader&quot; attribute for field variables</dt> 
 
<dt>Permit a space in &quot;-M&quot; command-line option</dt> 
 
<dt>Restrictions to &quot;use VERSION&quot; declarations</dt> 
 
<dt>New &quot;builtin::inf&quot; and &quot;builtin::nan&quot; functions (experimental)</dt> 
 
<dt>New &quot;^^&quot; logical xor operator</dt> 
 
<dt>&quot;try&quot;/&quot;catch&quot; feature is no longer experimental</dt> 
 
<dt>&quot;for&quot; iterating over multiple values at a time is no longer experimental</dt> 
 
<dt>&quot;builtin&quot; module is no longer experimental</dt> 
 
<dt>The &quot;:5.40&quot; feature bundle adds &quot;try&quot;</dt> 
 
<dt>&quot;use v5.40;&quot; imports builtin functions</dt> 

</dl> 
<dl> 
<dt>Security</dt> 

</dl> <dl> 
<dt>CVE-2023-47038 - Write past buffer end via illegal user-defined Unicode property</dt> 
 
<dt>CVE-2023-47039 - Perl for Windows binary hijacking vulnerability</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>reset EXPR now calls set-magic on scalars</dt> 
 
<dt>Calling the import method of an unknown package produces a warning</dt> 
 
<dt>&quot;return&quot; no longer allows an indirect object</dt> 
 
<dt>Class barewords no longer resolved as file handles in method calls under &quot;no feature &quot;bareword_filehandles&quot;&quot;</dt> 

</dl> 
<dl> 
<dt>Deprecations</dt> 
 
<dt>Performance Enhancements</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>New Modules and Pragmata</dt> 
 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>New Diagnostics</dt> 
 
<dt>Changes to Existing Diagnostics</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
 
<dt>Testing</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>New Platforms</dt> 
<dd>Serenity OS</dd> 
<dt>Platform-Specific Notes</dt> 
<dd>Windows, Linux, MacOS/Darwin, VMS, Oracle Developer Studio (Solaris, Oracle Linux)</dd>
</dl> 
<dl> 
<dt>Internal Changes</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>Known Problems</dt> 
<dd>perlivp is missing streamzip on Windows</dd> 
<dt>Errata From Previous Releases</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5385delta - what is new for perl v5.38.5</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>[CVE-2025-40909] Perl threads have a working directory race condition where file operations may target unintended paths</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Testing</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5384delta - what is new for perl v5.38.4</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>[CVE-2024-56406] Heap buffer overflow vulnerability with tr//</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5383delta - what is new for perl v5.38.3</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Testing</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5382delta - what is new for perl v5.38.2</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>CVE-2023-47038 - Write past buffer end via illegal user-defined Unicode property</dt> 
 
<dt>CVE-2023-47039 - Perl for Windows binary hijacking vulnerability</dt> 

</dl> 
<dl> 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5381delta - what is new for perl v5.38.1</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>CVE-2023-47038 - Write past buffer end via illegal user-defined Unicode property</dt> 
 
<dt>CVE-2023-47039 - Perl for Windows binary hijacking vulnerability</dt> 

</dl> 
<dl> 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5380delta - what is new for perl v5.38.0</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>New &quot;class&quot; Feature</dt> 
 
<dt>Unicode 15.0 is supported</dt> 
 
<dt>Deprecation warnings now have specific subcategories</dt> 
 
<dt>%{^HOOK} API introduced</dt> 
 
<dt>PERL_RAND_SEED</dt> 
 
<dt>Defined-or and logical-or assignment default expressions in signatures</dt> 
 
<dt>@INC Hook Enhancements and $INC and INCDIR</dt> 
 
<dt>Forbidden control flow out of &quot;defer&quot; or &quot;finally&quot; now detected at compile-time</dt> 
 
<dt>Optimistic Eval in Patterns</dt> 
 
<dt>REG_INF has been raised from 65,536 to 2,147,483,647</dt> 
 
<dt>New API functions optimize_optree and finalize_optree</dt> 
 
<dt>Some &quot;goto&quot;s are now permitted in &quot;defer&quot; and &quot;finally&quot; blocks</dt> 
 
<dt>New regexp variable ${^LAST_SUCCESSFUL_PATTERN}</dt> 
 
<dt>Locale category LC_NAME now supported on participating platforms</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt><b>readline()</b> no longer clears the stream error and eof flags</dt> 
 
<dt>&quot;INIT&quot; blocks no longer run after an exit() in &quot;BEGIN&quot;</dt> 
 
<dt>Syntax errors no longer produce &quot;phantom error messages&quot;</dt> 
 
<dt>utf8::upgrade()</dt> 
 
<dt>Changes to &quot;thread-safe&quot; locales</dt> 

</dl> 
<dl> 
<dt>Deprecations</dt> 

</dl> <dl> 
<dt>Use of &quot;'&quot; as a package name separator is deprecated</dt> 
 
<dt>Switch and Smart Match operator</dt> 

</dl> 
<dl> 
<dt>Performance Enhancements</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>New Documentation</dt> 
 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>New Diagnostics</dt> 
 
<dt>Changes to Existing Diagnostics</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
 
<dt>Testing</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Discontinued Platforms</dt> 
<dd>Ultrix</dd> 
<dt>Platform-Specific Notes</dt> 
<dd>DragonflyBSD, FreeBSD, Solaris, Synology, Windows</dd>
</dl> 
<dl> 
<dt>Internal Changes</dt> 
<dd>&quot;newSVbool(const bool bool_val)&quot;, newSV_true(), newSV_false(), &quot;sv_set_true(SV *sv)&quot;, &quot;sv_set_false(SV *sv)&quot;, &quot;sv_set_bool(SV *sv, const bool bool_val)&quot;, SvIandPOK(sv), SvIandPOK_off(sv), &quot;SvIandPOK_on&quot;, I32df -- Like %d, U32of -- Like %o, U32uf -- Like %u, U32xf -- Like %x, U32Xf -- Like %X</dd> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5363delta - what is new for perl v5.36.3</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>CVE-2023-47038 - Write past buffer end via illegal user-defined Unicode property</dt> 
 
<dt>CVE-2023-47039 - Perl for Windows binary hijacking vulnerability</dt> 

</dl> 
<dl> 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5362delta - what is new for perl v5.36.2</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>CVE-2023-47038 - Write past buffer end via illegal user-defined Unicode property</dt> 
 
<dt>CVE-2023-47039 - Perl for Windows binary hijacking vulnerability</dt> 

</dl> 
<dl> 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5361delta - what is new for perl v5.36.1</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
 
<dt>Testing</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5360delta - what is new for perl v5.36.0</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>&quot;use v5.36&quot;</dt> 
 
<dt>-g command-line flag</dt> 
 
<dt>Unicode 14.0 is supported</dt> 
 
<dt>regex sets are no longer considered experimental</dt> 
 
<dt>Variable length lookbehind is mostly no longer considered experimental</dt> 
 
<dt>SIGFPE no longer deferred</dt> 
 
<dt>Stable boolean tracking</dt> 
 
<dt>iterating over multiple values at a time (experimental)</dt> 
 
<dt>builtin functions (experimental)</dt> 
<dd>builtin::trim, builtin::indexed, builtin::true, builtin::false, builtin::is_bool, builtin::weaken, builtin::unweaken, builtin::is_weak, builtin::blessed, builtin::refaddr, builtin::reftype, builtin::ceil, builtin::floor</dd> 
<dt>&quot;defer&quot; blocks (experimental)</dt> 
 
<dt>try/catch can now have a &quot;finally&quot; block (experimental)</dt> 
 
<dt>non-ASCII delimiters for quote-like operators (experimental)</dt> 
 
<dt>@_ is now experimental within signatured subs</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>A physically empty sort is now a compile-time error</dt> 

</dl> 
<dl> 
<dt>Deprecations</dt> 

</dl> <dl> 
<dt>&quot;use VERSION&quot; (where VERSION is below v5.11) after &quot;use v5.11&quot; is deprecated</dt> 

</dl> 
<dl> 
<dt>Performance Enhancements</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>New Documentation</dt> 
 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>New Diagnostics</dt> 
 
<dt>Changes to Existing Diagnostics</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
 
<dt>Testing</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Windows</dt> 
 
<dt>VMS</dt> 
<dd>&quot;keys %ENV&quot; on VMS returns consistent results</dd> 
<dt>Discontinued Platforms</dt> 
<dd>AT&amp;T UWIN, DOS/DJGPP, NetWare</dd> 
<dt>Platform-Specific Notes</dt> 
<dd>z/OS</dd>
</dl> 
<dl> 
<dt>Internal Changes</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>Errata From Previous Releases</dt> 
 
<dt>Obituaries</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5343delta - what is new for perl v5.34.3</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>CVE-2023-47038 - Write past buffer end via illegal user-defined Unicode property</dt> 
 
<dt>CVE-2023-47039 - Perl for Windows binary hijacking vulnerability</dt> 

</dl> 
<dl> 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5342delta - what is new for perl v5.34.2</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>CVE-2023-47038 - Write past buffer end via illegal user-defined Unicode property</dt> 
 
<dt>CVE-2023-47039 - Perl for Windows binary hijacking vulnerability</dt> 

</dl> 
<dl> 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5341delta - what is new for perl v5.34.1</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Testing</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 
<dd>Windows</dd>
</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5340delta - what is new for perl v5.34.0</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>Experimental Try/Catch Syntax</dt> 
 
<dt>&quot;qr/{,n}/&quot; is now accepted</dt> 

</dl> 
<dl> 
<dt>Blanks freely allowed within but adjacent to curly braces</dt> 
 
<dt>New octal syntax &quot;0o<i>ddddd</i>&quot;</dt> 
 
<dt>Performance Enhancements</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>New Modules and Pragmata</dt> 
 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>New Documentation</dt> 
 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>New Diagnostics</dt> 
 
<dt>Changes to Existing Diagnostics</dt> 

</dl> 
<dl> 
<dt>Utility Changes</dt> 

</dl> <dl> 
<dt>perl5db.pl (the debugger)</dt> 
<dd>New option: &quot;HistItemMinLength&quot;, Fix to &quot;i&quot; and &quot;l&quot; commands</dd>
</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
<dd>stadtx hash support has been removed, Configure, &quot;-Dusedefaultstrict&quot;</dd> 
<dt>Testing</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>New Platforms</dt> 
<dd>9front</dd> 
<dt>Updated Platforms</dt> 
<dd>Plan9, MacOS (Darwin)</dd> 
<dt>Discontinued Platforms</dt> 
<dd>Symbian</dd> 
<dt>Platform-Specific Notes</dt> 
<dd>DragonFlyBSD, Mac OS X, Windows, z/OS</dd>
</dl> 
<dl> 
<dt>Internal Changes</dt> 
 
<dt>Selected Bug Fixes</dt> 
<dd>pack/unpack format 'D' now works on all systems that could support it</dd> 
<dt>Known Problems</dt> 
 
<dt>Errata From Previous Releases</dt> 
 
<dt>Obituary</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5321delta - what is new for perl v5.32.1</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>New Documentation</dt> 
 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>Changes to Existing Diagnostics</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
 
<dt>Testing</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 
<dd>MacOS (Darwin), Minix</dd>
</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5320delta - what is new for perl v5.32.0</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>The isa Operator</dt> 
 
<dt>Unicode 13.0 is supported</dt> 
 
<dt>Chained comparisons capability</dt> 
 
<dt>New Unicode properties &quot;Identifier_Status&quot; and &quot;Identifier_Type&quot; supported</dt> 
 
<dt>It is now possible to write &quot;qr/\p{Name=...}/&quot;, or &quot;qr!\p{na=/(SMILING|GRINNING) FACE/}!&quot;</dt> 
 
<dt>Improvement of POSIX::mblen(), &quot;mbtowc&quot;, and &quot;wctomb&quot;</dt> 
 
<dt>Alpha assertions are no longer experimental</dt> 
 
<dt>Script runs are no longer experimental</dt> 
 
<dt>Feature checks are now faster</dt> 
 
<dt>Perl is now developed on GitHub</dt> 
 
<dt>Compiled patterns can now be dumped before optimization</dt> 

</dl> 
<dl> 
<dt>Security</dt> 

</dl> <dl> 
<dt>[CVE-2020-10543] Buffer overflow caused by a crafted regular expression</dt> 
 
<dt>[CVE-2020-10878] Integer overflow via malformed bytecode produced by a crafted regular expression</dt> 
 
<dt>[CVE-2020-12723] Buffer overflow caused by a crafted regular expression</dt> 
 
<dt>Additional Note</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>Certain pattern matching features are now prohibited in compiling Unicode property value wildcard subpatterns</dt> 
 
<dt>Unused functions &quot;POSIX::mbstowcs&quot; and &quot;POSIX::wcstombs&quot; are removed</dt> 
 
<dt>A bug fix for &quot;(?[...])&quot; may have caused some patterns to no longer compile</dt> 
 
<dt>&quot;\p{<i>user-defined</i>}&quot; properties now always override official Unicode ones</dt> 
 
<dt>Modifiable variables are no longer permitted in constants</dt> 
 
<dt>Use of &quot;vec&quot; on strings with code points above 0xFF is forbidden</dt> 
 
<dt>Use of code points over 0xFF in string bitwise operators</dt> 
 
<dt>Sys::Hostname::hostname() does not accept arguments</dt> 
 
<dt>Plain &quot;0&quot; string now treated as a number for range operator</dt> 
 
<dt>&quot;\K&quot; now disallowed in look-ahead and look-behind assertions</dt> 

</dl> 
<dl> 
<dt>Performance Enhancements</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 
 
<dt>Removed Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 
<dd>&quot;caller&quot;, &quot;__FILE__&quot;, &quot;__LINE__&quot;, &quot;return&quot;, &quot;open&quot;</dd>
</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>New Diagnostics</dt> 
 
<dt>Changes to Existing Diagnostics</dt> 

</dl> 
<dl> 
<dt>Utility Changes</dt> 

</dl> <dl> 
<dt>perlbug</dt> 
<dd>The bug tracker homepage URL now points to GitHub</dd> 
<dt>streamzip</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 

</dl> <dl> 
<dt><i>Configure</i></dt> 

</dl> 
<dl> 
<dt>Testing</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Discontinued Platforms</dt> 
<dd>Windows CE</dd> 
<dt>Platform-Specific Notes</dt> 
<dd>Linux, NetBSD 8.0, Windows, Solaris, VMS, z/OS</dd>
</dl> 
<dl> 
<dt>Internal Changes</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>Obituary</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5303delta - what is new for perl v5.30.3</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>[CVE-2020-10543] Buffer overflow caused by a crafted regular expression</dt> 
 
<dt>[CVE-2020-10878] Integer overflow via malformed bytecode produced by a crafted regular expression</dt> 
 
<dt>[CVE-2020-12723] Buffer overflow caused by a crafted regular expression</dt> 
 
<dt>Additional Note</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Testing</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5302delta - what is new for perl v5.30.2</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
 
<dt>Testing</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 
<dd>Windows</dd>
</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5301delta - what is new for perl v5.30.1</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
 
<dt>Testing</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 
<dd>Win32</dd>
</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5300delta - what is new for perl v5.30.0</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Notice</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>Limited variable length lookbehind in regular expression pattern matching is now experimentally supported</dt> 
 
<dt>The upper limit &quot;n&quot; specifiable in a regular expression quantifier of the form &quot;{m,n}&quot; has been doubled to 65534</dt> 
 
<dt>Unicode 12.1 is supported</dt> 
 
<dt>Wildcards in Unicode property value specifications are now partially supported</dt> 
 
<dt>qr'\N{name}' is now supported</dt> 
 
<dt>Turkic UTF-8 locales are now seamlessly supported</dt> 
 
<dt>It is now possible to compile perl to always use thread-safe locale operations</dt> 
 
<dt>Eliminate opASSIGN macro usage from core</dt> 
 
<dt>&quot;-Drv&quot; now means something on &quot;-DDEBUGGING&quot; builds</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>Assigning non-zero to $[ is fatal</dt> 
 
<dt>Delimiters must now be graphemes</dt> 
 
<dt>Some formerly deprecated uses of an unescaped left brace &quot;{&quot; in regular expression patterns are now illegal</dt> 
 
<dt>Previously deprecated <b>sysread()</b>/<b>syswrite()</b> on :utf8 handles is now fatal</dt> 
 
<dt><b>my()</b> in false conditional prohibited</dt> 
 
<dt>Fatalize $* and $#</dt> 
 
<dt>Fatalize unqualified use of <b>dump()</b></dt> 
 
<dt>Remove <b>File::Glob::glob()</b></dt> 
 
<dt>pack() no longer can return malformed UTF-8</dt> 
 
<dt>Any set of digits in the Common script are legal in a script run of another script</dt> 
 
<dt>JSON::PP enables allow_nonref by default</dt> 

</dl> 
<dl> 
<dt>Deprecations</dt> 

</dl> <dl> 
<dt>In XS code, use of various macros dealing with UTF-8</dt> 

</dl> 
<dl> 
<dt>Performance Enhancements</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 
 
<dt>Removed Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>Changes to Existing Diagnostics</dt> 

</dl> 
<dl> 
<dt>Utility Changes</dt> 

</dl> <dl> 
<dt>xsubpp</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
 
<dt>Testing</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 
<dd>HP-UX 11.11, Mac OS X, Minix3, Cygwin, Win32 Mingw, Windows</dd>
</dl> 
<dl> 
<dt>Internal Changes</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5283delta - what is new for perl v5.28.3</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>[CVE-2020-10543] Buffer overflow caused by a crafted regular expression</dt> 
 
<dt>[CVE-2020-10878] Integer overflow via malformed bytecode produced by a crafted regular expression</dt> 
 
<dt>[CVE-2020-12723] Buffer overflow caused by a crafted regular expression</dt> 
 
<dt>Additional Note</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Testing</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5282delta - what is new for perl v5.28.2</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>Any set of digits in the Common script are legal in a script run of another script</dt> 

</dl> 
<dl> 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 
<dd>Windows, Mac OS X</dd>
</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5281delta - what is new for perl v5.28.1</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>[CVE-2018-18311] Integer overflow leading to buffer overflow and segmentation fault</dt> 
 
<dt>[CVE-2018-18312] Heap-buffer-overflow write in S_regatom (regcomp.c)</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5280delta - what is new for perl v5.28.0</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>Unicode 10.0 is supported</dt> 
 
<dt>&quot;delete&quot; on key/value hash slices</dt> 
 
<dt>Experimentally, there are now alphabetic synonyms for some regular expression assertions</dt> 
 
<dt>Mixed Unicode scripts are now detectable</dt> 
 
<dt>In-place editing with &quot;perl -i&quot; is now safer</dt> 
 
<dt>Initialisation of aggregate state variables</dt> 
 
<dt>Full-size inode numbers</dt> 
 
<dt>The &quot;sprintf&quot; %j format size modifier is now available with pre-C99 compilers</dt> 
 
<dt>Close-on-exec flag set atomically</dt> 
 
<dt>String- and number-specific bitwise ops are no longer experimental</dt> 
 
<dt>Locales are now thread-safe on systems that support them</dt> 
 
<dt>New read-only predefined variable &quot;${^SAFE_LOCALES}&quot;</dt> 

</dl> 
<dl> 
<dt>Security</dt> 

</dl> <dl> 
<dt>[CVE-2017-12837] Heap buffer overflow in regular expression compiler</dt> 
 
<dt>[CVE-2017-12883] Buffer over-read in regular expression parser</dt> 
 
<dt>[CVE-2017-12814] $ENV{$key} stack buffer overflow on Windows</dt> 
 
<dt>Default Hash Function Change</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>Subroutine attribute and signature order</dt> 
 
<dt>Comma-less variable lists in formats are no longer allowed</dt> 
 
<dt>The &quot;:locked&quot; and &quot;:unique&quot; attributes have been removed</dt> 
 
<dt>&quot;\N{}&quot; with nothing between the braces is now illegal</dt> 
 
<dt>Opening the same symbol as both a file and directory handle is no longer allowed</dt> 
 
<dt>Use of bare &quot;&lt;&lt;&quot; to mean &quot;&lt;&lt;&quot;&quot;&quot; is no longer allowed</dt> 
 
<dt>Setting $/ to a reference to a non-positive integer no longer allowed</dt> 
 
<dt>Unicode code points with values exceeding &quot;IV_MAX&quot; are now fatal</dt> 
 
<dt>The &quot;B::OP::terse&quot; method has been removed</dt> 
 
<dt>Use of inherited AUTOLOAD for non-methods is no longer allowed</dt> 
 
<dt>Use of strings with code points over 0xFF is not allowed for bitwise string operators</dt> 
 
<dt>Setting &quot;${^ENCODING}&quot; to a defined value is now illegal</dt> 
 
<dt>Backslash no longer escapes colon in PATH for the &quot;-S&quot; switch</dt> 
 
<dt>the -DH (DEBUG_H) misfeature has been removed</dt> 
 
<dt>Yada-yada is now strictly a statement</dt> 
 
<dt>Sort algorithm can no longer be specified</dt> 
 
<dt>Over-radix digits in floating point literals</dt> 
 
<dt>Return type of unpackstring()</dt> 

</dl> 
<dl> 
<dt>Deprecations</dt> 

</dl> <dl> 
<dt>Use of &quot;vec&quot; on strings with code points above 0xFF is deprecated</dt> 
 
<dt>Some uses of unescaped &quot;{&quot; in regexes are no longer fatal</dt> 
 
<dt>Use of unescaped &quot;{&quot; immediately after a &quot;(&quot; in regular expression patterns is deprecated</dt> 
 
<dt>Assignment to $[ will be fatal in Perl 5.30</dt> 
 
<dt><b>hostname()</b> won't accept arguments in Perl 5.32</dt> 
 
<dt>Module removals</dt> 
<dd>B::Debug, Locale::Codes and its associated Country, Currency and Language modules</dd>
</dl> 
<dl> 
<dt>Performance Enhancements</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Removal of use vars</dt> 
 
<dt>Use of DynaLoader changed to XSLoader in many modules</dt> 
 
<dt>Updated Modules and Pragmata</dt> 
 
<dt>Removed Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 
<dd>&quot;Variable length lookbehind not implemented in regex m/%s/&quot; in perldiag, &quot;Use of state $_ is experimental&quot; in perldiag</dd>
</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>New Diagnostics</dt> 
 
<dt>Changes to Existing Diagnostics</dt> 

</dl> 
<dl> 
<dt>Utility Changes</dt> 

</dl> <dl> 
<dt>perlbug</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
<dd>C89 requirement, New probes, HAS_BUILTIN_ADD_OVERFLOW, HAS_BUILTIN_MUL_OVERFLOW, HAS_BUILTIN_SUB_OVERFLOW, HAS_THREAD_SAFE_NL_LANGINFO_L, HAS_LOCALECONV_L, HAS_MBRLEN, HAS_MBRTOWC, HAS_MEMRCHR, HAS_NANOSLEEP, HAS_STRNLEN, HAS_STRTOLD_L, I_WCHAR</dd> 
<dt>Testing</dt> 
 
<dt>Packaging</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Discontinued Platforms</dt> 
<dd>PowerUX / Power MAX OS</dd> 
<dt>Platform-Specific Notes</dt> 
<dd>CentOS, Cygwin, Darwin, FreeBSD, VMS, Windows</dd>
</dl> 
<dl> 
<dt>Internal Changes</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5263delta - what is new for perl v5.26.3</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>[CVE-2018-12015] Directory traversal in module Archive::Tar</dt> 
 
<dt>[CVE-2018-18311] Integer overflow leading to buffer overflow and segmentation fault</dt> 
 
<dt>[CVE-2018-18312] Heap-buffer-overflow write in S_regatom (regcomp.c)</dt> 
 
<dt>[CVE-2018-18313] Heap-buffer-overflow read in S_grok_bslash_N (regcomp.c)</dt> 
 
<dt>[CVE-2018-18314] Heap-buffer-overflow write in S_regatom (regcomp.c)</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>New Diagnostics</dt> 
 
<dt>Changes to Existing Diagnostics</dt> 

</dl> 
<dl> 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5262delta - what is new for perl v5.26.2</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>[CVE-2018-6797] heap-buffer-overflow (WRITE of size 1) in S_regatom (regcomp.c)</dt> 
 
<dt>[CVE-2018-6798] Heap-buffer-overflow in Perl__byte_dump_string (utf8.c)</dt> 
 
<dt>[CVE-2018-6913] heap-buffer-overflow in S_pack_rec</dt> 
 
<dt>Assertion failure in Perl__core_swash_init (utf8.c)</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 
<dd>Windows</dd>
</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5261delta - what is new for perl v5.26.1</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>[CVE-2017-12837] Heap buffer overflow in regular expression compiler</dt> 
 
<dt>[CVE-2017-12883] Buffer over-read in regular expression parser</dt> 
 
<dt>[CVE-2017-12814] $ENV{$key} stack buffer overflow on Windows</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 
<dd>FreeBSD, Windows</dd>
</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5260delta - what is new for perl v5.26.0</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Notice</dt> 
<dd>&quot;.&quot; no longer in @INC, &quot;do&quot; may now warn, In regular expression patterns, a literal left brace &quot;{&quot; should be escaped</dd> 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>Lexical subroutines are no longer experimental</dt> 
 
<dt>Indented Here-documents</dt> 
 
<dt>New regular expression modifier &quot;/xx&quot;</dt> 
 
<dt>&quot;@{^CAPTURE}&quot;, &quot;%{^CAPTURE}&quot;, and &quot;%{^CAPTURE_ALL}&quot;</dt> 
 
<dt>Declaring a reference to a variable</dt> 
 
<dt>Unicode 9.0 is now supported</dt> 
 
<dt>Use of &quot;\p{<i>script</i>}&quot; uses the improved Script_Extensions property</dt> 
 
<dt>Perl can now do default collation in UTF-8 locales on platforms that support it</dt> 
 
<dt>Better locale collation of strings containing embedded &quot;NUL&quot; characters</dt> 
 
<dt>&quot;CORE&quot; subroutines for hash and array functions callable via reference</dt> 
 
<dt>New Hash Function For 64-bit Builds</dt> 

</dl> 
<dl> 
<dt>Security</dt> 

</dl> <dl> 
<dt>Removal of the current directory (&quot;.&quot;) from @INC</dt> 
<dd><i>Configure -Udefault_inc_excludes_dot</i>, &quot;PERL_USE_UNSAFE_INC&quot;, A new deprecation warning issued by &quot;do&quot;, Script authors, Installing and using CPAN modules, Module Authors</dd> 
<dt>Escaped colons and relative paths in PATH</dt> 
 
<dt>New &quot;-Di&quot; switch is now required for PerlIO debugging output</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>Unescaped literal &quot;{&quot; characters in regular expression patterns are no longer permissible</dt> 
 
<dt>scalar(%hash) return signature changed</dt> 
 
<dt>&quot;keys&quot; returned from an lvalue subroutine</dt> 
 
<dt>The &quot;${^ENCODING}&quot; facility has been removed</dt> 
 
<dt>POSIX::tmpnam() has been removed</dt> 
 
<dt>require ::Foo::Bar is now illegal</dt> 
 
<dt>Literal control character variable names are no longer permissible</dt> 
 
<dt>&quot;NBSP&quot; is no longer permissible in &quot;\N{...}&quot;</dt> 

</dl> 
<dl> 
<dt>Deprecations</dt> 

</dl> <dl> 
<dt>String delimiters that aren't stand-alone graphemes are now deprecated</dt> 
 
<dt>&quot;\c<i>X</i>&quot; that maps to a printable is no longer deprecated</dt> 

</dl> 
<dl> 
<dt>Performance Enhancements</dt> 
<dd>New Faster Hash Function on 64 bit builds, readline is faster</dd> 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>New Documentation</dt> 
 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>New Diagnostics</dt> 
 
<dt>Changes to Existing Diagnostics</dt> 

</dl> 
<dl> 
<dt>Utility Changes</dt> 

</dl> <dl> 
<dt><i>c2ph</i> and <i>pstruct</i></dt> 
 
<dt><i>Porting/pod_lib.pl</i></dt> 
 
<dt><i>Porting/sync-with-cpan</i></dt> 
 
<dt><i>perf/benchmarks</i></dt> 
 
<dt><i>Porting/checkAUTHORS.pl</i></dt> 
 
<dt><i>t/porting/regen.t</i></dt> 
 
<dt><i>utils/h2xs.PL</i></dt> 
 
<dt>perlbug</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
 
<dt>Testing</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>New Platforms</dt> 
<dd>NetBSD/VAX</dd> 
<dt>Platform-Specific Notes</dt> 
<dd>Darwin, EBCDIC, HP-UX, Hurd, VAX, VMS, Windows, Linux, OpenBSD 6, FreeBSD, DragonFly BSD</dd>
</dl> 
<dl> 
<dt>Internal Changes</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>Known Problems</dt> 
 
<dt>Errata From Previous Releases</dt> 
 
<dt>Obituary</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>Give Thanks</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5244delta - what is new for perl v5.24.4</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>[CVE-2018-6797] heap-buffer-overflow (WRITE of size 1) in S_regatom (regcomp.c)</dt> 
 
<dt>[CVE-2018-6798] Heap-buffer-overflow in Perl__byte_dump_string (utf8.c)</dt> 
 
<dt>[CVE-2018-6913] heap-buffer-overflow in S_pack_rec</dt> 
 
<dt>Assertion failure in Perl__core_swash_init (utf8.c)</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5243delta - what is new for perl v5.24.3</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>[CVE-2017-12837] Heap buffer overflow in regular expression compiler</dt> 
 
<dt>[CVE-2017-12883] Buffer over-read in regular expression parser</dt> 
 
<dt>[CVE-2017-12814] $ENV{$key} stack buffer overflow on Windows</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 
<dd>VMS, Windows</dd>
</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5242delta - what is new for perl v5.24.2</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>Improved handling of '.' in @INC in base.pm</dt> 
 
<dt>&quot;Escaped&quot; colons and relative paths in PATH</dt> 

</dl> 
<dl> 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5241delta - what is new for perl v5.24.1</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt><b>-Di</b> switch is now required for PerlIO debugging output</dt> 
 
<dt>Core modules and tools no longer search <i>&quot;.&quot;</i> for optional modules</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Testing</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5240delta - what is new for perl v5.24.0</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>Postfix dereferencing is no longer experimental</dt> 
 
<dt>Unicode 8.0 is now supported</dt> 
 
<dt>perl will now croak when closing an in-place output file fails</dt> 
 
<dt>New &quot;\b{lb}&quot; boundary in regular expressions</dt> 
 
<dt>&quot;qr/(?[ ])/&quot; now works in UTF-8 locales</dt> 
 
<dt>Integer shift (&quot;&lt;&lt;&quot; and &quot;&gt;&gt;&quot;) now more explicitly defined</dt> 
 
<dt>printf and sprintf now allow reordered precision arguments</dt> 
 
<dt>More fields provided to &quot;sigaction&quot; callback with &quot;SA_SIGINFO&quot;</dt> 
 
<dt>Hashbang redirection to Perl 6</dt> 

</dl> 
<dl> 
<dt>Security</dt> 

</dl> <dl> 
<dt>Set proper umask before calling <a href="/docs/linux/man/3-mkstemp/">mkstemp</a>(3)</dt> 
 
<dt>Fix out of boundary access in Win32 path handling</dt> 
 
<dt>Fix loss of taint in canonpath</dt> 
 
<dt>Avoid accessing uninitialized memory in win32 crypt()</dt> 
 
<dt>Remove duplicate environment variables from &quot;environ&quot;</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>The &quot;autoderef&quot; feature has been removed</dt> 
 
<dt>Lexical $_ has been removed</dt> 
 
<dt>&quot;qr/\b{wb}/&quot; is now tailored to Perl expectations</dt> 
 
<dt>Regular expression compilation errors</dt> 
 
<dt>&quot;qr/\N{}/&quot; now disallowed under &quot;use re &quot;strict&quot;&quot;</dt> 
 
<dt>Nested declarations are now disallowed</dt> 
 
<dt>The &quot;/\C/&quot; character class has been removed</dt> 
 
<dt>chdir('') no longer chdirs home</dt> 
 
<dt>ASCII characters in variable names must now be all visible</dt> 
 
<dt>An off by one issue in $Carp::MaxArgNums has been fixed</dt> 
 
<dt>Only blanks and tabs are now allowed within &quot;[...]&quot; within &quot;(?[...])&quot;</dt> 

</dl> 
<dl> 
<dt>Deprecations</dt> 

</dl> <dl> 
<dt>Using code points above the platform's &quot;IV_MAX&quot; is now deprecated</dt> 
 
<dt>Doing bitwise operations on strings containing code points above 0xFF is deprecated</dt> 
 
<dt>sysread(), syswrite(), recv() and send() are deprecated on :utf8 handles</dt> 

</dl> 
<dl> 
<dt>Performance Enhancements</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>New Diagnostics</dt> 
 
<dt>Changes to Existing Diagnostics</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
 
<dt>Testing</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 
<dd>AmigaOS, Cygwin, EBCDIC, UTF-EBCDIC extended, EBCDIC cmp() and sort() fixed for UTF-EBCDIC strings, EBCDIC &quot;tr///&quot; and &quot;y///&quot; fixed for &quot;\N{}&quot;, and &quot;use utf8&quot; ranges, FreeBSD, IRIX, MacOS X, Solaris, Tru64, VMS, Win32, ppc64el, floating point</dd>
</dl> 
<dl> 
<dt>Internal Changes</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5224delta - what is new for perl v5.22.4</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>Improved handling of '.' in @INC in base.pm</dt> 
 
<dt>&quot;Escaped&quot; colons and relative paths in PATH</dt> 

</dl> 
<dl> 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5223delta - what is new for perl v5.22.3</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt><b>-Di</b> switch is now required for PerlIO debugging output</dt> 
 
<dt>Core modules and tools no longer search <i>&quot;.&quot;</i> for optional modules</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Testing</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5222delta - what is new for perl v5.22.2</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>Fix out of boundary access in Win32 path handling</dt> 
 
<dt>Fix loss of taint in canonpath()</dt> 
 
<dt>Set proper umask before calling <a href="/docs/linux/man/3-mkstemp/">mkstemp</a>(3)</dt> 
 
<dt>Avoid accessing uninitialized memory in Win32 crypt()</dt> 
 
<dt>Remove duplicate environment variables from &quot;environ&quot;</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 
<dd>Darwin, OS X/Darwin, ppc64el, Tru64</dd>
</dl> 
<dl> 
<dt>Internal Changes</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5221delta - what is new for perl v5.22.1</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>Bounds Checking Constructs</dt> 

</dl> 
<dl> 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>Changes to Existing Diagnostics</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 
<dd>IRIX</dd>
</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5220delta - what is new for perl v5.22.0</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>New bitwise operators</dt> 
 
<dt>New double-diamond operator</dt> 
 
<dt>New &quot;\b&quot; boundaries in regular expressions</dt> 
 
<dt>Non-Capturing Regular Expression Flag</dt> 
 
<dt>&quot;use re 'strict'&quot;</dt> 
 
<dt>Unicode 7.0 (with correction) is now supported</dt> 
 
<dt>&quot;use locale&quot; can restrict which locale categories are affected</dt> 
 
<dt>Perl now supports POSIX 2008 locale currency additions</dt> 
 
<dt>Better heuristics on older platforms for determining locale UTF-8ness</dt> 
 
<dt>Aliasing via reference</dt> 
 
<dt>&quot;prototype&quot; with no arguments</dt> 
 
<dt>New &quot;:const&quot; subroutine attribute</dt> 
 
<dt>&quot;fileno&quot; now works on directory handles</dt> 
 
<dt>List form of pipe open implemented for Win32</dt> 
 
<dt>Assignment to list repetition</dt> 
 
<dt>Infinity and NaN (not-a-number) handling improved</dt> 
 
<dt>Floating point parsing has been improved</dt> 
 
<dt>Packing infinity or not-a-number into a character is now fatal</dt> 
 
<dt>Experimental C Backtrace API</dt> 

</dl> 
<dl> 
<dt>Security</dt> 

</dl> <dl> 
<dt>Perl is now compiled with &quot;-fstack-protector-strong&quot; if available</dt> 
 
<dt>The Safe module could allow outside packages to be replaced</dt> 
 
<dt>Perl is now always compiled with &quot;-D_FORTIFY_SOURCE=2&quot; if available</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>Subroutine signatures moved before attributes</dt> 
 
<dt>&quot;&amp;&quot; and &quot;\&amp;&quot; prototypes accepts only subs</dt> 
 
<dt>&quot;use encoding&quot; is now lexical</dt> 
 
<dt>List slices returning empty lists</dt> 
 
<dt>&quot;\N{}&quot; with a sequence of multiple spaces is now a fatal error</dt> 
 
<dt>&quot;use UNIVERSAL '...'&quot; is now a fatal error</dt> 
 
<dt>In double-quotish &quot;\c<i>X</i>&quot;, <i>X</i> must now be a printable ASCII character</dt> 
 
<dt>Splitting the tokens &quot;(?&quot; and &quot;(*&quot; in regular expressions is now a fatal compilation error</dt> 
 
<dt>&quot;qr/foo/x&quot; now ignores all Unicode pattern white space</dt> 
 
<dt>Comment lines within &quot;(?[ ])&quot; are now ended only by a &quot;\n&quot;</dt> 
 
<dt>&quot;(?[...])&quot; operators now follow standard Perl precedence</dt> 
 
<dt>Omitting &quot;%&quot; and &quot;@&quot; on hash and array names is no longer permitted</dt> 
 
<dt>&quot;$!&quot; text is now in English outside the scope of &quot;use locale&quot;</dt> 
 
<dt>&quot;$!&quot; text will be returned in UTF-8 when appropriate</dt> 
 
<dt>Support for &quot;?PATTERN?&quot; without explicit operator has been removed</dt> 
 
<dt>defined(@array) and defined(%hash) are now fatal errors</dt> 
 
<dt>Using a hash or an array as a reference are now fatal errors</dt> 
 
<dt>Changes to the &quot;*&quot; prototype</dt> 

</dl> 
<dl> 
<dt>Deprecations</dt> 

</dl> <dl> 
<dt>Setting &quot;${^ENCODING}&quot; to anything but &quot;undef&quot;</dt> 
 
<dt>Use of non-graphic characters in single-character variable names</dt> 
 
<dt>Inlining of &quot;sub () { $var }&quot; with observable side-effects</dt> 
 
<dt>Use of multiple &quot;/x&quot; regexp modifiers</dt> 
 
<dt>Using a NO-BREAK space in a character alias for &quot;\N{...}&quot; is now deprecated</dt> 
 
<dt>A literal &quot;{&quot; should now be escaped in a pattern</dt> 
 
<dt>Making all warnings fatal is discouraged</dt> 

</dl> 
<dl> 
<dt>Performance Enhancements</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 
 
<dt>Removed Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>New Documentation</dt> 
 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>New Diagnostics</dt> 
 
<dt>Changes to Existing Diagnostics</dt> 
 
<dt>Diagnostic Removals</dt> 

</dl> 
<dl> 
<dt>Utility Changes</dt> 

</dl> <dl> 
<dt><i>find2perl</i>, <i>s2p</i> and <i>a2p</i> removal</dt> 
 
<dt>h2ph</dt> 
 
<dt>encguess</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
 
<dt>Testing</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Regained Platforms</dt> 
<dd>IRIX and Tru64 platforms are working again, z/OS running EBCDIC Code Page 1047</dd> 
<dt>Discontinued Platforms</dt> 
<dd>NeXTSTEP/OPENSTEP</dd> 
<dt>Platform-Specific Notes</dt> 
<dd>EBCDIC, HP-UX, Android, VMS, Win32, OpenBSD, Solaris</dd>
</dl> 
<dl> 
<dt>Internal Changes</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>Known Problems</dt> 
 
<dt>Obituary</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5203delta - what is new for perl v5.20.3</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Utility Changes</dt> 

</dl> <dl> 
<dt>h2ph</dt> 

</dl> 
<dl> 
<dt>Testing</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 
<dd>Win32</dd>
</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5202delta - what is new for perl v5.20.2</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>New Documentation</dt> 
 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>Changes to Existing Diagnostics</dt> 

</dl> 
<dl> 
<dt>Testing</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Regained Platforms</dt> 

</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Known Problems</dt> 
 
<dt>Errata From Previous Releases</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5201delta - what is new for perl v5.20.1</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Performance Enhancements</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>Changes to Existing Diagnostics</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 
<dd>Android, OpenBSD, Solaris, VMS, Windows</dd>
</dl> 
<dl> 
<dt>Internal Changes</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5200delta - what is new for perl v5.20.0</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>Experimental Subroutine signatures</dt> 
 
<dt>&quot;sub&quot;s now take a &quot;prototype&quot; attribute</dt> 
 
<dt>More consistent prototype parsing</dt> 
 
<dt>&quot;rand&quot; now uses a consistent random number generator</dt> 
 
<dt>New slice syntax</dt> 
 
<dt>Experimental Postfix Dereferencing</dt> 
 
<dt>Unicode 6.3 now supported</dt> 
 
<dt>New &quot;\p{Unicode}&quot; regular expression pattern property</dt> 
 
<dt>Better 64-bit support</dt> 
 
<dt>&quot;use locale&quot; now works on UTF-8 locales</dt> 
 
<dt>&quot;use locale&quot; now compiles on systems without locale ability</dt> 
 
<dt>More locale initialization fallback options</dt> 
 
<dt>&quot;-DL&quot; runtime option now added for tracing locale setting</dt> 
 
<dt><b>-F</b> now implies <b>-a</b> and <b>-a</b> implies <b>-n</b></dt> 
 
<dt>$a and $b warnings exemption</dt> 

</dl> 
<dl> 
<dt>Security</dt> 

</dl> <dl> 
<dt>Avoid possible read of <b>free()</b>d memory during parsing</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>&quot;do&quot; can no longer be used to call subroutines</dt> 
 
<dt>Quote-like escape changes</dt> 
 
<dt>Tainting happens under more circumstances; now conforms to documentation</dt> 
 
<dt>&quot;\p{}&quot;, &quot;\P{}&quot; matching has changed for non-Unicode code points.</dt> 
 
<dt>&quot;\p{All}&quot; has been expanded to match all possible code points</dt> 
 
<dt>Data::Dumper's output may change</dt> 
 
<dt>Locale decimal point character no longer leaks outside of &quot;use locale&quot; scope</dt> 
 
<dt>Assignments of Windows sockets error codes to $! now prefer <i>errno.h</i> values over <b>WSAGetLastError()</b> values</dt> 
 
<dt>Functions &quot;PerlIO_vsprintf&quot; and &quot;PerlIO_sprintf&quot; have been removed</dt> 

</dl> 
<dl> 
<dt>Deprecations</dt> 

</dl> <dl> 
<dt>The &quot;/\C/&quot; character class</dt> 
 
<dt>Literal control characters in variable names</dt> 
 
<dt>References to non-integers and non-positive integers in $/</dt> 
 
<dt>Character matching routines in POSIX</dt> 
 
<dt>Interpreter-based threads are now <i>discouraged</i></dt> 
 
<dt>Module removals</dt> 
<dd>CGI and its associated CGI:: packages, inc::latest, Package::Constants, Module::Build and its associated Module::Build:: packages</dd> 
<dt>Utility removals</dt> 
<dd>find2perl, s2p, a2p</dd>
</dl> 
<dl> 
<dt>Performance Enhancements</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>New Modules and Pragmata</dt> 
 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>New Documentation</dt> 
 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>New Diagnostics</dt> 
 
<dt>Changes to Existing Diagnostics</dt> 

</dl> 
<dl> 
<dt>Utility Changes</dt> 
 
<dt>Configuration and Compilation</dt> 
 
<dt>Testing</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>New Platforms</dt> 
<dd>Android, Bitrig, FreeMiNT, Synology</dd> 
<dt>Discontinued Platforms</dt> 
<dd>&quot;sfio&quot;, AT&amp;T 3b1, DG/UX, EBCDIC</dd> 
<dt>Platform-Specific Notes</dt> 
<dd>Cygwin, GNU/Hurd, Linux, Mac OS, MidnightBSD, Mixed-endian platforms, VMS, Win32, WinCE</dd>
</dl> 
<dl> 
<dt>Internal Changes</dt> 
 
<dt>Selected Bug Fixes</dt> 

</dl> <dl> 
<dt>Regular Expressions</dt> 
 
<dt>Perl 5 Debugger and -d</dt> 
 
<dt>Lexical Subroutines</dt> 
 
<dt>Everything Else</dt> 

</dl> 
<dl> 
<dt>Known Problems</dt> 
 
<dt>Obituary</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5184delta - what is new for perl v5.18.4</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 
<dd>Win32</dd>
</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5182delta - what is new for perl v5.18.2</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5181delta - what is new for perl v5.18.1</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 
<dd>AIX, MidnightBSD</dd>
</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5180delta - what is new for perl v5.18.0</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>New mechanism for experimental features</dt> 
 
<dt>Hash overhaul</dt> 
 
<dt>Upgrade to Unicode 6.2</dt> 
 
<dt>Character name aliases may now include non-Latin1-range characters</dt> 
 
<dt>New DTrace probes</dt> 
 
<dt>&quot;${^LAST_FH}&quot;</dt> 
 
<dt>Regular Expression Set Operations</dt> 
 
<dt>Lexical subroutines</dt> 
 
<dt>Computed Labels</dt> 
 
<dt>More CORE:: subs</dt> 
 
<dt>&quot;kill&quot; with negative signal names</dt> 

</dl> 
<dl> 
<dt>Security</dt> 

</dl> <dl> 
<dt>See also: hash overhaul</dt> 
 
<dt>&quot;Storable&quot; security warning in documentation</dt> 
 
<dt>&quot;Locale::Maketext&quot; allowed code injection via a malicious template</dt> 
 
<dt>Avoid calling memset with a negative count</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>See also: hash overhaul</dt> 
 
<dt>An unknown character name in &quot;\N{...}&quot; is now a syntax error</dt> 
 
<dt>Formerly deprecated characters in &quot;\N{}&quot; character name aliases are now errors</dt> 
 
<dt>&quot;\N{BELL}&quot; now refers to U+1F514 instead of U+0007</dt> 
 
<dt>New Restrictions in Multi-Character Case-Insensitive Matching in Regular Expression Bracketed Character Classes</dt> 
 
<dt>Explicit rules for variable names and identifiers</dt> 
 
<dt>Vertical tabs are now whitespace</dt> 
 
<dt>&quot;/(?{})/&quot; and &quot;/(??{})/&quot; have been heavily reworked</dt> 
 
<dt>Stricter parsing of substitution replacement</dt> 
 
<dt>&quot;given&quot; now aliases the global $_</dt> 
 
<dt>The smartmatch family of features are now experimental</dt> 
 
<dt>Lexical $_ is now experimental</dt> 
 
<dt><b>readline()</b> with &quot;$/ = \N&quot; now reads N characters, not N bytes</dt> 
 
<dt>Overridden &quot;glob&quot; is now passed one argument</dt> 
 
<dt>Here doc parsing</dt> 
 
<dt>Alphanumeric operators must now be separated from the closing delimiter of regular expressions</dt> 
 
<dt>qw(...) can no longer be used as parentheses</dt> 
 
<dt>Interaction of lexical and default warnings</dt> 
 
<dt>&quot;state sub&quot; and &quot;our sub&quot;</dt> 
 
<dt>Defined values stored in environment are forced to byte strings</dt> 
 
<dt>&quot;require&quot; dies for unreadable files</dt> 
 
<dt>&quot;gv_fetchmeth_*&quot; and SUPER</dt> 
 
<dt>&quot;split&quot;'s first argument is more consistently interpreted</dt> 

</dl> 
<dl> 
<dt>Deprecations</dt> 

</dl> <dl> 
<dt>Module removals</dt> 
<dd>encoding, Archive::Extract, B::Lint, B::Lint::Debug, CPANPLUS and all included &quot;CPANPLUS::*&quot; modules, Devel::InnerPackage, Log::Message, Log::Message::Config, Log::Message::Handlers, Log::Message::Item, Log::Message::Simple, Module::Pluggable, Module::Pluggable::Object, Object::Accessor, Pod::LaTeX, Term::UI, Term::UI::History</dd> 
<dt>Deprecated Utilities</dt> 
<dd>cpanp, &quot;cpanp-run-perl&quot;, cpan2dist, pod2latex</dd> 
<dt>PL_sv_objcount</dt> 
 
<dt>Five additional characters should be escaped in patterns with &quot;/x&quot;</dt> 
 
<dt>User-defined charnames with surprising whitespace</dt> 
 
<dt>Various XS-callable functions are now deprecated</dt> 
 
<dt>Certain rare uses of backslashes within regexes are now deprecated</dt> 
 
<dt>Splitting the tokens &quot;(?&quot; and &quot;(*&quot; in regular expressions</dt> 
 
<dt>Pre-PerlIO IO implementations</dt> 

</dl> 
<dl> 
<dt>Future Deprecations</dt> 
<dd>DG/UX, NeXT</dd> 
<dt>Performance Enhancements</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>New Modules and Pragmata</dt> 
 
<dt>Updated Modules and Pragmata</dt> 
 
<dt>Removed Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>Changes to Existing Documentation</dt> 
 
<dt>New Diagnostics</dt> 
 
<dt>Changes to Existing Diagnostics</dt> 

</dl> 
<dl> 
<dt>Utility Changes</dt> 
 
<dt>Configuration and Compilation</dt> 
 
<dt>Testing</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Discontinued Platforms</dt> 
<dd>BeOS, UTS Global, VM/ESA, MPE/IX, EPOC, Rhapsody</dd> 
<dt>Platform-Specific Notes</dt> 

</dl> 
<dl> 
<dt>Internal Changes</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>Known Problems</dt> 
 
<dt>Obituary</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5163delta - what is new for perl v5.16.3</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Core Enhancements</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>CVE-2013-1667: memory exhaustion with arbitrary hash keys</dt> 
 
<dt>wrap-around with IO on long strings</dt> 
 
<dt>memory leak in Encode</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Deprecations</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Known Problems</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5162delta - what is new for perl v5.16.2</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
<dd>configuration should no longer be confused by ls colorization</dd> 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 
<dd>AIX</dd>
</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
<dd>fix /\h/ equivalence with /[\h]/</dd> 
<dt>Known Problems</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5161delta - what is new for perl v5.16.1</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>an off-by-two error in Scalar-List-Util has been fixed</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 
<dd>VMS</dd>
</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Known Problems</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5160delta - what is new for perl v5.16.0</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Notice</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>&quot;use <i>VERSION</i>&quot;</dt> 
 
<dt>&quot;__SUB__&quot;</dt> 
 
<dt>New and Improved Built-ins</dt> 
 
<dt>Unicode Support</dt> 
 
<dt>XS Changes</dt> 
 
<dt>Changes to Special Variables</dt> 
 
<dt>Debugger Changes</dt> 
 
<dt>The &quot;CORE&quot; Namespace</dt> 
 
<dt>Other Changes</dt> 

</dl> 
<dl> 
<dt>Security</dt> 

</dl> <dl> 
<dt>Use is_utf8_char_buf() and not is_utf8_char()</dt> 
 
<dt>Malformed UTF-8 input could cause attempts to read beyond the end of the buffer</dt> 
 
<dt>File::Glob::bsd_glob() memory error with GLOB_ALTDIRFUNC (CVE-2011-2728)</dt> 
 
<dt>Privileges are now set correctly when assigning to $(</dt> 

</dl> 
<dl> 
<dt>Deprecations</dt> 

</dl> <dl> 
<dt>Don't read the Unicode data base files in <i>lib/unicore</i></dt> 
 
<dt>XS functions is_utf8_char(), utf8_to_uvchr() and utf8_to_uvuni()</dt> 

</dl> 
<dl> 
<dt>Future Deprecations</dt> 

</dl> <dl> 
<dt>Core Modules</dt> 
 
<dt>Platforms with no supporting programmers</dt> 
 
<dt>Other Future Deprecations</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>Special blocks called in void context</dt> 
 
<dt>The &quot;overloading&quot; pragma and regexp objects</dt> 
 
<dt>Two XS typemap Entries removed</dt> 
 
<dt>Unicode 6.1 has incompatibilities with Unicode 6.0</dt> 
 
<dt>Borland compiler</dt> 
 
<dt>Certain deprecated Unicode properties are no longer supported by default</dt> 
 
<dt>Dereferencing IO thingies as typeglobs</dt> 
 
<dt>User-defined case-changing operations</dt> 
 
<dt>XSUBs are now 'static'</dt> 
 
<dt>Weakening read-only references</dt> 
 
<dt>Tying scalars that hold typeglobs</dt> 
 
<dt>IPC::Open3 no longer provides xfork(), xclose_on_exec() and xpipe_anon()</dt> 
 
<dt>$$ no longer caches PID</dt> 
 
<dt>$$ and getppid() no longer emulate POSIX semantics under LinuxThreads</dt> 
 
<dt>$&lt;, $&gt;, $( and $) are no longer cached</dt> 
 
<dt>Which Non-ASCII characters get quoted by &quot;quotemeta&quot; and &quot;\Q&quot; has changed</dt> 

</dl> 
<dl> 
<dt>Performance Enhancements</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Deprecated Modules</dt> 
<dd>Version::Requirements</dd> 
<dt>New Modules and Pragmata</dt> 
 
<dt>Updated Modules and Pragmata</dt> 
 
<dt>Removed Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>New Documentation</dt> 
 
<dt>Changes to Existing Documentation</dt> 
 
<dt>Removed Documentation</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>New Diagnostics</dt> 
 
<dt>Removed Errors</dt> 
 
<dt>Changes to Existing Diagnostics</dt> 

</dl> 
<dl> 
<dt>Utility Changes</dt> 
 
<dt>Configuration and Compilation</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>Platform-Specific Notes</dt> 

</dl> 
<dl> 
<dt>Internal Changes</dt> 
 
<dt>Selected Bug Fixes</dt> 

</dl> <dl> 
<dt>Array and hash</dt> 
 
<dt>C API fixes</dt> 
 
<dt>Compile-time hints</dt> 
 
<dt>Copy-on-write scalars</dt> 
 
<dt>The debugger</dt> 
 
<dt>Dereferencing operators</dt> 
 
<dt>Filehandle, last-accessed</dt> 
 
<dt>Filetests and &quot;stat&quot;</dt> 
 
<dt>Formats</dt> 
 
<dt>&quot;given&quot; and &quot;when&quot;</dt> 
 
<dt>The &quot;glob&quot; operator</dt> 
 
<dt>Lvalue subroutines</dt> 
 
<dt>Overloading</dt> 
 
<dt>Prototypes of built-in keywords</dt> 
 
<dt>Regular expressions</dt> 
 
<dt>Smartmatching</dt> 
 
<dt>The &quot;sort&quot; operator</dt> 
 
<dt>The &quot;substr&quot; operator</dt> 
 
<dt>Support for embedded nulls</dt> 
 
<dt>Threading bugs</dt> 
 
<dt>Tied variables</dt> 
 
<dt>Version objects and vstrings</dt> 
 
<dt>Warnings, redefinition</dt> 
 
<dt>Warnings, &quot;Uninitialized&quot;</dt> 
 
<dt>Weak references</dt> 
 
<dt>Other notable fixes</dt> 

</dl> 
<dl> 
<dt>Known Problems</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5144delta - what is new for perl v5.14.4</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Core Enhancements</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>CVE-2013-1667: memory exhaustion with arbitrary hash keys</dt> 
 
<dt>memory leak in Encode</dt> 
 
<dt>[perl #111594] Socket::unpack_sockaddr_un heap-buffer-overflow</dt> 
 
<dt>[perl #111586] SDBM_File: fix off-by-one access to global &quot;.dir&quot;</dt> 
 
<dt>off-by-two error in List::Util</dt> 
 
<dt>[perl #115994] fix segv in regcomp.<b>c:S_join_exact()</b></dt> 
 
<dt>[perl #115992] PL_eval_start use-after-free</dt> 
 
<dt>wrap-around with IO on long strings</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Deprecations</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>New Modules and Pragmata</dt> 
 
<dt>Updated Modules and Pragmata</dt> 
<dd>Socket, SDBM_File, List::Util</dd> 
<dt>Removed Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>New Documentation</dt> 
 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 
 
<dt>Utility Changes</dt> 
 
<dt>Configuration and Compilation</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>New Platforms</dt> 
 
<dt>Discontinued Platforms</dt> 
 
<dt>Platform-Specific Notes</dt> 
<dd>VMS</dd>
</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Known Problems</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5143delta - what is new for perl v5.14.3</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Core Enhancements</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>&quot;Digest&quot; unsafe use of eval (CVE-2011-3597)</dt> 
 
<dt>Heap buffer overrun in 'x' string repeat operator (CVE-2012-5195)</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Deprecations</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>New Modules and Pragmata</dt> 
 
<dt>Updated Modules and Pragmata</dt> 
 
<dt>Removed Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>New Documentation</dt> 
 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Configuration and Compilation</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>New Platforms</dt> 
 
<dt>Discontinued Platforms</dt> 
 
<dt>Platform-Specific Notes</dt> 
<dd>FreeBSD, Solaris and NetBSD, HP-UX, Linux, Mac OS X, GNU/Hurd, NetBSD</dd>
</dl> 
<dl> 
<dt>Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5142delta - what is new for perl v5.14.2</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Core Enhancements</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>File::Glob::bsd_glob() memory error with GLOB_ALTDIRFUNC (CVE-2011-2728)</dt> 
 
<dt>&quot;Encode&quot; decode_xs n-byte heap-overflow (CVE-2011-2939)</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Deprecations</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>New Modules and Pragmata</dt> 
 
<dt>Updated Modules and Pragmata</dt> 
 
<dt>Removed Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>New Platforms</dt> 
 
<dt>Discontinued Platforms</dt> 
 
<dt>Platform-Specific Notes</dt> 
<dd>HP-UX PA-RISC/64 now supports gcc-4.x, Building on OS X 10.7 Lion and Xcode 4 works again</dd>
</dl> 
<dl> 
<dt>Bug Fixes</dt> 
 
<dt>Known Problems</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5141delta - what is new for perl v5.14.1</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Core Enhancements</dt> 
 
<dt>Security</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Deprecations</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>New Modules and Pragmata</dt> 
 
<dt>Updated Modules and Pragmata</dt> 
 
<dt>Removed Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>New Documentation</dt> 
 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>New Diagnostics</dt> 
 
<dt>Changes to Existing Diagnostics</dt> 

</dl> 
<dl> 
<dt>Utility Changes</dt> 
 
<dt>Configuration and Compilation</dt> 
 
<dt>Testing</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>New Platforms</dt> 
 
<dt>Discontinued Platforms</dt> 
 
<dt>Platform-Specific Notes</dt> 

</dl> 
<dl> 
<dt>Internal Changes</dt> 
 
<dt>Bug Fixes</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5140delta - what is new for perl v5.14.0</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Notice</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>Unicode</dt> 
 
<dt>Regular Expressions</dt> 
 
<dt>Syntactical Enhancements</dt> 
 
<dt>Exception Handling</dt> 
 
<dt>Other Enhancements</dt> 
<dd>&quot;-d:-foo&quot;, &quot;-d:-foo=bar&quot;</dd> 
<dt>New C APIs</dt> 

</dl> 
<dl> 
<dt>Security</dt> 

</dl> <dl> 
<dt>User-defined regular expression properties</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>Regular Expressions and String Escapes</dt> 
 
<dt>Stashes and Package Variables</dt> 
 
<dt>Changes to Syntax or to Perl Operators</dt> 
 
<dt>Threads and Processes</dt> 
 
<dt>Configuration</dt> 

</dl> 
<dl> 
<dt>Deprecations</dt> 

</dl> <dl> 
<dt>Omitting a space between a regular expression and subsequent word</dt> 
 
<dt>&quot;\c<i>X</i>&quot;</dt> 
 
<dt>&quot;\b{&quot; and &quot;\B{&quot;</dt> 
 
<dt>Perl 4-era .pl libraries</dt> 
 
<dt>List assignment to $[</dt> 
 
<dt>Use of qw(...) as parentheses</dt> 
 
<dt>&quot;\N{BELL}&quot;</dt> 
 
<dt>&quot;?PATTERN?&quot;</dt> 
 
<dt>Tie functions on scalars holding typeglobs</dt> 
 
<dt>User-defined case-mapping</dt> 
 
<dt>Deprecated modules</dt> 
<dd>Devel::DProf</dd>
</dl> 
<dl> 
<dt>Performance Enhancements</dt> 

</dl> <dl> 
<dt>&quot;Safe signals&quot; optimisation</dt> 
 
<dt>Optimisation of <b>shift()</b> and <b>pop()</b> calls without arguments</dt> 
 
<dt>Optimisation of regexp engine string comparison work</dt> 
 
<dt>Regular expression compilation speed-up</dt> 
 
<dt>String appending is 100 times faster</dt> 
 
<dt>Eliminate &quot;PL_*&quot; accessor functions under ithreads</dt> 
 
<dt>Freeing weak references</dt> 
 
<dt>Lexical array and hash assignments</dt> 
 
<dt>@_ uses less memory</dt> 
 
<dt>Size optimisations to SV and HV structures</dt> 
 
<dt>Memory consumption improvements to Exporter</dt> 
 
<dt>Memory savings for weak references</dt> 
 
<dt>&quot;%+&quot; and &quot;%-&quot; use less memory</dt> 
 
<dt>Multiple small improvements to threads</dt> 
 
<dt>Adjacent pairs of nextstate opcodes are now optimized away</dt> 

</dl> 
<dl> 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>New Modules and Pragmata</dt> 
 
<dt>Updated Modules and Pragma</dt> 
<dd>much less configuration dialog hassle, support for <i>META/MYMETA.json</i>, support for local::lib, support for HTTP::Tiny to reduce the dependency on FTP sites, automatic mirror selection, iron out all known bugs in configure_requires, support for distributions compressed with <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1), allow <i>Foo/Bar.pm</i> on the command line to mean &quot;Foo::Bar&quot;, <b>charinfo()</b>, <b>charscript()</b>, <b>charblock()</b></dd> 
<dt>Removed Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>New Documentation</dt> 
 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Diagnostics</dt> 

</dl> <dl> 
<dt>New Diagnostics</dt> 
<dd>Closure prototype called, Insecure user-defined property %s, panic: gp_free failed to free glob pointer - something is repeatedly re-creating entries, Parsing code internal error (%s), refcnt: fd %d%s, Regexp modifier &quot;/%c&quot; may not appear twice, Regexp modifiers &quot;/%c&quot; and &quot;/%c&quot; are mutually exclusive, Using !~ with %s doesn't make sense, &quot;\b{&quot; is deprecated; use &quot;\b\{&quot; instead, &quot;\B{&quot; is deprecated; use &quot;\B\{&quot; instead, Operation &quot;%s&quot; returns its argument for .., Use of qw(...) as parentheses is deprecated</dd> 
<dt>Changes to Existing Diagnostics</dt> 

</dl> 
<dl> 
<dt>Utility Changes</dt> 
 
<dt>Configuration and Compilation</dt> 
 
<dt>Platform Support</dt> 

</dl> <dl> 
<dt>New Platforms</dt> 
<dd>AIX</dd> 
<dt>Discontinued Platforms</dt> 
<dd>Apollo DomainOS, MacOS Classic</dd> 
<dt>Platform-Specific Notes</dt> 

</dl> 
<dl> 
<dt>Internal Changes</dt> 

</dl> <dl> 
<dt>New APIs</dt> 
 
<dt>C API Changes</dt> 
 
<dt>Deprecated C APIs</dt> 
<dd>&quot;Perl_ptr_table_clear&quot;, &quot;sv_compile_2op&quot;, &quot;find_rundefsvoffset&quot;, &quot;CALL_FPTR&quot; and &quot;CPERLscope&quot;</dd> 
<dt>Other Internal Changes</dt> 

</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 

</dl> <dl> 
<dt>I/O</dt> 
 
<dt>Regular Expression Bug Fixes</dt> 
 
<dt>Syntax/Parsing Bugs</dt> 
 
<dt>Stashes, Globs and Method Lookup</dt> 
<dd>Aliasing packages by assigning to globs [perl #77358], Deleting packages by deleting their containing stash elements, Undefining the glob containing a package (&quot;undef *Foo::&quot;), Undefining an ISA glob (&quot;undef *Foo::ISA&quot;), Deleting an ISA stash element (&quot;delete $Foo::{ISA}&quot;), Sharing @ISA arrays between classes (via &quot;*Foo::ISA = \@Bar::ISA&quot; or &quot;*Foo::ISA = *Bar::ISA&quot;) [perl #77238]</dd> 
<dt>Unicode</dt> 
 
<dt>Ties, Overloading and Other Magic</dt> 
 
<dt>The Debugger</dt> 
 
<dt>Threads</dt> 
 
<dt>Scoping and Subroutines</dt> 
 
<dt>Signals</dt> 
 
<dt>Miscellaneous Memory Leaks</dt> 
 
<dt>Memory Corruption and Crashes</dt> 
 
<dt>Fixes to Various Perl Operators</dt> 
 
<dt>Bugs Relating to the C API</dt> 

</dl> 
<dl> 
<dt>Known Problems</dt> 
 
<dt>Errata</dt> 

</dl> <dl> 
<dt><b>keys()</b>, <b>values()</b>, and <b>each()</b> work on arrays</dt> 
 
<dt><b>split()</b> and @_</dt> 

</dl> 
<dl> 
<dt>Obituary</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5125delta - what is new for perl v5.12.5</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Security</dt> 

</dl> <dl> 
<dt>&quot;Encode&quot; decode_xs n-byte heap-overflow (CVE-2011-2939)</dt> 
 
<dt>File::Glob::bsd_glob() memory error with GLOB_ALTDIRFUNC (CVE-2011-2728)</dt> 
 
<dt>Heap buffer overrun in 'x' string repeat operator (CVE-2012-5195)</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules</dt> 

</dl> 
<dl> 
<dt>Changes to Existing Documentation</dt> 

</dl> <dl> 
<dt>perlebcdic</dt> 
 
<dt>perlunicode</dt> 
 
<dt>perluniprops</dt> 

</dl> 
<dl> 
<dt>Installation and Configuration Improvements</dt> 

</dl> <dl> 
<dt>Platform Specific Changes</dt> 
<dd>Mac OS X, NetBSD</dd>
</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Errata</dt> 

</dl> <dl> 
<dt><b>split()</b> and @_</dt> 

</dl> 
<dl> 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5124delta - what is new for perl v5.12.4</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>Modules and Pragmata</dt> 
 
<dt>Testing</dt> 
 
<dt>Documentation</dt> 
 
<dt>Platform Specific Notes</dt> 
<dd>Linux</dd> 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5123delta - what is new for perl v5.12.3</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>&quot;keys&quot;, &quot;values&quot; work on arrays</dt> 

</dl> 
<dl> 
<dt>Bug Fixes</dt> 
 
<dt>Platform Specific Notes</dt> 
<dd>Solaris, VMS, VOS</dd> 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5122delta - what is new for perl v5.12.2</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Core Enhancements</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>New Modules and Pragmata</dt> 
 
<dt>Pragmata Changes</dt> 
 
<dt>Updated Modules</dt> 
<dd>&quot;Carp&quot;, &quot;CPANPLUS&quot;, &quot;File::Glob&quot;, &quot;File::Copy&quot;, &quot;File::Spec&quot;</dd>
</dl> 
<dl> 
<dt>Utility Changes</dt> 
 
<dt>Changes to Existing Documentation</dt> 
 
<dt>Installation and Configuration Improvements</dt> 

</dl> <dl> 
<dt>Configuration improvements</dt> 
 
<dt>Compilation improvements</dt> 

</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Platform Specific Notes</dt> 

</dl> <dl> 
<dt>AIX</dt> 
 
<dt>Windows</dt> 
 
<dt>VMS</dt> 

</dl> 
<dl> 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5121delta - what is new for perl v5.12.1</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Core Enhancements</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Pragmata Changes</dt> 
 
<dt>Updated Modules</dt> 

</dl> 
<dl> 
<dt>Changes to Existing Documentation</dt> 
 
<dt>Testing</dt> 

</dl> <dl> 
<dt>Testing Improvements</dt> 

</dl> 
<dl> 
<dt>Installation and Configuration Improvements</dt> 

</dl> <dl> 
<dt>Configuration improvements</dt> 

</dl> 
<dl> 
<dt>Bug Fixes</dt> 
 
<dt>Platform Specific Notes</dt> 

</dl> <dl> 
<dt>HP-UX</dt> 
 
<dt>AIX</dt> 
 
<dt>FreeBSD 7</dt> 
 
<dt>VMS</dt> 

</dl> 
<dl> 
<dt>Known Problems</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5120delta - what is new for perl v5.12.0</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>New &quot;package NAME VERSION&quot; syntax</dt> 
 
<dt>The &quot;...&quot; operator</dt> 
 
<dt>Implicit strictures</dt> 
 
<dt>Unicode improvements</dt> 
 
<dt>Y2038 compliance</dt> 
 
<dt>qr overloading</dt> 
 
<dt>Pluggable keywords</dt> 
 
<dt>APIs for more internals</dt> 
 
<dt>Overridable function lookup</dt> 
 
<dt>A proper interface for pluggable Method Resolution Orders</dt> 
 
<dt>&quot;\N&quot; experimental regex escape</dt> 
 
<dt>DTrace support</dt> 
 
<dt>Support for &quot;configure_requires&quot; in CPAN module metadata</dt> 
 
<dt>&quot;each&quot;, &quot;keys&quot;, &quot;values&quot; are now more flexible</dt> 
 
<dt>&quot;when&quot; as a statement modifier</dt> 
 
<dt>$, flexibility</dt> 
 
<dt>// in when clauses</dt> 
 
<dt>Enabling warnings from your shell environment</dt> 
 
<dt>&quot;delete local&quot;</dt> 
 
<dt>New support for Abstract namespace sockets</dt> 
 
<dt>32-bit limit on substr arguments removed</dt> 

</dl> 
<dl> 
<dt>Potentially Incompatible Changes</dt> 

</dl> <dl> 
<dt>Deprecations warn by default</dt> 
 
<dt>Version number formats</dt> 
 
<dt>@INC reorganization</dt> 
 
<dt>REGEXPs are now first class</dt> 
 
<dt>Switch statement changes</dt> 
<dd>flip-flop operators, defined-or operator</dd> 
<dt>Smart match changes</dt> 
 
<dt>Other potentially incompatible changes</dt> 

</dl> 
<dl> 
<dt>Deprecations</dt> 
<dd>suidperl, Use of &quot;:=&quot; to mean an empty attribute list, &quot;UNIVERSAL-&gt;import()&quot;, Use of &quot;goto&quot; to jump into a construct, Custom character names in \N{name} that don't look like names, Deprecated Modules, Class::ISA, Pod::Plainer, Shell, Switch, Assignment to $[, Use of the attribute :locked on subroutines, Use of &quot;locked&quot; with the attributes pragma, Use of &quot;unique&quot; with the attributes pragma, Perl_pmflag, Numerous Perl 4-era libraries</dd> 
<dt>Unicode overhaul</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>New Modules and Pragmata</dt> 
<dd>&quot;autodie&quot;, &quot;Compress::Raw::Bzip2&quot;, &quot;overloading&quot;, &quot;parent&quot;, &quot;Parse::CPAN::Meta&quot;, &quot;VMS::DCLsym&quot;, &quot;VMS::Stdio&quot;, &quot;XS::APItest::KeywordRPN&quot;</dd> 
<dt>Updated Pragmata</dt> 
<dd>&quot;base&quot;, &quot;bignum&quot;, &quot;charnames&quot;, &quot;constant&quot;, &quot;diagnostics&quot;, &quot;feature&quot;, &quot;less&quot;, &quot;lib&quot;, &quot;mro&quot;, &quot;overload&quot;, &quot;threads&quot;, &quot;threads::shared&quot;, &quot;version&quot;, &quot;warnings&quot;</dd> 
<dt>Updated Modules</dt> 
<dd>&quot;Archive::Extract&quot;, &quot;Archive::Tar&quot;, &quot;Attribute::Handlers&quot;, &quot;AutoLoader&quot;, &quot;B::Concise&quot;, &quot;B::Debug&quot;, &quot;B::Deparse&quot;, &quot;B::Lint&quot;, &quot;CGI&quot;, &quot;Class::ISA&quot;, &quot;Compress::Raw::Zlib&quot;, &quot;CPAN&quot;, &quot;CPANPLUS&quot;, &quot;CPANPLUS::Dist::Build&quot;, &quot;Data::Dumper&quot;, &quot;DB_File&quot;, &quot;Devel::PPPort&quot;, &quot;Digest&quot;, &quot;Digest::MD5&quot;, &quot;Digest::SHA&quot;, &quot;Encode&quot;, &quot;Exporter&quot;, &quot;ExtUtils::CBuilder&quot;, &quot;ExtUtils::Command&quot;, &quot;ExtUtils::Constant&quot;, &quot;ExtUtils::Install&quot;, &quot;ExtUtils::MakeMaker&quot;, &quot;ExtUtils::Manifest&quot;, &quot;ExtUtils::ParseXS&quot;, &quot;File::Fetch&quot;, &quot;File::Path&quot;, &quot;File::Temp&quot;, &quot;Filter::Simple&quot;, &quot;Filter::Util::Call&quot;, &quot;Getopt::Long&quot;, &quot;IO&quot;, &quot;IO::Zlib&quot;, &quot;IPC::Cmd&quot;, &quot;IPC::SysV&quot;, &quot;Locale::Maketext&quot;, &quot;Locale::Maketext::Simple&quot;, &quot;Log::Message&quot;, &quot;Log::Message::Simple&quot;, &quot;Math::BigInt&quot;, &quot;Math::BigInt::FastCalc&quot;, &quot;Math::BigRat&quot;, &quot;Math::Complex&quot;, &quot;Memoize&quot;, &quot;MIME::Base64&quot;, &quot;Module::Build&quot;, &quot;Module::CoreList&quot;, &quot;Module::Load&quot;, &quot;Module::Load::Conditional&quot;, &quot;Module::Loaded&quot;, &quot;Module::Pluggable&quot;, &quot;Net::Ping&quot;, &quot;NEXT&quot;, &quot;Object::Accessor&quot;, &quot;Package::Constants&quot;, &quot;PerlIO&quot;, &quot;Pod::Parser&quot;, &quot;Pod::Perldoc&quot;, &quot;Pod::Plainer&quot;, &quot;Pod::Simple&quot;, &quot;Safe&quot;, &quot;SelfLoader&quot;, &quot;Storable&quot;, &quot;Switch&quot;, &quot;Sys::Syslog&quot;, &quot;Term::ANSIColor&quot;, &quot;Term::UI&quot;, &quot;Test&quot;, &quot;Test::Harness&quot;, &quot;Test::Simple&quot;, &quot;Text::Balanced&quot;, &quot;Text::ParseWords&quot;, &quot;Text::Soundex&quot;, &quot;Thread::Queue&quot;, &quot;Thread::Semaphore&quot;, &quot;Tie::RefHash&quot;, &quot;Time::HiRes&quot;, &quot;Time::Local&quot;, &quot;Time::Piece&quot;, &quot;Unicode::Collate&quot;, &quot;Unicode::Normalize&quot;, &quot;Win32&quot;, &quot;Win32API::File&quot;, &quot;XSLoader&quot;</dd> 
<dt>Removed Modules and Pragmata</dt> 
<dd>&quot;attrs&quot;, &quot;CPAN::API::HOWTO&quot;, &quot;CPAN::DeferedCode&quot;, &quot;CPANPLUS::inc&quot;, &quot;DCLsym&quot;, &quot;ExtUtils::MakeMaker::bytes&quot;, &quot;ExtUtils::MakeMaker::vmsish&quot;, &quot;Stdio&quot;, &quot;Test::Harness::Assert&quot;, &quot;Test::Harness::Iterator&quot;, &quot;Test::Harness::Point&quot;, &quot;Test::Harness::Results&quot;, &quot;Test::Harness::Straps&quot;, &quot;Test::Harness::Util&quot;, &quot;XSSymSet&quot;</dd> 
<dt>Deprecated Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>New Documentation</dt> 
 
<dt>Changes to Existing Documentation</dt> 

</dl> 
<dl> 
<dt>Selected Performance Enhancements</dt> 
 
<dt>Installation and Configuration Improvements</dt> 
 
<dt>Internal Changes</dt> 
 
<dt>Testing</dt> 

</dl> <dl> 
<dt>Testing improvements</dt> 
<dd>Parallel tests, Test harness flexibility, Test watchdog</dd> 
<dt>New Tests</dt> 

</dl> 
<dl> 
<dt>New or Changed Diagnostics</dt> 

</dl> <dl> 
<dt>New Diagnostics</dt> 
 
<dt>Changed Diagnostics</dt> 
<dd>&quot;Illegal character in prototype for %s : %s&quot;, &quot;Prototype after '%c' for %s : %s&quot;</dd>
</dl> 
<dl> 
<dt>Utility Changes</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>Platform Specific Changes</dt> 

</dl> <dl> 
<dt>New Platforms</dt> 
<dd>Haiku, MirOS BSD</dd> 
<dt>Discontinued Platforms</dt> 
<dd>Domain/OS, MiNT, Tenon MachTen</dd> 
<dt>Updated Platforms</dt> 
<dd>AIX, Cygwin, Darwin (Mac OS X), DragonFly BSD, FreeBSD, Irix, NetBSD, OpenVMS, Stratus VOS, Symbian, Windows</dd>
</dl> 
<dl> 
<dt>Known Problems</dt> 
 
<dt>Errata</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5101delta - what is new for perl v5.10.1</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>Switch statement changes</dt> 
<dd>flip-flop operators, defined-or operator</dd> 
<dt>Smart match changes</dt> 
 
<dt>Other incompatible changes</dt> 

</dl> 
<dl> 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>Unicode Character Database 5.1.0</dt> 
 
<dt>A proper interface for pluggable Method Resolution Orders</dt> 
 
<dt>The &quot;overloading&quot; pragma</dt> 
 
<dt>Parallel tests</dt> 
 
<dt>DTrace support</dt> 
 
<dt>Support for &quot;configure_requires&quot; in CPAN module metadata</dt> 

</dl> 
<dl> 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>New Modules and Pragmata</dt> 
<dd>&quot;autodie&quot;, &quot;Compress::Raw::Bzip2&quot;, &quot;parent&quot;, &quot;Parse::CPAN::Meta&quot;</dd> 
<dt>Pragmata Changes</dt> 
<dd>&quot;attributes&quot;, &quot;attrs&quot;, &quot;base&quot;, &quot;bigint&quot;, &quot;bignum&quot;, &quot;bigrat&quot;, &quot;charnames&quot;, &quot;constant&quot;, &quot;feature&quot;, &quot;fields&quot;, &quot;lib&quot;, &quot;open&quot;, &quot;overload&quot;, &quot;overloading&quot;, &quot;version&quot;</dd> 
<dt>Updated Modules</dt> 
<dd>&quot;Archive::Extract&quot;, &quot;Archive::Tar&quot;, &quot;Attribute::Handlers&quot;, &quot;AutoLoader&quot;, &quot;AutoSplit&quot;, &quot;B&quot;, &quot;B::Debug&quot;, &quot;B::Deparse&quot;, &quot;B::Lint&quot;, &quot;B::Xref&quot;, &quot;Benchmark&quot;, &quot;Carp&quot;, &quot;CGI&quot;, &quot;Compress::Zlib&quot;, &quot;CPAN&quot;, &quot;CPANPLUS&quot;, &quot;CPANPLUS::Dist::Build&quot;, &quot;Cwd&quot;, &quot;Data::Dumper&quot;, &quot;DB&quot;, &quot;DB_File&quot;, &quot;Devel::PPPort&quot;, &quot;Digest::MD5&quot;, &quot;Digest::SHA&quot;, &quot;DirHandle&quot;, &quot;Dumpvalue&quot;, &quot;DynaLoader&quot;, &quot;Encode&quot;, &quot;Errno&quot;, &quot;Exporter&quot;, &quot;ExtUtils::CBuilder&quot;, &quot;ExtUtils::Command&quot;, &quot;ExtUtils::Constant&quot;, &quot;ExtUtils::Embed&quot;, &quot;ExtUtils::Install&quot;, &quot;ExtUtils::MakeMaker&quot;, &quot;ExtUtils::Manifest&quot;, &quot;ExtUtils::ParseXS&quot;, &quot;Fatal&quot;, &quot;File::Basename&quot;, &quot;File::Compare&quot;, &quot;File::Copy&quot;, &quot;File::Fetch&quot;, &quot;File::Find&quot;, &quot;File::Path&quot;, &quot;File::Spec&quot;, &quot;File::stat&quot;, &quot;File::Temp&quot;, &quot;FileCache&quot;, &quot;FileHandle&quot;, &quot;Filter::Simple&quot;, &quot;Filter::Util::Call&quot;, &quot;FindBin&quot;, &quot;GDBM_File&quot;, &quot;Getopt::Long&quot;, &quot;Hash::Util::FieldHash&quot;, &quot;I18N::Collate&quot;, &quot;IO&quot;, &quot;IO::Compress::*&quot;, &quot;IO::Dir&quot;, &quot;IO::Handle&quot;, &quot;IO::Socket&quot;, &quot;IO::Zlib&quot;, &quot;IPC::Cmd&quot;, &quot;IPC::Open3&quot;, &quot;IPC::SysV&quot;, &quot;lib&quot;, &quot;List::Util&quot;, &quot;Locale::MakeText&quot;, &quot;Log::Message&quot;, &quot;Math::BigFloat&quot;, &quot;Math::BigInt&quot;, &quot;Math::BigInt::FastCalc&quot;, &quot;Math::BigRat&quot;, &quot;Math::Complex&quot;, &quot;Math::Trig&quot;, &quot;Memoize&quot;, &quot;Module::Build&quot;, &quot;Module::CoreList&quot;, &quot;Module::Load&quot;, &quot;Module::Load::Conditional&quot;, &quot;Module::Loaded&quot;, &quot;Module::Pluggable&quot;, &quot;NDBM_File&quot;, &quot;Net::Ping&quot;, &quot;NEXT&quot;, &quot;Object::Accessor&quot;, &quot;OS2::REXX&quot;, &quot;Package::Constants&quot;, &quot;PerlIO&quot;, &quot;PerlIO::via&quot;, &quot;Pod::Man&quot;, &quot;Pod::Parser&quot;, &quot;Pod::Simple&quot;, &quot;Pod::Text&quot;, &quot;POSIX&quot;, &quot;Safe&quot;, &quot;Scalar::Util&quot;, &quot;SelectSaver&quot;, &quot;SelfLoader&quot;, &quot;Socket&quot;, &quot;Storable&quot;, &quot;Switch&quot;, &quot;Symbol&quot;, &quot;Sys::Syslog&quot;, &quot;Term::ANSIColor&quot;, &quot;Term::ReadLine&quot;, &quot;Term::UI&quot;, &quot;Test::Harness&quot;, &quot;Test::Simple&quot;, &quot;Text::ParseWords&quot;, &quot;Text::Tabs&quot;, &quot;Text::Wrap&quot;, &quot;Thread::Queue&quot;, &quot;Thread::Semaphore&quot;, &quot;threads&quot;, &quot;threads::shared&quot;, &quot;Tie::RefHash&quot;, &quot;Tie::StdHandle&quot;, &quot;Time::HiRes&quot;, &quot;Time::Local&quot;, &quot;Time::Piece&quot;, &quot;Unicode::Normalize&quot;, &quot;Unicode::UCD&quot;, &quot;UNIVERSAL&quot;, &quot;Win32&quot;, &quot;Win32API::File&quot;, &quot;XSLoader&quot;</dd>
</dl> 
<dl> 
<dt>Utility Changes</dt> 
<dd><i>h2ph</i>, <i>h2xs</i>, <i>perl5db.pl</i>, <i>perlthanks</i></dd> 
<dt>New Documentation</dt> 
<dd>perlhaiku, perlmroapi, perlperf, perlrepository, perlthanks</dd> 
<dt>Changes to Existing Documentation</dt> 
 
<dt>Performance Enhancements</dt> 
 
<dt>Installation and Configuration Improvements</dt> 

</dl> <dl> 
<dt><i>ext/</i> reorganisation</dt> 
 
<dt>Configuration improvements</dt> 
 
<dt>Compilation improvements</dt> 
 
<dt>Platform Specific Changes</dt> 
<dd>AIX, Cygwin, FreeBSD, Irix, Haiku, MirOS BSD, NetBSD, Stratus VOS, Symbian, Win32, VMS</dd>
</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>New or Changed Diagnostics</dt> 
<dd>&quot;panic: sv_chop %s&quot;, &quot;Can't locate package %s for the parents of %s&quot;, &quot;v-string in use/require is non-portable&quot;, Deep recursion on subroutine &quot;%s&quot;</dd> 
<dt>Changed Internals</dt> 
<dd>&quot;SVf_UTF8&quot;, &quot;SVs_TEMP&quot;</dd> 
<dt>New Tests</dt> 
<dd>t/comp/retainedlines.t, t/io/perlio_fail.t, t/io/perlio_leaks.t, t/io/perlio_open.t, t/io/perlio.t, t/io/pvbm.t, t/mro/package_aliases.t, t/op/dbm.t, t/op/index_thr.t, t/op/pat_thr.t, t/op/qr_gc.t, t/op/reg_email_thr.t, t/op/regexp_qr_embed_thr.t, t/op/regexp_unicode_prop.t, t/op/regexp_unicode_prop_thr.t, t/op/reg_nc_tie.t, t/op/reg_posixcc.t, t/op/re.t, t/op/setpgrpstack.t, t/op/substr_thr.t, t/op/upgrade.t, t/uni/lex_utf8.t, t/uni/tie.t</dd> 
<dt>Known Problems</dt> 
 
<dt>Deprecations</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl5100delta - what is new for perl 5.10.0</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>The &quot;feature&quot; pragma</dt> 
 
<dt>New <b>-E</b> command-line switch</dt> 
 
<dt>Defined-or operator</dt> 
 
<dt>Switch and Smart Match operator</dt> 
 
<dt>Regular expressions</dt> 
<dd>Recursive Patterns, Named Capture Buffers, Possessive Quantifiers, Backtracking control verbs, Relative backreferences, &quot;\K&quot; escape, Vertical and horizontal whitespace, and linebreak, Optional pre-match and post-match captures with the /p flag</dd> 
<dt>say()</dt> 
 
<dt>Lexical $_</dt> 
 
<dt>The &quot;_&quot; prototype</dt> 
 
<dt>UNITCHECK blocks</dt> 
 
<dt>New Pragma, &quot;mro&quot;</dt> 
 
<dt><b>readdir()</b> may return a &quot;short filename&quot; on Windows</dt> 
 
<dt><b>readpipe()</b> is now overridable</dt> 
 
<dt>Default argument for <b>readline()</b></dt> 
 
<dt><b>state()</b> variables</dt> 
 
<dt>Stacked filetest operators</dt> 
 
<dt><b>UNIVERSAL::DOES()</b></dt> 
 
<dt>Formats</dt> 
 
<dt>Byte-order modifiers for <b>pack()</b> and <b>unpack()</b></dt> 
 
<dt>&quot;no VERSION&quot;</dt> 
 
<dt>&quot;chdir&quot;, &quot;chmod&quot; and &quot;chown&quot; on filehandles</dt> 
 
<dt>OS groups</dt> 
 
<dt>Recursive sort subs</dt> 
 
<dt>Exceptions in constant folding</dt> 
 
<dt>Source filters in @INC</dt> 
 
<dt>New internal variables</dt> 
<dd>&quot;${^RE_DEBUG_FLAGS}&quot;, &quot;${^CHILD_ERROR_NATIVE}&quot;, &quot;${^RE_TRIE_MAXBUF}&quot;, &quot;${^WIN32_SLOPPY_STAT}&quot;</dd> 
<dt>Miscellaneous</dt> 
 
<dt>UCD 5.0.0</dt> 
 
<dt>MAD</dt> 
 
<dt><b>kill()</b> on Windows</dt> 

</dl> 
<dl> 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>Packing and UTF-8 strings</dt> 
 
<dt>Byte/character count feature in <b>unpack()</b></dt> 
 
<dt>The $* and $# variables have been removed</dt> 
 
<dt><b>substr()</b> lvalues are no longer fixed-length</dt> 
 
<dt>Parsing of &quot;-f _&quot;</dt> 
 
<dt>&quot;:unique&quot;</dt> 
 
<dt>Effect of pragmas in eval</dt> 
 
<dt>chdir FOO</dt> 
 
<dt>Handling of .pmc files</dt> 
 
<dt>$^V is now a &quot;version&quot; object instead of a v-string</dt> 
 
<dt>@- and @+ in patterns</dt> 
 
<dt>$AUTOLOAD can now be tainted</dt> 
 
<dt>Tainting and printf</dt> 
 
<dt>undef and signal handlers</dt> 
 
<dt>strictures and dereferencing in <b>defined()</b></dt> 
 
<dt>&quot;(?p{})&quot; has been removed</dt> 
 
<dt>Pseudo-hashes have been removed</dt> 
 
<dt>Removal of the bytecode compiler and of perlcc</dt> 
 
<dt>Removal of the JPL</dt> 
 
<dt>Recursive inheritance detected earlier</dt> 
 
<dt>warnings::enabled and warnings::warnif changed to favor users of modules</dt> 
 
<dt>Removal of &quot;package;&quot; (&quot;package&quot; without arguments)</dt> 

</dl> 
<dl> 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Upgrading individual core modules</dt> 
 
<dt>Pragmata Changes</dt> 
<dd>&quot;feature&quot;, &quot;mro&quot;, Scoping of the &quot;sort&quot; pragma, Scoping of &quot;bignum&quot;, &quot;bigint&quot;, &quot;bigrat&quot;, &quot;base&quot;, &quot;strict&quot; and &quot;warnings&quot;, &quot;version&quot;, &quot;warnings&quot;, &quot;less&quot;</dd> 
<dt>New modules</dt> 
 
<dt>Selected Changes to Core Modules</dt> 
<dd>&quot;Attribute::Handlers&quot;, &quot;B::Lint&quot;, &quot;B&quot;, &quot;Thread&quot;</dd>
</dl> 
<dl> 
<dt>Utility Changes</dt> 
<dd>perl -d, ptar, ptardiff, shasum, corelist, h2ph and h2xs, perlivp, find2perl, config_data, cpanp, cpan2dist, pod2html</dd> 
<dt>New Documentation</dt> 
 
<dt>Performance Enhancements</dt> 

</dl> <dl> 
<dt>In-place sorting</dt> 
 
<dt>Lexical array access</dt> 
 
<dt>XS-assisted SWASHGET</dt> 
 
<dt>Constant subroutines</dt> 
 
<dt>&quot;PERL_DONT_CREATE_GVSV&quot;</dt> 
 
<dt>Weak references are cheaper</dt> 
 
<dt><b>sort()</b> enhancements</dt> 
 
<dt>Memory optimisations</dt> 
 
<dt>UTF-8 cache optimisation</dt> 
 
<dt>Sloppy stat on Windows</dt> 
 
<dt>Regular expressions optimisations</dt> 
<dd>Engine de-recursivised, Single char char-classes treated as literals, Trie optimisation of literal string alternations, Aho-Corasick start-point optimisation</dd>
</dl> 
<dl> 
<dt>Installation and Configuration Improvements</dt> 

</dl> <dl> 
<dt>Configuration improvements</dt> 
<dd>&quot;-Dusesitecustomize&quot;, Relocatable installations, <b>strlcat()</b> and <b>strlcpy()</b>, &quot;d_pseudofork&quot; and &quot;d_printf_format_null&quot;, Configure help</dd> 
<dt>Compilation improvements</dt> 
<dd>Parallel build, Borland's compilers support, Static build on Windows, ppport.h files, C++ compatibility, Support for Microsoft 64-bit compiler, Visual C++, Win32 builds</dd> 
<dt>Installation improvements</dt> 
<dd>Module auxiliary files</dd> 
<dt>New Or Improved Platforms</dt> 

</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
<dd>strictures in regexp-eval blocks, Calling <b>CORE::require()</b>, Subscripts of slices, &quot;no warnings 'category'&quot; works correctly with -w, threads improvements, <b>chr()</b> and negative values, PERL5SHELL and tainting, Using *FILE{IO}, Overloading and reblessing, Overloading and UTF-8, eval memory leaks fixed, Random device on Windows, PERLIO_DEBUG, PerlIO::scalar and read-only scalars, <b>study()</b> and UTF-8, Critical signals, @INC-hook fix, &quot;-t&quot; switch fix, Duping UTF-8 filehandles, Localisation of hash elements</dd> 
<dt>New or Changed Diagnostics</dt> 
<dd>Use of uninitialized value, Deprecated use of <b>my()</b> in false conditional, !=~ should be !~, Newline in left-justified string, Too late for &quot;-T&quot; option, &quot;%s&quot; variable %s masks earlier declaration, <b>readdir()</b>/<b>closedir()</b>/etc. attempted on invalid dirhandle, Opening dirhandle/filehandle %s also as a file/directory, Use of -P is deprecated, v-string in use/require is non-portable, perl -V</dd> 
<dt>Changed Internals</dt> 

</dl> <dl> 
<dt>Reordering of SVt_* constants</dt> 
 
<dt>Elimination of SVt_PVBM</dt> 
 
<dt>New type SVt_BIND</dt> 
 
<dt>Removal of CPP symbols</dt> 
 
<dt>Less space is used by ops</dt> 
 
<dt>New parser</dt> 
 
<dt>Use of &quot;const&quot;</dt> 
 
<dt>Mathoms</dt> 
 
<dt>&quot;AvFLAGS&quot; has been removed</dt> 
 
<dt>&quot;av_*&quot; changes</dt> 
 
<dt>$^H and %^H</dt> 
 
<dt>B:: modules inheritance changed</dt> 
 
<dt>Anonymous hash and array constructors</dt> 

</dl> 
<dl> 
<dt>Known Problems</dt> 

</dl> <dl> 
<dt>UTF-8 problems</dt> 

</dl> 
<dl> 
<dt>Platform Specific Problems</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl589delta - what is new for perl v5.8.9</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Notice</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>Unicode Character Database 5.1.0</dt> 
 
<dt>stat and -X on directory handles</dt> 
 
<dt>Source filters in @INC</dt> 
 
<dt>Exceptions in constant folding</dt> 
 
<dt>&quot;no VERSION&quot;</dt> 
 
<dt>Improved internal UTF-8 caching code</dt> 
 
<dt>Runtime relocatable installations</dt> 
 
<dt>New internal variables</dt> 
<dd>&quot;${^CHILD_ERROR_NATIVE}&quot;, &quot;${^UTF8CACHE}&quot;</dd> 
<dt>&quot;readpipe&quot; is now overridable</dt> 
 
<dt>simple exception handling macros</dt> 
 
<dt>-D option enhancements</dt> 
 
<dt>XS-assisted SWASHGET</dt> 
 
<dt>Constant subroutines</dt> 

</dl> 
<dl> 
<dt>New Platforms</dt> 
 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>New Modules</dt> 
 
<dt>Updated Modules</dt> 

</dl> 
<dl> 
<dt>Utility Changes</dt> 

</dl> <dl> 
<dt>debugger upgraded to version 1.31</dt> 
 
<dt><i>perlthanks</i></dt> 
 
<dt><i>perlbug</i></dt> 
 
<dt><i>h2xs</i></dt> 
 
<dt><i>h2ph</i></dt> 

</dl> 
<dl> 
<dt>New Documentation</dt> 
 
<dt>Changes to Existing Documentation</dt> 
 
<dt>Performance Enhancements</dt> 
 
<dt>Installation and Configuration Improvements</dt> 

</dl> <dl> 
<dt>Relocatable installations</dt> 
 
<dt>Configuration improvements</dt> 
 
<dt>Compilation improvements</dt> 
 
<dt>Installation improvements</dt> 
 
<dt>Platform Specific Changes</dt> 

</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 

</dl> <dl> 
<dt>Unicode</dt> 
 
<dt>PerlIO</dt> 
 
<dt>Magic</dt> 
 
<dt>Reblessing overloaded objects now works</dt> 
 
<dt>&quot;strict&quot; now propagates correctly into string evals</dt> 
 
<dt>Other fixes</dt> 
 
<dt>Platform Specific Fixes</dt> 
 
<dt>Smaller fixes</dt> 

</dl> 
<dl> 
<dt>New or Changed Diagnostics</dt> 

</dl> <dl> 
<dt>panic: sv_chop %s</dt> 
 
<dt>Maximal count of pending signals (%s) exceeded</dt> 
 
<dt>panic: attempt to call %s in %s</dt> 
 
<dt>FETCHSIZE returned a negative value</dt> 
 
<dt>Can't upgrade %s (%d) to %d</dt> 
 
<dt>%s argument is not a HASH or ARRAY element or a subroutine</dt> 
 
<dt>Cannot make the non-overridable builtin %s fatal</dt> 
 
<dt>Unrecognized character '%s' in column %d</dt> 
 
<dt>Offset outside string</dt> 
 
<dt>Invalid escape in the specified encoding in regexp; marked by &lt;-- HERE in m/%s/</dt> 
 
<dt>Your machine doesn't support dump/undump</dt> 

</dl> 
<dl> 
<dt>Changed Internals</dt> 

</dl> <dl> 
<dt>Macro cleanups</dt> 

</dl> 
<dl> 
<dt>New Tests</dt> 
<dd>ext/DynaLoader/t/DynaLoader.t, t/comp/fold.t, t/io/pvbm.t, t/lib/proxy_constant_subs.t, t/op/attrhand.t, t/op/dbm.t, t/op/inccode-tie.t, t/op/incfilter.t, t/op/kill0.t, t/op/qrstack.t, t/op/qr.t, t/op/regexp_qr_embed.t, t/op/regexp_qr.t, t/op/rxcode.t, t/op/studytied.t, t/op/substT.t, t/op/symbolcache.t, t/op/upgrade.t, t/mro/package_aliases.t, t/pod/twice.t, t/run/cloexec.t, t/uni/cache.t, t/uni/chr.t, t/uni/greek.t, t/uni/latin2.t, t/uni/overload.t, t/uni/tie.t</dd> 
<dt>Known Problems</dt> 
 
<dt>Platform Specific Notes</dt> 

</dl> <dl> 
<dt>Win32</dt> 
 
<dt>OS/2</dt> 
 
<dt>VMS</dt> 

</dl> 
<dl> 
<dt>Obituary</dt> 
 
<dt>Acknowledgements</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl588delta - what is new for perl v5.8.8</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Core Enhancements</dt> 
 
<dt>Modules and Pragmata</dt> 
 
<dt>Utility Changes</dt> 

</dl> <dl> 
<dt>&quot;h2xs&quot; enhancements</dt> 
 
<dt>&quot;perlivp&quot; enhancements</dt> 

</dl> 
<dl> 
<dt>New Documentation</dt> 
 
<dt>Performance Enhancements</dt> 
 
<dt>Installation and Configuration Improvements</dt> 
 
<dt>Selected Bug Fixes</dt> 

</dl> <dl> 
<dt>no warnings 'category' works correctly with -w</dt> 
 
<dt>Remove over-optimisation</dt> 
 
<dt><b>sprintf()</b> fixes</dt> 
 
<dt>Debugger and Unicode slowdown</dt> 
 
<dt>Smaller fixes</dt> 

</dl> 
<dl> 
<dt>New or Changed Diagnostics</dt> 

</dl> <dl> 
<dt>Attempt to set length of freed array</dt> 
 
<dt>Non-string passed as bitmask</dt> 
 
<dt>Search pattern not terminated or ternary operator parsed as search pattern</dt> 

</dl> 
<dl> 
<dt>Changed Internals</dt> 
 
<dt>Platform Specific Problems</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl587delta - what is new for perl v5.8.7</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>Unicode Character Database 4.1.0</dt> 
 
<dt>suidperl less insecure</dt> 
 
<dt>Optional site customization script</dt> 
 
<dt>&quot;Config.pm&quot; is now much smaller</dt> 

</dl> 
<dl> 
<dt>Modules and Pragmata</dt> 
 
<dt>Utility Changes</dt> 

</dl> <dl> 
<dt>find2perl enhancements</dt> 

</dl> 
<dl> 
<dt>Performance Enhancements</dt> 
 
<dt>Installation and Configuration Improvements</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>New or Changed Diagnostics</dt> 
 
<dt>Changed Internals</dt> 
 
<dt>Known Problems</dt> 
 
<dt>Platform Specific Problems</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl586delta - what is new for perl v5.8.6</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Core Enhancements</dt> 
 
<dt>Modules and Pragmata</dt> 
 
<dt>Utility Changes</dt> 
 
<dt>Performance Enhancements</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>New or Changed Diagnostics</dt> 
 
<dt>Changed Internals</dt> 
 
<dt>New Tests</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl585delta - what is new for perl v5.8.5</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Core Enhancements</dt> 
 
<dt>Modules and Pragmata</dt> 
 
<dt>Utility Changes</dt> 

</dl> <dl> 
<dt>Perl's debugger</dt> 
 
<dt>h2ph</dt> 

</dl> 
<dl> 
<dt>Installation and Configuration Improvements</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>New or Changed Diagnostics</dt> 
 
<dt>Changed Internals</dt> 
 
<dt>Known Problems</dt> 
 
<dt>Platform Specific Problems</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl584delta - what is new for perl v5.8.4</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>Malloc wrapping</dt> 
 
<dt>Unicode Character Database 4.0.1</dt> 
 
<dt>suidperl less insecure</dt> 
 
<dt>format</dt> 

</dl> 
<dl> 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated modules</dt> 
<dd>Attribute::Handlers, B, Benchmark, CGI, Carp, Cwd, Exporter, File::Find, IO, IPC::Open3, Local::Maketext, Math::BigFloat, Math::BigInt, Math::BigRat, MIME::Base64, ODBM_File, POSIX, Shell, Socket, Storable, Switch, Sys::Syslog, Term::ANSIColor, Time::HiRes, Unicode::UCD, Win32, base, open, threads, utf8</dd>
</dl> 
<dl> 
<dt>Performance Enhancements</dt> 
 
<dt>Utility Changes</dt> 
 
<dt>Installation and Configuration Improvements</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>New or Changed Diagnostics</dt> 
 
<dt>Changed Internals</dt> 
 
<dt>Future Directions</dt> 
 
<dt>Platform Specific Problems</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl583delta - what is new for perl v5.8.3</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Core Enhancements</dt> 
 
<dt>Modules and Pragmata</dt> 
<dd>CGI, Cwd, Digest, Digest::MD5, Encode, File::Spec, FindBin, List::Util, Math::BigInt, PodParser, Pod::Perldoc, POSIX, Unicode::Collate, Unicode::Normalize, Test::Harness, threads::shared</dd> 
<dt>Utility Changes</dt> 
 
<dt>New Documentation</dt> 
 
<dt>Installation and Configuration Improvements</dt> 
 
<dt>Selected Bug Fixes</dt> 
 
<dt>New or Changed Diagnostics</dt> 
 
<dt>Changed Internals</dt> 
 
<dt>Configuration and Building</dt> 
 
<dt>Platform Specific Problems</dt> 
 
<dt>Known Problems</dt> 
 
<dt>Future Directions</dt> 
 
<dt>Obituary</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl582delta - what is new for perl v5.8.2</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>Hash Randomisation</dt> 
 
<dt>Threading</dt> 

</dl> 
<dl> 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules And Pragmata</dt> 
<dd>Devel::PPPort, Digest::MD5, I18N::LangTags, libnet, MIME::Base64, Pod::Perldoc, strict, Tie::Hash, Time::HiRes, Unicode::Collate, Unicode::Normalize, UNIVERSAL</dd>
</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 
 
<dt>Changed Internals</dt> 
 
<dt>Platform Specific Problems</dt> 
 
<dt>Future Directions</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl581delta - what is new for perl v5.8.1</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>Hash Randomisation</dt> 
 
<dt>UTF-8 On Filehandles No Longer Activated By Locale</dt> 
 
<dt>Single-number v-strings are no longer v-strings before &quot;=&gt;&quot;</dt> 
 
<dt>(Win32) The -C Switch Has Been Repurposed</dt> 
 
<dt>(Win32) The /d Switch Of cmd.exe</dt> 

</dl> 
<dl> 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>UTF-8 no longer default under UTF-8 locales</dt> 
 
<dt>Unsafe signals again available</dt> 
 
<dt>Tied Arrays with Negative Array Indices</dt> 
 
<dt>local ${$x}</dt> 
 
<dt>Unicode Character Database 4.0.0</dt> 
 
<dt>Deprecation Warnings</dt> 
 
<dt>Miscellaneous Enhancements</dt> 

</dl> 
<dl> 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Updated Modules And Pragmata</dt> 
<dd>base, B::Bytecode, B::Concise, B::Deparse, Benchmark, ByteLoader, bytes, CGI, charnames, CPAN, Data::Dumper, DB_File, Devel::PPPort, Digest::MD5, Encode, fields, libnet, Math::BigInt, MIME::Base64, NEXT, Net::Ping, PerlIO::scalar, podlators, Pod::LaTeX, PodParsers, Pod::Perldoc, Scalar::Util, Storable, strict, Term::ANSIcolor, Test::Harness, Test::More, Test::Simple, Text::Balanced, Time::HiRes, threads, threads::shared, Unicode::Collate, Unicode::Normalize, Win32::GetFolderPath, Win32::GetOSVersion</dd>
</dl> 
<dl> 
<dt>Utility Changes</dt> 
 
<dt>New Documentation</dt> 
 
<dt>Installation and Configuration Improvements</dt> 

</dl> <dl> 
<dt>Platform-specific enhancements</dt> 

</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 

</dl> <dl> 
<dt>Closures, eval and lexicals</dt> 
 
<dt>Generic fixes</dt> 
 
<dt>Platform-specific fixes</dt> 

</dl> 
<dl> 
<dt>New or Changed Diagnostics</dt> 

</dl> <dl> 
<dt>Changed &quot;A thread exited while %d threads were running&quot;</dt> 
 
<dt>Removed &quot;Attempt to clear a restricted hash&quot;</dt> 
 
<dt>New &quot;Illegal declaration of anonymous subroutine&quot;</dt> 
 
<dt>Changed &quot;Invalid range &quot;%s&quot; in transliteration operator&quot;</dt> 
 
<dt>New &quot;Missing control char name in \c&quot;</dt> 
 
<dt>New &quot;Newline in left-justified string for %s&quot;</dt> 
 
<dt>New &quot;Possible precedence problem on bitwise %c operator&quot;</dt> 
 
<dt>New &quot;Pseudo-hashes are deprecated&quot;</dt> 
 
<dt>New &quot;<b>read()</b> on %s filehandle %s&quot;</dt> 
 
<dt>New &quot;5.005 threads are deprecated&quot;</dt> 
 
<dt>New &quot;Tied variable freed while still in use&quot;</dt> 
 
<dt>New &quot;To%s: illegal mapping '%s'&quot;</dt> 
 
<dt>New &quot;Use of freed value in iteration&quot;</dt> 

</dl> 
<dl> 
<dt>Changed Internals</dt> 
 
<dt>New Tests</dt> 
 
<dt>Known Problems</dt> 

</dl> <dl> 
<dt>Tied hashes in scalar context</dt> 
 
<dt>Net::Ping 450_service and 510_ping_udp failures</dt> 
 
<dt>B::C</dt> 

</dl> 
<dl> 
<dt>Platform Specific Problems</dt> 

</dl> <dl> 
<dt>EBCDIC Platforms</dt> 
 
<dt>Cygwin 1.5 problems</dt> 
 
<dt>HP-UX: HP cc warnings about sendfile and sendpath</dt> 
 
<dt>IRIX: t/uni/tr_7jis.t falsely failing</dt> 
 
<dt>Mac OS X: no usemymalloc</dt> 
 
<dt>Tru64: No threaded builds with GNU cc (gcc)</dt> 
 
<dt>Win32: sysopen, sysread, syswrite</dt> 

</dl> 
<dl> 
<dt>Future Directions</dt> 
 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perl58delta - what is new for perl v5.8.0</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Highlights In 5.8.0</dt> 
 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>Binary Incompatibility</dt> 
 
<dt>64-bit platforms and malloc</dt> 
 
<dt>AIX Dynaloading</dt> 
 
<dt>Attributes for &quot;my&quot; variables now handled at run-time</dt> 
 
<dt>Socket Extension Dynamic in VMS</dt> 
 
<dt>IEEE-format Floating Point Default on OpenVMS Alpha</dt> 
 
<dt>New Unicode Semantics (no more &quot;use utf8&quot;, almost)</dt> 
 
<dt>New Unicode Properties</dt> 
 
<dt>REF(...) Instead Of SCALAR(...)</dt> 
 
<dt>pack/unpack D/F recycled</dt> 
 
<dt><b>glob()</b> now returns filenames in alphabetical order</dt> 
 
<dt>Deprecations</dt> 

</dl> 
<dl> 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>Unicode Overhaul</dt> 
 
<dt>PerlIO is Now The Default</dt> 
 
<dt>ithreads</dt> 
 
<dt>Restricted Hashes</dt> 
 
<dt>Safe Signals</dt> 
 
<dt>Understanding of Numbers</dt> 
 
<dt>Arrays now always interpolate into double-quoted strings [561]</dt> 
 
<dt>Miscellaneous Changes</dt> 

</dl> 
<dl> 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>New Modules and Pragmata</dt> 
 
<dt>Updated And Improved Modules and Pragmata</dt> 

</dl> 
<dl> 
<dt>Utility Changes</dt> 
 
<dt>New Documentation</dt> 
 
<dt>Performance Enhancements</dt> 
 
<dt>Installation and Configuration Improvements</dt> 

</dl> <dl> 
<dt>Generic Improvements</dt> 
 
<dt>New Or Improved Platforms</dt> 

</dl> 
<dl> 
<dt>Selected Bug Fixes</dt> 

</dl> <dl> 
<dt>Platform Specific Changes and Fixes</dt> 

</dl> 
<dl> 
<dt>New or Changed Diagnostics</dt> 
 
<dt>Changed Internals</dt> 
 
<dt>Security Vulnerability Closed [561]</dt> 
 
<dt>New Tests</dt> 
 
<dt>Known Problems</dt> 

</dl> <dl> 
<dt>The Compiler Suite Is Still Very Experimental</dt> 
 
<dt>Localising Tied Arrays and Hashes Is Broken</dt> 
 
<dt>Building Extensions Can Fail Because Of Largefiles</dt> 
 
<dt>Modifying $_ Inside for(..)</dt> 
 
<dt>mod_perl 1.26 Doesn't Build With Threaded Perl</dt> 
 
<dt>lib/ftmp-security tests warn 'system possibly insecure'</dt> 
 
<dt>libwww-perl (LWP) fails base/date #51</dt> 
 
<dt>PDL failing some tests</dt> 
 
<dt>Perl_get_sv</dt> 
 
<dt>Self-tying Problems</dt> 
 
<dt>ext/threads/t/libc</dt> 
 
<dt>Failure of Thread (5.005-style) tests</dt> 
 
<dt>Timing problems</dt> 
 
<dt>Tied/Magical Array/Hash Elements Do Not Autovivify</dt> 
 
<dt>Unicode in package/class and subroutine names does not work</dt> 

</dl> 
<dl> 
<dt>Platform Specific Problems</dt> 

</dl> <dl> 
<dt>AIX</dt> 
 
<dt>Alpha systems with old gccs fail several tests</dt> 
 
<dt>AmigaOS</dt> 
 
<dt>BeOS</dt> 
 
<dt>Cygwin &quot;unable to remap&quot;</dt> 
 
<dt>Cygwin ndbm tests fail on FAT</dt> 
 
<dt>DJGPP Failures</dt> 
 
<dt>FreeBSD built with ithreads coredumps reading large directories</dt> 
 
<dt>FreeBSD Failing locale Test 117 For ISO 8859-15 Locales</dt> 
 
<dt>IRIX fails ext/List/Util/t/shuffle.t or Digest::MD5</dt> 
 
<dt>HP-UX lib/posix Subtest 9 Fails When LP64-Configured</dt> 
 
<dt>Linux with glibc 2.2.5 fails t/op/int subtest #6 with -Duse64bitint</dt> 
 
<dt>Linux With Sfio Fails op/misc Test 48</dt> 
 
<dt>Mac OS X</dt> 
 
<dt>Mac OS X dyld undefined symbols</dt> 
 
<dt>OS/2 Test Failures</dt> 
 
<dt>op/sprintf tests 91, 129, and 130</dt> 
 
<dt>SCO</dt> 
 
<dt>Solaris 2.5</dt> 
 
<dt>Solaris x86 Fails Tests With -Duse64bitint</dt> 
 
<dt>SUPER-UX (NEC SX)</dt> 
 
<dt>Term::ReadKey not working on Win32</dt> 
 
<dt>UNICOS/mk</dt> 
 
<dt>UTS</dt> 
 
<dt>VOS (Stratus)</dt> 
 
<dt>VMS</dt> 
 
<dt>Win32</dt> 
 
<dt>XML::Parser not working</dt> 
 
<dt>z/OS (OS/390)</dt> 
 
<dt>Unicode Support on EBCDIC Still Spotty</dt> 
 
<dt>Seen In Perl 5.7 But Gone Now</dt> 

</dl> 
<dl> 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>perl561delta - what's new for perl v5.6.1</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Summary of changes between 5.6.0 and 5.6.1</dt> 

</dl> <dl> 
<dt>Security Issues</dt> 
 
<dt>Core bug fixes</dt> 
<dd>UNIVERSAL::isa(), Memory leaks, Numeric conversions, qw(a\\b), <b>caller()</b>, Bugs in regular expressions, &quot;slurp&quot; mode, Autovivification of symbolic references to special variables, Lexical warnings, Spurious warnings and errors, <b>glob()</b>, Tainting, <b>sort()</b>, #line directives, Subroutine prototypes, <b>map()</b>, Debugger, PERL5OPT, <b>chop()</b>, Unicode support, 64-bit support, Compiler, Lvalue subroutines, IO::Socket, File::Find, xsubpp, &quot;no Module;&quot;, Tests</dd> 
<dt>Core features</dt> 
 
<dt>Configuration issues</dt> 
 
<dt>Documentation</dt> 
 
<dt>Bundled modules</dt> 
<dd>B::Concise, File::Temp, Pod::LaTeX, Pod::Text::Overstrike, CGI, CPAN, Class::Struct, DB_File, Devel::Peek, File::Find, Getopt::Long, IO::Poll, IPC::Open3, Math::BigFloat, Math::Complex, Net::Ping, Opcode, Pod::Parser, Pod::Text, SDBM_File, Sys::Syslog, Tie::RefHash, Tie::SubstrHash</dd> 
<dt>Platform-specific improvements</dt> 
<dd>NCR MP-RAS, NonStop-UX</dd>
</dl> 
<dl> 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>Interpreter cloning, threads, and concurrency</dt> 
 
<dt>Lexically scoped warning categories</dt> 
 
<dt>Unicode and UTF-8 support</dt> 
 
<dt>Support for interpolating named characters</dt> 
 
<dt>&quot;our&quot; declarations</dt> 
 
<dt>Support for strings represented as a vector of ordinals</dt> 
 
<dt>Improved Perl version numbering system</dt> 
 
<dt>New syntax for declaring subroutine attributes</dt> 
 
<dt>File and directory handles can be autovivified</dt> 
 
<dt><b>open()</b> with more than two arguments</dt> 
 
<dt>64-bit support</dt> 
 
<dt>Large file support</dt> 
 
<dt>Long doubles</dt> 
 
<dt>&quot;more bits&quot;</dt> 
 
<dt>Enhanced support for <b>sort()</b> subroutines</dt> 
 
<dt>&quot;sort $coderef @foo&quot; allowed</dt> 
 
<dt>File globbing implemented internally</dt> 
 
<dt>Support for CHECK blocks</dt> 
 
<dt>POSIX character class syntax [: :] supported</dt> 
 
<dt>Better pseudo-random number generator</dt> 
 
<dt>Improved &quot;qw//&quot; operator</dt> 
 
<dt>Better worst-case behavior of hashes</dt> 
 
<dt><b>pack()</b> format 'Z' supported</dt> 
 
<dt><b>pack()</b> format modifier '!' supported</dt> 
 
<dt><b>pack()</b> and <b>unpack()</b> support counted strings</dt> 
 
<dt>Comments in <b>pack()</b> templates</dt> 
 
<dt>Weak references</dt> 
 
<dt>Binary numbers supported</dt> 
 
<dt>Lvalue subroutines</dt> 
 
<dt>Some arrows may be omitted in calls through references</dt> 
 
<dt>Boolean assignment operators are legal lvalues</dt> 
 
<dt><b>exists()</b> is supported on subroutine names</dt> 
 
<dt><b>exists()</b> and <b>delete()</b> are supported on array elements</dt> 
 
<dt>Pseudo-hashes work better</dt> 
 
<dt>Automatic flushing of output buffers</dt> 
 
<dt>Better diagnostics on meaningless filehandle operations</dt> 
 
<dt>Where possible, buffered data discarded from duped input filehandle</dt> 
 
<dt><b>eof()</b> has the same old magic as &lt;&gt;</dt> 
 
<dt><b>binmode()</b> can be used to set :crlf and :raw modes</dt> 
 
<dt>&quot;-T&quot; filetest recognizes UTF-8 encoded files as &quot;text&quot;</dt> 
 
<dt><b>system()</b>, backticks and pipe open now reflect <b>exec()</b> failure</dt> 
 
<dt>Improved diagnostics</dt> 
 
<dt>Diagnostics follow STDERR</dt> 
 
<dt>More consistent close-on-exec behavior</dt> 
 
<dt><b>syswrite()</b> ease-of-use</dt> 
 
<dt>Better syntax checks on parenthesized unary operators</dt> 
 
<dt>Bit operators support full native integer width</dt> 
 
<dt>Improved security features</dt> 
 
<dt>More functional bareword prototype (*)</dt> 
 
<dt>&quot;require&quot; and &quot;do&quot; may be overridden</dt> 
 
<dt>$^X variables may now have names longer than one character</dt> 
 
<dt>New variable $^C reflects &quot;-c&quot; switch</dt> 
 
<dt>New variable $^V contains Perl version as a string</dt> 
 
<dt>Optional Y2K warnings</dt> 
 
<dt>Arrays now always interpolate into double-quoted strings</dt> 
 
<dt>@- and @+ provide starting/ending offsets of regex submatches</dt> 

</dl> 
<dl> 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Modules</dt> 
<dd>attributes, B, Benchmark, ByteLoader, constant, charnames, Data::Dumper, DB, DB_File, Devel::DProf, Devel::Peek, Dumpvalue, DynaLoader, English, Env, Fcntl, File::Compare, File::Find, File::Glob, File::Spec, File::Spec::Functions, Getopt::Long, IO, JPL, lib, Math::BigInt, Math::Complex, Math::Trig, Pod::Parser, Pod::InputObjects, Pod::Checker, podchecker, Pod::ParseUtils, Pod::Find, Pod::Select, podselect, Pod::Usage, pod2usage, Pod::Text and Pod::Man, SDBM_File, Sys::Syslog, Sys::Hostname, Term::ANSIColor, Time::Local, Win32, XSLoader, DBM Filters</dd> 
<dt>Pragmata</dt> 

</dl> 
<dl> 
<dt>Utility Changes</dt> 

</dl> <dl> 
<dt>dprofpp</dt> 
 
<dt>find2perl</dt> 
 
<dt>h2xs</dt> 
 
<dt>perlcc</dt> 
 
<dt>perldoc</dt> 
 
<dt>The Perl Debugger</dt> 

</dl> 
<dl> 
<dt>Improved Documentation</dt> 
<dd>perlapi.pod, perlboot.pod, perlcompile.pod, perldbmfilter.pod, perldebug.pod, perldebguts.pod, perlfork.pod, perlfilter.pod, perlhack.pod, perlintern.pod, perllexwarn.pod, perlnumber.pod, perlopentut.pod, perlreftut.pod, perltootc.pod, perltodo.pod, perlunicode.pod</dd> 
<dt>Performance enhancements</dt> 

</dl> <dl> 
<dt>Simple <b>sort()</b> using { $a &lt;=&gt; $b } and the like are optimized</dt> 
 
<dt>Optimized assignments to lexical variables</dt> 
 
<dt>Faster subroutine calls</dt> 
 
<dt><b>delete()</b>, <b>each()</b>, <b>values()</b> and hash iteration are faster</dt> 

</dl> 
<dl> 
<dt>Installation and Configuration Improvements</dt> 

</dl> <dl> 
<dt>-Dusethreads means something different</dt> 
 
<dt>New Configure flags</dt> 
 
<dt>Threadedness and 64-bitness now more daring</dt> 
 
<dt>Long Doubles</dt> 
 
<dt>-Dusemorebits</dt> 
 
<dt>-Duselargefiles</dt> 
 
<dt>installusrbinperl</dt> 
 
<dt>SOCKS support</dt> 
 
<dt>&quot;-A&quot; flag</dt> 
 
<dt>Enhanced Installation Directories</dt> 
 
<dt>gcc automatically tried if 'cc' does not seem to be working</dt> 

</dl> 
<dl> 
<dt>Platform specific changes</dt> 

</dl> <dl> 
<dt>Supported platforms</dt> 
 
<dt>DOS</dt> 
 
<dt>OS390 (OpenEdition MVS)</dt> 
 
<dt>VMS</dt> 
 
<dt>Win32</dt> 

</dl> 
<dl> 
<dt>Significant bug fixes</dt> 

</dl> <dl> 
<dt>&lt;HANDLE&gt; on empty files</dt> 
 
<dt>&quot;eval '...'&quot; improvements</dt> 
 
<dt>All compilation errors are true errors</dt> 
 
<dt>Implicitly closed filehandles are safer</dt> 
 
<dt>Behavior of list slices is more consistent</dt> 
 
<dt>&quot;(\$)&quot; prototype and $foo{a}</dt> 
 
<dt>&quot;goto &amp;sub&quot; and AUTOLOAD</dt> 
 
<dt>&quot;-bareword&quot; allowed under &quot;use integer&quot;</dt> 
 
<dt>Failures in <b>DESTROY()</b></dt> 
 
<dt>Locale bugs fixed</dt> 
 
<dt>Memory leaks</dt> 
 
<dt>Spurious subroutine stubs after failed subroutine calls</dt> 
 
<dt>Taint failures under &quot;-U&quot;</dt> 
 
<dt>END blocks and the &quot;-c&quot; switch</dt> 
 
<dt>Potential to leak DATA filehandles</dt> 

</dl> 
<dl> 
<dt>New or Changed Diagnostics</dt> 
<dd>&quot;%s&quot; variable %s masks earlier declaration in same %s, &quot;my sub&quot; not yet implemented, &quot;our&quot; variable %s redeclared, '!' allowed only after types %s, / cannot take a count, / must be followed by a, A or Z, / must be followed by a*, A* or Z*, / must follow a numeric type, /%s/: Unrecognized escape \\%c passed through, /%s/: Unrecognized escape \\%c in character class passed through, /%s/ should probably be written as &quot;%s&quot;, %s() called too early to check prototype, %s argument is not a HASH or ARRAY element, %s argument is not a HASH or ARRAY element or slice, %s argument is not a subroutine name, %s package attribute may clash with future reserved word: %s, (in cleanup) %s, &lt;&gt; should be quotes, Attempt to join self, Bad evalled substitution pattern, Bad <b>realloc()</b> ignored, Bareword found in conditional, Binary number &gt; 0b11111111111111111111111111111111 non-portable, Bit vector size &gt; 32 non-portable, Buffer overflow in prime_env_iter: %s, Can't check filesystem of script &quot;%s&quot;, Can't declare class for non-scalar %s in &quot;%s&quot;, Can't declare %s in &quot;%s&quot;, Can't ignore signal CHLD, forcing to default, Can't modify non-lvalue subroutine call, Can't read CRTL environ, Can't remove %s: %s, skipping file, Can't return %s from lvalue subroutine, Can't weaken a nonreference, Character class [:%s:] unknown, Character class syntax [%s] belongs inside character classes, Constant is not %s reference, constant(%s): %s, CORE::%s is not a keyword, defined(@array) is deprecated, defined(%hash) is deprecated, Did not produce a valid header, (Did you mean &quot;local&quot; instead of &quot;our&quot;?), Document contains no data, entering effective %s failed, false [] range &quot;%s&quot; in regexp, Filehandle %s opened only for output, <b>flock()</b> on closed filehandle %s, Global symbol &quot;%s&quot; requires explicit package name, Hexadecimal number &gt; 0xffffffff non-portable, Ill-formed CRTL environ value &quot;%s&quot;, Ill-formed message in prime_env_iter: |%s|, Illegal binary digit %s, Illegal binary digit %s ignored, Illegal number of bits in vec, Integer overflow in %s number, Invalid %s attribute: %s, Invalid %s attributes: %s, invalid [] range &quot;%s&quot; in regexp, Invalid separator character %s in attribute list, Invalid separator character %s in subroutine attribute list, leaving effective %s failed, Lvalue subs returning %s not implemented yet, Method %s not permitted, Missing %sbrace%s on \N{}, Missing command in piped open, Missing name in &quot;my sub&quot;, No %s specified for -%c, No package name allowed for variable %s in &quot;our&quot;, No space allowed after -%c, no UTC offset information; assuming local time is UTC, Octal number &gt; 037777777777 non-portable, panic: del_backref, panic: kid popen errno read, panic: magic_killbackrefs, Parentheses missing around &quot;%s&quot; list, Possible unintended interpolation of %s in string, Possible Y2K bug: %s, pragma &quot;attrs&quot; is deprecated, use &quot;sub NAME : ATTRS&quot; instead, Premature end of script headers, Repeat count in pack overflows, Repeat count in unpack overflows, <b>realloc()</b> of freed memory ignored, Reference is already weak, setpgrp can't take arguments, Strange *+?{} on zero-length expression, switching effective %s is not implemented, This Perl can't reset CRTL environ elements (%s), This Perl can't set CRTL environ elements (%s=%s), Too late to run %s block, Unknown <b>open()</b> mode '%s', Unknown process %x sent message to prime_env_iter: %s, Unrecognized escape \\%c passed through, Unterminated attribute parameter in attribute list, Unterminated attribute list, Unterminated attribute parameter in subroutine attribute list, Unterminated subroutine attribute list, Value of CLI symbol &quot;%s&quot; too long, Version number must be a constant number</dd> 
<dt>New tests</dt> 
 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>Perl Source Incompatibilities</dt> 
<dd>CHECK is a new keyword, Treatment of list slices of undef has changed, Format of $English::PERL_VERSION is different, Literals of the form 1.2.3 parse differently, Possibly changed pseudo-random number generator, Hashing function for hash keys has changed, &quot;undef&quot; fails on read only values, Close-on-exec bit may be set on pipe and socket handles, Writing &quot;$$1&quot; to mean &quot;${$}1&quot; is unsupported, <b>delete()</b>, <b>each()</b>, <b>values()</b> and &quot;\(%h)&quot;, vec(EXPR,OFFSET,BITS) enforces powers-of-two BITS, Text of some diagnostic output has changed, &quot;%@&quot; has been removed, Parenthesized <b>not()</b> behaves like a list operator, Semantics of bareword prototype &quot;(*)&quot; have changed, Semantics of bit operators may have changed on 64-bit platforms, More builtins taint their results</dd> 
<dt>C Source Incompatibilities</dt> 
<dd>&quot;PERL_POLLUTE&quot;, &quot;PERL_IMPLICIT_CONTEXT&quot;, &quot;PERL_POLLUTE_MALLOC&quot;</dd> 
<dt>Compatible C Source API Changes</dt> 
<dd>&quot;PATCHLEVEL&quot; is now &quot;PERL_VERSION&quot;</dd> 
<dt>Binary Incompatibilities</dt> 

</dl> 
<dl> 
<dt>Known Problems</dt> 

</dl> <dl> 
<dt>Localizing a tied hash element may leak memory</dt> 
 
<dt>Known test failures</dt> 
 
<dt>EBCDIC platforms not fully supported</dt> 
 
<dt>UNICOS/mk CC failures during Configure run</dt> 
 
<dt>Arrow operator and arrays</dt> 
 
<dt>Experimental features</dt> 
<dd>Threads, Unicode, 64-bit support, Lvalue subroutines, Weak references, The pseudo-hash data type, The Compiler suite, Internal implementation of file globbing, The DB module, The regular expression code constructs:</dd>
</dl> 
<dl> 
<dt>Obsolete Diagnostics</dt> 
<dd>Character class syntax [: :] is reserved for future extensions, Ill-formed logical name |%s| in prime_env_iter, In string, @%s now must be written as \@%s, Probable precedence problem on %s, regexp too big, Use of &quot;$$&lt;digit&gt;&quot; to mean &quot;${$}&lt;digit&gt;&quot; is deprecated</dd> 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>perl56delta - what's new for perl v5.6.0</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Core Enhancements</dt> 

</dl> <dl> 
<dt>Interpreter cloning, threads, and concurrency</dt> 
 
<dt>Lexically scoped warning categories</dt> 
 
<dt>Unicode and UTF-8 support</dt> 
 
<dt>Support for interpolating named characters</dt> 
 
<dt>&quot;our&quot; declarations</dt> 
 
<dt>Support for strings represented as a vector of ordinals</dt> 
 
<dt>Improved Perl version numbering system</dt> 
 
<dt>New syntax for declaring subroutine attributes</dt> 
 
<dt>File and directory handles can be autovivified</dt> 
 
<dt><b>open()</b> with more than two arguments</dt> 
 
<dt>64-bit support</dt> 
 
<dt>Large file support</dt> 
 
<dt>Long doubles</dt> 
 
<dt>&quot;more bits&quot;</dt> 
 
<dt>Enhanced support for <b>sort()</b> subroutines</dt> 
 
<dt>&quot;sort $coderef @foo&quot; allowed</dt> 
 
<dt>File globbing implemented internally</dt> 
 
<dt>Support for CHECK blocks</dt> 
 
<dt>POSIX character class syntax [: :] supported</dt> 
 
<dt>Better pseudo-random number generator</dt> 
 
<dt>Improved &quot;qw//&quot; operator</dt> 
 
<dt>Better worst-case behavior of hashes</dt> 
 
<dt><b>pack()</b> format 'Z' supported</dt> 
 
<dt><b>pack()</b> format modifier '!' supported</dt> 
 
<dt><b>pack()</b> and <b>unpack()</b> support counted strings</dt> 
 
<dt>Comments in <b>pack()</b> templates</dt> 
 
<dt>Weak references</dt> 
 
<dt>Binary numbers supported</dt> 
 
<dt>Lvalue subroutines</dt> 
 
<dt>Some arrows may be omitted in calls through references</dt> 
 
<dt>Boolean assignment operators are legal lvalues</dt> 
 
<dt><b>exists()</b> is supported on subroutine names</dt> 
 
<dt><b>exists()</b> and <b>delete()</b> are supported on array elements</dt> 
 
<dt>Pseudo-hashes work better</dt> 
 
<dt>Automatic flushing of output buffers</dt> 
 
<dt>Better diagnostics on meaningless filehandle operations</dt> 
 
<dt>Where possible, buffered data discarded from duped input filehandle</dt> 
 
<dt><b>eof()</b> has the same old magic as &lt;&gt;</dt> 
 
<dt><b>binmode()</b> can be used to set :crlf and :raw modes</dt> 
 
<dt>&quot;-T&quot; filetest recognizes UTF-8 encoded files as &quot;text&quot;</dt> 
 
<dt><b>system()</b>, backticks and pipe open now reflect <b>exec()</b> failure</dt> 
 
<dt>Improved diagnostics</dt> 
 
<dt>Diagnostics follow STDERR</dt> 
 
<dt>More consistent close-on-exec behavior</dt> 
 
<dt><b>syswrite()</b> ease-of-use</dt> 
 
<dt>Better syntax checks on parenthesized unary operators</dt> 
 
<dt>Bit operators support full native integer width</dt> 
 
<dt>Improved security features</dt> 
 
<dt>More functional bareword prototype (*)</dt> 
 
<dt>&quot;require&quot; and &quot;do&quot; may be overridden</dt> 
 
<dt>$^X variables may now have names longer than one character</dt> 
 
<dt>New variable $^C reflects &quot;-c&quot; switch</dt> 
 
<dt>New variable $^V contains Perl version as a string</dt> 
 
<dt>Optional Y2K warnings</dt> 
 
<dt>Arrays now always interpolate into double-quoted strings</dt> 
 
<dt>@- and @+ provide starting/ending offsets of regex matches</dt> 

</dl> 
<dl> 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>Modules</dt> 
<dd>attributes, B, Benchmark, ByteLoader, constant, charnames, Data::Dumper, DB, DB_File, Devel::DProf, Devel::Peek, Dumpvalue, DynaLoader, English, Env, Fcntl, File::Compare, File::Find, File::Glob, File::Spec, File::Spec::Functions, Getopt::Long, IO, JPL, lib, Math::BigInt, Math::Complex, Math::Trig, Pod::Parser, Pod::InputObjects, Pod::Checker, podchecker, Pod::ParseUtils, Pod::Find, Pod::Select, podselect, Pod::Usage, pod2usage, Pod::Text and Pod::Man, SDBM_File, Sys::Syslog, Sys::Hostname, Term::ANSIColor, Time::Local, Win32, XSLoader, DBM Filters</dd> 
<dt>Pragmata</dt> 

</dl> 
<dl> 
<dt>Utility Changes</dt> 

</dl> <dl> 
<dt>dprofpp</dt> 
 
<dt>find2perl</dt> 
 
<dt>h2xs</dt> 
 
<dt>perlcc</dt> 
 
<dt>perldoc</dt> 
 
<dt>The Perl Debugger</dt> 

</dl> 
<dl> 
<dt>Improved Documentation</dt> 
<dd>perlapi.pod, perlboot.pod, perlcompile.pod, perldbmfilter.pod, perldebug.pod, perldebguts.pod, perlfork.pod, perlfilter.pod, perlhack.pod, perlintern.pod, perllexwarn.pod, perlnumber.pod, perlopentut.pod, perlreftut.pod, perltootc.pod, perltodo.pod, perlunicode.pod</dd> 
<dt>Performance enhancements</dt> 

</dl> <dl> 
<dt>Simple <b>sort()</b> using { $a &lt;=&gt; $b } and the like are optimized</dt> 
 
<dt>Optimized assignments to lexical variables</dt> 
 
<dt>Faster subroutine calls</dt> 
 
<dt><b>delete()</b>, <b>each()</b>, <b>values()</b> and hash iteration are faster</dt> 

</dl> 
<dl> 
<dt>Installation and Configuration Improvements</dt> 

</dl> <dl> 
<dt>-Dusethreads means something different</dt> 
 
<dt>New Configure flags</dt> 
 
<dt>Threadedness and 64-bitness now more daring</dt> 
 
<dt>Long Doubles</dt> 
 
<dt>-Dusemorebits</dt> 
 
<dt>-Duselargefiles</dt> 
 
<dt>installusrbinperl</dt> 
 
<dt>SOCKS support</dt> 
 
<dt>&quot;-A&quot; flag</dt> 
 
<dt>Enhanced Installation Directories</dt> 

</dl> 
<dl> 
<dt>Platform specific changes</dt> 

</dl> <dl> 
<dt>Supported platforms</dt> 
 
<dt>DOS</dt> 
 
<dt>OS390 (OpenEdition MVS)</dt> 
 
<dt>VMS</dt> 
 
<dt>Win32</dt> 

</dl> 
<dl> 
<dt>Significant bug fixes</dt> 

</dl> <dl> 
<dt>&lt;HANDLE&gt; on empty files</dt> 
 
<dt>&quot;eval '...'&quot; improvements</dt> 
 
<dt>All compilation errors are true errors</dt> 
 
<dt>Implicitly closed filehandles are safer</dt> 
 
<dt>Behavior of list slices is more consistent</dt> 
 
<dt>&quot;(\$)&quot; prototype and $foo{a}</dt> 
 
<dt>&quot;goto &amp;sub&quot; and AUTOLOAD</dt> 
 
<dt>&quot;-bareword&quot; allowed under &quot;use integer&quot;</dt> 
 
<dt>Failures in <b>DESTROY()</b></dt> 
 
<dt>Locale bugs fixed</dt> 
 
<dt>Memory leaks</dt> 
 
<dt>Spurious subroutine stubs after failed subroutine calls</dt> 
 
<dt>Taint failures under &quot;-U&quot;</dt> 
 
<dt>END blocks and the &quot;-c&quot; switch</dt> 
 
<dt>Potential to leak DATA filehandles</dt> 

</dl> 
<dl> 
<dt>New or Changed Diagnostics</dt> 
<dd>&quot;%s&quot; variable %s masks earlier declaration in same %s, &quot;my sub&quot; not yet implemented, &quot;our&quot; variable %s redeclared, '!' allowed only after types %s, / cannot take a count, / must be followed by a, A or Z, / must be followed by a*, A* or Z*, / must follow a numeric type, /%s/: Unrecognized escape \\%c passed through, /%s/: Unrecognized escape \\%c in character class passed through, /%s/ should probably be written as &quot;%s&quot;, %s() called too early to check prototype, %s argument is not a HASH or ARRAY element, %s argument is not a HASH or ARRAY element or slice, %s argument is not a subroutine name, %s package attribute may clash with future reserved word: %s, (in cleanup) %s, &lt;&gt; should be quotes, Attempt to join self, Bad evalled substitution pattern, Bad <b>realloc()</b> ignored, Bareword found in conditional, Binary number &gt; 0b11111111111111111111111111111111 non-portable, Bit vector size &gt; 32 non-portable, Buffer overflow in prime_env_iter: %s, Can't check filesystem of script &quot;%s&quot;, Can't declare class for non-scalar %s in &quot;%s&quot;, Can't declare %s in &quot;%s&quot;, Can't ignore signal CHLD, forcing to default, Can't modify non-lvalue subroutine call, Can't read CRTL environ, Can't remove %s: %s, skipping file, Can't return %s from lvalue subroutine, Can't weaken a nonreference, Character class [:%s:] unknown, Character class syntax [%s] belongs inside character classes, Constant is not %s reference, constant(%s): %s, CORE::%s is not a keyword, defined(@array) is deprecated, defined(%hash) is deprecated, Did not produce a valid header, (Did you mean &quot;local&quot; instead of &quot;our&quot;?), Document contains no data, entering effective %s failed, false [] range &quot;%s&quot; in regexp, Filehandle %s opened only for output, <b>flock()</b> on closed filehandle %s, Global symbol &quot;%s&quot; requires explicit package name, Hexadecimal number &gt; 0xffffffff non-portable, Ill-formed CRTL environ value &quot;%s&quot;, Ill-formed message in prime_env_iter: |%s|, Illegal binary digit %s, Illegal binary digit %s ignored, Illegal number of bits in vec, Integer overflow in %s number, Invalid %s attribute: %s, Invalid %s attributes: %s, invalid [] range &quot;%s&quot; in regexp, Invalid separator character %s in attribute list, Invalid separator character %s in subroutine attribute list, leaving effective %s failed, Lvalue subs returning %s not implemented yet, Method %s not permitted, Missing %sbrace%s on \N{}, Missing command in piped open, Missing name in &quot;my sub&quot;, No %s specified for -%c, No package name allowed for variable %s in &quot;our&quot;, No space allowed after -%c, no UTC offset information; assuming local time is UTC, Octal number &gt; 037777777777 non-portable, panic: del_backref, panic: kid popen errno read, panic: magic_killbackrefs, Parentheses missing around &quot;%s&quot; list, Possible unintended interpolation of %s in string, Possible Y2K bug: %s, pragma &quot;attrs&quot; is deprecated, use &quot;sub NAME : ATTRS&quot; instead, Premature end of script headers, Repeat count in pack overflows, Repeat count in unpack overflows, <b>realloc()</b> of freed memory ignored, Reference is already weak, setpgrp can't take arguments, Strange *+?{} on zero-length expression, switching effective %s is not implemented, This Perl can't reset CRTL environ elements (%s), This Perl can't set CRTL environ elements (%s=%s), Too late to run %s block, Unknown <b>open()</b> mode '%s', Unknown process %x sent message to prime_env_iter: %s, Unrecognized escape \\%c passed through, Unterminated attribute parameter in attribute list, Unterminated attribute list, Unterminated attribute parameter in subroutine attribute list, Unterminated subroutine attribute list, Value of CLI symbol &quot;%s&quot; too long, Version number must be a constant number</dd> 
<dt>New tests</dt> 
 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>Perl Source Incompatibilities</dt> 
<dd>CHECK is a new keyword, Treatment of list slices of undef has changed, Format of $English::PERL_VERSION is different, Literals of the form 1.2.3 parse differently, Possibly changed pseudo-random number generator, Hashing function for hash keys has changed, &quot;undef&quot; fails on read only values, Close-on-exec bit may be set on pipe and socket handles, Writing &quot;$$1&quot; to mean &quot;${$}1&quot; is unsupported, <b>delete()</b>, <b>each()</b>, <b>values()</b> and &quot;\(%h)&quot;, vec(EXPR,OFFSET,BITS) enforces powers-of-two BITS, Text of some diagnostic output has changed, &quot;%@&quot; has been removed, Parenthesized <b>not()</b> behaves like a list operator, Semantics of bareword prototype &quot;(*)&quot; have changed, Semantics of bit operators may have changed on 64-bit platforms, More builtins taint their results</dd> 
<dt>C Source Incompatibilities</dt> 
<dd>&quot;PERL_POLLUTE&quot;, &quot;PERL_IMPLICIT_CONTEXT&quot;, &quot;PERL_POLLUTE_MALLOC&quot;</dd> 
<dt>Compatible C Source API Changes</dt> 
<dd>&quot;PATCHLEVEL&quot; is now &quot;PERL_VERSION&quot;</dd> 
<dt>Binary Incompatibilities</dt> 

</dl> 
<dl> 
<dt>Known Problems</dt> 

</dl> <dl> 
<dt>Thread test failures</dt> 
 
<dt>EBCDIC platforms not supported</dt> 
 
<dt>In 64-bit HP-UX the lib/io_multihomed test may hang</dt> 
 
<dt>NEXTSTEP 3.3 POSIX test failure</dt> 
 
<dt>Tru64 (aka Digital UNIX, aka DEC OSF/1) lib/sdbm test failure with gcc</dt> 
 
<dt>UNICOS/mk CC failures during Configure run</dt> 
 
<dt>Arrow operator and arrays</dt> 
 
<dt>Experimental features</dt> 
<dd>Threads, Unicode, 64-bit support, Lvalue subroutines, Weak references, The pseudo-hash data type, The Compiler suite, Internal implementation of file globbing, The DB module, The regular expression code constructs:</dd>
</dl> 
<dl> 
<dt>Obsolete Diagnostics</dt> 
<dd>Character class syntax [: :] is reserved for future extensions, Ill-formed logical name |%s| in prime_env_iter, In string, @%s now must be written as \@%s, Probable precedence problem on %s, regexp too big, Use of &quot;$$&lt;digit&gt;&quot; to mean &quot;${$}&lt;digit&gt;&quot; is deprecated</dd> 
<dt>Reporting Bugs</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>perl5005delta - what's new for perl5.005</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>About the new versioning system</dt> 
 
<dt>Incompatible Changes</dt> 

</dl> <dl> 
<dt>WARNING:	This version is not binary compatible with Perl 5.004</dt> 
 
<dt>Default installation structure has changed</dt> 
 
<dt>Perl Source Compatibility</dt> 
 
<dt>C Source Compatibility</dt> 
 
<dt>Binary Compatibility</dt> 
 
<dt>Security fixes may affect compatibility</dt> 
 
<dt>Relaxed new mandatory warnings introduced in 5.004</dt> 
 
<dt>Licensing</dt> 

</dl> 
<dl> 
<dt>Core Changes</dt> 

</dl> <dl> 
<dt>Threads</dt> 
 
<dt>Compiler</dt> 
 
<dt>Regular Expressions</dt> 
<dd>Many new and improved optimizations, Many bug fixes, New regular expression constructs, New operator for precompiled regular expressions, Other improvements, Incompatible changes</dd> 
<dt>Improved <b>malloc()</b></dt> 
 
<dt>Quicksort is internally implemented</dt> 
 
<dt>Reliable signals</dt> 
 
<dt>Reliable stack pointers</dt> 
 
<dt>More generous treatment of carriage returns</dt> 
 
<dt>Memory leaks</dt> 
 
<dt>Better support for multiple interpreters</dt> 
 
<dt>Behavior of <b>local()</b> on array and hash elements is now well-defined</dt> 
 
<dt>&quot;%!&quot; is transparently tied to the Errno module</dt> 
 
<dt>Pseudo-hashes are supported</dt> 
 
<dt>&quot;EXPR foreach EXPR&quot; is supported</dt> 
 
<dt>Keywords can be globally overridden</dt> 
 
<dt>$^E is meaningful on Win32</dt> 
 
<dt>&quot;foreach (1..1000000)&quot; optimized</dt> 
 
<dt>&quot;Foo::&quot; can be used as implicitly quoted package name</dt> 
 
<dt>&quot;exists $Foo::{Bar::}&quot; tests existence of a package</dt> 
 
<dt>Better locale support</dt> 
 
<dt>Experimental support for 64-bit platforms</dt> 
 
<dt><b>prototype()</b> returns useful results on builtins</dt> 
 
<dt>Extended support for exception handling</dt> 
 
<dt>Re-blessing in <b>DESTROY()</b> supported for chaining <b>DESTROY()</b> methods</dt> 
 
<dt>All &quot;printf&quot; format conversions are handled internally</dt> 
 
<dt>New &quot;INIT&quot; keyword</dt> 
 
<dt>New &quot;lock&quot; keyword</dt> 
 
<dt>New &quot;qr//&quot; operator</dt> 
 
<dt>&quot;our&quot; is now a reserved word</dt> 
 
<dt>Tied arrays are now fully supported</dt> 
 
<dt>Tied handles support is better</dt> 
 
<dt>4th argument to substr</dt> 
 
<dt>Negative LENGTH argument to splice</dt> 
 
<dt>Magic lvalues are now more magical</dt> 
 
<dt>&lt;&gt; now reads in records</dt> 

</dl> 
<dl> 
<dt>Supported Platforms</dt> 

</dl> <dl> 
<dt>New Platforms</dt> 
 
<dt>Changes in existing support</dt> 

</dl> 
<dl> 
<dt>Modules and Pragmata</dt> 

</dl> <dl> 
<dt>New Modules</dt> 
<dd>B, Data::Dumper, Dumpvalue, Errno, File::Spec, ExtUtils::Installed, ExtUtils::Packlist, Fatal, IPC::SysV, Test, Tie::Array, Tie::Handle, Thread, attrs, fields, re</dd> 
<dt>Changes in existing modules</dt> 
<dd>Benchmark, Carp, CGI, Fcntl, Math::Complex, Math::Trig, POSIX, DB_File, MakeMaker, CPAN, Cwd</dd>
</dl> 
<dl> 
<dt>Utility Changes</dt> 
 
<dt>Documentation Changes</dt> 
 
<dt>New Diagnostics</dt> 
<dd>Ambiguous call resolved as CORE::%s(), qualify as such or use &amp;, Bad index while coercing array into hash, Bareword &quot;%s&quot; refers to nonexistent package, Can't call method &quot;%s&quot; on an undefined value, Can't check filesystem of script &quot;%s&quot; for nosuid, Can't coerce array into hash, Can't goto subroutine from an eval-string, Can't localize pseudo-hash element, Can't use %%! because Errno.pm is not available, Cannot find an opnumber for &quot;%s&quot;, Character class syntax [. .] is reserved for future extensions, Character class syntax [: :] is reserved for future extensions, Character class syntax [= =] is reserved for future extensions, %s: Eval-group in insecure regular expression, %s: Eval-group not allowed, use re 'eval', %s: Eval-group not allowed at run time, Explicit blessing to '' (assuming package main), Illegal hex digit ignored, No such array field, No such field &quot;%s&quot; in variable %s of type %s, Out of memory during ridiculously large request, Range iterator outside integer range, Recursive inheritance detected while looking for method '%s' %s, Reference found where even-sized list expected, Undefined value assigned to typeglob, Use of reserved word &quot;%s&quot; is deprecated, perl: warning: Setting locale failed</dd> 
<dt>Obsolete Diagnostics</dt> 
<dd>Can't <b>mktemp()</b>, Can't write to temp file for <b>-e</b>: %s, Cannot open temporary file, regexp too big</dd> 
<dt>Configuration Changes</dt> 
 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>perl5004delta - what's new for perl5.004</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Supported Environments</dt> 
 
<dt>Core Changes</dt> 

</dl> <dl> 
<dt>List assignment to %ENV works</dt> 
 
<dt>Change to &quot;Can't locate Foo.pm in @INC&quot; error</dt> 
 
<dt>Compilation option: Binary compatibility with 5.003</dt> 
 
<dt>$PERL5OPT environment variable</dt> 
 
<dt>Limitations on <b>-M</b>, <b>-m</b>, and <b>-T</b> options</dt> 
 
<dt>More precise warnings</dt> 
 
<dt>Deprecated: Inherited &quot;AUTOLOAD&quot; for non-methods</dt> 
 
<dt>Previously deprecated %OVERLOAD is no longer usable</dt> 
 
<dt>Subroutine arguments created only when they're modified</dt> 
 
<dt>Group vector changeable with $)</dt> 
 
<dt>Fixed parsing of $$&lt;digit&gt;, &amp;$&lt;digit&gt;, etc.</dt> 
 
<dt>Fixed localization of $&lt;digit&gt;, $&amp;, etc.</dt> 
 
<dt>No resetting of $. on implicit close</dt> 
 
<dt>&quot;wantarray&quot; may return undef</dt> 
 
<dt>&quot;eval EXPR&quot; determines value of EXPR in scalar context</dt> 
 
<dt>Changes to tainting checks</dt> 
<dd>No <b>glob()</b> or &lt;*&gt;, No spawning if tainted $CDPATH, $ENV, $BASH_ENV, No spawning if tainted $TERM doesn't look like a terminal name</dd> 
<dt>New Opcode module and revised Safe module</dt> 
 
<dt>Embedding improvements</dt> 
 
<dt>Internal change: FileHandle class based on IO::* classes</dt> 
 
<dt>Internal change: PerlIO abstraction interface</dt> 
 
<dt>New and changed syntax</dt> 
<dd>$coderef-&gt;(PARAMS)</dd> 
<dt>New and changed builtin constants</dt> 
<dd>__PACKAGE__</dd> 
<dt>New and changed builtin variables</dt> 
<dd>$^E, $^H, $^M</dd> 
<dt>New and changed builtin functions</dt> 
<dd>delete on slices, flock, printf and sprintf, keys as an lvalue, <b>my()</b> in Control Structures, <b>pack()</b> and <b>unpack()</b>, <b>sysseek()</b>, use VERSION, use Module VERSION LIST, prototype(FUNCTION), srand, $_ as Default, &quot;m//gc&quot; does not reset search position on failure, &quot;m//x&quot; ignores whitespace before ?*+{}, nested &quot;sub{}&quot; closures work now, formats work right on changing lexicals</dd> 
<dt>New builtin methods</dt> 
<dd>isa(CLASS), can(METHOD), VERSION( [NEED] )</dd> 
<dt>TIEHANDLE now supported</dt> 
<dd>TIEHANDLE classname, LIST, PRINT this, LIST, PRINTF this, LIST, READ this LIST, READLINE this, GETC this, DESTROY this</dd> 
<dt>Malloc enhancements</dt> 
<dd>-DPERL_EMERGENCY_SBRK, -DPACK_MALLOC, -DTWO_POT_OPTIMIZE</dd> 
<dt>Miscellaneous efficiency enhancements</dt> 

</dl> 
<dl> 
<dt>Support for More Operating Systems</dt> 

</dl> <dl> 
<dt>Win32</dt> 
 
<dt>Plan 9</dt> 
 
<dt>QNX</dt> 
 
<dt>AmigaOS</dt> 

</dl> 
<dl> 
<dt>Pragmata</dt> 
<dd>use autouse MODULE =&gt; qw(sub1 sub2 sub3), use blib, use blib 'dir', use constant NAME =&gt; VALUE, use locale, use ops, use vmsish</dd> 
<dt>Modules</dt> 

</dl> <dl> 
<dt>Required Updates</dt> 
 
<dt>Installation directories</dt> 
 
<dt>Module information summary</dt> 
 
<dt>Fcntl</dt> 
 
<dt>IO</dt> 
 
<dt>Math::Complex</dt> 
 
<dt>Math::Trig</dt> 
 
<dt>DB_File</dt> 
 
<dt>Net::Ping</dt> 
 
<dt>Object-oriented overrides for builtin operators</dt> 

</dl> 
<dl> 
<dt>Utility Changes</dt> 

</dl> <dl> 
<dt>pod2html</dt> 
<dd>Sends converted HTML to standard output</dd> 
<dt>xsubpp</dt> 
<dd>&quot;void&quot; XSUBs now default to returning nothing</dd>
</dl> 
<dl> 
<dt>C Language API Changes</dt> 
<dd>&quot;gv_fetchmethod&quot; and &quot;perl_call_sv&quot;, &quot;perl_eval_pv&quot;, Extended API for manipulating hashes</dd> 
<dt>Documentation Changes</dt> 
<dd>perldelta, perlfaq, perllocale, perltoot, perlapio, perlmodlib, perldebug, perlsec</dd> 
<dt>New Diagnostics</dt> 
<dd>&quot;my&quot; variable %s masks earlier declaration in same scope, %s argument is not a HASH element or slice, Allocation too large: %lx, Allocation too large, Applying %s to %s will act on scalar(%s), Attempt to free nonexistent shared string, Attempt to use reference as lvalue in substr, Bareword &quot;%s&quot; refers to nonexistent package, Can't redefine active sort subroutine %s, Can't use bareword (&quot;%s&quot;) as %s ref while &quot;strict refs&quot; in use, Cannot resolve method `%s' overloading `%s' in package `%s', Constant subroutine %s redefined, Constant subroutine %s undefined, Copy method did not return a reference, Died, Exiting pseudo-block via %s, Identifier too long, Illegal character %s (carriage return), Illegal switch in PERL5OPT: %s, Integer overflow in hex number, Integer overflow in octal number, internal error: glob failed, Invalid conversion in %s: &quot;%s&quot;, Invalid type in pack: '%s', Invalid type in unpack: '%s', Name &quot;%s::%s&quot; used only once: possible typo, Null picture in formline, Offset outside string, Out of memory!, Out of memory during request for %s, panic: frexp, Possible attempt to put comments in <b>qw()</b> list, Possible attempt to separate words with commas, Scalar value @%s{%s} better written as $%s{%s}, Stub found while resolving method `%s' overloading `%s' in %s, Too late for &quot;<b>-T</b>&quot; option, untie attempted while %d inner references still exist, Unrecognized character %s, Unsupported function fork, Use of &quot;$$&lt;digit&gt;&quot; to mean &quot;${$}&lt;digit&gt;&quot; is deprecated, Value of %s can be &quot;0&quot;; test with <b>defined()</b>, Variable &quot;%s&quot; may be unavailable, Variable &quot;%s&quot; will not stay shared, Warning: something's wrong, Ill-formed logical name |%s| in prime_env_iter, Got an error from DosAllocMem, Malformed PERLLIB_PREFIX, PERL_SH_DIR too long, Process terminated by SIG%s</dd> 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>perlbook - Books about and related to Perl</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>The most popular books</dt> 
<dd><i>Programming Perl</i> (the &quot;Camel Book&quot;):, <i>The Perl Cookbook</i> (the &quot;Ram Book&quot;):, <i>Learning Perl</i> (the &quot;Llama Book&quot;), <i>Intermediate Perl</i> (the &quot;Alpaca Book&quot;)</dd> 
<dt>References</dt> 
<dd><i>Perl 5 Pocket Reference</i>, <i>Perl Debugger Pocket Reference</i>, <i>Regular</i> <i>Expression Pocket Reference</i></dd> 
<dt>Tutorials</dt> 
<dd><i>Beginning Perl</i>, <i>Learning Perl</i> (the &quot;Llama Book&quot;), <i>Intermediate</i> <i>Perl</i> (the &quot;Alpaca Book&quot;), <i>Mastering Perl</i>, <i>Effective Perl Programming</i></dd> 
<dt>Task-Oriented</dt> 
<dd><i>Writing Perl Modules for CPAN</i>, <i>The Perl Cookbook</i>, <i>Automating System</i> <i>Administration with Perl</i>, <i>Real World SQL Server Administration with</i> <i>Perl</i></dd> 
<dt>Special Topics</dt> 
<dd><i>Regular Expressions Cookbook</i>, <i>Programming the Perl DBI</i>, <i>Perl Best</i> <i>Practices</i>, <i>Higher-Order Perl</i>, <i>Mastering Regular Expressions</i>, <i>Network Programming with Perl</i>, <i>Perl Template Toolkit</i>, <i>Object</i> <i>Oriented Perl</i>, <i>Data Munging with Perl</i>, <i>Mastering Perl/Tk</i>, <i>Extending and Embedding Perl</i>, <i>Pro Perl Debugging</i></dd> 
<dt>Free (as in beer) books</dt> 
 
<dt>Other interesting, non-Perl books</dt> 
<dd><i>Programming Pearls</i>, <i>More Programming Pearls</i></dd> 
<dt>A note on freshness</dt> 
 
<dt>Get your book listed</dt> 

</dl>  <h3>perlcommunity - a brief overview of the Perl community</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Where to Find the Community</dt> 
 
<dt>Mailing Lists and Newsgroups</dt> 
 
<dt>IRC</dt> 
 
<dt>Websites</dt> 
<dd>&lt;https://perl.com/&gt;, &lt;https://blogs.perl.org/&gt;, &lt;https://perl.theplanetarium.org/&gt;, &lt;https://perlweekly.com/&gt;, &lt;https://www.perlmonks.org/&gt;, &lt;https://stackoverflow.com/&gt;</dd> 
<dt>User Groups</dt> 
 
<dt>Workshops</dt> 
 
<dt>Hackathons</dt> 
 
<dt>Conventions</dt> 
<dd>The Perl Conference, OSCON</dd>
</dl> 
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>perldoc - Look up Perl documentation in Pod format.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>OPTIONS</dt> 
<dd><b>-h</b>, <b>-D</b>, <b>-t</b>, <b>-u</b>, <b>-m</b> <i>module</i>, <b>-l</b>, <b>-U</b>, <b>-F</b>, <b>-f</b> <i>perlfunc</i>, <b>-q</b> <i>perlfaq-search-regexp</i>, <b>-a</b> <i>perlapifunc</i>, <b>-v</b> <i>perlvar</i>, <b>-T</b>, <b>-d</b> <i>destination-filename</i>, <b>-o</b> <i>output-formatname</i>, <b>-M</b> <i>module-name</i>, <b>-w</b> <i>option:value</i> or <b>-w</b> <i>option</i>, <b>-X</b>, <b>-L</b> <i>language_code</i>, <b>PageName|ModuleName|ProgramName|URL</b>, <b>-n</b> <i>some-formatter</i>, <b>-r</b>, <b>-i</b>, <b>-V</b></dd> 
<dt>SECURITY</dt> 
 
<dt>ENVIRONMENT</dt> 
 
<dt>CHANGES</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>perlexperiment - A listing of experimental features in Perl</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Current experiments</dt> 
<dd>Pluggable keywords, Aliasing via reference, use re 'strict';, Declaring a reference to a variable, There is an &quot;installhtml&quot; target in the Makefile, (Limited) Variable-length look-behind, Unicode private use character hooks, Unicode property wildcards, try/catch control structure, Use of @_ within subroutine signatures, The builtin namespace, The defer block modifier, Extra paired delimiters for quote-like operators, &quot;any&quot; and &quot;all&quot; list processing operators</dd> 
<dt>Accepted features</dt> 
<dd>64-bit support, die accepts a reference, DB module, Weak references, Internal file glob, <b>fork()</b> emulation, -Dusemultiplicity -Duseithreads, Support for long doubles, The &quot;\N&quot; regex character class, &quot;(?{code})&quot; and &quot;(??{ code })&quot;, Linux abstract Unix domain sockets, Lvalue subroutines, Backtracking control verbs, The &quot;:pop&quot; IO pseudolayer, &quot;\s&quot; in regexp matches vertical tab, Postfix dereference syntax, Lexical subroutines, String- and number-specific bitwise operators, Alphabetic assertions, Script runs, The infix &quot;isa&quot; operator, Subroutine signatures, Regular Expression Set Operations, try/catch control structure, The &quot;const&quot; attribute, for loop with multiple iteration variables</dd> 
<dt>Removed features</dt> 
<dd>5.005-style threading, perlcc, The pseudo-hash data type, GetOpt::Long Options can now take multiple values at once (experimental), Assertions, Test::Harness::Straps, &quot;legacy&quot;, Lexical $_, Array and hash container functions accept references, &quot;our&quot; can have an experimental optional attribute &quot;unique&quot;, The &quot;:win32&quot; IO pseudolayer</dd> 
<dt>Features abandoned in place</dt> 
<dd>Smart match (&quot;~~&quot;), Switch (given/when)</dd>
</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>perlartistic - the Perl Artistic License</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>The &quot;Artistic License&quot;</dt> 

</dl> <dl> 
<dt>Preamble</dt> 
 
<dt>Definitions</dt> 
<dd>&quot;Package&quot;, &quot;Standard Version&quot;, &quot;Copyright Holder&quot;, &quot;You&quot;, &quot;Reasonable copying fee&quot;, &quot;Freely Available&quot;</dd> 
<dt>Conditions</dt> 
<dd>a), b), c), d), a), b), c), d)</dd>
</dl>  <h3>perlgpl - the GNU General Public License, version 1</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>GNU GENERAL PUBLIC LICENSE</dt> 

</dl> <h3>perlaix - Perl version 5 on IBM AIX (UNIX) systems</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Compiling Perl 5 on AIX</dt> 
 
<dt>Supported Compilers</dt> 
 
<dt>Incompatibility with AIX Toolbox lib gdbm</dt> 
 
<dt>Perl 5 was successfully compiled and tested on:</dt> 
 
<dt>Building Dynamic Extensions on AIX</dt> 
 
<dt>Using Large Files with Perl</dt> 
 
<dt>Threaded Perl</dt> 
 
<dt>64-bit Perl</dt> 
 
<dt>Long doubles</dt> 
 
<dt>Recommended Options AIX 5.1/5.2/5.3/6.1 and 7.1 (threaded/32-bit)</dt> 
 
<dt>Recommended Options AIX 5.1/5.2/5.3/6.1 and 7.1 (32-bit)</dt> 
 
<dt>Recommended Options AIX 5.1/5.2/5.3/6.1 and 7.1 (threaded/64-bit)</dt> 
 
<dt>Recommended Options AIX 5.1/5.2/5.3/6.1 and 7.1 (64-bit)</dt> 
 
<dt>Compiling Perl 5 on AIX 7.1.0</dt> 
 
<dt>Compiling Perl 5 on older AIX versions up to 4.3.3</dt> 
 
<dt>OS level</dt> 
 
<dt>Building Dynamic Extensions on AIX &lt; 5L</dt> 
 
<dt>The IBM ANSI C Compiler</dt> 
 
<dt>The usenm option</dt> 
 
<dt>Using GNU's gcc for building Perl</dt> 
 
<dt>Using Large Files with Perl &lt; 5L</dt> 
 
<dt>Threaded Perl &lt; 5L</dt> 
 
<dt>64-bit Perl &lt; 5L</dt> 
 
<dt>AIX 4.2 and extensions using C++ with statics</dt> 

</dl> 
<dl> 
<dt>AUTHORS</dt> 

</dl> <h3>perlamiga - Perl under AmigaOS 4.1</h3>
<dl> 
<dt>NOTE</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Prerequisites for running Perl 5.22.1 under AmigaOS 4.1</dt> 
<dd><b>AmigaOS 4.1 update 6 with all updates applied as of 9th October 2013</b>, <b>newlib.library version 53.28 or greater</b>, <b>AmigaOS SDK</b>, <b>abc-shell</b></dd> 
<dt>Starting Perl programs under AmigaOS 4.1</dt> 
 
<dt>Limitations of Perl under AmigaOS 4.1</dt> 
<dd><b>Nested Piped programs can crash when run from older abc-shells</b>, <b>Incorrect or unexpected command line unescaping</b>, <b>Starting subprocesses</b> <b>via open has limitations</b>, If you find any other limitations or bugs then let me know</dd>
</dl> 
<dl> 
<dt>INSTALLATION</dt> 
 
<dt>Amiga Specific Modules</dt> 

</dl> <dl> 
<dt>Amiga::ARexx</dt> 
 
<dt>Amiga::Exec</dt> 

</dl> 
<dl> 
<dt>BUILDING</dt> 
 
<dt>CHANGES</dt> 
<dd><b>August 2015</b>, Port to Perl 5.22, Add handling of NIL: to <b>afstat()</b>, Fix inheritance of environment variables by subprocesses, Fix exec, and exit in &quot;forked&quot; subprocesses, Fix issue with newlib's unlink, which could cause infinite loops, Add <b>flock()</b> emulation using IDOS-&gt;LockRecord thanks to Tony Cook for the suggestion, Fix issue where kill was using the wrong kind of process ID, <b>27th November 2013</b>, Create new installation system based on installperl links and Amiga protection bits now set correctly, Pod now defaults to text, File::Spec should now recognise an Amiga style absolute path as well as an Unix style one. Relative paths must always be Unix style, <b>20th November 2013</b>, Configured to use SDK:Local/C/perl to start standard scripts, Added Amiga::Exec module with support for <b>Wait()</b> and AmigaOS signal numbers, <b>10th October 13</b></dd> 
<dt>SEE ALSO</dt> 

</dl> <h3>perlandroid - Perl under Android</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Cross-compilation</dt> 

</dl> <dl> 
<dt>Get the Android Native Development Kit (NDK)</dt> 
 
<dt>Determine the architecture you'll be cross-compiling for</dt> 
 
<dt>Set up a standalone toolchain</dt> 
 
<dt>adb or ssh?</dt> 
 
<dt>Configure and beyond</dt> 

</dl> 
<dl> 
<dt>Native Builds</dt> 

</dl> <dl> 
<dt>CCTools</dt> 
 
<dt>Termux</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>perlbs2000 - building and installing Perl for BS2000.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>gzip on BS2000</dt> 
 
<dt>bison on BS2000</dt> 
 
<dt>Unpacking Perl Distribution on BS2000</dt> 
 
<dt>Compiling Perl on BS2000</dt> 
 
<dt>Testing Perl on BS2000</dt> 
 
<dt>Installing Perl on BS2000</dt> 
 
<dt>Using Perl in the Posix-Shell of BS2000</dt> 
 
<dt>Using Perl in &quot;native&quot; BS2000</dt> 
 
<dt>Floating point anomalies on BS2000</dt> 
 
<dt>Using PerlIO and different encodings on ASCII and EBCDIC partitions</dt> 

</dl> 
<dl> 
<dt>AUTHORS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <dl> 
<dt>Mailing list</dt> 

</dl> 
<dl> 
<dt>HISTORY</dt> 

</dl> <h3>perlcygwin - Perl for Cygwin</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>PREREQUISITES FOR COMPILING PERL ON CYGWIN</dt> 

</dl> <dl> 
<dt>Cygwin = GNU+Cygnus+Windows (Don't leave UNIX without it)</dt> 
 
<dt>Cygwin Configuration</dt> 
<dd>&quot;PATH&quot;, <i>nroff</i></dd>
</dl> 
<dl> 
<dt>CONFIGURE PERL ON CYGWIN</dt> 

</dl> <dl> 
<dt>Stripping Perl Binaries on Cygwin</dt> 
 
<dt>Optional Libraries for Perl on Cygwin</dt> 
<dd>&quot;-lcrypt&quot;, &quot;-lgdbm_compat&quot; (&quot;use GDBM_File&quot;), &quot;-ldb&quot; (&quot;use DB_File&quot;), &quot;cygserver&quot; (&quot;use IPC::SysV&quot;), &quot;-lutil&quot;</dd> 
<dt>Configure-time Options for Perl on Cygwin</dt> 
<dd>&quot;-Uusedl&quot;, &quot;-Dusemymalloc&quot;, &quot;-Uuseperlio&quot;, &quot;-Dusemultiplicity&quot;, &quot;-Uuse64bitint&quot;, &quot;-Duselongdouble&quot;, &quot;-Uuseithreads&quot;, &quot;-Duselargefiles&quot;, &quot;-Dmksymlinks&quot;</dd>
</dl> 
<dl> 
<dt>MAKE ON CYGWIN</dt> 
 
<dt>TEST ON CYGWIN</dt> 

</dl> <dl> 
<dt>File Permissions on Cygwin</dt> 
 
<dt>NDBM_File and ODBM_File do not work on FAT filesystems</dt> 
 
<dt>fork() failures in io_* tests</dt> 

</dl> 
<dl> 
<dt>Specific features of the Cygwin port</dt> 

</dl> <dl> 
<dt>Script Portability on Cygwin</dt> 
<dd>Pathnames, Text/Binary, PerlIO, <i>.exe</i>, Cygwin vs. Windows process ids, Cygwin vs. Windows errors, rebase errors on fork or system, Miscellaneous</dd> 
<dt>Prebuilt methods:</dt> 
<dd>&quot;Cwd::cwd&quot;, &quot;Cygwin::pid_to_winpid&quot;, &quot;Cygwin::winpid_to_pid&quot;, &quot;Cygwin::win_to_posix_path&quot;, &quot;Cygwin::posix_to_win_path&quot;, Cygwin::mount_table(), &quot;Cygwin::mount_flags&quot;, &quot;Cygwin::is_binmount&quot;, &quot;Cygwin::sync_winenv&quot;</dd>
</dl> 
<dl> 
<dt>INSTALL PERL ON CYGWIN</dt> 
 
<dt>MANIFEST ON CYGWIN</dt> 
<dd>Documentation, Build, Configure, Make, Install, Tests, Compiled Perl Source, Compiled Module Source, Perl Modules/Scripts, Perl Module Tests</dd> 
<dt>BUGS ON CYGWIN</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>perlfreebsd - Perl version 5 on FreeBSD systems</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>FreeBSD core dumps from readdir_r with ithreads</dt> 
 
<dt>$^X doesn't always contain a full path in FreeBSD</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>perlhaiku - Perl version 5.10+ on Haiku</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>BUILD AND INSTALL</dt> 
 
<dt>KNOWN PROBLEMS</dt> 
 
<dt>CONTACT</dt> 

</dl> <h3>perlhpux - Perl version 5 on Hewlett-Packard Unix (HP-UX) systems</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Using perl as shipped with HP-UX</dt> 
 
<dt>Using perl from HP's porting centre</dt> 
 
<dt>Other prebuilt perl binaries</dt> 
 
<dt>Compiling Perl 5 on HP-UX</dt> 
 
<dt>PA-RISC</dt> 
 
<dt>PA-RISC 1.0</dt> 
 
<dt>PA-RISC 1.1</dt> 
 
<dt>PA-RISC 2.0</dt> 
 
<dt>Portability Between PA-RISC Versions</dt> 
 
<dt>Itanium Processor Family (IPF) and HP-UX</dt> 
 
<dt>Itanium, Itanium 2 &amp; Madison 6</dt> 
 
<dt>HP-UX versions</dt> 
 
<dt>Building Dynamic Extensions on HP-UX</dt> 
 
<dt>The HP ANSI C Compiler</dt> 
 
<dt>The GNU C Compiler</dt> 
 
<dt>Using Large Files with Perl on HP-UX</dt> 
 
<dt>Threaded Perl on HP-UX</dt> 
 
<dt>64-bit Perl on HP-UX</dt> 
 
<dt>Oracle on HP-UX</dt> 
 
<dt>GDBM and Threads on HP-UX</dt> 
 
<dt>NFS filesystems and <b><a href="/docs/linux/man/2-utime/">utime</a></b>(2) on HP-UX</dt> 
 
<dt>HP-UX Kernel Parameters (maxdsiz) for Compiling Perl</dt> 

</dl> 
<dl> 
<dt>nss_delete core dump from op/pwent or op/grent</dt> 
 
<dt>error: pasting &quot;)&quot; and &quot;l&quot; does not give a valid preprocessing token</dt> 
 
<dt>Redeclaration of &quot;sendpath&quot; with a different storage class specifier</dt> 
 
<dt>Miscellaneous</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>perlhurd - Perl version 5 on Hurd</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Known Problems with Perl on Hurd</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>perlirix - Perl version 5 on Irix systems</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Building 32-bit Perl in Irix</dt> 
 
<dt>Building 64-bit Perl in Irix</dt> 
 
<dt>About Compiler Versions of Irix</dt> 
 
<dt>Linker Problems in Irix</dt> 
 
<dt>Malloc in Irix</dt> 
 
<dt>Building with threads in Irix</dt> 
 
<dt>Irix 5.3</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>perllinux - Perl version 5 on Linux systems</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Deploying Perl on Linux</dt> 
 
<dt>Experimental Support for Sun Studio Compilers for Linux OS</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>perlmacosx - Perl under Mac OS X</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Installation Prefix</dt> 
 
<dt>SDK support</dt> 
 
<dt>Universal Binary support</dt> 
 
<dt>64-bit PPC support</dt> 
 
<dt>libperl and Prebinding</dt> 
 
<dt>Updating Apple's Perl</dt> 
 
<dt>Known problems</dt> 
 
<dt>Cocoa</dt> 

</dl> 
<dl> 
<dt>Starting From Scratch</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>DATE</dt> 

</dl> <h3>perlopenbsd - Perl version 5 on OpenBSD systems</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>OpenBSD core dumps from getprotobyname_r and getservbyname_r with ithreads</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>perlos2 - Perl under OS/2, DOS, Win0.3*, Win0.95 and WinNT.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Target</dt> 
 
<dt>Other OSes</dt> 
 
<dt>Prerequisites</dt> 
<dd>EMX, RSX, HPFS, pdksh</dd> 
<dt>Starting Perl programs under OS/2 (and DOS and...)</dt> 
 
<dt>Starting OS/2 (and DOS) programs under Perl</dt> 

</dl> 
<dl> 
<dt>Frequently asked questions</dt> 

</dl> <dl> 
<dt>&quot;It does not work&quot;</dt> 
 
<dt>I cannot run external programs</dt> 
 
<dt>I cannot embed perl into my program, or use <i>perl.dll</i> from my program.</dt> 
<dd>Is your program EMX-compiled with &quot;-Zmt -Zcrtdll&quot;?, Did you use ExtUtils::Embed?</dd> 
<dt>`` and pipe-&quot;open&quot; do not work under DOS</dt> 
 
<dt>Cannot start &quot;find.exe &quot;pattern&quot; file&quot;</dt> 

</dl> 
<dl> 
<dt>INSTALLATION</dt> 

</dl> <dl> 
<dt>Automatic binary installation</dt> 
<dd>&quot;PERL_BADLANG&quot;, &quot;PERL_BADFREE&quot;, <i>Config.pm</i></dd> 
<dt>Manual binary installation</dt> 
<dd>Perl VIO and PM executables (dynamically linked), Perl_ VIO executable (statically linked), Executables for Perl utilities, Main Perl library, Additional Perl modules, Tools to compile Perl modules, Manpages for Perl and utilities, Manpages for Perl modules, Source for Perl documentation, Perl manual in <i>.INF</i> format, Pdksh</dd> 
<dt><b>Warning</b></dt> 

</dl> 
<dl> 
<dt>Accessing documentation</dt> 

</dl> <dl> 
<dt>OS/2 <i>.INF</i> file</dt> 
 
<dt>Plain text</dt> 
 
<dt>Manpages</dt> 
 
<dt>HTML</dt> 
 
<dt>GNU &quot;info&quot; files</dt> 
 
<dt><i>PDF</i> files</dt> 
 
<dt>&quot;LaTeX&quot; docs</dt> 

</dl> 
<dl> 
<dt>BUILD</dt> 

</dl> <dl> 
<dt>The short story</dt> 
 
<dt>Prerequisites</dt> 
 
<dt>Getting perl source</dt> 
 
<dt>Application of the patches</dt> 
 
<dt>Hand-editing</dt> 
 
<dt>Making</dt> 
 
<dt>Testing</dt> 
<dd>A lot of &quot;bad free&quot;, Process terminated by SIGTERM/SIGINT, <i>op/fs.t</i>, 18, 25, <i>op/stat.t</i></dd> 
<dt>Installing the built perl</dt> 
 
<dt>&quot;a.out&quot;-style build</dt> 

</dl> 
<dl> 
<dt>Building a binary distribution</dt> 
 
<dt>Building custom <i>.EXE</i> files</dt> 

</dl> <dl> 
<dt>Making executables with a custom collection of statically loaded extensions</dt> 
 
<dt>Making executables with a custom search-paths</dt> 

</dl> 
<dl> 
<dt>Build FAQ</dt> 

</dl> <dl> 
<dt>Some &quot;/&quot; became &quot;\&quot; in pdksh</dt> 
 
<dt>'errno' - unresolved external</dt> 
 
<dt>Problems with tr or sed</dt> 
 
<dt>Some problem (forget which ;-)</dt> 
 
<dt>Library ... not found</dt> 
 
<dt>Segfault in make</dt> 
 
<dt>op/sprintf test failure</dt> 

</dl> 
<dl> 
<dt>Specific (mis)features of OS/2 port</dt> 

</dl> <dl> 
<dt>&quot;setpriority&quot;, &quot;getpriority&quot;</dt> 
 
<dt>system()</dt> 
 
<dt>&quot;extproc&quot; on the first line</dt> 
 
<dt>Additional modules:</dt> 
 
<dt>Prebuilt methods:</dt> 
<dd>&quot;File::Copy::syscopy&quot;, &quot;DynaLoader::mod2fname&quot;, Cwd::current_drive(), <br/> Cwd::sys_chdir(name), Cwd::change_drive(name), Cwd::sys_is_absolute(name),	Cwd::sys_is_rooted(name), Cwd::sys_is_relative(name),	Cwd::sys_cwd(name), &quot;Cwd::sys_abspath(name, dir)&quot;, Cwd::extLibpath([type]), &quot;Cwd::extLibpath_set( path [, type ] )&quot;, &quot;OS2::Error(do_harderror,do_exception)&quot;, OS2::Errors2Drive(drive), <b>OS2::SysInfo()</b>, <b>OS2::BootDrive()</b>, OS2::MorphPM(serve), OS2::UnMorphPM(serve), OS2::Serve_Messages(force), &quot;OS2::Process_Messages(force [, cnt])&quot;, &quot;OS2::_control87(new,mask)&quot;, <b>OS2::get_control87()</b>, &quot;OS2::set_control87_em(new=MCW_EM,mask=MCW_EM)&quot;, &quot;OS2::DLLname([how [, \&amp;xsub]])&quot;</dd> 
<dt>Prebuilt variables:</dt> 
<dd>$OS2::emx_rev, $OS2::emx_env, $OS2::os_ver, $OS2::is_aout, $OS2::can_fork, $OS2::nsyserror</dd> 
<dt>Misfeatures</dt> 
 
<dt>Modifications</dt> 
<dd>&quot;popen&quot;, &quot;tmpnam&quot;, &quot;tmpfile&quot;, &quot;ctermid&quot;, &quot;stat&quot;, &quot;mkdir&quot;, &quot;rmdir&quot;, &quot;flock&quot;</dd> 
<dt>Identifying DLLs</dt> 
 
<dt>Centralized management of resources</dt> 
<dd>&quot;HAB&quot;, &quot;HMQ&quot;, Treating errors reported by OS/2 API, CheckOSError(expr), CheckWinError(expr), SaveWinError(expr), &quot;SaveCroakWinError(expr,die,name1,name2)&quot;, &quot;WinError_2_Perl_rc&quot;, &quot;FillWinError&quot;, FillOSError(rc), Loading DLLs and ordinals in DLLs</dd>
</dl> 
<dl> 
<dt>Perl flavors</dt> 

</dl> <dl> 
<dt><i>perl.exe</i></dt> 
 
<dt><i>perl_.exe</i></dt> 
 
<dt><i>perl__.exe</i></dt> 
 
<dt><i>perl___.exe</i></dt> 
 
<dt>Why strange names?</dt> 
 
<dt>Why dynamic linking?</dt> 
 
<dt>Why chimera build?</dt> 

</dl> 
<dl> 
<dt>ENVIRONMENT</dt> 

</dl> <dl> 
<dt>&quot;PERLLIB_PREFIX&quot;</dt> 
 
<dt>&quot;PERL_BADLANG&quot;</dt> 
 
<dt>&quot;PERL_BADFREE&quot;</dt> 
 
<dt>&quot;PERL_SH_DIR&quot;</dt> 
 
<dt>&quot;USE_PERL_FLOCK&quot;</dt> 
 
<dt>&quot;TMP&quot; or &quot;TEMP&quot;</dt> 

</dl> 
<dl> 
<dt>Evolution</dt> 

</dl> <dl> 
<dt>Text-mode filehandles</dt> 
 
<dt>Priorities</dt> 
 
<dt>DLL name mangling: pre 5.6.2</dt> 
 
<dt>DLL name mangling: 5.6.2 and beyond</dt> 
<dd>Global DLLs, specific DLLs, &quot;BEGINLIBPATH&quot; and &quot;ENDLIBPATH&quot;, <i>.</i> from &quot;LIBPATH&quot;</dd> 
<dt>DLL forwarder generation</dt> 
 
<dt>Threading</dt> 
 
<dt>Calls to external programs</dt> 
 
<dt>Memory allocation</dt> 
 
<dt>Threads</dt> 
<dd>&quot;COND_WAIT&quot;, <i>os2.c</i></dd>
</dl> 
<dl> 
<dt>BUGS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>perlos390 - building and installing Perl for z/OS (previously called OS/390)</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Tools</dt> 
 
<dt>Building a 64-bit Dynamic ASCII Perl</dt> 
 
<dt>Building a 64-bit Dynamic EBCDIC Perl</dt> 
 
<dt>Setup and utilities for Perl on OS/390</dt> 
 
<dt>Useful files for trouble-shooting</dt> 
 
<dt>Build Anomalies with Perl on OS/390</dt> 
 
<dt>Testing Anomalies with Perl on OS/390</dt> 
 
<dt>Usage Hints for Perl on z/OS</dt> 
 
<dt>Modules and Extensions for Perl on z/OS (Static Only)</dt> 
 
<dt>Running Perl on z/OS</dt> 
<dd>For ASCII Only:, For ASCII or EBCDIC:</dd>
</dl> 
<dl> 
<dt>AUTHORS</dt> 
 
<dt>OTHER SITES</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>perlos400 - Perl version 5 on OS/400</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Compiling Perl for OS/400 PASE</dt> 
 
<dt>Installing Perl in OS/400 PASE</dt> 
 
<dt>Using Perl in OS/400 PASE</dt> 
 
<dt>Known Problems</dt> 
 
<dt>Perl on ILE</dt> 

</dl> 
<dl> 
<dt>AUTHORS</dt> 

</dl> <h3>perlplan9 - Plan 9-specific documentation for Perl</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Invoking Perl</dt> 
 
<dt>What's in Plan 9 Perl</dt> 
 
<dt>What's not in Plan 9 Perl</dt> 
 
<dt>Perl5 Functions not currently supported in Plan 9 Perl</dt> 
 
<dt>Signals in Plan 9 Perl</dt> 

</dl> 
<dl> 
<dt>COMPILING AND INSTALLING PERL ON PLAN 9</dt> 

</dl> <dl> 
<dt>Installing Perl Documentation on Plan 9</dt> 

</dl> 
<dl> 
<dt>BUGS</dt> 
 
<dt>Revision date</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>perlqnx - Perl version 5 on QNX</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Required Software for Compiling Perl on QNX4</dt> 
<dd>/bin/sh, ar, nm, cpp, make</dd> 
<dt>Outstanding Issues with Perl on QNX4</dt> 
 
<dt>QNX auxiliary files</dt> 
<dd>qnx/ar, qnx/cpp</dd> 
<dt>Outstanding issues with perl under QNX6</dt> 
 
<dt>Cross-compilation</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>perlriscos - Perl version 5 for RISC OS</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>BUILD</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>perlsolaris - Perl version 5 on Solaris systems</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Solaris Version Numbers</dt> 

</dl> 
<dl> 
<dt>RESOURCES</dt> 
<dd>Solaris FAQ, Precompiled Binaries, Solaris Documentation</dd> 
<dt>SETTING UP</dt> 

</dl> <dl> 
<dt>File Extraction Problems on Solaris</dt> 
 
<dt>Compiler and Related Tools on Solaris</dt> 
 
<dt>Environment for Compiling perl on Solaris</dt> 

</dl> 
<dl> 
<dt>RUN CONFIGURE</dt> 

</dl> <dl> 
<dt>64-bit perl on Solaris</dt> 
 
<dt>Threads in perl on Solaris</dt> 
 
<dt>Malloc Issues with perl on Solaris</dt> 

</dl> 
<dl> 
<dt>MAKE PROBLEMS</dt> 
<dd>Dynamic Loading Problems With GNU as and GNU ld, ld.so.1: ./perl: fatal: relocation error:, dlopen: stub interception failed, #error &quot;No DATAMODEL_NATIVE specified&quot;, sh: ar: not found</dd> 
<dt>MAKE TEST</dt> 

</dl> <dl> 
<dt>op/stat.t test 4 in Solaris</dt> 
 
<dt>nss_delete core dump from op/pwent or op/grent</dt> 

</dl> 
<dl> 
<dt>CROSS-COMPILATION</dt> 
 
<dt>PREBUILT BINARIES OF PERL FOR SOLARIS</dt> 
 
<dt>RUNTIME ISSUES FOR PERL ON SOLARIS</dt> 

</dl> <dl> 
<dt>Limits on Numbers of Open Files on Solaris</dt> 

</dl> 
<dl> 
<dt>SOLARIS-SPECIFIC MODULES</dt> 
 
<dt>SOLARIS-SPECIFIC PROBLEMS WITH MODULES</dt> 

</dl> <dl> 
<dt>Proc::ProcessTable on Solaris</dt> 
 
<dt>BSD::Resource on Solaris</dt> 
 
<dt>Net::SSLeay on Solaris</dt> 

</dl> 
<dl> 
<dt>SunOS 4.x</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>perlsynology - Perl 5 on Synology DSM systems</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Setting up the build environment</dt> 
 
<dt>Compiling Perl 5</dt> 
 
<dt>Known problems</dt> 
<dd>Error message &quot;No error definitions found&quot;, <i>ext/DynaLoader/t/DynaLoader.t</i></dd> 
<dt>Smoke testing Perl</dt> 
 
<dt>Adding libraries</dt> 

</dl> 
<dl> 
<dt>REVISION</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>perltru64 - Perl version 5 on Tru64 (formerly known as Digital UNIX formerly known as DEC OSF/1) systems</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Compiling Perl 5 on Tru64</dt> 
 
<dt>Using Large Files with Perl on Tru64</dt> 
 
<dt>Threaded Perl on Tru64</dt> 
 
<dt>Long Doubles on Tru64</dt> 
 
<dt>DB_File tests failing on Tru64</dt> 
 
<dt>64-bit Perl on Tru64</dt> 
 
<dt>Warnings about floating-point overflow when compiling Perl on Tru64</dt> 

</dl> 
<dl> 
<dt>Testing Perl on Tru64</dt> 
 
<dt>ext/ODBM_File/odbm Test Failing With Static Builds</dt> 
 
<dt>Perl Fails Because Of Unresolved Symbol sockatmark</dt> 
 
<dt>read_cur_obj_info: bad file magic number</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>perlvms - VMS-specific documentation for Perl</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Installation</dt> 
 
<dt>Organization of Perl Images</dt> 

</dl> <dl> 
<dt>Core Images</dt> 
 
<dt>Perl Extensions</dt> 
 
<dt>Installing static extensions</dt> 
 
<dt>Installing dynamic extensions</dt> 

</dl> 
<dl> 
<dt>File specifications</dt> 

</dl> <dl> 
<dt>Syntax</dt> 
 
<dt>Filename Case</dt> 
 
<dt>Symbolic Links</dt> 
 
<dt>Wildcard expansion</dt> 
 
<dt>Pipes</dt> 

</dl> 
<dl> 
<dt>PERL5LIB and PERLLIB</dt> 
 
<dt>The Perl Forked Debugger</dt> 
 
<dt>PERL_VMS_EXCEPTION_DEBUG</dt> 
 
<dt>Command line</dt> 

</dl> <dl> 
<dt>I/O redirection and backgrounding</dt> 
 
<dt>Command line switches</dt> 
<dd>-i, -S, -u</dd>
</dl> 
<dl> 
<dt>Perl functions</dt> 
<dd>File tests, backticks, binmode FILEHANDLE, crypt PLAINTEXT, USER, die, dump, exec LIST, fork, getpwent, getpwnam, getpwuid, gmtime, kill, qx//, select (system call), stat EXPR, system LIST, time, times, unlink LIST, utime LIST, waitpid PID,FLAGS</dd> 
<dt>Perl variables</dt> 
<dd>%ENV, CRTL_ENV, CLISYM_[LOCAL], Any other string, $!, $^E, $?, $|</dd> 
<dt>Standard modules with VMS-specific differences</dt> 

</dl> <dl> 
<dt>SDBM_File</dt> 

</dl> 
<dl> 
<dt>Revision date</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>perlvos - Perl for Stratus OpenVOS</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>BUILDING PERL FOR OPENVOS</dt> 
 
<dt>INSTALLING PERL IN OPENVOS</dt> 
 
<dt>USING PERL IN OPENVOS</dt> 

</dl> <dl> 
<dt>Restrictions of Perl on OpenVOS</dt> 

</dl> 
<dl> 
<dt>TEST STATUS</dt> 
 
<dt>SUPPORT STATUS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>LAST UPDATE</dt> 

</dl> <h3>perlwin32 - Perl under Windows</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>&lt;https://osdn.net/projects/mingw/&gt;, &lt;https://mingw-w64.org&gt;</dd>
</dl> <dl> 
<dt>Setting Up Perl on Windows</dt> 
<dd>Make, Command Shell, Microsoft Visual C++, Microsoft Visual C++ 2015-2022 Community Edition, Microsoft C++ Build Tools, GCC, Intel C++ Compiler</dd> 
<dt>Building</dt> 
 
<dt>Testing Perl on Windows</dt> 
 
<dt>Installation of Perl on Windows</dt> 
 
<dt>Usage Hints for Perl on Windows</dt> 
<dd>Environment Variables, File Globbing, Using perl from the command line, Building Extensions, Command-line Wildcard Expansion, Notes on 64-bit Windows</dd> 
<dt>Running Perl Scripts</dt> 
 
<dt>Miscellaneous Things</dt> 

</dl> 
<dl> 
<dt>BUGS AND CAVEATS</dt> 
 
<dt>ACKNOWLEDGEMENTS</dt> 
 
<dt>AUTHORS</dt> 
<dd>Gary Ng &lt;71564.1743@CompuServe.COM&gt;, Gurusamy Sarathy &lt;gsar@activestate.com&gt;, Nick Ing-Simmons &lt;nick@ing-simmons.net&gt;, Jan Dubois &lt;jand@activestate.com&gt;, Steve Hay &lt;steve.m.hay@googlemail.com&gt;</dd> 
<dt>SEE ALSO</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>perlboot - Links to information on object-oriented programming in Perl</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <h3>perlbot - Links to information on object-oriented programming in Perl</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <h3>perlrepository - Links to current information on the Perl source repository</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <h3>perltodo - Link to the Perl to-do list</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <h3>perltooc - Links to information on object-oriented programming in Perl</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <h3>perltoot - Links to information on object-oriented programming in Perl</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <h2>PRAGMA DOCUMENTATION</h2> <h3>attributes - get/set subroutine or variable attributes</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>What &quot;import&quot; does</dt> 
 
<dt>Built-in Attributes</dt> 
<dd>lvalue, method, prototype(..), const, shared</dd> 
<dt>Available Subroutines</dt> 
<dd>get, reftype</dd> 
<dt>Package-specific Attribute Handling</dt> 
<dd>FETCH_<i>type</i>_ATTRIBUTES, MODIFY_<i>type</i>_ATTRIBUTES</dd> 
<dt>Syntax of Attribute Lists</dt> 

</dl> 
<dl> 
<dt>EXPORTS</dt> 

</dl> <dl> 
<dt>Default exports</dt> 
 
<dt>Available exports</dt> 
 
<dt>Export tags defined</dt> 

</dl> 
<dl> 
<dt>EXAMPLES</dt> 
 
<dt>MORE EXAMPLES</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>autodie - Replace functions with ones that succeed or die with lexical scope</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>EXCEPTIONS</dt> 
 
<dt>CATEGORIES</dt> 
 
<dt>FUNCTION SPECIFIC NOTES</dt> 

</dl> <dl> 
<dt>print</dt> 
 
<dt>flock</dt> 
 
<dt>system/exec</dt> 

</dl> 
<dl> 
<dt>GOTCHAS</dt> 
 
<dt>DIAGNOSTICS</dt> 
<dd>:void cannot be used with lexical scope, No user hints defined for %s</dd> 
<dt>Tips and Tricks</dt> 

</dl> <dl> 
<dt>Importing autodie into another namespace than &quot;caller&quot;</dt> 

</dl> 
<dl> 
<dt>BUGS</dt> 

</dl> <dl> 
<dt>autodie and string eval</dt> 
 
<dt>REPORTING BUGS</dt> 

</dl> 
<dl> 
<dt>FEEDBACK</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>ACKNOWLEDGEMENTS</dt> 

</dl> <h3>autodie::Scope::Guard - Wrapper class for calling subs at end of scope</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Methods</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>autodie::Scope::GuardStack - Hook stack for managing scopes via %^H</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Methods</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>autodie::Util - Internal Utility subroutines for autodie and Fatal</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Methods</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>autodie::exception - Exceptions from autodying functions.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Common Methods</dt> 

</dl> 
<dl> 
<dt>Advanced methods</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>LICENSE</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>autodie::exception::system - Exceptions from autodying <b>system()</b>.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>stringify</dt> 
 
<dt>LICENSE</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>autodie::hints - Provide hints about user subroutines to autodie</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Introduction</dt> 
 
<dt>What are hints?</dt> 
 
<dt>Example hints</dt> 

</dl> 
<dl> 
<dt>Manually setting hints from within your program</dt> 
 
<dt>Adding hints to your module</dt> 
 
<dt>Insisting on hints</dt> 
 
<dt>Diagnostics</dt> 
<dd>Attempts to set_hints_for unidentifiable subroutine, fail hints cannot be provided with either scalar or list hints for %s, %s hint missing for %s</dd> 
<dt>ACKNOWLEDGEMENTS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>autodie::skip - Skip a package when throwing autodie exceptions</h3>
<dl> 
<dt>SYNPOSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>autouse - postpone load of modules until a function is used</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>WARNING</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>base - Establish an ISA relationship with base classes at compile time</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>DIAGNOSTICS</dt> 
<dd>Base class package &quot;%s&quot; is empty, Class 'Foo' tried to inherit from itself</dd> 
<dt>HISTORY</dt> 
 
<dt>CAVEATS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>bigfloat - transparent big floating point number support for Perl</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Options</dt> 
<dd>a or accuracy, p or precision, t or trace, l, lib, try, or only, hex, oct, v or version</dd> 
<dt>Math Library</dt> 
 
<dt>Method calls</dt> 
 
<dt>Methods</dt> 
<dd><b>inf()</b>, <b>NaN()</b>, e, PI, <b>bexp()</b>, <b>bpi()</b>, <b>accuracy()</b>, <b>precision()</b>, <b>round_mode()</b>, <b>div_scale()</b>, <b>upgrade()</b>, <b>downgrade()</b>, <b>in_effect()</b></dd>
</dl> 
<dl> 
<dt>CAVEATS</dt> 
<dd>Hexadecimal, octal, and binary floating point literals, Operator vs literal overloading, Ranges, <b>in_effect()</b>, <b>hex()</b>/<b>oct()</b></dd> 
<dt>EXAMPLES</dt> 
 
<dt>BUGS</dt> 
 
<dt>SUPPORT</dt> 
<dd>GitHub, RT: CPAN's request tracker, MetaCPAN, CPAN Testers Matrix</dd> 
<dt>LICENSE</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 

</dl> <h3>bigint - transparent big integer support for Perl</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>use integer vs. use bigint</dt> 
 
<dt>Options</dt> 
<dd>a or accuracy, p or precision, t or trace, l, lib, try, or only, hex, oct, v or version</dd> 
<dt>Math Library</dt> 
 
<dt>Method calls</dt> 
 
<dt>Methods</dt> 
<dd><b>inf()</b>, <b>NaN()</b>, e, PI, <b>bexp()</b>, <b>bpi()</b>, <b>accuracy()</b>, <b>precision()</b>, <b>round_mode()</b>, <b>div_scale()</b>, <b>in_effect()</b></dd>
</dl> 
<dl> 
<dt>CAVEATS</dt> 
<dd>Hexadecimal, octal, and binary floating point literals, Operator vs literal overloading, Ranges, <b>in_effect()</b>, <b>hex()</b>/<b>oct()</b></dd> 
<dt>EXAMPLES</dt> 
 
<dt>BUGS</dt> 
 
<dt>SUPPORT</dt> 
<dd>GitHub, RT: CPAN's request tracker, MetaCPAN, CPAN Testers Matrix</dd> 
<dt>LICENSE</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 

</dl> <h3>bignum - transparent big number support for Perl</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Literal numeric constants</dt> 
 
<dt>Upgrading and downgrading</dt> 
 
<dt>Overloading</dt> 
 
<dt>Options</dt> 
<dd>a or accuracy, p or precision, l, lib, try, or only, hex, oct, v or version</dd> 
<dt>Math Library</dt> 
 
<dt>Method calls</dt> 
 
<dt>Methods</dt> 
<dd><b>inf()</b>, <b>NaN()</b>, e, PI, <b>bexp()</b>, <b>bpi()</b>, <b>accuracy()</b>, <b>precision()</b>, <b>round_mode()</b>, <b>div_scale()</b>, <b>upgrade()</b>, <b>downgrade()</b>, <b>in_effect()</b></dd>
</dl> 
<dl> 
<dt>CAVEATS</dt> 
<dd>The <b>upgrade()</b> and <b>downgrade()</b> methods, Hexadecimal, octal, and binary floating point literals, Operator vs literal overloading, Ranges, <b>in_effect()</b>, <b>hex()</b>/<b>oct()</b></dd> 
<dt>EXAMPLES</dt> 
 
<dt>BUGS</dt> 
 
<dt>SUPPORT</dt> 
<dd>GitHub, RT: CPAN's request tracker, MetaCPAN, CPAN Testers Matrix</dd> 
<dt>LICENSE</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 

</dl> <h3>bigrat - transparent big rational number support for Perl</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Options</dt> 
<dd>a or accuracy, p or precision, t or trace, l, lib, try, or only, hex, oct, v or version</dd> 
<dt>Math Library</dt> 
 
<dt>Method calls</dt> 
 
<dt>Methods</dt> 
<dd><b>inf()</b>, <b>NaN()</b>, e, PI, <b>bexp()</b>, <b>bpi()</b>, <b>accuracy()</b>, <b>precision()</b>, <b>round_mode()</b>, <b>div_scale()</b>, <b>in_effect()</b></dd>
</dl> 
<dl> 
<dt>CAVEATS</dt> 
<dd>Hexadecimal, octal, and binary floating point literals, Operator vs literal overloading, Ranges, <b>in_effect()</b>, <b>hex()</b>/<b>oct()</b></dd> 
<dt>EXAMPLES</dt> 
 
<dt>BUGS</dt> 
 
<dt>SUPPORT</dt> 
<dd>GitHub, RT: CPAN's request tracker, MetaCPAN, CPAN Testers Matrix</dd> 
<dt>LICENSE</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 

</dl> <h3>blib - Use MakeMaker's uninstalled version of a package</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>BUGS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>builtin - Perl pragma to import built-in utility functions</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Lexical Import</dt> 
 
<dt>Version Bundles</dt> 
 
<dt>Function Optimisations</dt> 

</dl> 
<dl> 
<dt>FUNCTIONS</dt> 

</dl> <dl> 
<dt>true</dt> 
 
<dt>false</dt> 
 
<dt>is_bool</dt> 
 
<dt>inf</dt> 
 
<dt>nan</dt> 
 
<dt>weaken</dt> 
 
<dt>unweaken</dt> 
 
<dt>is_weak</dt> 
 
<dt>blessed</dt> 
 
<dt>refaddr</dt> 
 
<dt>reftype</dt> 
 
<dt>created_as_string</dt> 
 
<dt>created_as_number</dt> 
 
<dt>stringify</dt> 
 
<dt>ceil</dt> 
 
<dt>floor</dt> 
 
<dt>indexed</dt> 
 
<dt>trim</dt> 
 
<dt>is_tainted</dt> 
 
<dt>export_lexically</dt> 
 
<dt>load_module</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>bytes - Perl pragma to expose the individual bytes of characters</h3>
<dl> 
<dt>NOTICE</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>LIMITATIONS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>charnames - access to Unicode character names and named character sequences; also define character names</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>LOOSE MATCHES</dt> 
 
<dt>ALIASES</dt> 
 
<dt>CUSTOM ALIASES</dt> 
 
<dt>charnames::string_vianame(<i>name</i>)</dt> 
 
<dt>charnames::vianame(<i>name</i>)</dt> 
 
<dt>charnames::viacode(<i>code</i>)</dt> 
 
<dt>CUSTOM TRANSLATORS</dt> 
 
<dt>BUGS</dt> 

</dl> <h3>constant - Perl pragma to declare constants</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>NOTES</dt> 

</dl> <dl> 
<dt>List constants</dt> 
 
<dt>Defining multiple constants at once</dt> 
 
<dt>Magic constants</dt> 

</dl> 
<dl> 
<dt>TECHNICAL NOTES</dt> 
 
<dt>CAVEATS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>BUGS</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT &amp; LICENSE</dt> 

</dl> <h3>deprecate - Perl pragma for deprecating the inclusion of a module in core</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Important Caveat</dt> 

</dl> 
<dl> 
<dt>EXPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>diagnostics, splain - produce verbose warning diagnostics</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>The &quot;diagnostics&quot; Pragma</dt> 
 
<dt>The <i>splain</i> Program</dt> 

</dl> 
<dl> 
<dt>EXAMPLES</dt> 
 
<dt>INTERNALS</dt> 
 
<dt>BUGS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>encoding - allows you to write your script in non-ASCII and non-UTF-8</h3>
<dl> 
<dt>WARNING</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>&quot;use encoding ['<i>ENCNAME</i>'] ;&quot;, &quot;use encoding <i>ENCNAME</i>, Filter=&gt;1;&quot;, &quot;no encoding;&quot;</dd> 
<dt>OPTIONS</dt> 

</dl> <dl> 
<dt>Setting &quot;STDIN&quot; and/or &quot;STDOUT&quot; individually</dt> 
 
<dt>The &quot;:locale&quot; sub-pragma</dt> 

</dl> 
<dl> 
<dt>CAVEATS</dt> 

</dl> <dl> 
<dt>SIDE EFFECTS</dt> 
 
<dt>DO NOT MIX MULTIPLE ENCODINGS</dt> 
 
<dt>Prior to Perl v5.22</dt> 
 
<dt>Prior to Encode version 1.87</dt> 
 
<dt>Prior to Perl v5.8.1</dt> 
<dd>&quot;NON-EUC&quot; doublebyte encodings, &quot;tr///&quot;, Legend of characters above</dd>
</dl> 
<dl> 
<dt>EXAMPLE - Greekperl</dt> 
 
<dt>BUGS</dt> 
<dd>Thread safety, Can't be used by more than one module in a single program, Other modules using &quot;STDIN&quot; and &quot;STDOUT&quot; get the encoded stream, literals in regex that are longer than 127 bytes, EBCDIC, &quot;format&quot;, See also &quot;CAVEATS&quot; in encoding</dd> 
<dt>HISTORY</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>encoding::warnings - Warn on implicit encoding conversions</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>NOTICE</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Overview of the problem</dt> 
 
<dt>Detecting the problem</dt> 
 
<dt>Solving the problem</dt> 
<dd>Upgrade both sides to unicode-strings, Downgrade both sides to byte-strings, Specify the encoding for implicit byte-string upgrading, PerlIO layers for <b>STDIN</b> and <b>STDOUT</b>, Literal conversions, Implicit upgrading for byte-strings</dd>
</dl> 
<dl> 
<dt>CAVEATS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>experimental - Experimental features made easy</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>&quot;args_array_with_signatures&quot; - allow @_ to be used in signatured subs, &quot;array_base&quot; - allow the use of $[ to change the starting index of @array, &quot;autoderef&quot; - allow push, each, keys, and other built-ins on references, &quot;bitwise&quot; - allow the new stringwise bit operators, &quot;builtin&quot; - allow the use of the functions in the builtin:: namespace, &quot;const_attr&quot; - allow the :const attribute on subs, &quot;declared_refs&quot; - enables aliasing via assignment to references, &quot;defer&quot; - enables the use of defer blocks, &quot;extra_paired_delimiters&quot; - enables the use of more paired string delimiters than the traditional four, &quot;&lt;  &gt;&quot;, &quot;( )&quot;, &quot;{ }&quot;, and &quot;[ ]&quot;, &quot;for_list&quot; - allows iterating over multiple values at a time with &quot;for&quot;, &quot;isa&quot; - allow the use of the &quot;isa&quot; infix operator, &quot;lexical_topic&quot; - allow the use of lexical $_ via &quot;my $_&quot;, &quot;lexical_subs&quot; - allow the use of lexical subroutines, &quot;postderef&quot; - allow the use of postfix dereferencing expressions, &quot;postderef_qq&quot; - allow the use of postfix dereferencing expressions inside interpolating strings, &quot;re_strict&quot; - enables strict mode in regular expressions, &quot;refaliasing&quot; - allow aliasing via &quot;\$x = \$y&quot;, &quot;regex_sets&quot; - allow extended bracketed character classes in regexps, &quot;signatures&quot; - allow subroutine signatures (for named arguments), &quot;smartmatch&quot; - allow the use of &quot;~~&quot;, &quot;switch&quot; - allow the use of &quot;~~&quot;, given, and when, &quot;try&quot; - allow the use of &quot;try&quot; and &quot;catch&quot;, &quot;win32_perlio&quot; - allows the use of the :win32 IO layer</dd>
</dl> <dl> 
<dt>Ordering matters</dt> 
 
<dt>Disclaimer</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>feature - Perl pragma to enable new features</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Lexical effect</dt> 
 
<dt>&quot;no feature&quot;</dt> 

</dl> 
<dl> 
<dt>AVAILABLE FEATURES</dt> 

</dl> <dl> 
<dt>The 'say' feature</dt> 
 
<dt>The 'state' feature</dt> 
 
<dt>The 'smartmatch' feature</dt> 
 
<dt>The 'switch' feature</dt> 
 
<dt>The 'unicode_strings' feature</dt> 
 
<dt>The 'unicode_eval' and 'evalbytes' features</dt> 
 
<dt>The 'current_sub' feature</dt> 
 
<dt>The 'array_base' feature</dt> 
 
<dt>The 'fc' feature</dt> 
 
<dt>The 'lexical_subs' feature</dt> 
 
<dt>The 'postderef' and 'postderef_qq' features</dt> 
 
<dt>The 'signatures' feature</dt> 
 
<dt>The 'refaliasing' feature</dt> 
 
<dt>The 'bitwise' feature</dt> 
 
<dt>The 'declared_refs' feature</dt> 
 
<dt>The 'isa' feature</dt> 
 
<dt>The 'indirect' feature</dt> 
 
<dt>The 'multidimensional' feature</dt> 
 
<dt>The 'bareword_filehandles' feature</dt> 
 
<dt>The 'try' feature</dt> 
 
<dt>The 'defer' feature</dt> 
 
<dt>The 'extra_paired_delimiters' feature</dt> 
 
<dt>The 'module_true' feature</dt> 
 
<dt>The 'class' feature</dt> 
 
<dt>The 'apostrophe_as_package_separator' feature</dt> 
 
<dt>The 'keyword_any' feature</dt> 
 
<dt>The 'keyword_all' feature</dt> 

</dl> 
<dl> 
<dt>FEATURE BUNDLES</dt> 
 
<dt>IMPLICIT LOADING</dt> 
 
<dt>CHECKING FEATURES</dt> 
<dd>feature_enabled($feature), feature_enabled($feature, $depth), <b>features_enabled()</b>, features_enabled($depth), <b>feature_bundle()</b>, feature_bundle($depth)</dd>
</dl> <h3>fields - compile-time class fields</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>new, phash</dd> 
<dt>SEE ALSO</dt> 

</dl> <h3>filetest - Perl pragma to control the filetest permission operators</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Consider this carefully</dt> 
 
<dt>The &quot;access&quot; sub-pragma</dt> 
 
<dt>Limitation with regard to &quot;_&quot;</dt> 

</dl>  <h3>if - &quot;use&quot; a Perl module if a condition holds</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>&quot;use if&quot;</dt> 
 
<dt>&quot;no if&quot;</dt> 

</dl> 
<dl> 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENCE</dt> 

</dl> <h3>integer - Perl pragma to use integer arithmetic instead of floating point</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>less - perl pragma to request less of something</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>FOR MODULE AUTHORS</dt> 

</dl> <dl> 
<dt>&quot;BOOLEAN = less-&gt;of( FEATURE )&quot;</dt> 
 
<dt>&quot;FEATURES = less-&gt;of()&quot;</dt> 

</dl> 
<dl> 
<dt>CAVEATS</dt> 
<dd>This probably does nothing, This works only on 5.10+</dd>
</dl> <h3>lib - manipulate @INC at compile time</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Adding directories to @INC</dt> 
 
<dt>Deleting directories from @INC</dt> 
 
<dt>Restoring original @INC</dt> 

</dl> 
<dl> 
<dt>CAVEATS</dt> 
 
<dt>NOTES</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>locale - Perl pragma to use or avoid POSIX locales for built-in operations</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>mro - Method Resolution Order</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>OVERVIEW</dt> 
 
<dt>The C3 MRO</dt> 

</dl> <dl> 
<dt>What is C3?</dt> 
 
<dt>How does C3 work</dt> 

</dl> 
<dl> 
<dt>Functions</dt> 

</dl> <dl> 
<dt>mro::get_linear_isa($classname[, $type])</dt> 
 
<dt>mro::set_mro ($classname, $type)</dt> 
 
<dt>mro::get_mro($classname)</dt> 
 
<dt>mro::get_isarev($classname)</dt> 
 
<dt>mro::is_universal($classname)</dt> 
 
<dt><b>mro::invalidate_all_method_caches()</b></dt> 
 
<dt>mro::method_changed_in($classname)</dt> 
 
<dt>mro::get_pkg_gen($classname)</dt> 
 
<dt>next::method</dt> 
 
<dt>next::can</dt> 
 
<dt>maybe::next::method</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <dl> 
<dt>The original Dylan paper</dt> 
<dd>&quot;/citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.19.3910&amp;rep=rep1 &amp;type=pdf&quot; in http:</dd> 
<dt>Python 2.3 MRO</dt> 
<dd>&lt;https://www.python.org/download/releases/2.3/mro/&gt;</dd> 
<dt>Class::C3</dt> 
<dd>Class::C3</dd>
</dl> 
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>ok - Alternative to Test::More::use_ok</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CC0 1.0 Universal</dt> 

</dl> <h3>open - perl pragma to set default PerlIO layers for input and output</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>IMPLEMENTATION DETAILS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>ops - Perl pragma to restrict unsafe operations when compiling</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>overload - Package for overloading Perl operations</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Fundamentals</dt> 
 
<dt>Overloadable Operations</dt> 
<dd>&quot;not&quot;, &quot;neg&quot;, &quot;++&quot;, &quot;--&quot;, <i>Assignments</i>, <i>Non-mutators with a mutator</i> <i>variant</i>, &quot;int&quot;, <i>String, numeric, boolean, and regexp conversions</i>, <i>Iteration</i>, <i>File tests</i>, <i>Matching</i>, <i>Dereferencing</i>, <i>Special</i></dd> 
<dt>Magic Autogeneration</dt> 
 
<dt>Special Keys for &quot;use overload&quot;</dt> 
<dd>defined, but FALSE, &quot;undef&quot;, TRUE</dd> 
<dt>How Perl Chooses an Operator Implementation</dt> 
 
<dt>Losing Overloading</dt> 
 
<dt>Inheritance and Overloading</dt> 
<dd>Method names in the &quot;use overload&quot; directive, Overloading of an operation is inherited by derived classes</dd> 
<dt>Run-time Overloading</dt> 
 
<dt>Public Functions</dt> 
<dd>overload::StrVal(arg), overload::Overloaded(arg), overload::Method(obj,op)</dd> 
<dt>Overloading Constants</dt> 
<dd>integer, float, binary, q, qr</dd>
</dl> 
<dl> 
<dt>IMPLEMENTATION</dt> 
 
<dt>COOKBOOK</dt> 

</dl> <dl> 
<dt>Two-face Scalars</dt> 
 
<dt>Two-face References</dt> 
 
<dt>Symbolic Calculator</dt> 
 
<dt><i>Really</i> Symbolic Calculator</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>DIAGNOSTICS</dt> 
<dd>Odd number of arguments for overload::constant, '%s' is not an overloadable type, '%s' is not a code reference, overload arg '%s' is invalid</dd> 
<dt>BUGS AND PITFALLS</dt> 

</dl> <h3>overloading - perl pragma to lexically control overloading</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>&quot;no overloading&quot;, &quot;no overloading @ops&quot;, &quot;use overloading&quot;, &quot;use overloading @ops&quot;</dd>
</dl> <h3>parent - Establish an ISA relationship with base classes at compile time</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>HISTORY</dt> 
 
<dt>CAVEATS</dt> 
 
<dt>SEE ALSO</dt> 
<dd>base, parent::versioned</dd> 
<dt>AUTHORS AND CONTRIBUTORS</dt> 
 
<dt>MAINTAINER</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>re - Perl pragma to alter regular expression behaviour</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>'taint' mode</dt> 
 
<dt>'eval' mode</dt> 
 
<dt>'strict' mode</dt> 
 
<dt>'/flags' mode</dt> 
 
<dt>'debug' mode</dt> 
 
<dt>'Debug' mode</dt> 
<dd>Compile related options, COMPILE, PARSE, OPTIMISE, TRIEC, DUMP, FLAGS, TEST, Execute related options, EXECUTE, MATCH, TRIEE, INTUIT, Extra debugging options, EXTRA, BUFFERS, TRIEM, STATE, STACK, GPOS, OPTIMISEM, DUMP_PRE_OPTIMIZE, WILDCARD, Other useful flags, ALL, All, MORE, More</dd> 
<dt>Exportable Functions</dt> 
<dd>is_regexp($ref), regexp_pattern($ref), regname($name,$all), regnames($all), <b>regnames_count()</b>, regmust($ref), optimization($ref), minlen, minlenret, gofs, noscan, isall, anchor SBOL, anchor MBOL, anchor GPOS, skip, implicit, anchored/floating, anchored utf8/floating utf8, anchored min offset/floating min offset, anchored max offset/floating max offset, anchored end shift/floating end shift, checking, stclass</dd>
</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>sigtrap - Perl pragma to enable simple signal handling</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>OPTIONS</dt> 

</dl> <dl> 
<dt>SIGNAL HANDLERS</dt> 
<dd><b>stack-trace</b>, <b>die</b>, <b>handler</b> <i>your-handler</i></dd> 
<dt>SIGNAL LISTS</dt> 
<dd><b>normal-signals</b>, <b>error-signals</b>, <b>old-interface-signals</b></dd> 
<dt>OTHER</dt> 
<dd><b>untrapped</b>, <b>any</b>, <i>signal</i>, <i>number</i></dd>
</dl> 
<dl> 
<dt>EXAMPLES</dt> 

</dl> <h3>sort - perl pragma to control <b>sort()</b> behaviour</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CAVEATS</dt> 

</dl> <h3>source::encoding -- Declare Perl source code encoding</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>stable - Experimental features made easy, once we know they're stable</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>&quot;bitwise&quot; - stable as of perl 5.22, available via stable 0.031, &quot;isa&quot; - stable as of perl 5.32, available via stable 0.031, &quot;lexical_subs&quot; - stable as of perl 5.22, available via stable 0.031, &quot;postderef&quot; - stable as of perl 5.20, available via stable 0.031, &quot;const_attr&quot; - stable as of perl 5.22, available via stable 0.032, &quot;for_list&quot; - stable as of perl 5.36, available via stable 0.032</dd> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>strict - Perl pragma to restrict unsafe constructs</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>&quot;strict refs&quot;, &quot;strict vars&quot;, &quot;strict subs&quot;</dd> 
<dt>HISTORY</dt> 

</dl> <h3>subs - Perl pragma to predeclare subroutine names</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>threads - Perl interpreter-based threads</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>WARNING</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>$thr = threads-&gt;create(FUNCTION, ARGS), $thr-&gt;<b>join()</b>, $thr-&gt;<b>detach()</b>, threads-&gt;<b>detach()</b>, threads-&gt;<b>self()</b>, $thr-&gt;<b>tid()</b>, threads-&gt;<b>tid()</b>, &quot;$thr&quot;, threads-&gt;object($tid), threads-&gt;<b>yield()</b>, threads-&gt;<b>list()</b>, threads-&gt;list(threads::all), threads-&gt;list(threads::running), threads-&gt;list(threads::joinable), $thr1-&gt;equal($thr2), async BLOCK;, $thr-&gt;<b>error()</b>, $thr-&gt;<b>_handle()</b>, threads-&gt;<b>_handle()</b></dd> 
<dt>EXITING A THREAD</dt> 
<dd>threads-&gt;<b>exit()</b>, threads-&gt;exit(status), <b>die()</b>, exit(status), use threads 'exit' =&gt; 'threads_only', threads-&gt;create({'exit' =&gt; 'thread_only'}, ...), $thr-&gt;set_thread_exit_only(boolean), threads-&gt;set_thread_exit_only(boolean)</dd> 
<dt>THREAD STATE</dt> 
<dd>$thr-&gt;<b>is_running()</b>, $thr-&gt;<b>is_joinable()</b>, $thr-&gt;<b>is_detached()</b>, threads-&gt;<b>is_detached()</b></dd> 
<dt>THREAD CONTEXT</dt> 

</dl> <dl> 
<dt>Explicit context</dt> 
 
<dt>Implicit context</dt> 
 
<dt>$thr-&gt;<b>wantarray()</b></dt> 
 
<dt>threads-&gt;<b>wantarray()</b></dt> 

</dl> 
<dl> 
<dt>THREAD STACK SIZE</dt> 
<dd>threads-&gt;<b>get_stack_size()</b>;, $size = $thr-&gt;<b>get_stack_size()</b>;, $old_size = threads-&gt;set_stack_size($new_size);, use threads ('stack_size' =&gt; VALUE);, $ENV{'PERL5_ITHREADS_STACK_SIZE'}, threads-&gt;create({'stack_size' =&gt; VALUE}, FUNCTION, ARGS), $thr2 = $thr1-&gt;create(FUNCTION, ARGS)</dd> 
<dt>THREAD SIGNALLING</dt> 
<dd>$thr-&gt;kill('SIG...');</dd> 
<dt>WARNINGS</dt> 
<dd>Perl exited with active threads:, Thread creation failed: pthread_create returned #, Thread # terminated abnormally: .., Using minimum thread stack size of #, Thread creation failed: pthread_attr_setstacksize(<i>SIZE</i>) returned 22</dd> 
<dt>ERRORS</dt> 
<dd>This Perl not built to support threads, Cannot change stack size of an existing thread, Cannot signal threads without safe signals, Unrecognized signal name: ..</dd> 
<dt>BUGS AND LIMITATIONS</dt> 
<dd>Thread-safe modules, Using non-thread-safe modules, Memory consumption, Current working directory, Locales, Environment variables, Catching signals, Parent-child threads, Unsafe signals, Perl has been built with &quot;PERL_OLD_SIGNALS&quot; (see &quot;perl -V&quot;), The environment variable &quot;PERL_SIGNALS&quot; is set to &quot;unsafe&quot; (see &quot;PERL_SIGNALS&quot; in perlrun), The module Perl::Unsafe::Signals is used, Identity of objects returned from threads, Returning blessed objects from threads, END blocks in threads, Open directory handles, Detached threads and global destruction, Perl Bugs and the CPAN Version of threads</dd> 
<dt>REQUIREMENTS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 
 
<dt>ACKNOWLEDGEMENTS</dt> 

</dl> <h3>threads::shared - Perl extension for sharing data structures between threads</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>EXPORT</dt> 
 
<dt>FUNCTIONS</dt> 
<dd>share VARIABLE, shared_clone REF, is_shared VARIABLE, lock VARIABLE, cond_wait VARIABLE, cond_wait CONDVAR, LOCKVAR, cond_timedwait VARIABLE, ABS_TIMEOUT, cond_timedwait CONDVAR, ABS_TIMEOUT, LOCKVAR, cond_signal VARIABLE, cond_broadcast VARIABLE</dd> 
<dt>OBJECTS</dt> 
 
<dt>NOTES</dt> 
 
<dt>WARNINGS</dt> 
<dd><b>cond_broadcast()</b> called on unlocked variable, <b>cond_signal()</b> called on unlocked variable</dd> 
<dt>BUGS AND LIMITATIONS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>utf8 - Perl pragma to enable/disable UTF-8 (or UTF-EBCDIC) in source code</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Utility functions</dt> 
<dd>&quot;$num_octets = utf8::upgrade($string)&quot;, &quot;$success = utf8::downgrade($string[, $fail_ok])&quot;, utf8::encode($string), &quot;$success = utf8::decode($string)&quot;, $unicode = utf8::native_to_unicode($code_point), $native = utf8::unicode_to_native($code_point), &quot;$flag = utf8::is_utf8($string)&quot;, &quot;$flag = utf8::valid($string)&quot;</dd>
</dl> 
<dl> 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>vars - Perl pragma to predeclare global variable names</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>version - Perl extension for Version Objects</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>TYPES OF VERSION OBJECTS</dt> 
<dd>Decimal Versions, Dotted Decimal Versions</dd> 
<dt>DECLARING VERSIONS</dt> 

</dl> <dl> 
<dt>How to convert a module from decimal to dotted-decimal</dt> 
 
<dt>How to declare() a dotted-decimal version</dt> 

</dl> 
<dl> 
<dt>PARSING AND COMPARING VERSIONS</dt> 

</dl> <dl> 
<dt>How to parse() a version</dt> 
 
<dt>How to check for a legal version string</dt> 
<dd>is_lax(), is_strict()</dd> 
<dt>How to compare version objects</dt> 

</dl> 
<dl> 
<dt>OBJECT METHODS</dt> 

</dl> <dl> 
<dt><b>is_alpha()</b></dt> 
 
<dt><b>is_qv()</b></dt> 
 
<dt><b>normal()</b></dt> 
 
<dt><b>numify()</b></dt> 
 
<dt>to_decimal</dt> 
 
<dt>to_dotted_decimal</dt> 
 
<dt><b>tuple()</b></dt> 
 
<dt>from_tuple(...)</dt> 
 
<dt><b>stringify()</b></dt> 
 
<dt>tuple</dt> 

</dl> 
<dl> 
<dt>EXPORTED FUNCTIONS</dt> 

</dl> <dl> 
<dt><b>qv()</b></dt> 
 
<dt><b>is_lax()</b></dt> 
 
<dt><b>is_strict()</b></dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>version::Internals - Perl extension for Version Objects</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>WHAT IS A VERSION?</dt> 
<dd>Decimal versions, Dotted-Decimal versions</dd>
</dl> <dl> 
<dt>Decimal Versions</dt> 
 
<dt>Dotted-Decimal Versions</dt> 
 
<dt>Alpha Versions</dt> 
 
<dt>Regular Expressions for Version Parsing</dt> 
<dd>$version::LAX, $version::STRICT, v1.234.5</dd>
</dl> 
<dl> 
<dt>IMPLEMENTATION DETAILS</dt> 

</dl> <dl> 
<dt>Equivalence between Decimal and Dotted-Decimal Versions</dt> 
 
<dt>Quoting Rules</dt> 
 
<dt>What about v-strings?</dt> 
 
<dt>Replacement UNIVERSAL::VERSION</dt> 

</dl> 
<dl> 
<dt>USAGE DETAILS</dt> 

</dl> <dl> 
<dt>Using modules that use version.pm</dt> 
<dd>Decimal versions always work, Dotted-Decimal version work sometimes</dd> 
<dt>Object Methods</dt> 
<dd><b>new()</b>, <b>qv()</b>, Normal Form, Numification, Stringification, Comparison operators, Logical Operators</dd>
</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>vmsish - Perl pragma to control VMS-specific language features</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>&quot;vmsish status&quot;, &quot;vmsish exit&quot;, &quot;vmsish time&quot;, &quot;vmsish hushed&quot;</dd>
</dl> <h3>warnings - Perl pragma to control optional warnings</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Default Warnings and Optional Warnings</dt> 
 
<dt>&quot;Negative warnings&quot;</dt> 
 
<dt>What's wrong with <b>-w</b> and $^W</dt> 
 
<dt>Controlling Warnings from the Command Line</dt> 
<dd><b>-w</b> , <b>-W</b> , <b>-X</b></dd> 
<dt>Backward Compatibility</dt> 
 
<dt>Category Hierarchy</dt> 
 
<dt>Fatal Warnings</dt> 
 
<dt>Reporting Warnings from a Module</dt> 

</dl> 
<dl> 
<dt>FUNCTIONS</dt> 
<dd>use warnings::register, <b>warnings::enabled()</b>, warnings::enabled($category), warnings::enabled($object), warnings::enabled_at_level($category, $level), <b>warnings::fatal_enabled()</b>, warnings::fatal_enabled($category), warnings::fatal_enabled($object), warnings::fatal_enabled_at_level($category, $level), warnings::warn($message), warnings::warn($category, $message), warnings::warn($object, $message), warnings::warn_at_level($category, $level, $message), warnings::warnif($message), warnings::warnif($category, $message), warnings::warnif($object, $message), warnings::warnif_at_level($category, $level, $message), warnings::register_categories(@names)</dd>
</dl> <h3>warnings::register - warnings import function</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h2>MODULE DOCUMENTATION</h2> <h3>AnyDBM_File - provide framework for multiple DBMs</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>DBM Comparisons</dt> 
<dd>[0], [1], [2], [3]</dd>
</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>App::Cpan - easily interact with CPAN from the command line</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Options</dt> 
<dd>-a, -A module [ module ... ], -c module, -C module [ module ... ], -D module [ module ... ], -f, -F, -g module [ module ... ], -G module [ module ... ], -h, -i module [ module ... ], -I, -j Config.pm, -J, -l, -L author [ author ... ], -m, -M mirror1,mirror2,.., -n, -O, -p, -P, -r, -s, -t module [ module ... ], -T, -u, -v, -V, -w, -x module [ module ... ], -<i>X</i></dd> 
<dt>Examples</dt> 
 
<dt>Environment variables</dt> 
<dd>NONINTERACTIVE_TESTING, PERL_MM_USE_DEFAULT, CPAN_OPTS, CPANSCRIPT_LOGLEVEL, GIT_COMMAND</dd> 
<dt>Methods</dt> 

</dl> 
<p>run( ARGS )</p>
<dl> 
<dt>EXIT VALUES</dt> 
 
<dt>TO DO</dt> 
 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE AVAILABILITY</dt> 
 
<dt>CREDITS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>App::Prove - Implements the &quot;prove&quot; command.</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl> 
<dl> 
<dt>Attributes</dt> 
<dd>&quot;archive&quot;, &quot;argv&quot;, &quot;backwards&quot;, &quot;blib&quot;, &quot;color&quot;, &quot;directives&quot;, &quot;dry&quot;, &quot;exec&quot;, &quot;extensions&quot;, &quot;failures&quot;, &quot;comments&quot;, &quot;formatter&quot;, &quot;harness&quot;, &quot;ignore_exit&quot;, &quot;includes&quot;, &quot;jobs&quot;, &quot;lib&quot;, &quot;merge&quot;, &quot;modules&quot;, &quot;parse&quot;, &quot;plugins&quot;, &quot;quiet&quot;, &quot;really_quiet&quot;, &quot;recurse&quot;, &quot;rules&quot;, &quot;show_count&quot;, &quot;show_help&quot;, &quot;show_man&quot;, &quot;show_version&quot;, &quot;shuffle&quot;, &quot;state&quot;, &quot;state_class&quot;, &quot;taint_fail&quot;, &quot;taint_warn&quot;, &quot;test_args&quot;, &quot;timer&quot;, &quot;verbose&quot;, &quot;warnings_fail&quot;, &quot;warnings_warn&quot;, &quot;tapversion&quot;, &quot;trap&quot;</dd> 
<dt>PLUGINS</dt> 

</dl> <dl> 
<dt>Sample Plugin</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>App::Prove::State - State storage for the &quot;prove&quot; command.</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 
<dd>&quot;store&quot;, &quot;extensions&quot; (optional), &quot;result_class&quot; (optional)</dd>
</dl> 
<dl> 
<dt>&quot;result_class&quot;</dt> 
 
<dt>&quot;extensions&quot;</dt> 
 
<dt>&quot;results&quot;</dt> 
 
<dt>&quot;commit&quot;</dt> 
 
<dt>Instance Methods</dt> 
<dd>&quot;last&quot;, &quot;failed&quot;, &quot;passed&quot;, &quot;all&quot;, &quot;hot&quot;, &quot;todo&quot;, &quot;slow&quot;, &quot;fast&quot;, &quot;new&quot;, &quot;old&quot;, &quot;save&quot;</dd>
</dl> <h3>App::Prove::State::Result - Individual test suite results.</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl> 
<dl> 
<dt>&quot;state_version&quot;</dt> 
 
<dt>&quot;test_class&quot;</dt> 

</dl> <h3>App::Prove::State::Result::Test - Individual test results.</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl> 
<dl> 
<dt>Instance Methods</dt> 

</dl> <h3>Archive::Tar - module for manipulations of tar archives</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Object Methods</dt> 

</dl> <dl> 
<dt>Archive::Tar-&gt;new( [$file, $compressed] )</dt> 

</dl> 
<dl> 
<dt>$tar-&gt;read ( $filename|$handle, [$compressed, {opt =&gt; 'val'}] )</dt> 
<dd>limit, filter, md5, extract</dd> 
<dt>$tar-&gt;contains_file( $filename )</dt> 
 
<dt>$tar-&gt;extract( [@filenames] )</dt> 
 
<dt>$tar-&gt;extract_file( $file, [$extract_path] )</dt> 
 
<dt>$tar-&gt;list_files( [\@properties] )</dt> 
 
<dt>$tar-&gt;get_files( [@filenames] )</dt> 
 
<dt>$tar-&gt;get_content( $file )</dt> 
 
<dt>$tar-&gt;replace_content( $file, $content )</dt> 
 
<dt>$tar-&gt;rename( $file, $new_name )</dt> 
 
<dt>$tar-&gt;chmod( $file, $mode )</dt> 
 
<dt>$tar-&gt;chown( $file, $uname [, $gname] )</dt> 
 
<dt>$tar-&gt;remove (@filenamelist)</dt> 
 
<dt>$tar-&gt;clear</dt> 
 
<dt>$tar-&gt;write ( [$file, $compressed, $prefix] )</dt> 
 
<dt>$tar-&gt;add_files( @filenamelist )</dt> 
 
<dt>$tar-&gt;add_data ( $filename, $data, [$opthashref] )</dt> 
<dd>FILE, HARDLINK, SYMLINK, CHARDEV, BLOCKDEV, DIR, FIFO, SOCKET</dd> 
<dt>$tar-&gt;error( [$BOOL] )</dt> 
 
<dt>$tar-&gt;setcwd( $cwd );</dt> 
 
<dt>Class Methods</dt> 

</dl> <dl> 
<dt>Archive::Tar-&gt;create_archive($file, $compressed, @filelist)</dt> 

</dl> 
<dl> 
<dt>Archive::Tar-&gt;iter( $filename, [ $compressed, {opt =&gt; $val} ] )</dt> 
 
<dt>Archive::Tar-&gt;list_archive($file, $compressed, [\@properties])</dt> 
 
<dt>Archive::Tar-&gt;extract_archive($file, $compressed)</dt> 
 
<dt>$bool = Archive::Tar-&gt;has_io_string</dt> 
 
<dt>$bool = Archive::Tar-&gt;has_perlio</dt> 
 
<dt>$bool = Archive::Tar-&gt;has_zlib_support</dt> 
 
<dt>$bool = Archive::Tar-&gt;has_bzip2_support</dt> 
 
<dt>$bool = Archive::Tar-&gt;has_xz_support</dt> 
 
<dt>Archive::Tar-&gt;can_handle_compressed_files</dt> 
 
<dt>GLOBAL VARIABLES</dt> 

</dl> <dl> 
<dt>$Archive::Tar::FOLLOW_SYMLINK</dt> 
 
<dt>$Archive::Tar::CHOWN</dt> 
 
<dt>$Archive::Tar::CHMOD</dt> 
 
<dt>$Archive::Tar::SAME_PERMISSIONS</dt> 
 
<dt>$Archive::Tar::DO_NOT_USE_PREFIX</dt> 
 
<dt>$Archive::Tar::DEBUG</dt> 
 
<dt>$Archive::Tar::WARN</dt> 
 
<dt>$Archive::Tar::error</dt> 
 
<dt>$Archive::Tar::INSECURE_EXTRACT_MODE</dt> 
 
<dt>$Archive::Tar::EXTRACT_HARDLINK</dt> 
 
<dt>$Archive::Tar::HAS_PERLIO</dt> 
 
<dt>$Archive::Tar::HAS_IO_STRING</dt> 
 
<dt>$Archive::Tar::ZERO_PAD_NUMBERS</dt> 
 
<dt>Tuning the way RESOLVE_SYMLINK will works</dt> 
<dd>none, speed (default), memory</dd> 
<dt>$Archive::Tar::EXTRACT_BLOCK_SIZE</dt> 
 
<dt>$Archive::Tar::MAX_FILE_SIZE</dt> 

</dl> 
<dl> 
<dt>FAQ</dt> 
<dd>What's the minimum perl version required to run Archive::Tar?, Isn't Archive::Tar slow?, Isn't Archive::Tar heavier on memory than /bin/tar?, Can you lazy-load data instead?, How much memory will an X kb tar file need?, What do you do with unsupported filetypes in an archive?, I'm using WinZip, or some other non-POSIX client, and files are not being extracted properly!, How do I extract only files that have property X from an archive?, How do I access .tar.Z files?, How do I handle Unicode strings?</dd> 
<dt>CAVEATS</dt> 
 
<dt>TODO</dt> 
<dd>Check if passed in handles are open for read/write, Allow archives to be passed in as string, Facilitate processing an opened filehandle of a compressed archive</dd> 
<dt>SEE ALSO</dt> 
<dd>The GNU tar specification, The PAX format specification</dd> 
<dt>AUTHOR</dt> 
 
<dt>ACKNOWLEDGEMENTS</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>Archive::Tar::File - a subclass for in-memory extracted file from Archive::Tar</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Accessors</dt> 
<dd>name, mode, uid, gid, size, mtime, chksum, type, linkname, magic, version, uname, gname, devmajor, devminor, prefix, raw</dd>
</dl> 
<dl> 
<dt>Methods</dt> 

</dl> <dl> 
<dt>Archive::Tar::File-&gt;new( file =&gt; $path )</dt> 
 
<dt>Archive::Tar::File-&gt;new( data =&gt; $path, $data, $opt )</dt> 
 
<dt>Archive::Tar::File-&gt;new( chunk =&gt; $chunk )</dt> 

</dl> 
<dl> 
<dt>$bool = $file-&gt;extract( [ $alternative_name ] )</dt> 
 
<dt>$path = $file-&gt;full_path</dt> 
 
<dt>$bool = $file-&gt;validate</dt> 
 
<dt>$bool = $file-&gt;has_content</dt> 
 
<dt>$content = $file-&gt;get_content</dt> 
 
<dt>$cref = $file-&gt;get_content_by_ref</dt> 
 
<dt>$bool = $file-&gt;replace_content( $content )</dt> 
 
<dt>$bool = $file-&gt;rename( $new_name )</dt> 
 
<dt>$bool = $file-&gt;chmod( $mode )</dt> 
 
<dt>$bool = $file-&gt;chown( $user [, $group])</dt> 
 
<dt>Convenience methods</dt> 
<dd>$file-&gt;is_file, $file-&gt;is_dir, $file-&gt;is_hardlink, $file-&gt;is_symlink, $file-&gt;is_chardev, $file-&gt;is_blockdev, $file-&gt;is_fifo, $file-&gt;is_socket, $file-&gt;is_longlink, $file-&gt;is_label, $file-&gt;is_unknown</dd>
</dl> <h3>Attribute::Handlers - Simpler definition of attribute handlers</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>[0], [1], [2], [3], [4], [5], [6], [7]</dd>
</dl> <dl> 
<dt>Typed lexicals</dt> 
 
<dt>Type-specific attribute handlers</dt> 
 
<dt>Non-interpretive attribute handlers</dt> 
 
<dt>Phase-specific attribute handlers</dt> 
 
<dt>Attributes as &quot;tie&quot; interfaces</dt> 

</dl> 
<dl> 
<dt>EXAMPLES</dt> 
 
<dt>UTILITY FUNCTIONS</dt> 
<dd>findsym</dd> 
<dt>DIAGNOSTICS</dt> 
<dd>&quot;Bad attribute type: ATTR(%s)&quot;, &quot;Attribute handler %s doesn't handle %s attributes&quot;, &quot;Declaration of %s attribute in package %s may clash with future reserved word&quot;, &quot;Can't have two ATTR specifiers on one subroutine&quot;, &quot;Can't autotie a %s&quot;, &quot;Internal error: %s symbol went missing&quot;, &quot;Won't be able to apply END handler&quot;</dd> 
<dt>AUTHOR</dt> 
 
<dt>BUGS</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>AutoLoader - load subroutines only on demand</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Subroutine Stubs</dt> 
 
<dt>Using <b>AutoLoader</b>'s AUTOLOAD Subroutine</dt> 
 
<dt>Overriding <b>AutoLoader</b>'s AUTOLOAD Subroutine</dt> 
 
<dt>Package Lexicals</dt> 
 
<dt>Not Using AutoLoader</dt> 
 
<dt><b>AutoLoader</b> vs. <b>SelfLoader</b></dt> 
 
<dt>Forcing AutoLoader to Load a Function</dt> 

</dl> 
<dl> 
<dt>CAVEATS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>AutoSplit - split a package for autoloading</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>$keep, $check, $modtime</dd>
</dl> <dl> 
<dt>Multiple packages</dt> 

</dl> 
<dl> 
<dt>DIAGNOSTICS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>B - The Perl Compiler Backend</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>OVERVIEW</dt> 
 
<dt>Utility Functions</dt> 

</dl> <dl> 
<dt>Functions Returning &quot;B::SV&quot;, &quot;B::AV&quot;, &quot;B::HV&quot;, and &quot;B::CV&quot; objects</dt> 
<dd>sv_undef, sv_yes, sv_no, svref_2object(SVREF), amagic_generation, init_av, check_av, unitcheck_av, begin_av, end_av, comppadlist, regex_padav, main_cv</dd> 
<dt>Functions for Examining the Symbol Table</dt> 
<dd>walksymtable(SYMREF, METHOD, RECURSE, PREFIX)</dd> 
<dt>Functions Returning &quot;B::OP&quot; objects or for walking op trees</dt> 
<dd>main_root, main_start, walkoptree(OP, METHOD), walkoptree_debug(DEBUG)</dd> 
<dt>Miscellaneous Utility Functions</dt> 
<dd>ppname(OPNUM), hash(STR), cast_I32(I), minus_c, cstring(STR), perlstring(STR), safename(STR), class(OBJ), threadsv_names</dd> 
<dt>Exported utility variables</dt> 
<dd>@optype, @specialsv_name</dd>
</dl> 
<dl> 
<dt>OVERVIEW OF CLASSES</dt> 

</dl> <dl> 
<dt>SV-RELATED CLASSES</dt> 
 
<dt>B::SV Methods</dt> 
<dd>REFCNT, FLAGS, IsBOOL, object_2svref, TRUE, TRUE_nomg</dd> 
<dt>B::IV Methods</dt> 
<dd>IV, IVX, UVX, int_value, needs64bits, packiv</dd> 
<dt>B::NV Methods</dt> 
<dd>NV, NVX, COP_SEQ_RANGE_LOW, COP_SEQ_RANGE_HIGH</dd> 
<dt>B::RV Methods</dt> 
<dd>RV</dd> 
<dt>B::PV Methods</dt> 
<dd>PV, RV, PVX, CUR, LEN</dd> 
<dt>B::PVMG Methods</dt> 
<dd>MAGIC, SvSTASH</dd> 
<dt>B::MAGIC Methods</dt> 
<dd>MOREMAGIC, precomp, PRIVATE, TYPE, FLAGS, OBJ, PTR, REGEX</dd> 
<dt>B::INVLIST Methods</dt> 
<dd>prev_index, is_offset, array_len, get_invlist_array</dd> 
<dt>B::PVLV Methods</dt> 
<dd>TARGOFF, TARGLEN, TYPE, TARG</dd> 
<dt>B::BM Methods</dt> 
<dd>USEFUL, PREVIOUS, RARE, TABLE</dd> 
<dt>B::REGEXP Methods</dt> 
<dd>REGEX, precomp, qr_anoncv, compflags</dd> 
<dt>B::GV Methods</dt> 
<dd>is_empty, NAME, SAFENAME, STASH, SV, IO, FORM, AV, HV, EGV, CV, CVGEN, LINE, FILE, FILEGV, GvREFCNT, FLAGS, GPFLAGS</dd> 
<dt>B::IO Methods</dt> 
<dd>LINES, PAGE, PAGE_LEN, LINES_LEFT, TOP_NAME, TOP_GV, FMT_NAME, FMT_GV, BOTTOM_NAME, BOTTOM_GV, SUBPROCESS, IoTYPE, IoFLAGS, IsSTD</dd> 
<dt>B::AV Methods</dt> 
<dd>FILL, MAX, ARRAY, ARRAYelt</dd> 
<dt>B::CV Methods</dt> 
<dd>STASH, START, ROOT, GV, FILE, DEPTH, PADLIST, OUTSIDE, OUTSIDE_SEQ, XSUB, XSUBANY, CvFLAGS, const_sv, NAME_HEK</dd> 
<dt>B::HV Methods</dt> 
<dd>FILL, MAX, KEYS, RITER, NAME, ARRAY</dd> 
<dt>OP-RELATED CLASSES</dt> 
 
<dt>B::OP Methods</dt> 
<dd>next, sibling, parent, name, ppaddr, desc, targ, type, opt, flags, private, spare</dd> 
<dt>B::UNOP Method</dt> 
<dd>first</dd> 
<dt>B::UNOP_AUX Methods (since 5.22)</dt> 
<dd>aux_list(cv), string(cv)</dd> 
<dt>B::BINOP Method</dt> 
<dd>last</dd> 
<dt>B::LOGOP Method</dt> 
<dd>other</dd> 
<dt>B::LISTOP Method</dt> 
<dd>children</dd> 
<dt>B::PMOP Methods</dt> 
<dd>pmreplroot, pmreplstart, pmflags, precomp, pmoffset, code_list, pmregexp</dd> 
<dt>B::SVOP Methods</dt> 
<dd>sv, gv</dd> 
<dt>B::PADOP Method</dt> 
<dd>padix</dd> 
<dt>B::PVOP Method</dt> 
<dd>pv</dd> 
<dt>B::LOOP Methods</dt> 
<dd>redoop, nextop, lastop</dd> 
<dt>B::COP Methods</dt> 
<dd>label, stash, stashpv, stashoff (threaded only), file, cop_seq, line, warnings, io, hints, hints_hash</dd> 
<dt>B::METHOP Methods (Since Perl 5.22)</dt> 
<dd>first, meth_sv</dd> 
<dt>PAD-RELATED CLASSES</dt> 
 
<dt>B::PADLIST Methods</dt> 
<dd>MAX, ARRAY, ARRAYelt, NAMES, REFCNT, id, outid</dd> 
<dt>B::PADNAMELIST Methods</dt> 
<dd>MAX, ARRAY, ARRAYelt, REFCNT</dd> 
<dt>B::PADNAME Methods</dt> 
<dd>PV, PVX, LEN, REFCNT, GEN, FLAGS, TYPE, SvSTASH, OURSTASH, PROTOCV, COP_SEQ_RANGE_LOW, COP_SEQ_RANGE_HIGH, PARENT_PAD_INDEX, PARENT_FAKELEX_FLAGS, IsUndef</dd> 
<dt>$B::overlay</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>B::Concise - Walk Perl syntax tree, printing concise info about ops</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>EXAMPLE</dt> 
 
<dt>OPTIONS</dt> 

</dl> <dl> 
<dt>Options for Opcode Ordering</dt> 
<dd><b>-basic</b>, <b>-exec</b>, <b>-tree</b></dd> 
<dt>Options for Line-Style</dt> 
<dd><b>-concise</b>, <b>-terse</b>, <b>-linenoise</b>, <b>-debug</b>, <b>-env</b></dd> 
<dt>Options for tree-specific formatting</dt> 
<dd><b>-compact</b>, <b>-loose</b>, <b>-vt</b>, <b>-ascii</b></dd> 
<dt>Options controlling sequence numbering</dt> 
<dd><b>-base</b><i>n</i>, <b>-bigendian</b>, <b>-littleendian</b></dd> 
<dt>Other options</dt> 
<dd><b>-src</b>, <b>-stash=&quot;somepackage&quot;</b>, <b>-main</b>, <b>-nomain</b>, <b>-nobanner</b>, <b>-banner</b>, <b>-banneris</b> =&gt; subref</dd> 
<dt>Option Stickiness</dt> 

</dl> 
<dl> 
<dt>ABBREVIATIONS</dt> 

</dl> <dl> 
<dt>OP class abbreviations</dt> 
 
<dt>OP flags abbreviations</dt> 

</dl> 
<dl> 
<dt>FORMATTING SPECIFICATIONS</dt> 

</dl> <dl> 
<dt>Special Patterns</dt> 
<dd><b>(x(</b><i>exec_text</i><b>;</b><i>basic_text</i><b>)x)</b>, <b>(*(</b><i>text</i><b>)*)</b>, <b>(*(</b><i>text1</i><b>;</b><i>text2</i><b>)*)</b>, <b>(?(</b><i>text1</i><b>#</b><i>var</i><i>Text2</i><b>)?)</b>, <b>~</b></dd> 
<dt># Variables</dt> 
<dd><b>#</b><i>var</i>, <b>#</b><i>var</i><i>N</i>, <b>#</b><i>Var</i>, <b>#addr</b>, <b>#arg</b>, <b>#class</b>, <b>#classsym</b>, <b>#coplabel</b>, <b>#exname</b>, <b>#extarg</b>, <b>#firstaddr</b>, <b>#flags</b>, <b>#flagval</b>, <b>#hints</b>, <b>#hintsval</b>, <b>#hyphseq</b>, <b>#label</b>, <b>#lastaddr</b>, <b>#name</b>, <b>#NAME</b>, <b>#next</b>, <b>#nextaddr</b>, <b>#noise</b>, <b>#private</b>, <b>#privval</b>, <b>#seq</b>, <b>#opt</b>, <b>#sibaddr</b>, <b>#svaddr</b>, <b>#svclass</b>, <b>#svval</b>, <b>#targ</b>, <b>#targarg</b>, <b>#targarglife</b>, <b>#typenum</b></dd>
</dl> 
<dl> 
<dt>One-Liner Command tips</dt> 
<dd>perl -MO=Concise,bar foo.pl, perl -MDigest::MD5=md5 -MO=Concise,md5 -e1, perl -MPOSIX -MO=Concise,_POSIX_ARG_MAX -e1, perl -MPOSIX -MO=Concise,a -e 'print _POSIX_SAVED_IDS', perl -MPOSIX -MO=Concise,a -e 'sub a{_POSIX_SAVED_IDS}', perl -MB::Concise -e 'B::Concise::compile(&quot;-exec&quot;,&quot;-src&quot;, \%B::Concise::)-&gt;()'</dd> 
<dt>Using B::Concise outside of the O framework</dt> 

</dl> <dl> 
<dt>Example: Altering Concise Renderings</dt> 
 
<dt><b>set_style()</b></dt> 
 
<dt>set_style_standard($name)</dt> 
 
<dt>add_style ()</dt> 
 
<dt>add_callback ()</dt> 
 
<dt>Running <b>B::Concise::compile()</b></dt> 
 
<dt><b>B::Concise::reset_sequence()</b></dt> 
 
<dt>Errors</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>B::Deparse - Perl compiler backend to produce perl code</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>OPTIONS</dt> 
<dd><b>-d</b>, <b>-f</b><i>FILE</i>, <b>-l</b>, <b>-p</b>, <b>-P</b>, <b>-q</b>, <b>-s</b><i>LETTERS</i>, <b>C</b>, <b>i</b><i>NUMBER</i>, <b>T</b>, <b>v</b><i>STRING</i><b>.</b>, <b>-x</b><i>LEVEL</i></dd> 
<dt>USING B::Deparse AS A MODULE</dt> 

</dl> <dl> 
<dt>Synopsis</dt> 
 
<dt>Description</dt> 
 
<dt>new</dt> 
 
<dt>ambient_pragmas</dt> 
<dd>strict, $[, bytes, utf8, integer, re, warnings, hint_bits, warning_bits, %^H</dd> 
<dt>coderef2text</dt> 

</dl> 
<dl> 
<dt>BUGS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>B::Op_private - OP op_private flag definitions</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>%bits</dt> 
 
<dt>%defines</dt> 
 
<dt>%labels</dt> 
 
<dt>%ops_using</dt> 

</dl>  <h3>B::Showlex - Show lexical variables used in functions or files</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>OPTIONS</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>TODO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>B::Terse - Walk Perl syntax tree, printing terse info about ops</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>B::Xref - Generates cross reference reports for Perl programs</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>i, &amp;, s, r</dd> 
<dt>OPTIONS</dt> 
<dd>&quot;-oFILENAME&quot;, &quot;-r&quot;, &quot;-d&quot;, &quot;-D[tO]&quot;</dd> 
<dt>BUGS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Benchmark - Benchmark running times of Perl code</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Methods</dt> 
<dd>new, debug, iters</dd> 
<dt>Standard Exports</dt> 
<dd>timeit(COUNT, CODE), timethis ( COUNT, CODE, [ TITLE, [ STYLE ]] ), timethese ( COUNT, CODEHASHREF, [ STYLE ] ), timediff ( T1, T2 ), timestr ( TIMEDIFF, [ STYLE, [ FORMAT ] ] )</dd> 
<dt>Optional Exports</dt> 
<dd>clearcache ( COUNT ), clearallcache ( ), cmpthese ( COUNT, CODEHASHREF, [ STYLE ] ), cmpthese ( RESULTSHASHREF, [ STYLE ] ), countit(TIME, CODE), disablecache ( ), enablecache ( ), timesum ( T1, T2 )</dd> 
<dt>:hireswallclock</dt> 

</dl> 
<dl> 
<dt>Benchmark Object</dt> 
<dd>cpu_p, cpu_c, cpu_a, real, iters</dd> 
<dt>NOTES</dt> 
 
<dt>EXAMPLES</dt> 
 
<dt>INHERITANCE</dt> 
 
<dt>CAVEATS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>MODIFICATION HISTORY</dt> 

</dl> <h3>CORE - Namespace for Perl's core routines</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>OVERRIDING CORE FUNCTIONS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>CPAN - query, download and build perl modules from CPAN sites</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>CPAN::shell([$prompt, $command]) Starting Interactive Mode</dt> 
<dd>Searching for authors, bundles, distribution files and modules, &quot;get&quot;, &quot;make&quot;, &quot;test&quot;, &quot;install&quot;, &quot;clean&quot; modules or distributions, &quot;readme&quot;, &quot;perldoc&quot;, &quot;look&quot; module or distribution, &quot;ls&quot; author, &quot;ls&quot; globbing_expression, &quot;failed&quot;, Persistence between sessions, The &quot;force&quot; and the &quot;fforce&quot; pragma, Lockfile, Signals</dd> 
<dt>CPAN::Shell</dt> 
 
<dt>autobundle</dt> 
 
<dt>hosts</dt> 
 
<dt>install_tested</dt> 
 
<dt>is_tested</dt> 
 
<dt>mkmyconfig</dt> 
 
<dt>r [Module|/Regexp/]...</dt> 
 
<dt>recent ***EXPERIMENTAL COMMAND***</dt> 
 
<dt>recompile</dt> 
 
<dt>report Bundle|Distribution|Module</dt> 
 
<dt>smoke ***EXPERIMENTAL COMMAND***</dt> 
 
<dt>upgrade [Module|/Regexp/]...</dt> 
 
<dt>The four &quot;CPAN::*&quot; Classes: Author, Bundle, Module, Distribution</dt> 
 
<dt>Integrating local directories</dt> 
 
<dt>Redirection</dt> 
 
<dt>Plugin support ***EXPERIMENTAL***</dt> 

</dl> 
<dl> 
<dt>CONFIGURATION</dt> 
<dd>completion support, displaying some help: o conf help, displaying current values: o conf [KEY], changing of scalar values: o conf KEY VALUE, changing of list values: o conf KEY SHIFT|UNSHIFT|PUSH|POP|SPLICE|LIST, reverting to saved: o conf defaults, saving the config: o conf commit</dd>
</dl> <dl> 
<dt>Config Variables</dt> 
<dd>&quot;o conf &lt;scalar option&gt;&quot;, &quot;o conf &lt;scalar option&gt; &lt;value&gt;&quot;, &quot;o conf &lt;list option&gt;&quot;, &quot;o conf &lt;list option&gt; [shift|pop]&quot;, &quot;o conf &lt;list option&gt; [unshift|push|splice] &lt;list&gt;&quot;, interactive editing: o conf init [MATCH|LIST]</dd> 
<dt>CPAN::anycwd($path): Note on config variable getcwd</dt> 
<dd>cwd, getcwd, fastcwd, getdcwd, backtickcwd</dd> 
<dt>Note on the format of the urllist parameter</dt> 
 
<dt>The urllist parameter has CD-ROM support</dt> 
 
<dt>Maintaining the urllist parameter</dt> 
 
<dt>The &quot;requires&quot; and &quot;build_requires&quot; dependency declarations</dt> 
 
<dt>Configuration of the allow_installing_* parameters</dt> 
 
<dt>Configuration for individual distributions (<i>Distroprefs</i>)</dt> 
 
<dt>Filenames</dt> 
 
<dt>Fallback Data::Dumper and Storable</dt> 
 
<dt>Blueprint</dt> 
 
<dt>Language Specs</dt> 
<dd>comment [scalar], cpanconfig [hash], depends [hash] *** EXPERIMENTAL FEATURE ***, disabled [boolean], features [array] *** EXPERIMENTAL FEATURE ***, goto [string], install [hash], make [hash], match [hash], patches [array], pl [hash], test [hash]</dd> 
<dt>Processing Instructions</dt> 
<dd>args [array], commandline, eexpect [hash], env [hash], expect [array]</dd> 
<dt>Schema verification with &quot;Kwalify&quot;</dt> 
 
<dt>Example Distroprefs Files</dt> 

</dl> 
<dl> 
<dt>PROGRAMMER'S INTERFACE</dt> 
<dd>expand($type,@things), expandany(@things), Programming Examples</dd>
</dl> <dl> 
<dt>Methods in the other Classes</dt> 
<dd><b>CPAN::Author::as_glimpse()</b>, <b>CPAN::Author::as_string()</b>, <b>CPAN::Author::email()</b>, <b>CPAN::Author::fullname()</b>, <b>CPAN::Author::name()</b>, <b>CPAN::Bundle::as_glimpse()</b>, <b>CPAN::Bundle::as_string()</b>, <b>CPAN::Bundle::clean()</b>, <b>CPAN::Bundle::contains()</b>, CPAN::Bundle::force($method,@args), <b>CPAN::Bundle::get()</b>, <b>CPAN::Bundle::inst_file()</b>, <b>CPAN::Bundle::inst_version()</b>, <b>CPAN::Bundle::uptodate()</b>, <b>CPAN::Bundle::install()</b>, <b>CPAN::Bundle::make()</b>, <b>CPAN::Bundle::readme()</b>, <b>CPAN::Bundle::test()</b>, <b>CPAN::Distribution::as_glimpse()</b>, <b>CPAN::Distribution::as_string()</b>, CPAN::Distribution::author, <b>CPAN::Distribution::pretty_id()</b>, <b>CPAN::Distribution::base_id()</b>, <b>CPAN::Distribution::clean()</b>, <b>CPAN::Distribution::containsmods()</b>, <b>CPAN::Distribution::cvs_import()</b>, <b>CPAN::Distribution::dir()</b>, CPAN::Distribution::force($method,@args), <b>CPAN::Distribution::get()</b>, <b>CPAN::Distribution::install()</b>, <b>CPAN::Distribution::isa_perl()</b>, <b>CPAN::Distribution::look()</b>, <b>CPAN::Distribution::make()</b>, <b>CPAN::Distribution::perldoc()</b>, <b>CPAN::Distribution::prefs()</b>, <b>CPAN::Distribution::prereq_pm()</b>, <b>CPAN::Distribution::readme()</b>, <b>CPAN::Distribution::reports()</b>, <b>CPAN::Distribution::read_yaml()</b>, <b>CPAN::Distribution::test()</b>, <b>CPAN::Distribution::uptodate()</b>, <b>CPAN::Index::force_reload()</b>, <b>CPAN::Index::reload()</b>, <b>CPAN::InfoObj::dump()</b>, <b>CPAN::Module::as_glimpse()</b>, <b>CPAN::Module::as_string()</b>, <b>CPAN::Module::clean()</b>, <b>CPAN::Module::cpan_file()</b>, <b>CPAN::Module::cpan_version()</b>, <b>CPAN::Module::cvs_import()</b>, <b>CPAN::Module::description()</b>, <b>CPAN::Module::distribution()</b>, <b>CPAN::Module::dslip_status()</b>, CPAN::Module::force($method,@args), <b>CPAN::Module::get()</b>, <b>CPAN::Module::inst_file()</b>, <b>CPAN::Module::available_file()</b>, <b>CPAN::Module::inst_version()</b>, <b>CPAN::Module::available_version()</b>, <b>CPAN::Module::install()</b>, <b>CPAN::Module::look()</b>, <b>CPAN::Module::make()</b>, <b>CPAN::Module::manpage_headline()</b>, <b>CPAN::Module::perldoc()</b>, <b>CPAN::Module::readme()</b>, <b>CPAN::Module::reports()</b>, <b>CPAN::Module::test()</b>, <b>CPAN::Module::uptodate()</b>, <b>CPAN::Module::userid()</b></dd> 
<dt>Cache Manager</dt> 
 
<dt>Bundles</dt> 

</dl> 
<dl> 
<dt>PREREQUISITES</dt> 
 
<dt>UTILITIES</dt> 

</dl> <dl> 
<dt>Finding packages and VERSION</dt> 
 
<dt>Debugging</dt> 
<dd>o debug package.., o debug -package.., o debug all, o debug number</dd> 
<dt>Floppy, Zip, Offline Mode</dt> 
 
<dt>Basic Utilities for Programmers</dt> 
<dd>has_inst($module), use_inst($module), has_usable($module), instance($module), <b>frontend()</b>, frontend($new_frontend)</dd>
</dl> 
<dl> 
<dt>SECURITY</dt> 

</dl> <dl> 
<dt>Cryptographically signed modules</dt> 

</dl> 
<dl> 
<dt>EXPORT</dt> 
 
<dt>ENVIRONMENT</dt> 
 
<dt>POPULATE AN INSTALLATION WITH LOTS OF MODULES</dt> 
 
<dt>WORKING WITH CPAN.pm BEHIND FIREWALLS</dt> 

</dl> <dl> 
<dt>Three basic types of firewalls</dt> 
<dd>http firewall, ftp firewall, One-way visibility, SOCKS, IP Masquerade</dd> 
<dt>Configuring lynx or ncftp for going through a firewall</dt> 

</dl> 
<dl> 
<dt>FAQ</dt> 
<dd>1), 2), 3), 4), 5), 6), 7), 8), 9), 10), 11), 12), 13), 14), 15), 16), 17), 18), 19), 20)</dd> 
<dt>COMPATIBILITY</dt> 

</dl> <dl> 
<dt>OLD PERL VERSIONS</dt> 
 
<dt>CPANPLUS</dt> 
 
<dt>CPANMINUS</dt> 

</dl> 
<dl> 
<dt>SECURITY ADVICE</dt> 
 
<dt>BUGS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 
 
<dt>TRANSLATIONS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>CPAN::API::HOWTO - a recipe book for programming with CPAN.pm</h3>
<dl> 
<dt>RECIPES</dt> 

</dl> <dl> 
<dt>What distribution contains a particular module?</dt> 
 
<dt>What modules does a particular distribution contain?</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>LICENSE</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>CPAN::Debug - internal debugging for CPAN.pm</h3>
<dl> 
<dt>LICENSE</dt> 

</dl> <h3>CPAN::Distroprefs -- read and match distroprefs</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>INTERFACE</dt> 
<dd>a CPAN::Distroprefs::Result object, &quot;undef&quot;, indicating that no prefs files remain to be found</dd> 
<dt>RESULTS</dt> 

</dl> <dl> 
<dt>Common</dt> 
 
<dt>Errors</dt> 
 
<dt>Successes</dt> 

</dl> 
<dl> 
<dt>PREFS</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>CPAN::FirstTime - Utility for CPAN::Config file Initialization</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl>
<p>allow_installing_module_downgrades, allow_installing_outdated_dists, auto_commit, build_cache, build_dir, build_dir_reuse, build_requires_install_policy, cache_metadata, check_sigs, cleanup_after_install, colorize_output, colorize_print, colorize_warn, colorize_debug, commandnumber_in_prompt, connect_to_internet_ok, ftp_passive, ftpstats_period, ftpstats_size, getcwd, halt_on_failure, histfile, histsize, inactivity_timeout, index_expire, inhibit_startup_message, keep_source_where, load_module_verbosity, makepl_arg, make_arg, make_install_arg, make_install_make_command, mbuildpl_arg, mbuild_arg, mbuild_install_arg, mbuild_install_build_command, pager, prefer_installer, prefs_dir, prerequisites_policy, pushy_https, randomize_urllist, recommends_policy, scan_cache, shell, show_unparsable_versions, show_upload_date, show_zero_versions, suggests_policy, tar_verbosity, term_is_latin, term_ornaments, test_report, perl5lib_verbosity, prefer_external_tar, trust_test_report_history, urllist_ping_external, urllist_ping_verbose, use_prompt_default, use_sqlite, version_timeout, yaml_load_code, yaml_module</p>
<dl> 
<dt>LICENSE</dt> 

</dl> <h3>CPAN::HandleConfig - internal configuration handling for CPAN.pm</h3>
<dl> 
<dt>&quot;CLASS-&gt;safe_quote ITEM&quot;</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>CPAN::Kwalify - Interface between CPAN.pm and Kwalify.pm</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>_validate($schema_name, $data, $file, $doc), yaml($schema_name)</dd> 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>CPAN::Meta - the distribution metadata for a CPAN dist</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>new</dt> 
 
<dt>create</dt> 
 
<dt>load_file</dt> 
 
<dt>load_yaml_string</dt> 
 
<dt>load_json_string</dt> 
 
<dt>load_string</dt> 
 
<dt>save</dt> 
 
<dt>meta_spec_version</dt> 
 
<dt>effective_prereqs</dt> 
 
<dt>should_index_file</dt> 
 
<dt>should_index_package</dt> 
 
<dt>features</dt> 
 
<dt>feature</dt> 
 
<dt>as_struct</dt> 
 
<dt>as_string</dt> 

</dl> 
<dl> 
<dt>STRING DATA</dt> 
 
<dt>LIST DATA</dt> 
 
<dt>MAP DATA</dt> 
 
<dt>CUSTOM DATA</dt> 
 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 

</dl> <dl> 
<dt>Bugs / Feature Requests</dt> 
 
<dt>Source Code</dt> 

</dl> 
<dl> 
<dt>AUTHORS</dt> 
 
<dt>CONTRIBUTORS</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>CPAN::Meta::Converter - Convert CPAN distribution metadata structures</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>new</dt> 
 
<dt>convert</dt> 
 
<dt>upgrade_fragment</dt> 

</dl> 
<dl> 
<dt>BUGS</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>CPAN::Meta::Feature - an optional feature provided by a CPAN distribution</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>new</dt> 
 
<dt>identifier</dt> 
 
<dt>description</dt> 
 
<dt>prereqs</dt> 

</dl> 
<dl> 
<dt>BUGS</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>CPAN::Meta::History - history of CPAN Meta Spec changes</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>HISTORY</dt> 

</dl> <dl> 
<dt>Version 2</dt> 
 
<dt>Version 1.4</dt> 
 
<dt>Version 1.3</dt> 
 
<dt>Version 1.2</dt> 
 
<dt>Version 1.1</dt> 
 
<dt>Version 1.0</dt> 

</dl> 
<dl> 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>CPAN::Meta::History::Meta_1_0 - Version 1.0 metadata specification for META.yml</h3>
<dl> 
<dt>PREFACE</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Format</dt> 
 
<dt>Fields</dt> 
<dd>name, version, license, perl, gpl, lgpl, artistic, bsd, open_source, unrestricted, restrictive, distribution_type, requires, recommends, build_requires, conflicts, dynamic_config, generated_by</dd> 
<dt>Related Projects</dt> 
<dd>DOAP</dd> 
<dt>History</dt> 

</dl> <h3>CPAN::Meta::History::Meta_1_1 - Version 1.1 metadata specification for META.yml</h3>
<dl> 
<dt>PREFACE</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Format</dt> 
 
<dt>Fields</dt> 
<dd>name, version, license, perl, gpl, lgpl, artistic, bsd, open_source, unrestricted, restrictive, license_uri, distribution_type, private, requires, recommends, build_requires, conflicts, dynamic_config, generated_by</dd>
</dl> <dl> 
<dt>Ingy's suggestions</dt> 
<dd>short_description, description, maturity, author_id, owner_id, categorization, keyword, chapter_id, URL for further information, namespaces</dd>
</dl> 
<dl> 
<dt>History</dt> 

</dl> <h3>CPAN::Meta::History::Meta_1_2 - Version 1.2 metadata specification for META.yml</h3>
<dl> 
<dt>PREFACE</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>FORMAT</dt> 
 
<dt>TERMINOLOGY</dt> 
<dd>distribution, module</dd> 
<dt>VERSION SPECIFICATIONS</dt> 
 
<dt>HEADER</dt> 
 
<dt>FIELDS</dt> 

</dl> <dl> 
<dt>meta-spec</dt> 
 
<dt>name</dt> 
 
<dt>version</dt> 
 
<dt>abstract</dt> 
 
<dt>author</dt> 
 
<dt>license</dt> 
<dd>perl, gpl, lgpl, artistic, bsd, open_source, unrestricted, restrictive</dd> 
<dt>distribution_type</dt> 
 
<dt>requires</dt> 
 
<dt>recommends</dt> 
 
<dt>build_requires</dt> 
 
<dt>conflicts</dt> 
 
<dt>dynamic_config</dt> 
 
<dt>private</dt> 
 
<dt>provides</dt> 
 
<dt>no_index</dt> 
 
<dt>keywords</dt> 
 
<dt>resources</dt> 
<dd>homepage, license, bugtracker</dd> 
<dt>generated_by</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>HISTORY</dt> 
<dd>March 14, 2003 (Pi day), May 8, 2003, November 13, 2003, November 16, 2003, December 9, 2003, December 15, 2003, July 26, 2005, August 23, 2005</dd>
</dl> <h3>CPAN::Meta::History::Meta_1_3 - Version 1.3 metadata specification for META.yml</h3>
<dl> 
<dt>PREFACE</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>FORMAT</dt> 
 
<dt>TERMINOLOGY</dt> 
<dd>distribution, module</dd> 
<dt>HEADER</dt> 
 
<dt>FIELDS</dt> 

</dl> <dl> 
<dt>meta-spec</dt> 
 
<dt>name</dt> 
 
<dt>version</dt> 
 
<dt>abstract</dt> 
 
<dt>author</dt> 
 
<dt>license</dt> 
<dd>apache, artistic, bsd, gpl, lgpl, mit, mozilla, open_source, perl, restrictive, unrestricted</dd> 
<dt>distribution_type</dt> 
 
<dt>requires</dt> 
 
<dt>recommends</dt> 
 
<dt>build_requires</dt> 
 
<dt>conflicts</dt> 
 
<dt>dynamic_config</dt> 
 
<dt>private</dt> 
 
<dt>provides</dt> 
 
<dt>no_index</dt> 
 
<dt>keywords</dt> 
 
<dt>resources</dt> 
<dd>homepage, license, bugtracker</dd> 
<dt>generated_by</dt> 

</dl> 
<dl> 
<dt>VERSION SPECIFICATIONS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>HISTORY</dt> 
<dd>March 14, 2003 (Pi day), May 8, 2003, November 13, 2003, November 16, 2003, December 9, 2003, December 15, 2003, July 26, 2005, August 23, 2005</dd>
</dl> <h3>CPAN::Meta::History::Meta_1_4 - Version 1.4 metadata specification for META.yml</h3>
<dl> 
<dt>PREFACE</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>FORMAT</dt> 
 
<dt>TERMINOLOGY</dt> 
<dd>distribution, module</dd> 
<dt>HEADER</dt> 
 
<dt>FIELDS</dt> 

</dl> <dl> 
<dt>meta-spec</dt> 
 
<dt>name</dt> 
 
<dt>version</dt> 
 
<dt>abstract</dt> 
 
<dt>author</dt> 
 
<dt>license</dt> 
<dd>apache, artistic, bsd, gpl, lgpl, mit, mozilla, open_source, perl, restrictive, unrestricted</dd> 
<dt>distribution_type</dt> 
 
<dt>requires</dt> 
 
<dt>recommends</dt> 
 
<dt>build_requires</dt> 
 
<dt>configure_requires</dt> 
 
<dt>conflicts</dt> 
 
<dt>dynamic_config</dt> 
 
<dt>private</dt> 
 
<dt>provides</dt> 
 
<dt>no_index</dt> 
 
<dt>keywords</dt> 
 
<dt>resources</dt> 
<dd>homepage, license, bugtracker</dd> 
<dt>generated_by</dt> 

</dl> 
<dl> 
<dt>VERSION SPECIFICATIONS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>HISTORY</dt> 
<dd>March 14, 2003 (Pi day), May 8, 2003, November 13, 2003, November 16, 2003, December 9, 2003, December 15, 2003, July 26, 2005, August 23, 2005, June 12, 2007</dd>
</dl> <h3>CPAN::Meta::Merge - Merging CPAN Meta fragments</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>new</dt> 
 
<dt>merge(@fragments)</dt> 

</dl> 
<dl> 
<dt>MERGE STRATEGIES</dt> 
<dd>identical, set_addition, uniq_map, improvise</dd> 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>CPAN::Meta::Prereqs - a set of distribution prerequisites by phase and type</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>new</dt> 
 
<dt>requirements_for</dt> 
 
<dt>phases</dt> 
 
<dt>types_in</dt> 
 
<dt>with_merged_prereqs</dt> 
 
<dt>merged_requirements</dt> 
 
<dt>as_string_hash</dt> 
 
<dt>is_finalized</dt> 
 
<dt>finalize</dt> 
 
<dt>clone</dt> 

</dl> 
<dl> 
<dt>BUGS</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>CPAN::Meta::Requirements - a set of version requirements for a CPAN dist</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>new</dt> 
 
<dt>add_minimum</dt> 
 
<dt>add_maximum</dt> 
 
<dt>add_exclusion</dt> 
 
<dt>exact_version</dt> 
 
<dt>version_range_for_module</dt> 
 
<dt>add_requirements</dt> 
 
<dt>accepts_module</dt> 
 
<dt>clear_requirement</dt> 
 
<dt>requirements_for_module</dt> 
 
<dt>structured_requirements_for_module</dt> 
 
<dt>required_modules</dt> 
 
<dt>clone</dt> 
 
<dt>is_simple</dt> 
 
<dt>is_finalized</dt> 
 
<dt>finalize</dt> 
 
<dt>as_string_hash</dt> 
 
<dt>add_string_requirement</dt> 
<dd>&gt;= 1.3, &lt;= 1.3, != 1.3, &gt; 1.3, &lt; 1.3, &gt;= 1.3, != 1.5, &lt;= 2.0</dd> 
<dt>from_string_hash</dt> 

</dl> 
<dl> 
<dt>SUPPORT</dt> 

</dl> <dl> 
<dt>Bugs / Feature Requests</dt> 
 
<dt>Source Code</dt> 

</dl> 
<dl> 
<dt>AUTHORS</dt> 
 
<dt>CONTRIBUTORS</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>CPAN::Meta::Requirements::Range - a set of version requirements for a CPAN dist</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>with_string_requirement</dt> 
<dd>&gt;= 1.3, &lt;= 1.3, != 1.3, &gt; 1.3, &lt; 1.3, &gt;= 1.3, != 1.5, &lt;= 2.0</dd> 
<dt>with_range</dt> 
 
<dt>with_exact_version</dt> 
 
<dt>with_minimum</dt> 
 
<dt>with_maximum</dt> 
 
<dt>with_exclusion</dt> 
 
<dt>as_struct</dt> 
 
<dt>as_string</dt> 
 
<dt>accepts</dt> 
 
<dt>is_simple</dt> 

</dl> 
<dl> 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>CPAN::Meta::Spec - specification for CPAN distribution metadata</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>TERMINOLOGY</dt> 
<dd>distribution, module, package, consumer, producer, must, should, may, etc</dd> 
<dt>DATA TYPES</dt> 

</dl> <dl> 
<dt>Boolean</dt> 
 
<dt>String</dt> 
 
<dt>List</dt> 
 
<dt>Map</dt> 
 
<dt>License String</dt> 
 
<dt>URL</dt> 
 
<dt>Version</dt> 
 
<dt>Version Range</dt> 

</dl> 
<dl> 
<dt>STRUCTURE</dt> 

</dl> <dl> 
<dt>REQUIRED FIELDS</dt> 
<dd>version, url, stable, testing, unstable</dd> 
<dt>OPTIONAL FIELDS</dt> 
<dd>file, directory, package, namespace, description, prereqs, file, version, homepage, license, bugtracker, repository</dd> 
<dt>DEPRECATED FIELDS</dt> 

</dl> 
<dl> 
<dt>VERSION NUMBERS</dt> 

</dl> <dl> 
<dt>Version Formats</dt> 
<dd>Decimal versions, Dotted-integer versions</dd> 
<dt>Version Ranges</dt> 

</dl> 
<dl> 
<dt>PREREQUISITES</dt> 

</dl> <dl> 
<dt>Prereq Spec</dt> 
<dd>configure, build, test, runtime, develop, requires, recommends, suggests, conflicts</dd> 
<dt>Merging and Resolving Prerequisites</dt> 

</dl> 
<dl> 
<dt>SERIALIZATION</dt> 
 
<dt>NOTES FOR IMPLEMENTORS</dt> 

</dl> <dl> 
<dt>Extracting Version Numbers from Perl Modules</dt> 
 
<dt>Comparing Version Numbers</dt> 
 
<dt>Prerequisites for dynamically configured distributions</dt> 
 
<dt>Indexing distributions a la PAUSE</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>HISTORY</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>CPAN::Meta::Validator - validate CPAN distribution metadata structures</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>new</dt> 
 
<dt>is_valid</dt> 
 
<dt>errors</dt> 
 
<dt>Check Methods</dt> 
 
<dt>Validator Methods</dt> 

</dl> 
<dl> 
<dt>BUGS</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>CPAN::Meta::YAML - Read and write a subset of YAML for CPAN Meta files</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>CONTRIBUTOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl>
<p>new( LOCAL_FILE_NAME )</p>
<p><b>continents()</b></p>
<p>countries( [CONTINENTS] )</p>
<p>mirrors( [COUNTRIES] )</p>
<p>get_mirrors_by_countries( [COUNTRIES] )</p>
<p>get_mirrors_by_continents( [CONTINENTS] )</p>
<p>get_countries_by_continents( [CONTINENTS] )</p>
<p>default_mirror</p>
<p>best_mirrors</p>
<p>get_n_random_mirrors_by_continents( N, [CONTINENTS] )</p>
<p>get_mirrors_timings( MIRROR_LIST, SEEN, CALLBACK, %ARGS );</p>
<p>find_best_continents( HASH_REF );</p>
<dl> 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>CPAN::Nox - Wrapper around CPAN.pm without using any XS module</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>LICENSE</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>CPAN::Plugin - Base class for CPAN shell extensions</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Alpha Status</dt> 
 
<dt>How Plugins work?</dt> 

</dl> 
<dl> 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>plugin_requires</dt> 
 
<dt>distribution_object</dt> 
 
<dt>distribution</dt> 
 
<dt>distribution_info</dt> 
 
<dt>build_dir</dt> 
 
<dt>is_xs</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>CPAN::Plugin::Specfile - Proof of concept implementation of a trivial CPAN::Plugin</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>OPTIONS</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>CPAN::Queue - internal queue support for CPAN.pm</h3>
<dl> 
<dt>LICENSE</dt> 

</dl> <h3>CPAN::Tarzip - internal handling of tar archives for CPAN.pm</h3>
<dl> 
<dt>LICENSE</dt> 

</dl> <h3>CPAN::Version - utility functions to compare CPAN versions</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>Carp - alternative warn and die for modules</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Forcing a Stack Trace</dt> 
 
<dt>Stack Trace formatting</dt> 

</dl> 
<dl> 
<dt>GLOBAL VARIABLES</dt> 

</dl> <dl> 
<dt>$Carp::MaxEvalLen</dt> 
 
<dt>$Carp::MaxArgLen</dt> 
 
<dt>$Carp::MaxArgNums</dt> 
 
<dt>$Carp::Verbose</dt> 
 
<dt>$Carp::RefArgFormatter</dt> 
 
<dt>@CARP_NOT</dt> 
 
<dt>%Carp::Internal</dt> 
 
<dt>%Carp::CarpInternal</dt> 
 
<dt>$Carp::CarpLevel</dt> 

</dl> 
<dl> 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>CONTRIBUTING</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>Class::Struct - declare struct-like datatypes as Perl classes</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>The struct() function</dt> 
 
<dt>Class Creation at Compile Time</dt> 
 
<dt>Element Types and Accessor Methods</dt> 
<dd>Scalar ('$' or '*$'), Array ('@' or '*@'), Hash ('%' or '*%'), Class ('Class_Name' or '*Class_Name')</dd> 
<dt>Initializing with &quot;new&quot;</dt> 

</dl> 
<dl> 
<dt>EXAMPLES</dt> 
<dd>Example 1, Example 2, Example 3</dd> 
<dt>Author and Modification History</dt> 

</dl> <h3>Compress::Raw::Bzip2 - Low-Level Interface to bzip2 compression library</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Compression</dt> 

</dl> <dl> 
<dt>($z, $status) = new Compress::Raw::Bzip2 $appendOutput, $blockSize100k, $workfactor;</dt> 
<dd><b>$appendOutput</b><b></b>, <b></b><b>$blockSize100k</b><b></b>, <b></b><b>$workfactor</b><b></b></dd> 
<dt>$status = $bz-&gt;bzdeflate($input, $output);</dt> 
 
<dt>$status = $bz-&gt;bzflush($output);</dt> 
 
<dt>$status = $bz-&gt;bzclose($output);</dt> 
 
<dt>Example</dt> 

</dl> 
<dl> 
<dt>Uncompression</dt> 

</dl> <dl> 
<dt>($z, $status) = new Compress::Raw::Bunzip2 $appendOutput, $consumeInput, $small, $verbosity, $limitOutput;</dt> 
<dd><b>$appendOutput</b><b></b>, <b></b><b>$consumeInput</b><b></b>, <b></b><b>$small</b><b></b>, <b></b><b>$limitOutput</b><b></b>, <b></b><b>$verbosity</b><b></b></dd> 
<dt>$status = $z-&gt;bzinflate($input, $output);</dt> 

</dl> 
<dl> 
<dt>Misc</dt> 

</dl> <dl> 
<dt>my $version = <b>Compress::Raw::Bzip2::bzlibversion()</b>;</dt> 

</dl> 
<dl> 
<dt>Constants</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>MODIFICATION HISTORY</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>Compress::Raw::Zlib - Low-Level Interface to zlib or zlib-ng compression library</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Compress::Raw::Zlib::Deflate</dt> 

</dl> <dl> 
<dt><b>($d, </b><b>$status</b><b>) = new Compress::Raw::Zlib::Deflate( [OPT] ) </b></dt> 
<dd><b>-Level</b>, <b>-Method</b>, <b>-WindowBits</b>, <b>-MemLevel</b>, <b>-Strategy</b>, <b>-Dictionary</b>, <b>-Bufsize</b>, <b>-AppendOutput</b>, <b>-CRC32</b>, <b>-ADLER32</b></dd> 
<dt><b>$status</b><b> = </b><b>$d</b><b>-&gt;deflate($input, </b><b>$output</b><b>)</b></dt> 
 
<dt><b>$status</b><b> = </b><b>$d</b><b>-&gt;flush($output [, </b><b>$flush_type</b><b>]) </b></dt> 
 
<dt><b>$status</b><b> = </b><b>$d</b><b>-&gt;deflateReset() </b></dt> 
 
<dt><b>$status</b><b> = </b><b>$d</b><b>-&gt;deflateParams([OPT])</b></dt> 
<dd><b>-Level</b>, <b>-Strategy</b>, <b>-BufSize</b></dd> 
<dt><b>$status</b><b> = </b><b>$d</b><b>-&gt;deflateTune($good_length, </b><b>$max_lazy</b><b>, </b><b>$nice_length</b><b>, </b><b>$max_chain</b><b>)</b></dt> 
 
<dt><b>$d</b><b>-&gt;dict_adler()</b></dt> 
 
<dt><b>$d</b><b>-&gt;crc32()</b></dt> 
 
<dt><b>$d</b><b>-&gt;adler32()</b></dt> 
 
<dt><b>$d</b><b>-&gt;msg()</b></dt> 
 
<dt><b>$d</b><b>-&gt;total_in()</b></dt> 
 
<dt><b>$d</b><b>-&gt;total_out()</b></dt> 
 
<dt><b>$d</b><b>-&gt;get_Strategy()</b></dt> 
 
<dt><b>$d</b><b>-&gt;get_Level()</b></dt> 
 
<dt><b>$d</b><b>-&gt;get_Bufsize()</b></dt> 
 
<dt>Example</dt> 

</dl> 
<dl> 
<dt>Compress::Raw::Zlib::Inflate</dt> 

</dl> <dl> 
<dt><b> ($i, </b><b>$status</b><b>) = new Compress::Raw::Zlib::Inflate( [OPT] ) </b></dt> 
<dd><b>-WindowBits</b>, <b>-Bufsize</b>, <b>-Dictionary</b>, <b>-AppendOutput</b>, <b>-CRC32</b>, <b>-ADLER32</b>, <b>-ConsumeInput</b>, <b>-LimitOutput</b></dd> 
<dt><b> </b><b>$status</b><b> = </b><b>$i</b><b>-&gt;inflate($input, </b><b>$output</b><b> [,$eof]) </b></dt> 
 
<dt><b>$status</b><b> = </b><b>$i</b><b>-&gt;inflateSync($input)</b></dt> 
 
<dt><b>$status</b><b> = </b><b>$i</b><b>-&gt;inflateReset() </b></dt> 
 
<dt><b>$i</b><b>-&gt;dict_adler()</b></dt> 
 
<dt><b>$i</b><b>-&gt;crc32()</b></dt> 
 
<dt><b>$i</b><b>-&gt;adler32()</b></dt> 
 
<dt><b>$i</b><b>-&gt;msg()</b></dt> 
 
<dt><b>$i</b><b>-&gt;total_in()</b></dt> 
 
<dt><b>$i</b><b>-&gt;total_out()</b></dt> 
 
<dt><b>$d</b><b>-&gt;get_Bufsize()</b></dt> 
 
<dt>Examples</dt> 

</dl> 
<dl> 
<dt>CHECKSUM FUNCTIONS</dt> 
 
<dt>Misc</dt> 

</dl> <dl> 
<dt>my $version = <b>Compress::Raw::Zlib::zlib_version()</b>;</dt> 
 
<dt>my $version = <b>Compress::Raw::Zlib::zlibng_version()</b>;</dt> 
 
<dt>my $flags = <b>Compress::Raw::Zlib::zlibCompileFlags()</b>;</dt> 
 
<dt><b>is_zlib_native()</b>; =head2 <b>is_zlibng_native()</b>; =head2 <b>is_zlibng_compat()</b>; =head2 <b>is_zlibng()</b>;</dt> 

</dl> 
<dl> 
<dt>The LimitOutput option.</dt> 
 
<dt>ACCESSING ZIP FILES</dt> 
 
<dt>FAQ</dt> 

</dl> <dl> 
<dt>Compatibility with Unix compress/uncompress.</dt> 
 
<dt>Accessing .tar.Z files</dt> 
 
<dt>Zlib Library Version Support</dt> 

</dl> 
<dl> 
<dt>CONSTANTS</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>MODIFICATION HISTORY</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>Compress::Zlib - Interface to zlib compression library</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Notes for users of Compress::Zlib version 1</dt> 

</dl> 
<dl> 
<dt>GZIP INTERFACE</dt> 
<dd><b>$gz</b><b> = gzopen($filename, </b><b>$mode</b><b>)</b>, <b></b><b>$gz</b><b> = gzopen($filehandle, </b><b>$mode</b><b>)</b>, <b></b><b>$bytesread</b><b> = </b><b>$gz</b><b>-&gt;gzread($buffer [, </b><b>$size</b><b>]) ;</b>, <b></b><b>$bytesread</b><b> =</b> <b></b><b>$gz</b><b>-&gt;gzreadline($line) ;</b>, <b></b><b>$byteswritten</b><b> = </b><b>$gz</b><b>-&gt;gzwrite($buffer)</b> <b>;</b>, <b></b><b>$status</b><b> = </b><b>$gz</b><b>-&gt;gzflush($flush_type) ;</b>, <b></b><b>$offset</b><b> =</b> <b></b><b>$gz</b><b>-&gt;gztell() ;</b>, <b></b><b>$status</b><b> = </b><b>$gz</b><b>-&gt;gzseek($offset, </b><b>$whence</b><b>) ;</b>, <b></b><b>$gz</b><b>-&gt;gzclose</b>, <b></b><b>$gz</b><b>-&gt;gzsetparams($level, </b><b>$strategy</b><b></b>, <b></b><b>$level</b><b></b>, <b></b><b>$strategy</b><b></b>, <b></b><b>$gz</b><b>-&gt;gzerror</b>, <b></b><b>$gzerrno</b><b></b></dd>
</dl> <dl> 
<dt>Examples</dt> 
 
<dt>Compress::Zlib::memGzip</dt> 
 
<dt>Compress::Zlib::memGunzip</dt> 

</dl> 
<dl> 
<dt>COMPRESS/UNCOMPRESS</dt> 
<dd><b>$dest</b><b> = compress($source [, </b><b>$level</b><b>] ) ;</b>, <b></b><b>$dest</b><b> = uncompress($source)</b> <b>;</b></dd> 
<dt>Deflate Interface</dt> 

</dl> <dl> 
<dt><b>($d, </b><b>$status</b><b>) = deflateInit( [OPT] )</b></dt> 
<dd><b>-Level</b>, <b>-Method</b>, <b>-WindowBits</b>, <b>-MemLevel</b>, <b>-Strategy</b>, <b>-Dictionary</b>, <b>-Bufsize</b></dd> 
<dt><b>($out, </b><b>$status</b><b>) = </b><b>$d</b><b>-&gt;deflate($buffer)</b></dt> 
 
<dt><b>($out, </b><b>$status</b><b>) = </b><b>$d</b><b>-&gt;flush()</b> =head2 <b>($out, </b><b>$status</b><b>) = </b><b>$d</b><b>-&gt;flush($flush_type)</b></dt> 
 
<dt><b>$status</b><b> = </b><b>$d</b><b>-&gt;deflateParams([OPT])</b></dt> 
<dd><b>-Level</b>, <b>-Strategy</b></dd> 
<dt><b>$d</b><b>-&gt;dict_adler()</b></dt> 
 
<dt><b>$d</b><b>-&gt;msg()</b></dt> 
 
<dt><b>$d</b><b>-&gt;total_in()</b></dt> 
 
<dt><b>$d</b><b>-&gt;total_out()</b></dt> 
 
<dt>Example</dt> 

</dl> 
<dl> 
<dt>Inflate Interface</dt> 

</dl> <dl> 
<dt><b>($i, </b><b>$status</b><b>) = inflateInit()</b></dt> 
<dd><b>-WindowBits</b>, <b>-Bufsize</b>, <b>-Dictionary</b></dd> 
<dt><b>($out, </b><b>$status</b><b>) = </b><b>$i</b><b>-&gt;inflate($buffer)</b></dt> 
 
<dt><b>$status</b><b> = </b><b>$i</b><b>-&gt;inflateSync($buffer)</b></dt> 
 
<dt><b>$i</b><b>-&gt;dict_adler()</b></dt> 
 
<dt><b>$i</b><b>-&gt;msg()</b></dt> 
 
<dt><b>$i</b><b>-&gt;total_in()</b></dt> 
 
<dt><b>$i</b><b>-&gt;total_out()</b></dt> 
 
<dt>Example</dt> 

</dl> 
<dl> 
<dt>CHECKSUM FUNCTIONS</dt> 
 
<dt>Misc</dt> 

</dl> <dl> 
<dt>my $version = <b>Compress::Zlib::zlib_version()</b>;</dt> 

</dl> 
<dl> 
<dt>CONSTANTS</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>MODIFICATION HISTORY</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>Config, =for comment Generated by configpm. Any changes made here will be lost!</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd><b>myconfig()</b>, <b>config_sh()</b>, config_re($regex), config_vars(@names), <b>bincompat_options()</b>, <b>non_bincompat_options()</b>, <b>compile_date()</b>, <b>local_patches()</b>, <b>header_files()</b></dd> 
<dt>EXAMPLE</dt> 
 
<dt>WARNING</dt> 
 
<dt>GLOSSARY</dt> 
 
<dt>P</dt> 
<dd>&quot;PERL_API_REVISION&quot;, &quot;PERL_API_SUBVERSION&quot;, &quot;PERL_API_VERSION&quot;, &quot;PERL_CONFIG_SH&quot;, &quot;PERL_PATCHLEVEL&quot;, &quot;PERL_REVISION&quot;, &quot;PERL_SUBVERSION&quot;, &quot;PERL_VERSION&quot;</dd> 
<dt>_</dt> 
<dd>&quot;_a&quot;, &quot;_exe&quot;, &quot;_o&quot;</dd> 
<dt>a</dt> 
<dd>&quot;afs&quot;, &quot;afsroot&quot;, &quot;alignbytes&quot;, &quot;aphostname&quot;, &quot;api_revision&quot;, &quot;api_subversion&quot;, &quot;api_version&quot;, &quot;api_versionstring&quot;, &quot;ar&quot;, &quot;archlib&quot;, &quot;archlibexp&quot;, &quot;archname&quot;, &quot;archname64&quot;, &quot;archobjs&quot;, &quot;asctime_r_proto&quot;, &quot;awk&quot;</dd> 
<dt>b</dt> 
<dd>&quot;baserev&quot;, &quot;bash&quot;, &quot;bin&quot;, &quot;bin_ELF&quot;, &quot;binexp&quot;, &quot;bison&quot;, &quot;byacc&quot;, &quot;byteorder&quot;</dd> 
<dt>c</dt> 
<dd>&quot;c&quot;, &quot;castflags&quot;, &quot;cat&quot;, &quot;cc&quot;, &quot;cccdlflags&quot;, &quot;ccdlflags&quot;, &quot;ccflags&quot;, &quot;ccflags_uselargefiles&quot;, &quot;ccname&quot;, &quot;ccsymbols&quot;, &quot;ccversion&quot;, &quot;cf_by&quot;, &quot;cf_email&quot;, &quot;cf_time&quot;, &quot;charbits&quot;, &quot;charsize&quot;, &quot;chgrp&quot;, &quot;chmod&quot;, &quot;chown&quot;, &quot;clocktype&quot;, &quot;comm&quot;, &quot;compiler_warning&quot;, &quot;compress&quot;, &quot;config_arg0&quot;, &quot;config_argc&quot;, &quot;config_args&quot;, &quot;contains&quot;, &quot;cp&quot;, &quot;cpio&quot;, &quot;cpp&quot;, &quot;cpp_stuff&quot;, &quot;cppccsymbols&quot;, &quot;cppflags&quot;, &quot;cpplast&quot;, &quot;cppminus&quot;, &quot;cpprun&quot;, &quot;cppstdin&quot;, &quot;cppsymbols&quot;, &quot;crypt_r_proto&quot;, &quot;cryptlib&quot;, &quot;csh&quot;, &quot;ctermid_r_proto&quot;, &quot;ctime_r_proto&quot;</dd> 
<dt>d</dt> 
<dd>&quot;d_Gconvert&quot;, &quot;d_PRIEUldbl&quot;, &quot;d_PRIFUldbl&quot;, &quot;d_PRIGUldbl&quot;, &quot;d_PRIXU64&quot;, &quot;d_PRId64&quot;, &quot;d_PRIeldbl&quot;, &quot;d_PRIfldbl&quot;, &quot;d_PRIgldbl&quot;, &quot;d_PRIi64&quot;, &quot;d_PRIo64&quot;, &quot;d_PRIu64&quot;, &quot;d_PRIx64&quot;, &quot;d_SCNfldbl&quot;, &quot;d__fwalk&quot;, &quot;d_accept4&quot;, &quot;d_access&quot;, &quot;d_accessx&quot;, &quot;d_acosh&quot;, &quot;d_aintl&quot;, &quot;d_alarm&quot;, &quot;d_archlib&quot;, &quot;d_asctime64&quot;, &quot;d_asctime_r&quot;, &quot;d_asinh&quot;, &quot;d_atanh&quot;, &quot;d_atolf&quot;, &quot;d_atoll&quot;, &quot;d_attribute_always_inline&quot;, &quot;d_attribute_deprecated&quot;, &quot;d_attribute_format&quot;, &quot;d_attribute_malloc&quot;, &quot;d_attribute_nonnull&quot;, &quot;d_attribute_noreturn&quot;, &quot;d_attribute_pure&quot;, &quot;d_attribute_unused&quot;, &quot;d_attribute_visibility&quot;, &quot;d_attribute_warn_unused_result&quot;, &quot;d_backtrace&quot;, &quot;d_bsd&quot;, &quot;d_bsdgetpgrp&quot;, &quot;d_bsdsetpgrp&quot;, &quot;d_builtin_add_overflow&quot;, &quot;d_builtin_choose_expr&quot;, &quot;d_builtin_expect&quot;, &quot;d_builtin_mul_overflow&quot;, &quot;d_builtin_sub_overflow&quot;, &quot;d_c99_variadic_macros&quot;, &quot;d_casti32&quot;, &quot;d_castneg&quot;, &quot;d_cbrt&quot;, &quot;d_chown&quot;, &quot;d_chroot&quot;, &quot;d_chsize&quot;, &quot;d_class&quot;, &quot;d_clearenv&quot;, &quot;d_closedir&quot;, &quot;d_cmsghdr_s&quot;, &quot;d_copysign&quot;, &quot;d_copysignl&quot;, &quot;d_cplusplus&quot;, &quot;d_crypt&quot;, &quot;d_crypt_r&quot;, &quot;d_csh&quot;, &quot;d_ctermid&quot;, &quot;d_ctermid_r&quot;, &quot;d_ctime64&quot;, &quot;d_ctime_r&quot;, &quot;d_cuserid&quot;, &quot;d_dbminitproto&quot;, &quot;d_difftime&quot;, &quot;d_difftime64&quot;, &quot;d_dir_dd_fd&quot;, &quot;d_dirfd&quot;, &quot;d_dirnamlen&quot;, &quot;d_dladdr&quot;, &quot;d_dlerror&quot;, &quot;d_dlopen&quot;, &quot;d_dlsymun&quot;, &quot;d_dosuid&quot;, &quot;d_double_has_inf&quot;, &quot;d_double_has_nan&quot;, &quot;d_double_has_negative_zero&quot;, &quot;d_double_has_subnormals&quot;, &quot;d_double_style_cray&quot;, &quot;d_double_style_ibm&quot;, &quot;d_double_style_ieee&quot;, &quot;d_double_style_vax&quot;, &quot;d_drand48_r&quot;, &quot;d_drand48proto&quot;, &quot;d_dup2&quot;, &quot;d_dup3&quot;, &quot;d_duplocale&quot;, &quot;d_eaccess&quot;, &quot;d_endgrent&quot;, &quot;d_endgrent_r&quot;, &quot;d_endhent&quot;, &quot;d_endhostent_r&quot;, &quot;d_endnent&quot;, &quot;d_endnetent_r&quot;, &quot;d_endpent&quot;, &quot;d_endprotoent_r&quot;, &quot;d_endpwent&quot;, &quot;d_endpwent_r&quot;, &quot;d_endsent&quot;, &quot;d_endservent_r&quot;, &quot;d_eofnblk&quot;, &quot;d_erf&quot;, &quot;d_erfc&quot;, &quot;d_eunice&quot;, &quot;d_exp2&quot;, &quot;d_expm1&quot;, &quot;d_faststdio&quot;, &quot;d_fchdir&quot;, &quot;d_fchmod&quot;, &quot;d_fchmodat&quot;, &quot;d_fchown&quot;, &quot;d_fcntl&quot;, &quot;d_fcntl_can_lock&quot;, &quot;d_fd_macros&quot;, &quot;d_fd_set&quot;, &quot;d_fdclose&quot;, &quot;d_fdim&quot;, &quot;d_fdopendir&quot;, &quot;d_fds_bits&quot;, &quot;d_fegetround&quot;, &quot;d_ffs&quot;, &quot;d_ffsl&quot;, &quot;d_fgetpos&quot;, &quot;d_finite&quot;, &quot;d_finitel&quot;, &quot;d_flexfnam&quot;, &quot;d_flock&quot;, &quot;d_flockproto&quot;, &quot;d_fma&quot;, &quot;d_fmax&quot;, &quot;d_fmin&quot;, &quot;d_fork&quot;, &quot;d_fp_class&quot;, &quot;d_fp_classify&quot;, &quot;d_fp_classl&quot;, &quot;d_fpathconf&quot;, &quot;d_fpclass&quot;, &quot;d_fpclassify&quot;, &quot;d_fpclassl&quot;, &quot;d_fpgetround&quot;, &quot;d_fpos64_t&quot;, &quot;d_freelocale&quot;, &quot;d_frexpl&quot;, &quot;d_fs_data_s&quot;, &quot;d_fseeko&quot;, &quot;d_fsetpos&quot;, &quot;d_fstatfs&quot;, &quot;d_fstatvfs&quot;, &quot;d_fsync&quot;, &quot;d_ftello&quot;, &quot;d_ftime&quot;, &quot;d_futimes&quot;, &quot;d_gai_strerror&quot;, &quot;d_gdbm_ndbm_h_uses_prototypes&quot;, &quot;d_gdbmndbm_h_uses_prototypes&quot;, &quot;d_getaddrinfo&quot;, &quot;d_getcwd&quot;, &quot;d_getenv_preserves_other_thread&quot;, &quot;d_getespwnam&quot;, &quot;d_getfsstat&quot;, &quot;d_getgrent&quot;, &quot;d_getgrent_r&quot;, &quot;d_getgrgid_r&quot;, &quot;d_getgrnam_r&quot;, &quot;d_getgrps&quot;, &quot;d_gethbyaddr&quot;, &quot;d_gethbyname&quot;, &quot;d_gethent&quot;, &quot;d_gethname&quot;, &quot;d_gethostbyaddr_r&quot;, &quot;d_gethostbyname_r&quot;, &quot;d_gethostent_r&quot;, &quot;d_gethostprotos&quot;, &quot;d_getitimer&quot;, &quot;d_getlogin&quot;, &quot;d_getlogin_r&quot;, &quot;d_getmnt&quot;, &quot;d_getmntent&quot;, &quot;d_getnameinfo&quot;, &quot;d_getnbyaddr&quot;, &quot;d_getnbyname&quot;, &quot;d_getnent&quot;, &quot;d_getnetbyaddr_r&quot;, &quot;d_getnetbyname_r&quot;, &quot;d_getnetent_r&quot;, &quot;d_getnetprotos&quot;, &quot;d_getpagsz&quot;, &quot;d_getpbyname&quot;, &quot;d_getpbynumber&quot;, &quot;d_getpent&quot;, &quot;d_getpgid&quot;, &quot;d_getpgrp&quot;, &quot;d_getpgrp2&quot;, &quot;d_getppid&quot;, &quot;d_getprior&quot;, &quot;d_getprotobyname_r&quot;, &quot;d_getprotobynumber_r&quot;, &quot;d_getprotoent_r&quot;, &quot;d_getprotoprotos&quot;, &quot;d_getprpwnam&quot;, &quot;d_getpwent&quot;, &quot;d_getpwent_r&quot;, &quot;d_getpwnam_r&quot;, &quot;d_getpwuid_r&quot;, &quot;d_getsbyname&quot;, &quot;d_getsbyport&quot;, &quot;d_getsent&quot;, &quot;d_getservbyname_r&quot;, &quot;d_getservbyport_r&quot;, &quot;d_getservent_r&quot;, &quot;d_getservprotos&quot;, &quot;d_getspnam&quot;, &quot;d_getspnam_r&quot;, &quot;d_gettimeod&quot;, &quot;d_gmtime64&quot;, &quot;d_gmtime_r&quot;, &quot;d_gnulibc&quot;, &quot;d_grpasswd&quot;, &quot;d_has_C_UTF8&quot;, &quot;d_hasmntopt&quot;, &quot;d_htonl&quot;, &quot;d_hypot&quot;, &quot;d_ilogb&quot;, &quot;d_ilogbl&quot;, &quot;d_inc_version_list&quot;, &quot;d_inetaton&quot;, &quot;d_inetntop&quot;, &quot;d_inetpton&quot;, &quot;d_int64_t&quot;, &quot;d_ip_mreq&quot;, &quot;d_ip_mreq_source&quot;, &quot;d_ipv6_mreq&quot;, &quot;d_ipv6_mreq_source&quot;, &quot;d_isascii&quot;, &quot;d_isblank&quot;, &quot;d_isfinite&quot;, &quot;d_isfinitel&quot;, &quot;d_isinf&quot;, &quot;d_isinfl&quot;, &quot;d_isless&quot;, &quot;d_isnan&quot;, &quot;d_isnanl&quot;, &quot;d_isnormal&quot;, &quot;d_j0&quot;, &quot;d_j0l&quot;, &quot;d_killpg&quot;, &quot;d_lc_monetary_2008&quot;, &quot;d_lchown&quot;, &quot;d_ldbl_dig&quot;, &quot;d_ldexpl&quot;, &quot;d_lgamma&quot;, &quot;d_lgamma_r&quot;, &quot;d_libm_lib_version&quot;, &quot;d_libname_unique&quot;, &quot;d_link&quot;, &quot;d_linkat&quot;, &quot;d_llrint&quot;, &quot;d_llrintl&quot;, &quot;d_llround&quot;, &quot;d_llroundl&quot;, &quot;d_localeconv_l&quot;, &quot;d_localtime64&quot;, &quot;d_localtime_r&quot;, &quot;d_localtime_r_needs_tzset&quot;, &quot;d_locconv&quot;, &quot;d_lockf&quot;, &quot;d_log1p&quot;, &quot;d_log2&quot;, &quot;d_logb&quot;, &quot;d_long_double_style_ieee&quot;, &quot;d_long_double_style_ieee_doubledouble&quot;, &quot;d_long_double_style_ieee_extended&quot;, &quot;d_long_double_style_ieee_std&quot;, &quot;d_long_double_style_vax&quot;, &quot;d_longdbl&quot;, &quot;d_longlong&quot;, &quot;d_lrint&quot;, &quot;d_lrintl&quot;, &quot;d_lround&quot;, &quot;d_lroundl&quot;, &quot;d_lseekproto&quot;, &quot;d_lstat&quot;, &quot;d_madvise&quot;, &quot;d_malloc_good_size&quot;, &quot;d_malloc_size&quot;, &quot;d_malloc_usable_size&quot;, &quot;d_mblen&quot;, &quot;d_mbrlen&quot;, &quot;d_mbrtowc&quot;, &quot;d_mbstowcs&quot;, &quot;d_mbtowc&quot;, &quot;d_memmem&quot;, &quot;d_memrchr&quot;, &quot;d_mkdir&quot;, &quot;d_mkdtemp&quot;, &quot;d_mkfifo&quot;, &quot;d_mkostemp&quot;, &quot;d_mkstemp&quot;, &quot;d_mkstemps&quot;, &quot;d_mktime&quot;, &quot;d_mktime64&quot;, &quot;d_mmap&quot;, &quot;d_modfl&quot;, &quot;d_modflproto&quot;, &quot;d_mprotect&quot;, &quot;d_msg&quot;, &quot;d_msg_ctrunc&quot;, &quot;d_msg_dontroute&quot;, &quot;d_msg_oob&quot;, &quot;d_msg_peek&quot;, &quot;d_msg_proxy&quot;, &quot;d_msgctl&quot;, &quot;d_msgget&quot;, &quot;d_msghdr_s&quot;, &quot;d_msgrcv&quot;, &quot;d_msgsnd&quot;, &quot;d_msync&quot;, &quot;d_munmap&quot;, &quot;d_mymalloc&quot;, &quot;d_nan&quot;, &quot;d_nanosleep&quot;, &quot;d_ndbm&quot;, &quot;d_ndbm_h_uses_prototypes&quot;, &quot;d_nearbyint&quot;, &quot;d_newlocale&quot;, &quot;d_nextafter&quot;, &quot;d_nexttoward&quot;, &quot;d_nice&quot;, &quot;d_nl_langinfo&quot;, &quot;d_nl_langinfo_l&quot;, &quot;d_non_int_bitfields&quot;, &quot;d_nv_preserves_uv&quot;, &quot;d_nv_zero_is_allbits_zero&quot;, &quot;d_off64_t&quot;, &quot;d_old_pthread_create_joinable&quot;, &quot;d_oldpthreads&quot;, &quot;d_oldsock&quot;, &quot;d_open3&quot;, &quot;d_openat&quot;, &quot;d_pathconf&quot;, &quot;d_pause&quot;, &quot;d_perl_lc_all_category_positions_init&quot;, &quot;d_perl_lc_all_separator&quot;, &quot;d_perl_lc_all_uses_name_value_pairs&quot;, &quot;d_perl_otherlibdirs&quot;, &quot;d_phostname&quot;, &quot;d_pipe&quot;, &quot;d_pipe2&quot;, &quot;d_poll&quot;, &quot;d_portable&quot;, &quot;d_prctl&quot;, &quot;d_prctl_set_name&quot;, &quot;d_printf_format_null&quot;, &quot;d_procselfexe&quot;, &quot;d_pseudofork&quot;, &quot;d_pthread_atfork&quot;, &quot;d_pthread_attr_setscope&quot;, &quot;d_pthread_yield&quot;, &quot;d_ptrdiff_t&quot;, &quot;d_pwage&quot;, &quot;d_pwchange&quot;, &quot;d_pwclass&quot;, &quot;d_pwcomment&quot;, &quot;d_pwexpire&quot;, &quot;d_pwgecos&quot;, &quot;d_pwpasswd&quot;, &quot;d_pwquota&quot;, &quot;d_qgcvt&quot;, &quot;d_quad&quot;, &quot;d_querylocale&quot;, &quot;d_random_r&quot;, &quot;d_re_comp&quot;, &quot;d_readdir&quot;, &quot;d_readdir64_r&quot;, &quot;d_readdir_r&quot;, &quot;d_readlink&quot;, &quot;d_readv&quot;, &quot;d_recvmsg&quot;, &quot;d_regcmp&quot;, &quot;d_regcomp&quot;, &quot;d_remainder&quot;, &quot;d_remquo&quot;, &quot;d_rename&quot;, &quot;d_renameat&quot;, &quot;d_rewinddir&quot;, &quot;d_rint&quot;, &quot;d_rmdir&quot;, &quot;d_round&quot;, &quot;d_sbrkproto&quot;, &quot;d_scalbn&quot;, &quot;d_scalbnl&quot;, &quot;d_sched_yield&quot;, &quot;d_scm_rights&quot;, &quot;d_seekdir&quot;, &quot;d_select&quot;, &quot;d_sem&quot;, &quot;d_semctl&quot;, &quot;d_semctl_semid_ds&quot;, &quot;d_semctl_semun&quot;, &quot;d_semget&quot;, &quot;d_semop&quot;, &quot;d_sendmsg&quot;, &quot;d_setegid&quot;, &quot;d_setenv&quot;, &quot;d_seteuid&quot;, &quot;d_setgrent&quot;, &quot;d_setgrent_r&quot;, &quot;d_setgrps&quot;, &quot;d_sethent&quot;, &quot;d_sethostent_r&quot;, &quot;d_setitimer&quot;, &quot;d_setlinebuf&quot;, &quot;d_setlocale&quot;, &quot;d_setlocale_accepts_any_locale_name&quot;, &quot;d_setlocale_r&quot;, &quot;d_setnent&quot;, &quot;d_setnetent_r&quot;, &quot;d_setpent&quot;, &quot;d_setpgid&quot;, &quot;d_setpgrp&quot;, &quot;d_setpgrp2&quot;, &quot;d_setprior&quot;, &quot;d_setproctitle&quot;, &quot;d_setprotoent_r&quot;, &quot;d_setpwent&quot;, &quot;d_setpwent_r&quot;, &quot;d_setregid&quot;, &quot;d_setresgid&quot;, &quot;d_setresuid&quot;, &quot;d_setreuid&quot;, &quot;d_setrgid&quot;, &quot;d_setruid&quot;, &quot;d_setsent&quot;, &quot;d_setservent_r&quot;, &quot;d_setsid&quot;, &quot;d_setvbuf&quot;, &quot;d_shm&quot;, &quot;d_shmat&quot;, &quot;d_shmatprototype&quot;, &quot;d_shmctl&quot;, &quot;d_shmdt&quot;, &quot;d_shmget&quot;, &quot;d_sigaction&quot;, &quot;d_siginfo_si_addr&quot;, &quot;d_siginfo_si_band&quot;, &quot;d_siginfo_si_errno&quot;, &quot;d_siginfo_si_fd&quot;, &quot;d_siginfo_si_pid&quot;, &quot;d_siginfo_si_status&quot;, &quot;d_siginfo_si_uid&quot;, &quot;d_siginfo_si_value&quot;, &quot;d_signbit&quot;, &quot;d_sigprocmask&quot;, &quot;d_sigsetjmp&quot;, &quot;d_sin6_scope_id&quot;, &quot;d_sitearch&quot;, &quot;d_snprintf&quot;, &quot;d_sockaddr_in6&quot;, &quot;d_sockaddr_sa_len&quot;, &quot;d_sockaddr_storage&quot;, &quot;d_sockatmark&quot;, &quot;d_sockatmarkproto&quot;, &quot;d_socket&quot;, &quot;d_socklen_t&quot;, &quot;d_sockpair&quot;, &quot;d_socks5_init&quot;, &quot;d_sqrtl&quot;, &quot;d_srand48_r&quot;, &quot;d_srandom_r&quot;, &quot;d_sresgproto&quot;, &quot;d_sresuproto&quot;, &quot;d_stat&quot;, &quot;d_statblks&quot;, &quot;d_statfs_f_flags&quot;, &quot;d_statfs_s&quot;, &quot;d_static_inline&quot;, &quot;d_statvfs&quot;, &quot;d_stdio_cnt_lval&quot;, &quot;d_stdio_ptr_lval&quot;, &quot;d_stdio_ptr_lval_nochange_cnt&quot;, &quot;d_stdio_ptr_lval_sets_cnt&quot;, &quot;d_stdio_stream_array&quot;, &quot;d_stdiobase&quot;, &quot;d_stdstdio&quot;, &quot;d_strcoll&quot;, &quot;d_strerror_l&quot;, &quot;d_strerror_r&quot;, &quot;d_strftime&quot;, &quot;d_strlcat&quot;, &quot;d_strlcpy&quot;, &quot;d_strnlen&quot;, &quot;d_strtod&quot;, &quot;d_strtod_l&quot;, &quot;d_strtol&quot;, &quot;d_strtold&quot;, &quot;d_strtold_l&quot;, &quot;d_strtoll&quot;, &quot;d_strtoq&quot;, &quot;d_strtoul&quot;, &quot;d_strtoull&quot;, &quot;d_strtouq&quot;, &quot;d_strxfrm&quot;, &quot;d_strxfrm_l&quot;, &quot;d_suidsafe&quot;, &quot;d_symlink&quot;, &quot;d_syscall&quot;, &quot;d_syscallproto&quot;, &quot;d_sysconf&quot;, &quot;d_sysernlst&quot;, &quot;d_syserrlst&quot;, &quot;d_system&quot;, &quot;d_tcgetpgrp&quot;, &quot;d_tcsetpgrp&quot;, &quot;d_telldir&quot;, &quot;d_telldirproto&quot;, &quot;d_tgamma&quot;, &quot;d_thread_local&quot;, &quot;d_time&quot;, &quot;d_timegm&quot;, &quot;d_times&quot;, &quot;d_tm_tm_gmtoff&quot;, &quot;d_tm_tm_zone&quot;, &quot;d_tmpnam_r&quot;, &quot;d_towlower&quot;, &quot;d_towupper&quot;, &quot;d_trunc&quot;, &quot;d_truncate&quot;, &quot;d_truncl&quot;, &quot;d_ttyname_r&quot;, &quot;d_tzname&quot;, &quot;d_u32align&quot;, &quot;d_ualarm&quot;, &quot;d_umask&quot;, &quot;d_uname&quot;, &quot;d_union_semun&quot;, &quot;d_unlinkat&quot;, &quot;d_unordered&quot;, &quot;d_unsetenv&quot;, &quot;d_uselocale&quot;, &quot;d_usleep&quot;, &quot;d_usleepproto&quot;, &quot;d_ustat&quot;, &quot;d_vendorarch&quot;, &quot;d_vendorbin&quot;, &quot;d_vendorlib&quot;, &quot;d_vendorscript&quot;, &quot;d_vfork&quot;, &quot;d_void_closedir&quot;, &quot;d_voidsig&quot;, &quot;d_voidtty&quot;, &quot;d_vsnprintf&quot;, &quot;d_wait4&quot;, &quot;d_waitpid&quot;, &quot;d_wcrtomb&quot;, &quot;d_wcscmp&quot;, &quot;d_wcstombs&quot;, &quot;d_wcsxfrm&quot;, &quot;d_wctomb&quot;, &quot;d_writev&quot;, &quot;d_xenix&quot;, &quot;date&quot;, &quot;db_hashtype&quot;, &quot;db_prefixtype&quot;, &quot;db_version_major&quot;, &quot;db_version_minor&quot;, &quot;db_version_patch&quot;, &quot;default_inc_excludes_dot&quot;, &quot;direntrytype&quot;, &quot;dlext&quot;, &quot;dlsrc&quot;, &quot;doubleinfbytes&quot;, &quot;doublekind&quot;, &quot;doublemantbits&quot;, &quot;doublenanbytes&quot;, &quot;doublesize&quot;, &quot;drand01&quot;, &quot;drand48_r_proto&quot;, &quot;dtrace&quot;, &quot;dtraceobject&quot;, &quot;dtracexnolibs&quot;, &quot;dynamic_ext&quot;</dd> 
<dt>e</dt> 
<dd>&quot;eagain&quot;, &quot;ebcdic&quot;, &quot;echo&quot;, &quot;egrep&quot;, &quot;emacs&quot;, &quot;endgrent_r_proto&quot;, &quot;endhostent_r_proto&quot;, &quot;endnetent_r_proto&quot;, &quot;endprotoent_r_proto&quot;, &quot;endpwent_r_proto&quot;, &quot;endservent_r_proto&quot;, &quot;eunicefix&quot;, &quot;exe_ext&quot;, &quot;expr&quot;, &quot;extensions&quot;, &quot;extern_C&quot;, &quot;extras&quot;</dd> 
<dt>f</dt> 
<dd>&quot;fflushNULL&quot;, &quot;fflushall&quot;, &quot;find&quot;, &quot;firstmakefile&quot;, &quot;flex&quot;, &quot;fpossize&quot;, &quot;fpostype&quot;, &quot;freetype&quot;, &quot;from&quot;, &quot;full_ar&quot;, &quot;full_csh&quot;, &quot;full_sed&quot;</dd> 
<dt>g</dt> 
<dd>&quot;gccansipedantic&quot;, &quot;gccosandvers&quot;, &quot;gccversion&quot;, &quot;getgrent_r_proto&quot;, &quot;getgrgid_r_proto&quot;, &quot;getgrnam_r_proto&quot;, &quot;gethostbyaddr_r_proto&quot;, &quot;gethostbyname_r_proto&quot;, &quot;gethostent_r_proto&quot;, &quot;getlogin_r_proto&quot;, &quot;getnetbyaddr_r_proto&quot;, &quot;getnetbyname_r_proto&quot;, &quot;getnetent_r_proto&quot;, &quot;getprotobyname_r_proto&quot;, &quot;getprotobynumber_r_proto&quot;, &quot;getprotoent_r_proto&quot;, &quot;getpwent_r_proto&quot;, &quot;getpwnam_r_proto&quot;, &quot;getpwuid_r_proto&quot;, &quot;getservbyname_r_proto&quot;, &quot;getservbyport_r_proto&quot;, &quot;getservent_r_proto&quot;, &quot;getspnam_r_proto&quot;, &quot;gidformat&quot;, &quot;gidsign&quot;, &quot;gidsize&quot;, &quot;gidtype&quot;, &quot;glibpth&quot;, &quot;gmake&quot;, &quot;gmtime_r_proto&quot;, &quot;gnulibc_version&quot;, &quot;grep&quot;, &quot;groupcat&quot;, &quot;groupstype&quot;, &quot;gzip&quot;</dd> 
<dt>h</dt> 
<dd>&quot;h_fcntl&quot;, &quot;h_sysfile&quot;, &quot;hint&quot;, &quot;hostcat&quot;, &quot;hostgenerate&quot;, &quot;hostosname&quot;, &quot;hostperl&quot;, &quot;html1dir&quot;, &quot;html1direxp&quot;, &quot;html3dir&quot;, &quot;html3direxp&quot;</dd> 
<dt>i</dt> 
<dd>&quot;i16size&quot;, &quot;i16type&quot;, &quot;i32dformat&quot;, &quot;i32size&quot;, &quot;i32type&quot;, &quot;i64size&quot;, &quot;i64type&quot;, &quot;i8size&quot;, &quot;i8type&quot;, &quot;i_arpainet&quot;, &quot;i_bfd&quot;, &quot;i_bsdioctl&quot;, &quot;i_crypt&quot;, &quot;i_db&quot;, &quot;i_dbm&quot;, &quot;i_dirent&quot;, &quot;i_dlfcn&quot;, &quot;i_execinfo&quot;, &quot;i_fcntl&quot;, &quot;i_fenv&quot;, &quot;i_fp&quot;, &quot;i_fp_class&quot;, &quot;i_gdbm&quot;, &quot;i_gdbm_ndbm&quot;, &quot;i_gdbmndbm&quot;, &quot;i_grp&quot;, &quot;i_ieeefp&quot;, &quot;i_inttypes&quot;, &quot;i_langinfo&quot;, &quot;i_libutil&quot;, &quot;i_locale&quot;, &quot;i_machcthr&quot;, &quot;i_malloc&quot;, &quot;i_mallocmalloc&quot;, &quot;i_mntent&quot;, &quot;i_ndbm&quot;, &quot;i_netdb&quot;, &quot;i_neterrno&quot;, &quot;i_netinettcp&quot;, &quot;i_niin&quot;, &quot;i_poll&quot;, &quot;i_prot&quot;, &quot;i_pthread&quot;, &quot;i_pwd&quot;, &quot;i_quadmath&quot;, &quot;i_rpcsvcdbm&quot;, &quot;i_sgtty&quot;, &quot;i_shadow&quot;, &quot;i_socks&quot;, &quot;i_stdbool&quot;, &quot;i_stdint&quot;, &quot;i_stdlib&quot;, &quot;i_sunmath&quot;, &quot;i_sysaccess&quot;, &quot;i_sysdir&quot;, &quot;i_sysfile&quot;, &quot;i_sysfilio&quot;, &quot;i_sysin&quot;, &quot;i_sysioctl&quot;, &quot;i_syslog&quot;, &quot;i_sysmman&quot;, &quot;i_sysmode&quot;, &quot;i_sysmount&quot;, &quot;i_sysndir&quot;, &quot;i_sysparam&quot;, &quot;i_syspoll&quot;, &quot;i_sysresrc&quot;, &quot;i_syssecrt&quot;, &quot;i_sysselct&quot;, &quot;i_syssockio&quot;, &quot;i_sysstat&quot;, &quot;i_sysstatfs&quot;, &quot;i_sysstatvfs&quot;, &quot;i_syssyscall&quot;, &quot;i_systime&quot;, &quot;i_systimek&quot;, &quot;i_systimes&quot;, &quot;i_systypes&quot;, &quot;i_sysuio&quot;, &quot;i_sysun&quot;, &quot;i_sysutsname&quot;, &quot;i_sysvfs&quot;, &quot;i_syswait&quot;, &quot;i_termio&quot;, &quot;i_termios&quot;, &quot;i_time&quot;, &quot;i_unistd&quot;, &quot;i_ustat&quot;, &quot;i_utime&quot;, &quot;i_vfork&quot;, &quot;i_wchar&quot;, &quot;i_wctype&quot;, &quot;i_xlocale&quot;, &quot;ignore_versioned_solibs&quot;, &quot;inc_version_list&quot;, &quot;inc_version_list_init&quot;, &quot;incpath&quot;, &quot;incpth&quot;, &quot;inews&quot;, &quot;initialinstalllocation&quot;, &quot;installarchlib&quot;, &quot;installbin&quot;, &quot;installhtml1dir&quot;, &quot;installhtml3dir&quot;, &quot;installman1dir&quot;, &quot;installman3dir&quot;, &quot;installprefix&quot;, &quot;installprefixexp&quot;, &quot;installprivlib&quot;, &quot;installscript&quot;, &quot;installsitearch&quot;, &quot;installsitebin&quot;, &quot;installsitehtml1dir&quot;, &quot;installsitehtml3dir&quot;, &quot;installsitelib&quot;, &quot;installsiteman1dir&quot;, &quot;installsiteman3dir&quot;, &quot;installsitescript&quot;, &quot;installstyle&quot;, &quot;installusrbinperl&quot;, &quot;installvendorarch&quot;, &quot;installvendorbin&quot;, &quot;installvendorhtml1dir&quot;, &quot;installvendorhtml3dir&quot;, &quot;installvendorlib&quot;, &quot;installvendorman1dir&quot;, &quot;installvendorman3dir&quot;, &quot;installvendorscript&quot;, &quot;intsize&quot;, &quot;issymlink&quot;, &quot;ivdformat&quot;, &quot;ivsize&quot;, &quot;ivtype&quot;</dd> 
<dt>k</dt> 
<dd>&quot;known_extensions&quot;, &quot;ksh&quot;</dd> 
<dt>l</dt> 
<dd>&quot;ld&quot;, &quot;ld_can_script&quot;, &quot;lddlflags&quot;, &quot;ldflags&quot;, &quot;ldflags_uselargefiles&quot;, &quot;ldlibpthname&quot;, &quot;less&quot;, &quot;lib_ext&quot;, &quot;libc&quot;, &quot;libperl&quot;, &quot;libpth&quot;, &quot;libs&quot;, &quot;libsdirs&quot;, &quot;libsfiles&quot;, &quot;libsfound&quot;, &quot;libspath&quot;, &quot;libswanted&quot;, &quot;libswanted_uselargefiles&quot;, &quot;line&quot;, &quot;lint&quot;, &quot;lkflags&quot;, &quot;ln&quot;, &quot;lns&quot;, &quot;localtime_r_proto&quot;, &quot;locincpth&quot;, &quot;loclibpth&quot;, &quot;longdblinfbytes&quot;, &quot;longdblkind&quot;, &quot;longdblmantbits&quot;, &quot;longdblnanbytes&quot;, &quot;longdblsize&quot;, &quot;longlongsize&quot;, &quot;longsize&quot;, &quot;lp&quot;, &quot;lpr&quot;, &quot;ls&quot;, &quot;lseeksize&quot;, &quot;lseektype&quot;</dd> 
<dt>m</dt> 
<dd>&quot;mail&quot;, &quot;mailx&quot;, &quot;make&quot;, &quot;make_set_make&quot;, &quot;mallocobj&quot;, &quot;mallocsrc&quot;, &quot;malloctype&quot;, &quot;man1dir&quot;, &quot;man1direxp&quot;, &quot;man1ext&quot;, &quot;man3dir&quot;, &quot;man3direxp&quot;, &quot;man3ext&quot;, &quot;mips_type&quot;, &quot;mistrustnm&quot;, &quot;mkdir&quot;, &quot;mmaptype&quot;, &quot;modetype&quot;, &quot;more&quot;, &quot;multiarch&quot;, &quot;mv&quot;, &quot;myarchname&quot;, &quot;mydomain&quot;, &quot;myhostname&quot;, &quot;myuname&quot;</dd> 
<dt>n</dt> 
<dd>&quot;n&quot;, &quot;need_va_copy&quot;, &quot;netdb_hlen_type&quot;, &quot;netdb_host_type&quot;, &quot;netdb_name_type&quot;, &quot;netdb_net_type&quot;, &quot;nm&quot;, &quot;nm_opt&quot;, &quot;nm_so_opt&quot;, &quot;nonxs_ext&quot;, &quot;nroff&quot;, &quot;nvEUformat&quot;, &quot;nvFUformat&quot;, &quot;nvGUformat&quot;, &quot;nv_overflows_integers_at&quot;, &quot;nv_preserves_uv_bits&quot;, &quot;nveformat&quot;, &quot;nvfformat&quot;, &quot;nvgformat&quot;, &quot;nvmantbits&quot;, &quot;nvsize&quot;, &quot;nvtype&quot;</dd> 
<dt>o</dt> 
<dd>&quot;o_nonblock&quot;, &quot;obj_ext&quot;, &quot;old_pthread_create_joinable&quot;, &quot;optimize&quot;, &quot;orderlib&quot;, &quot;osname&quot;, &quot;osvers&quot;, &quot;otherlibdirs&quot;</dd> 
<dt>p</dt> 
<dd>&quot;package&quot;, &quot;pager&quot;, &quot;passcat&quot;, &quot;patchlevel&quot;, &quot;path_sep&quot;, &quot;perl&quot;, &quot;perl5&quot;, &quot;perl_lc_all_category_positions_init&quot;, &quot;perl_lc_all_separator&quot;, &quot;perl_patchlevel&quot;, &quot;perl_static_inline&quot;, &quot;perl_thread_local&quot;, &quot;perladmin&quot;, &quot;perllibs&quot;, &quot;perlpath&quot;, &quot;pg&quot;, &quot;phostname&quot;, &quot;pidtype&quot;, &quot;plibpth&quot;, &quot;pmake&quot;, &quot;pr&quot;, &quot;prefix&quot;, &quot;prefixexp&quot;, &quot;privlib&quot;, &quot;privlibexp&quot;, &quot;procselfexe&quot;, &quot;ptrsize&quot;</dd> 
<dt>q</dt> 
<dd>&quot;quadkind&quot;, &quot;quadtype&quot;</dd> 
<dt>r</dt> 
<dd>&quot;randbits&quot;, &quot;randfunc&quot;, &quot;random_r_proto&quot;, &quot;randseedtype&quot;, &quot;ranlib&quot;, &quot;rd_nodata&quot;, &quot;readdir64_r_proto&quot;, &quot;readdir_r_proto&quot;, &quot;revision&quot;, &quot;rm&quot;, &quot;rm_try&quot;, &quot;rmail&quot;, &quot;run&quot;, &quot;runnm&quot;</dd> 
<dt>s</dt> 
<dd>&quot;sGMTIME_max&quot;, &quot;sGMTIME_min&quot;, &quot;sLOCALTIME_max&quot;, &quot;sLOCALTIME_min&quot;, &quot;sPRIEUldbl&quot;, &quot;sPRIFUldbl&quot;, &quot;sPRIGUldbl&quot;, &quot;sPRIXU64&quot;, &quot;sPRId64&quot;, &quot;sPRIeldbl&quot;, &quot;sPRIfldbl&quot;, &quot;sPRIgldbl&quot;, &quot;sPRIi64&quot;, &quot;sPRIo64&quot;, &quot;sPRIu64&quot;, &quot;sPRIx64&quot;, &quot;sSCNfldbl&quot;, &quot;sched_yield&quot;, &quot;scriptdir&quot;, &quot;scriptdirexp&quot;, &quot;sed&quot;, &quot;seedfunc&quot;, &quot;selectminbits&quot;, &quot;selecttype&quot;, &quot;sendmail&quot;, &quot;setgrent_r_proto&quot;, &quot;sethostent_r_proto&quot;, &quot;setlocale_r_proto&quot;, &quot;setnetent_r_proto&quot;, &quot;setprotoent_r_proto&quot;, &quot;setpwent_r_proto&quot;, &quot;setservent_r_proto&quot;, &quot;sh&quot;, &quot;shar&quot;, &quot;sharpbang&quot;, &quot;shmattype&quot;, &quot;shortsize&quot;, &quot;shrpenv&quot;, &quot;shsharp&quot;, &quot;sig_count&quot;, &quot;sig_name&quot;, &quot;sig_name_init&quot;, &quot;sig_num&quot;, &quot;sig_num_init&quot;, &quot;sig_size&quot;, &quot;signal_t&quot;, &quot;sitearch&quot;, &quot;sitearchexp&quot;, &quot;sitebin&quot;, &quot;sitebinexp&quot;, &quot;sitehtml1dir&quot;, &quot;sitehtml1direxp&quot;, &quot;sitehtml3dir&quot;, &quot;sitehtml3direxp&quot;, &quot;sitelib&quot;, &quot;sitelib_stem&quot;, &quot;sitelibexp&quot;, &quot;siteman1dir&quot;, &quot;siteman1direxp&quot;, &quot;siteman3dir&quot;, &quot;siteman3direxp&quot;, &quot;siteprefix&quot;, &quot;siteprefixexp&quot;, &quot;sitescript&quot;, &quot;sitescriptexp&quot;, &quot;sizesize&quot;, &quot;sizetype&quot;, &quot;sleep&quot;, &quot;smail&quot;, &quot;so&quot;, &quot;sockethdr&quot;, &quot;socketlib&quot;, &quot;socksizetype&quot;, &quot;sort&quot;, &quot;spackage&quot;, &quot;spitshell&quot;, &quot;srand48_r_proto&quot;, &quot;srandom_r_proto&quot;, &quot;src&quot;, &quot;ssizetype&quot;, &quot;st_dev_sign&quot;, &quot;st_dev_size&quot;, &quot;st_ino_sign&quot;, &quot;st_ino_size&quot;, &quot;startperl&quot;, &quot;startsh&quot;, &quot;static_ext&quot;, &quot;stdchar&quot;, &quot;stdio_base&quot;, &quot;stdio_bufsiz&quot;, &quot;stdio_cnt&quot;, &quot;stdio_filbuf&quot;, &quot;stdio_ptr&quot;, &quot;stdio_stream_array&quot;, &quot;strerror_r_proto&quot;, &quot;submit&quot;, &quot;subversion&quot;, &quot;sysman&quot;, &quot;sysroot&quot;</dd> 
<dt>t</dt> 
<dd>&quot;tail&quot;, &quot;taint_disabled&quot;, &quot;taint_support&quot;, &quot;tar&quot;, &quot;targetarch&quot;, &quot;targetdir&quot;, &quot;targetenv&quot;, &quot;targethost&quot;, &quot;targetmkdir&quot;, &quot;targetport&quot;, &quot;targetsh&quot;, &quot;tbl&quot;, &quot;tee&quot;, &quot;test&quot;, &quot;timeincl&quot;, &quot;timetype&quot;, &quot;tmpnam_r_proto&quot;, &quot;to&quot;, &quot;touch&quot;, &quot;tr&quot;, &quot;trnl&quot;, &quot;troff&quot;, &quot;ttyname_r_proto&quot;</dd> 
<dt>u</dt> 
<dd>&quot;u16size&quot;, &quot;u16type&quot;, &quot;u32XUformat&quot;, &quot;u32oformat&quot;, &quot;u32size&quot;, &quot;u32type&quot;, &quot;u32uformat&quot;, &quot;u32xformat&quot;, &quot;u64size&quot;, &quot;u64type&quot;, &quot;u8size&quot;, &quot;u8type&quot;, &quot;uidformat&quot;, &quot;uidsign&quot;, &quot;uidsize&quot;, &quot;uidtype&quot;, &quot;uname&quot;, &quot;uniq&quot;, &quot;uquadtype&quot;, &quot;use64bitall&quot;, &quot;use64bitint&quot;, &quot;usecbacktrace&quot;, &quot;usecrosscompile&quot;, &quot;usedefaultstrict&quot;, &quot;usedevel&quot;, &quot;usedl&quot;, &quot;usedtrace&quot;, &quot;usefaststdio&quot;, &quot;useithreads&quot;, &quot;usekernprocpathname&quot;, &quot;uselanginfo&quot;, &quot;uselargefiles&quot;, &quot;uselongdouble&quot;, &quot;usemallocwrap&quot;, &quot;usemorebits&quot;, &quot;usemultiplicity&quot;, &quot;usemymalloc&quot;, &quot;usenm&quot;, &quot;usensgetexecutablepath&quot;, &quot;useopcode&quot;, &quot;useperlio&quot;, &quot;useposix&quot;, &quot;usequadmath&quot;, &quot;usereentrant&quot;, &quot;userelocatableinc&quot;, &quot;useshrplib&quot;, &quot;usesitecustomize&quot;, &quot;usesocks&quot;, &quot;usethreads&quot;, &quot;usevendorprefix&quot;, &quot;useversionedarchname&quot;, &quot;usevfork&quot;, &quot;usrinc&quot;, &quot;uuname&quot;, &quot;uvXUformat&quot;, &quot;uvoformat&quot;, &quot;uvsize&quot;, &quot;uvtype&quot;, &quot;uvuformat&quot;, &quot;uvxformat&quot;</dd> 
<dt>v</dt> 
<dd>&quot;vendorarch&quot;, &quot;vendorarchexp&quot;, &quot;vendorbin&quot;, &quot;vendorbinexp&quot;, &quot;vendorhtml1dir&quot;, &quot;vendorhtml1direxp&quot;, &quot;vendorhtml3dir&quot;, &quot;vendorhtml3direxp&quot;, &quot;vendorlib&quot;, &quot;vendorlib_stem&quot;, &quot;vendorlibexp&quot;, &quot;vendorman1dir&quot;, &quot;vendorman1direxp&quot;, &quot;vendorman3dir&quot;, &quot;vendorman3direxp&quot;, &quot;vendorprefix&quot;, &quot;vendorprefixexp&quot;, &quot;vendorscript&quot;, &quot;vendorscriptexp&quot;, &quot;version&quot;, &quot;version_patchlevel_string&quot;, &quot;versiononly&quot;, &quot;vi&quot;</dd> 
<dt>x</dt> 
<dd>&quot;xlibpth&quot;, &quot;xlocale_needed&quot;</dd> 
<dt>y</dt> 
<dd>&quot;yacc&quot;, &quot;yaccflags&quot;</dd> 
<dt>z</dt> 
<dd>&quot;zcat&quot;, &quot;zip&quot;</dd> 
<dt>GIT DATA</dt> 
 
<dt>NOTE</dt> 

</dl> <h3>Config::Extensions - hash lookup of which core extensions were built.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>dynamic, nonxs, static</dd> 
<dt>AUTHOR</dt> 

</dl> <h3>Config::Perl::V - Structured data retrieval of perl -V output</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>$conf = myconfig ()</dt> 
 
<dt>$conf = plv2hash ($text [, ...])</dt> 
 
<dt>$info = summary ([$conf])</dt> 
 
<dt>$md5 = signature ([$conf])</dt> 
 
<dt>The hash structure</dt> 
<dd>build, osname, stamp, options, derived, patches, environment, config, inc</dd>
</dl> 
<dl> 
<dt>REASONING</dt> 
 
<dt>BUGS</dt> 
 
<dt>TODO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>Cwd - get pathname of current working directory</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>getcwd and friends</dt> 
<dd>getcwd, cwd, fastcwd, fastgetcwd, getdcwd</dd> 
<dt>abs_path and friends</dt> 
<dd>abs_path, realpath, fast_abs_path</dd> 
<dt>$ENV{PWD}</dt> 

</dl> 
<dl> 
<dt>NOTES</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>DB - programmatic interface to the Perl debugging API</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Global Variables</dt> 
<dd> <pre> $DB::sub,  %DB::sub,  $DB::single,  $DB::signal,  $DB::trace,  @DB::args, 
@DB::dbline,  %DB::dbline,  $DB::package,  $DB::filename,  $DB::subname, 
$DB::lineno
    </pre> </dd> 
<dt>API Methods</dt> 
<dd>CLIENT-&gt;<b>register()</b>, CLIENT-&gt;evalcode(STRING), CLIENT-&gt;skippkg('D::hide'), CLIENT-&gt;<b>run()</b>, CLIENT-&gt;<b>step()</b>, CLIENT-&gt;<b>next()</b>, CLIENT-&gt;<b>done()</b></dd> 
<dt>Client Callback Methods</dt> 
<dd>CLIENT-&gt;<b>init()</b>, CLIENT-&gt;prestop([STRING]), CLIENT-&gt;<b>stop()</b>, CLIENT-&gt;<b>idle()</b>, CLIENT-&gt;poststop([STRING]), CLIENT-&gt;evalcode(STRING), CLIENT-&gt;<b>cleanup()</b>, CLIENT-&gt;output(LIST)</dd>
</dl> 
<dl> 
<dt>BUGS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>DBM_Filter -- Filter DBM keys/values</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>What is a DBM Filter?</dt> 

</dl> <dl> 
<dt>So what's new?</dt> 

</dl> 
<dl> 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>$db-&gt;<b>Filter_Push()</b> / $db-&gt;<b>Filter_Key_Push()</b> / $db-&gt;<b>Filter_Value_Push()</b></dt> 
<dd>Filter_Push, Filter_Key_Push, Filter_Value_Push</dd> 
<dt>$db-&gt;<b>Filter_Pop()</b></dt> 
 
<dt>$db-&gt;<b>Filtered()</b></dt> 

</dl> 
<dl> 
<dt>Writing a Filter</dt> 

</dl> <dl> 
<dt>Immediate Filters</dt> 
 
<dt>Canned Filters</dt> 
<dd>&quot;name&quot;, params</dd>
</dl> 
<dl> 
<dt>Filters Included</dt> 
<dd>utf8, encode, compress, int32, null</dd> 
<dt>NOTES</dt> 

</dl> <dl> 
<dt>Maintain Round Trip Integrity</dt> 
 
<dt>Don't mix filtered &amp; non-filtered data in the same database file.</dt> 

</dl> 
<dl> 
<dt>EXAMPLE</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>DBM_Filter::compress - filter for DBM_Filter</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>DBM_Filter::encode - filter for DBM_Filter</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>DBM_Filter::int32 - filter for DBM_Filter</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>DBM_Filter::null - filter for DBM_Filter</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>DBM_Filter::utf8 - filter for DBM_Filter</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>DB_File - Perl5 access to Berkeley DB version 1.x</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd><b>DB_HASH</b>, <b>DB_BTREE</b>, <b>DB_RECNO</b></dd>
</dl> <dl> 
<dt>Using DB_File with Berkeley DB version 2 or greater</dt> 
 
<dt>Interface to Berkeley DB</dt> 
 
<dt>Opening a Berkeley DB Database File</dt> 
 
<dt>Default Parameters</dt> 
 
<dt>In Memory Databases</dt> 

</dl> 
<dl> 
<dt>DB_HASH</dt> 

</dl> <dl> 
<dt>A Simple Example</dt> 

</dl> 
<dl> 
<dt>DB_BTREE</dt> 

</dl> <dl> 
<dt>Changing the BTREE sort order</dt> 
 
<dt>Handling Duplicate Keys</dt> 
 
<dt>The <b>get_dup()</b> Method</dt> 
 
<dt>The <b>find_dup()</b> Method</dt> 
 
<dt>The <b>del_dup()</b> Method</dt> 
 
<dt>Matching Partial Keys</dt> 

</dl> 
<dl> 
<dt>DB_RECNO</dt> 

</dl> <dl> 
<dt>The 'bval' Option</dt> 
 
<dt>A Simple Example</dt> 
 
<dt>Extra RECNO Methods</dt> 
<dd><b>$X</b><b>-&gt;push(list) ;</b>, <b></b><b>$value</b><b> = </b><b>$X</b><b>-&gt;pop ;</b>, <b></b><b>$X</b><b>-&gt;shift</b>, <b></b><b>$X</b><b>-&gt;unshift(list) ;</b>, <b></b><b>$X</b><b>-&gt;length</b>, <b></b><b>$X</b><b>-&gt;splice(offset,</b> <b>length, elements);</b></dd> 
<dt>Another Example</dt> 

</dl> 
<dl> 
<dt>THE API INTERFACE</dt> 
<dd><b>$status</b><b> = </b><b>$X</b><b>-&gt;get($key, </b><b>$value</b><b> [, </b><b>$flags</b><b>]) ;</b>, <b></b><b>$status</b><b> =</b> <b></b><b>$X</b><b>-&gt;put($key, </b><b>$value</b><b> [, </b><b>$flags</b><b>]) ;</b>, <b></b><b>$status</b><b> = </b><b>$X</b><b>-&gt;del($key [,</b> <b></b><b>$flags</b><b>]) ;</b>, <b></b><b>$status</b><b> = </b><b>$X</b><b>-&gt;fd ;</b>, <b></b><b>$status</b><b> = </b><b>$X</b><b>-&gt;seq($key,</b> <b></b><b>$value</b><b>, </b><b>$flags</b><b>) ;</b>, <b></b><b>$status</b><b> = </b><b>$X</b><b>-&gt;sync([$flags]) ;</b></dd> 
<dt>DBM FILTERS</dt> 

</dl> <dl> 
<dt>DBM Filter Low-level API</dt> 
<dd><b>filter_store_key</b>, <b>filter_store_value</b>, <b>filter_fetch_key</b>, <b>filter_fetch_value</b></dd> 
<dt>The Filter</dt> 
 
<dt>An Example -- the NULL termination problem.</dt> 
 
<dt>Another Example -- Key is a C int.</dt> 

</dl> 
<dl> 
<dt>HINTS AND TIPS</dt> 

</dl> <dl> 
<dt>Locking: The Trouble with fd</dt> 
 
<dt>Safe ways to lock a database</dt> 
<dd><b>Tie::DB_Lock</b>, <b>Tie::DB_LockFile</b>, <b>DB_File::Lock</b></dd> 
<dt>Sharing Databases With C Applications</dt> 
 
<dt>The <b>untie()</b> Gotcha</dt> 

</dl> 
<dl> 
<dt>COMMON QUESTIONS</dt> 

</dl> <dl> 
<dt>Why is there Perl source in my database?</dt> 
 
<dt>How do I store complex data structures with DB_File?</dt> 
 
<dt>What does &quot;wide character in subroutine entry&quot; mean?</dt> 
 
<dt>What does &quot;Invalid Argument&quot; mean?</dt> 
 
<dt>What does &quot;Bareword 'DB_File' not allowed&quot; mean?</dt> 

</dl> 
<dl> 
<dt>REFERENCES</dt> 
 
<dt>HISTORY</dt> 
 
<dt>BUGS</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>AVAILABILITY</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Data::Dumper - stringified perl data structures, suitable for both printing and &quot;eval&quot;</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Methods</dt> 
<dd><i>PACKAGE</i>-&gt;new(<i>ARRAYREF [</i>, <i>ARRAYREF]</i>), <i>$OBJ</i><i></i>-&gt;Dump <i>or</i> <i>PACKAGE</i>-&gt;Dump(<i>ARRAYREF [</i>, <i>ARRAYREF]</i>), <i></i><i>$OBJ</i><i></i>-&gt;Seen(<i>[HASHREF]</i>), <i></i><i>$OBJ</i><i></i>-&gt;Values(<i>[ARRAYREF]</i>), <i></i><i>$OBJ</i><i></i>-&gt;Names(<i>[ARRAYREF]</i>), <i></i><i>$OBJ</i><i></i>-&gt;Reset</dd> 
<dt>Functions</dt> 
<dd>Dumper(<i>LIST</i>)</dd> 
<dt>Configuration Variables or Methods</dt> 
 
<dt>Exports</dt> 
<dd>Dumper</dd>
</dl> 
<dl> 
<dt>EXAMPLES</dt> 
 
<dt>BUGS</dt> 

</dl> <dl> 
<dt>NOTE</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>VERSION</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Devel::PPPort - Perl/Pollution/Portability</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>Start using Devel::PPPort for XS projects</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Why use ppport.h?</dt> 
 
<dt>How to use ppport.h</dt> 
 
<dt>Running ppport.h</dt> 

</dl> 
<dl> 
<dt>FUNCTIONS</dt> 

</dl> <dl> 
<dt>WriteFile</dt> 
 
<dt>GetFileContents</dt> 

</dl> 
<dl> 
<dt>COMPATIBILITY</dt> 

</dl> <dl> 
<dt>Provided Perl compatibility API</dt> 
 
<dt>Supported Perl API, sorted by version</dt> 
<dd>perl 5.35.9, perl 5.35.8, perl 5.35.7, perl 5.35.6, perl 5.35.5, perl 5.35.4, perl 5.35.1, perl 5.33.8, perl 5.33.7, perl 5.33.5, perl 5.33.2, perl 5.32.1, perl 5.31.9, perl 5.31.7, perl 5.31.5, perl 5.31.4, perl 5.31.3, perl 5.29.10, perl 5.29.9, perl 5.27.11, perl 5.27.9, perl 5.27.8, perl 5.27.7, perl 5.27.6, perl 5.27.5, perl 5.27.4, perl 5.27.3, perl 5.27.2, perl 5.27.1, perl 5.25.11, perl 5.25.10, perl 5.25.9, perl 5.25.8, perl 5.25.7, perl 5.25.6, perl 5.25.5, perl 5.25.4, perl 5.25.3, perl 5.25.2, perl 5.25.1, perl 5.24.0, perl 5.23.9, perl 5.23.8, perl 5.23.6, perl 5.23.5, perl 5.23.2, perl 5.23.0, perl 5.21.10, perl 5.21.9, perl 5.21.8, perl 5.21.7, perl 5.21.6, perl 5.21.5, perl 5.21.4, perl 5.21.3, perl 5.21.2, perl 5.21.1, perl 5.19.10, perl 5.19.9, perl 5.19.7, perl 5.19.5, perl 5.19.4, perl 5.19.3, perl 5.19.2, perl 5.19.1, perl 5.18.0, perl 5.17.11, perl 5.17.8, perl 5.17.7, perl 5.17.6, perl 5.17.5, perl 5.17.4, perl 5.17.2, perl 5.17.1, perl 5.16.0, perl 5.15.8, perl 5.15.7, perl 5.15.6, perl 5.15.4, perl 5.15.3, perl 5.15.2, perl 5.15.1, perl 5.13.10, perl 5.13.9, perl 5.13.8, perl 5.13.7, perl 5.13.6, perl 5.13.5, perl 5.13.4, perl 5.13.3, perl 5.13.2, perl 5.13.1, perl 5.13.0, perl 5.11.5, perl 5.11.4, perl 5.11.2, perl 5.11.0, perl 5.10.1, perl 5.10.0, perl 5.9.5, perl 5.9.4, perl 5.9.3, perl 5.9.2, perl 5.9.1, perl 5.9.0, perl 5.8.9, perl 5.8.8, perl 5.8.3, perl 5.8.1, perl 5.8.0, perl 5.7.3, perl 5.7.2, perl 5.7.1, perl 5.7.0, perl 5.6.1, perl 5.6.0, perl 5.005_03, perl 5.005, perl 5.004_05, perl 5.004, perl 5.003_07 (or maybe earlier), Backported version unknown</dd>
</dl> 
<dl> 
<dt>BUGS</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Devel::Peek - A data debugging tool for the XS programmer</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Runtime debugging</dt> 
 
<dt>Memory footprint debugging</dt> 

</dl> 
<dl> 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>A simple scalar string</dt> 
 
<dt>A simple scalar number</dt> 
 
<dt>A simple scalar with an extra reference</dt> 
 
<dt>A reference to a simple scalar</dt> 
 
<dt>A reference to an array</dt> 
 
<dt>A reference to a hash</dt> 
 
<dt>Dumping a large array or hash</dt> 
 
<dt>A reference to an SV which holds a C pointer</dt> 
 
<dt>A reference to a subroutine</dt> 

</dl> 
<dl> 
<dt>EXPORTS</dt> 
 
<dt>BUGS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Devel::SelfStubber - generate stubs for a SelfLoading module</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>Digest - Modules that calculate message digests</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd><i>binary</i>, <i>hex</i>, <i>base64</i></dd> 
<dt>OO INTERFACE</dt> 
<dd>$ctx = Digest-&gt;XXX($arg,...), $ctx = Digest-&gt;new(XXX =&gt; $arg,...), $ctx = Digest::XXX-&gt;new($arg,...), $other_ctx = $ctx-&gt;clone, $ctx-&gt;reset, $ctx-&gt;add( $data ), $ctx-&gt;add( $chunk1, $chunk2, ... ), $ctx-&gt;addfile( $io_handle ), $ctx-&gt;add_bits( $data, $nbits ), $ctx-&gt;add_bits( $bitstring ), $ctx-&gt;digest, $ctx-&gt;hexdigest, $ctx-&gt;b64digest, $ctx-&gt;base64_padded_digest</dd> 
<dt>Digest speed</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Digest::MD5 - Perl interface to the MD5 Algorithm</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>FUNCTIONS</dt> 
<dd>md5($data,...), md5_hex($data,...), md5_base64($data,...)</dd> 
<dt>METHODS</dt> 
<dd>$md5 = Digest::MD5-&gt;new, $md5-&gt;reset, $md5-&gt;clone, $md5-&gt;add($data,...), $md5-&gt;addfile($io_handle), $md5-&gt;add_bits($data, $nbits), $md5-&gt;add_bits($bitstring), $md5-&gt;digest, $md5-&gt;hexdigest, $md5-&gt;b64digest, @ctx = $md5-&gt;context, $md5-&gt;context(@ctx)</dd> 
<dt>EXAMPLES</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>AUTHORS</dt> 

</dl> <h3>Digest::SHA - Perl extension for SHA-1/224/256/384/512</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>SYNOPSIS (HMAC-SHA)</dt> 
 
<dt>ABSTRACT</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>UNICODE AND SIDE EFFECTS</dt> 
 
<dt>NIST STATEMENT ON SHA-1</dt> 
 
<dt>PADDING OF BASE64 DIGESTS</dt> 
 
<dt>EXPORT</dt> 
 
<dt>EXPORTABLE FUNCTIONS</dt> 
<dd><b>sha1($data, ...)</b>, <b>sha224($data, ...)</b>, <b>sha256($data, ...)</b>, <b>sha384($data, ...)</b>, <b>sha512($data, ...)</b>, <b>sha512224($data, ...)</b>, <b>sha512256($data, ...)</b>, <b>sha1_hex($data, ...)</b>, <b>sha224_hex($data,</b> <b>...)</b>, <b>sha256_hex($data, ...)</b>, <b>sha384_hex($data, ...)</b>, <b>sha512_hex($data, ...)</b>, <b>sha512224_hex($data, ...)</b>, <b>sha512256_hex($data, ...)</b>, <b>sha1_base64($data, ...)</b>, <b>sha224_base64($data, ...)</b>, <b>sha256_base64($data, ...)</b>, <b>sha384_base64($data, ...)</b>, <b>sha512_base64($data, ...)</b>, <b>sha512224_base64($data, ...)</b>, <b>sha512256_base64($data, ...)</b>, <b>new($alg)</b>, <b>reset($alg)</b>, <b>hashsize</b>, <b>algorithm</b>, <b>clone</b>, <b>add($data, ...)</b>, <b>add_bits($data, </b><b>$nbits</b><b>)</b>, <b>add_bits($bits)</b>, <b>addfile(*FILE)</b>, <b>addfile($filename [, </b><b>$mode</b><b>])</b>, <b>getstate</b>, <b>putstate($str)</b>, <b>dump($filename)</b>, <b>load($filename)</b>, <b>digest</b>, <b>hexdigest</b>, <b>b64digest</b>, <b>hmac_sha1($data, </b><b>$key</b><b>)</b>, <b>hmac_sha224($data,</b> <b></b><b>$key</b><b>)</b>, <b>hmac_sha256($data, </b><b>$key</b><b>)</b>, <b>hmac_sha384($data, </b><b>$key</b><b>)</b>, <b>hmac_sha512($data, </b><b>$key</b><b>)</b>, <b>hmac_sha512224($data, </b><b>$key</b><b>)</b>, <b>hmac_sha512256($data, </b><b>$key</b><b>)</b>, <b>hmac_sha1_hex($data, </b><b>$key</b><b>)</b>, <b>hmac_sha224_hex($data, </b><b>$key</b><b>)</b>, <b>hmac_sha256_hex($data, </b><b>$key</b><b>)</b>, <b>hmac_sha384_hex($data, </b><b>$key</b><b>)</b>, <b>hmac_sha512_hex($data, </b><b>$key</b><b>)</b>, <b>hmac_sha512224_hex($data, </b><b>$key</b><b>)</b>, <b>hmac_sha512256_hex($data, </b><b>$key</b><b>)</b>, <b>hmac_sha1_base64($data, </b><b>$key</b><b>)</b>, <b>hmac_sha224_base64($data, </b><b>$key</b><b>)</b>, <b>hmac_sha256_base64($data, </b><b>$key</b><b>)</b>, <b>hmac_sha384_base64($data, </b><b>$key</b><b>)</b>, <b>hmac_sha512_base64($data, </b><b>$key</b><b>)</b>, <b>hmac_sha512224_base64($data, </b><b>$key</b><b>)</b>, <b>hmac_sha512256_base64($data, </b><b>$key</b><b>)</b></dd> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>ACKNOWLEDGMENTS</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>Digest::base - Digest base class</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Digest::file - Calculate digests of files</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>digest_file( $file, $algorithm, [$arg,...] ), digest_file_hex( $file, $algorithm, [$arg,...] ), digest_file_base64( $file, $algorithm, [$arg,...] )</dd> 
<dt>SEE ALSO</dt> 

</dl> <h3>DirHandle - (obsolete) supply object methods for directory handles</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>Dumpvalue - provides screen dump of Perl data.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Creation</dt> 
<dd>&quot;arrayDepth&quot;, &quot;hashDepth&quot;, &quot;compactDump&quot;, &quot;veryCompact&quot;, &quot;globPrint&quot;, &quot;dumpDBFiles&quot;, &quot;dumpPackages&quot;, &quot;dumpReused&quot;, &quot;tick&quot;, &quot;quoteHighBit&quot;, &quot;printUndef&quot;, &quot;usageOnly&quot;, unctrl, subdump, bareStringify, quoteHighBit, stopDbSignal</dd> 
<dt>Methods</dt> 
<dd>dumpValue, dumpValues, stringify, dumpvars, set_quote, set_unctrl, compactDump, veryCompact, set, get</dd>
</dl>  <h3>DynaLoader - Dynamically load C libraries into Perl code</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>@dl_library_path, @dl_resolve_using, @dl_require_symbols, @dl_librefs, @dl_modules, @dl_shared_objects, <b>dl_error()</b>, $dl_debug, $dl_dlext, <b>dl_findfile()</b>, <b>dl_expandspec()</b>, <b>dl_load_file()</b>, <b>dl_unload_file()</b>, <b>dl_load_flags()</b>, <b>dl_find_symbol()</b>, <b>dl_find_symbol_anywhere()</b>, <b>dl_undef_symbols()</b>, <b>dl_install_xsub()</b>, <b>bootstrap()</b></dd> 
<dt>AUTHOR</dt> 

</dl> <h3>Encode - character encodings in Perl</h3>
<dl> 
<dt>SYNOPSIS</dt> 

</dl> <dl> 
<dt>Table of Contents</dt> 
<dd>Encode::Alias - Alias definitions to encodings, Encode::Encoding - Encode Implementation Base Class, Encode::Supported - List of Supported Encodings, Encode::CN - Simplified Chinese Encodings, Encode::JP - Japanese Encodings, Encode::KR - Korean Encodings, Encode::TW - Traditional Chinese Encodings</dd>
</dl> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>TERMINOLOGY</dt> 

</dl> 
<dl> 
<dt>THE PERL ENCODING API</dt> 

</dl> <dl> 
<dt>Basic methods</dt> 
 
<dt>Listing available encodings</dt> 
 
<dt>Defining Aliases</dt> 
 
<dt>Finding IANA Character Set Registry names</dt> 

</dl> 
<dl> 
<dt>Encoding via PerlIO</dt> 
 
<dt>Handling Malformed Data</dt> 

</dl> <dl> 
<dt>List of <i>CHECK</i> values</dt> 
<dd>perlqq mode (<i>CHECK</i> = Encode::FB_PERLQQ), HTML charref mode (<i>CHECK</i> = Encode::FB_HTMLCREF), XML charref mode (<i>CHECK</i> = Encode::FB_XMLCREF)</dd> 
<dt>coderef for CHECK</dt> 

</dl> 
<dl> 
<dt>Defining Encodings</dt> 
 
<dt>The UTF8 flag</dt> 
<dd>Goal #1:, Goal #2:, Goal #3:, Goal #4:</dd>
</dl> <dl> 
<dt>Messing with Perl's Internals</dt> 

</dl> 
<dl> 
<dt>UTF-8 vs. utf8 vs. UTF8</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>MAINTAINER</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>Encode::Alias - alias definitions to encodings</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>As a simple string, As a qr// compiled regular expression, e.g.:, As a code reference, e.g.:</dd>
</dl> <dl> 
<dt>Alias overloading</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>Encode::Byte - Single Byte Encodings</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>ABSTRACT</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Encode::CJKConstants -- Internally used by Encode::??::ISO_2022_*</h3> <h3>Encode::CN - China-based Chinese Encodings</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>NOTES</dt> 
 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Encode::CN::HZ -- internally used by Encode::CN</h3> <h3>Encode::Config -- internally used by Encode</h3> <h3>Encode::EBCDIC - EBCDIC Encodings</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>ABSTRACT</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Encode::Encoder -- Object Oriented Encoder</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>ABSTRACT</dt> 
 
<dt>Description</dt> 

</dl> <dl> 
<dt>Predefined Methods</dt> 
<dd>$e = Encode::Encoder-&gt;new([$data, $encoding]);, <b>encoder()</b>, $e-&gt;data([$data]), $e-&gt;encoding([$encoding]), $e-&gt;bytes([$encoding])</dd> 
<dt>Example: base64 transcoder</dt> 
 
<dt>Operator Overloading</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>Encode::Encoding - Encode Implementation Base Class</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Methods you should implement</dt> 
<dd>-&gt;encode($string [,$check]), -&gt;decode($octets [,$check]), -&gt;cat_decode($destination, $octets, $offset, $terminator [,$check])</dd> 
<dt>Other methods defined in Encode::Encodings</dt> 
<dd>-&gt;name, -&gt;mime_name, -&gt;renew, -&gt;renewed, -&gt;<b>perlio_ok()</b>, -&gt;<b>needs_lines()</b></dd> 
<dt>Example: Encode::ROT13</dt> 

</dl> 
<dl> 
<dt>Why the heck Encode API is different?</dt> 

</dl> <dl> 
<dt>Compiled Encodings</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
<dd>Scheme 1, Scheme 2, Other Schemes</dd>
</dl> <h3>Encode::GSM0338 -- ETSI GSM 03.38 Encoding</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Septets</dt> 

</dl> 
<dl> 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Encode::Guess -- Guesses encoding from data</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>ABSTRACT</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>Encode::Guess-&gt;set_suspects, Encode::Guess-&gt;add_suspects, Encode::decode(&quot;Guess&quot; ...), Encode::Guess-&gt;guess($data), guess_encoding($data, [, <i>list of suspects</i>])</dd> 
<dt>CAVEATS</dt> 
 
<dt>TO DO</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Encode::JP - Japanese Encodings</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>ABSTRACT</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Note on ISO-2022-JP(-1)?</dt> 
 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Encode::JP::H2Z -- internally used by Encode::JP::2022_JP*</h3> <h3>Encode::JP::JIS7 -- internally used by Encode::JP</h3> <h3>Encode::KR - Korean Encodings</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Encode::KR::2022_KR -- internally used by Encode::KR</h3> <h3>Encode::MIME::Header -- MIME encoding for an unstructured email header</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>ABSTRACT</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>BUGS</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Encode::MIME::Name, Encode::MIME::NAME -- internally used by Encode</h3>
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>Encode::PerlIO -- a detailed document on Encode and PerlIO</h3>
<dl> 
<dt>Overview</dt> 
 
<dt>How does it work?</dt> 
 
<dt>Line Buffering</dt> 

</dl> <dl> 
<dt>How can I tell whether my encoding fully supports PerlIO ?</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>Encode::Supported -- Encodings supported by Encode</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Encoding Names</dt> 

</dl> 
<dl> 
<dt>Supported Encodings</dt> 

</dl> <dl> 
<dt>Built-in Encodings</dt> 
 
<dt>Encode::Unicode -- other Unicode encodings</dt> 
 
<dt>Encode::Byte -- Extended ASCII</dt> 
<dd>ISO-8859 and corresponding vendor mappings, KOI8 - De Facto Standard for the Cyrillic world</dd> 
<dt>gsm0338 - Hentai Latin 1</dt> 
<dd>gsm0338 support before 2.19</dd> 
<dt>CJK: Chinese, Japanese, Korean (Multibyte)</dt> 
<dd>Encode::CN -- Continental China, Encode::JP -- Japan, Encode::KR -- Korea, Encode::TW -- Taiwan, Encode::HanExtra -- More Chinese via CPAN, Encode::JIS2K -- JIS X 0213 encodings via CPAN</dd> 
<dt>Miscellaneous encodings</dt> 
<dd>Encode::EBCDIC, Encode::Symbol, Encode::MIME::Header, Encode::Guess</dd>
</dl> 
<dl> 
<dt>Unsupported encodings</dt> 
<dd> <pre>  ISO-2022-JP-2 [RFC1554], ISO-2022-CN [RFC1922], Various HP-UX encodings,
Cyrillic encoding ISO-IR-111, ISO-8859-8-1 [Hebrew], ISIRI 3342, Iran
System, ISIRI 2900 [Farsi], Thai encoding TCVN, Vietnamese encodings VPS,
Various Mac encodings, (Mac) Indic encodings
    </pre> </dd> 
<dt>Encoding vs. Charset -- terminology</dt> 
 
<dt>Encoding Classification (by Anton Tagunov and Dan Kogai)</dt> 

</dl> <dl> 
<dt>Microsoft-related naming mess</dt> 
<dd>KS_C_5601-1987, GB2312, Big5, Shift_JIS</dd>
</dl> 
<dl> 
<dt>Glossary</dt> 
<dd>character repertoire, coded character set (CCS), character encoding scheme (CES), charset (in MIME context), EUC, ISO-2022, UCS, UCS-2, Unicode, UTF, UTF-16</dd> 
<dt>See Also</dt> 
 
<dt>References</dt> 
<dd>ECMA, ECMA-035 (eq &quot;ISO-2022&quot;), IANA, Assigned Charset Names by IANA, ISO, RFC, UC, Unicode Glossary</dd>
</dl> <dl> 
<dt>Other Notable Sites</dt> 
<dd>czyborra.com, CJK.inf, Jungshik Shin's Hangul FAQ, debian.org: &quot;Introduction to i18n&quot;</dd> 
<dt>Offline sources</dt> 
<dd>&quot;CJKV Information Processing&quot; by Ken Lunde</dd>
</dl>  <h3>Encode::Symbol - Symbol Encodings</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>ABSTRACT</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Encode::TW - Taiwan-based Chinese Encodings</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>NOTES</dt> 
 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Encode::Unicode -- Various Unicode Transformation Formats</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>ABSTRACT</dt> 
<dd>&lt;http://www.unicode.org/glossary/&gt; says:, Quick Reference</dd> 
<dt>Size, Endianness, and BOM</dt> 

</dl> <dl> 
<dt>by size</dt> 
 
<dt>by endianness</dt> 
<dd>BOM as integer when fetched in network byte order</dd>
</dl> 
<dl> 
<dt>Surrogate Pairs</dt> 
 
<dt>Error Checking</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Encode::Unicode::UTF7 -- UTF-7 encoding</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>ABSTRACT</dt> 
 
<dt>In Practice</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>English - use nice English (or awk) names for ugly punctuation variables</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>PERFORMANCE</dt> 

</dl> <h3>Env - perl module that imports environment variables as scalars or arrays</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>LIMITATIONS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Errno - System errno constants</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CAVEATS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>Exporter - Implements default import method for modules</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>How to Export</dt> 
 
<dt>Selecting What to Export</dt> 
 
<dt>How to Import</dt> 
<dd>&quot;use YourModule;&quot;, &quot;use YourModule ();&quot;, &quot;use YourModule qw(...);&quot;</dd>
</dl> 
<dl> 
<dt>Advanced Features</dt> 

</dl> <dl> 
<dt>Specialised Import Lists</dt> 
 
<dt>Exporting Without Using Exporter's import Method</dt> 
 
<dt>Exporting Without Inheriting from Exporter</dt> 
 
<dt>Module Version Checking</dt> 
 
<dt>Managing Unknown Symbols</dt> 
 
<dt>Tag Handling Utility Functions</dt> 
 
<dt>Generating Combined Tags</dt> 
 
<dt>&quot;AUTOLOAD&quot;ed Constants</dt> 

</dl> 
<dl> 
<dt>Good Practices</dt> 

</dl> <dl> 
<dt>Declaring @EXPORT_OK and Friends</dt> 
 
<dt>Playing Safe</dt> 
 
<dt>What Not to Export</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>Exporter::Heavy - Exporter guts</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>ExtUtils::CBuilder - Compile and link C code for Perl modules</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
<dd>new, have_compiler, have_cplusplus, compile, &quot;object_file&quot;, &quot;include_dirs&quot;, &quot;extra_compiler_flags&quot;, &quot;C++&quot;, link, lib_file, module_name, extra_linker_flags, link_executable, exe_file, object_file, lib_file, exe_file, prelink, need_prelink, extra_link_args_after_prelink</dd> 
<dt>TO DO</dt> 
 
<dt>HISTORY</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>ExtUtils::CBuilder::Platform::Windows - Builder class for Windows platforms</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>ExtUtils::Command - utilities to replace common UNIX commands in Makefiles etc.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>FUNCTIONS</dt> 

</dl> 
<p>cat</p>
<p>eqtime</p>
<p>rm_rf</p>
<p>rm_f</p>
<p>touch</p>
<p>mv</p>
<p>cp</p>
<p>chmod</p>
<p>mkpath</p>
<p>test_f</p>
<p>test_d</p>
<p>dos2unix</p>
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>ExtUtils::Command::MM - Commands for the MM's to use in Makefiles</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd><b>test_harness</b></dd>
</dl>
<p><b>pod2man</b></p>
<p><b>warn_if_old_packlist</b></p>
<p><b>perllocal_install</b></p>
<p><b>uninstall</b></p>
<p><b>test_s</b></p>
<p><b>cp_nonempty</b></p> <h3>ExtUtils::Constant - generate XS code to import C header constants</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>USAGE</dt> 
<dd>IV, UV, NV, PV, PVN, SV, YES, NO, UNDEF</dd> 
<dt>FUNCTIONS</dt> 

</dl>
<p>constant_types</p>
<p>XS_constant PACKAGE, TYPES, XS_SUBNAME, C_SUBNAME</p>
<p>autoload PACKAGE, VERSION, AUTOLOADER</p>
<p>WriteMakefileSnippet</p>
<p>WriteConstants ATTRIBUTE =&gt; VALUE [, ...], NAME, DEFAULT_TYPE, BREAKOUT_AT, NAMES, PROXYSUBS, C_FH, C_FILE, XS_FH, XS_FILE, XS_SUBNAME, C_SUBNAME</p>
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>ExtUtils::Constant::Base - base class for ExtUtils::Constant objects</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>USAGE</dt> 

</dl>
<p>header</p>
<p>memEQ_clause args_hashref</p>
<p>dump_names arg_hashref, ITEM..</p>
<p>assign arg_hashref, VALUE..</p>
<p>return_clause arg_hashref, ITEM</p>
<p>switch_clause arg_hashref, NAMELEN, ITEMHASH, ITEM..</p>
<p>params WHAT</p>
<p>dogfood arg_hashref, ITEM..</p>
<p>normalise_items args, default_type, seen_types, seen_items, ITEM..</p>
<p>C_constant arg_hashref, ITEM.., name, type, value, macro, default, pre, post, def_pre, def_post, utf8, weight</p>
<dl> 
<dt>BUGS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>ExtUtils::Constant::Utils - helper functions for ExtUtils::Constant</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>USAGE</dt> 
<dd>C_stringify NAME</dd>
</dl>
<p>perl_stringify NAME</p>
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>ExtUtils::Constant::XS - generate C code for XS modules' constants.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>BUGS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>ExtUtils::Embed - Utilities for embedding Perl in C/C++ applications</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>@EXPORT</dt> 
 
<dt>FUNCTIONS</dt> 
<dd><b>xsinit()</b>, Examples, <b>ldopts()</b>, Examples, <b>perl_inc()</b>, <b>ccflags()</b>, <b>ccdlflags()</b>, <b>ccopts()</b>, <b>xsi_header()</b>, xsi_protos(@modules), xsi_body(@modules)</dd> 
<dt>EXAMPLES</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>ExtUtils::Install - install files from here to there</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>_chmod($$;$)</dt> 
 
<dt>_warnonce(@)</dt> 
 
<dt>_choke(@)</dt> 

</dl> 
<dl> 
<dt>_move_file_at_boot( $file, $target, $moan )</dt> 
 
<dt>_unlink_or_rename( $file, $tryhard, $installing )</dt> 
 
<dt>Functions</dt> 

</dl> <dl> 
<dt>_get_install_skip</dt> 

</dl> 
<dl> 
<dt>_have_write_access</dt> 
 
<dt>_can_write_dir($dir)</dt> 
 
<dt>_mkpath($dir,$show,$verbose,$dry_run)</dt> 
 
<dt>_copy($from,$to,$verbose,$dry_run)</dt> 
 
<dt>_chdir($from)</dt> 
 
<dt>install</dt> 
 
<dt>_do_cleanup</dt> 
 
<dt>install_rooted_file( $file )</dt> 
 
<dt>install_rooted_dir( $dir )</dt> 
 
<dt>forceunlink( $file, $tryhard )</dt> 
 
<dt>directory_not_empty( $dir )</dt> 
 
<dt>install_default</dt> 
 
<dt>uninstall</dt> 
 
<dt>inc_uninstall($filepath,$libdir,$verbose,$dry_run,$ignore,$results)</dt> 
 
<dt>run_filter($cmd,$src,$dest)</dt> 
 
<dt>pm_to_blib</dt> 
 
<dt>_autosplit</dt> 
 
<dt>_invokant</dt> 
 
<dt>ENVIRONMENT</dt> 
<dd><b>PERL_INSTALL_ROOT</b>, <b>EU_INSTALL_IGNORE_SKIP</b>, <b>EU_INSTALL_SITE_SKIPFILE</b>, <b>EU_INSTALL_ALWAYS_COPY</b></dd> 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>ExtUtils::Installed - Inventory management of installed modules</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>USAGE</dt> 
 
<dt>METHODS</dt> 
<dd><b>new()</b>, <b>modules()</b>, <b>files()</b>, <b>directories()</b>, <b>directory_tree()</b>, <b>validate()</b>, <b>packlist()</b>, <b>version()</b></dd> 
<dt>EXAMPLE</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>ExtUtils::Liblist - determine libraries to use and how to use them</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>For static extensions, For dynamic extensions at build/link time, For dynamic extensions at load time</dd>
</dl> <dl> 
<dt>EXTRALIBS</dt> 
 
<dt>LDLOADLIBS and LD_RUN_PATH</dt> 
 
<dt>BSLOADLIBS</dt> 

</dl> 
<dl> 
<dt>PORTABILITY</dt> 

</dl> <dl> 
<dt>VMS implementation</dt> 
 
<dt>Win32 implementation</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>ExtUtils::MM - OS adjusted ExtUtils::MakeMaker subclass</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>ExtUtils::MM_AIX - AIX specific subclass of ExtUtils::MM_Unix</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Overridden methods</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>ExtUtils::MM_Any - Platform-agnostic MM methods</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Cross-platform helper methods</dt> 

</dl> 
<dl> 
<dt>Targets</dt> 
 
<dt>Init methods</dt> 
 
<dt>Tools</dt> 
 
<dt>File::Spec wrappers</dt> 
 
<dt>Misc</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>ExtUtils::MM_BeOS - methods to override UN*X behaviour in ExtUtils::MakeMaker</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl>
<p>os_flavor</p>
<p>init_linker</p> <h3>ExtUtils::MM_Cygwin - methods to override UN*X behaviour in ExtUtils::MakeMaker</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>os_flavor</dd>
</dl>
<p>cflags</p>
<p>replace_manpage_separator</p>
<p>init_linker</p>
<p>maybe_command</p>
<p>dynamic_lib</p>
<p>install</p> <h3>ExtUtils::MM_DOS - DOS specific subclass of ExtUtils::MM_Unix</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Overridden methods</dt> 
<dd>os_flavor</dd>
</dl> 
<p><b>replace_manpage_separator</b></p>
<p>xs_static_lib_is_xs</p>
<dl> 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>ExtUtils::MM_Darwin - special behaviors for OS X</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Overridden Methods</dt> 

</dl>  <h3>ExtUtils::MM_MacOS - once produced Makefiles for MacOS Classic</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>ExtUtils::MM_NW5 - methods to override UN*X behaviour in ExtUtils::MakeMaker</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl>
<p>os_flavor</p>
<p>init_platform, platform_constants</p>
<p>static_lib_pure_cmd</p>
<p>xs_static_lib_is_xs</p>
<p>dynamic_lib</p> <h3>ExtUtils::MM_OS2 - methods to override UN*X behaviour in ExtUtils::MakeMaker</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
<dd>init_dist</dd>
</dl>
<p>init_linker</p>
<p>os_flavor</p>
<p>xs_static_lib_is_xs</p> <h3>ExtUtils::MM_OS390 - OS390 specific subclass of ExtUtils::MM_Unix</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Overriden methods</dt> 
<dd>xs_make_dynamic_lib</dd>
</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>ExtUtils::MM_QNX - QNX specific subclass of ExtUtils::MM_Unix</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Overridden methods</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>ExtUtils::MM_UWIN - U/WIN specific subclass of ExtUtils::MM_Unix</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Overridden methods</dt> 
<dd>os_flavor</dd>
</dl> 
<p><b>replace_manpage_separator</b></p>
<dl> 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>ExtUtils::MM_Unix - methods used by ExtUtils::MakeMaker</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
 
<dt>Methods</dt> 
<dd>os_flavor</dd>
</dl>
<p>c_o (o)</p>
<p>xs_obj_opt</p>
<p>dbgoutflag</p>
<p>cflags (o)</p>
<p>const_cccmd (o)</p>
<p>const_config (o)</p>
<p>const_loadlibs (o)</p>
<p>constants (o)</p>
<p>dep_constants (o)</p>
<p>depend (o)</p>
<p>init_DEST</p>
<p>init_dist</p>
<p>dist (o)</p>
<p>dist_basics (o)</p>
<p>dist_ci (o)</p>
<p>dist_core (o)</p>
<p><b>dist_target</b></p>
<p><b>tardist_target</b></p>
<p><b>zipdist_target</b></p>
<p><b>tarfile_target</b></p>
<p>zipfile_target</p>
<p>uutardist_target</p>
<p>shdist_target</p>
<p>dlsyms (o)</p>
<p>dynamic_bs (o)</p>
<p>dynamic_lib (o)</p>
<p>xs_dynamic_lib_macros</p>
<p>xs_make_dynamic_lib</p>
<p>exescan</p>
<p>extliblist</p>
<p>find_perl</p>
<p>fixin</p>
<p>force (o)</p>
<p>guess_name</p>
<p>has_link_code</p>
<p>init_dirscan</p>
<p>init_MANPODS</p>
<p>init_MAN1PODS</p>
<p>init_MAN3PODS</p>
<p>init_PM</p>
<p>init_DIRFILESEP</p>
<p>init_main</p>
<p>init_tools</p>
<p>init_linker</p>
<p>init_lib2arch</p>
<p>init_PERL</p>
<p>init_platform, platform_constants</p>
<p>init_PERM</p>
<p>init_xs</p>
<p>install (o)</p>
<p>installbin (o)</p>
<p>linkext (o)</p>
<p>lsdir</p>
<p>macro (o)</p>
<p>makeaperl (o)</p>
<p>xs_static_lib_is_xs (o)</p>
<p>makefile (o)</p>
<p>maybe_command</p>
<p>needs_linking (o)</p>
<p>parse_abstract</p>
<p>parse_version</p>
<p>pasthru (o)</p>
<p>perl_script</p>
<p>perldepend (o)</p>
<p>pm_to_blib</p>
<p>ppd</p>
<p>prefixify</p>
<p>processPL (o)</p>
<p>specify_shell</p>
<p>quote_paren</p>
<p>replace_manpage_separator</p>
<p>cd</p>
<p>oneliner</p>
<p>quote_literal</p>
<p>escape_newlines</p>
<p>max_exec_len</p>
<p>static (o)</p>
<p>xs_make_static_lib</p>
<p>static_lib_closures</p>
<p>static_lib_fixtures</p>
<p>static_lib_pure_cmd</p>
<p>staticmake (o)</p>
<p>subdir_x (o)</p>
<p>subdirs (o)</p>
<p>test (o)</p>
<p>test_via_harness (override)</p>
<p>test_via_script (override)</p>
<p>tool_xsubpp (o)</p>
<p>all_target</p>
<p>top_targets (o)</p>
<p>writedoc</p>
<p>xs_c (o)</p>
<p>xs_cpp (o)</p>
<p>xs_o (o)</p>
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>ExtUtils::MM_VMS - methods to override UN*X behaviour in ExtUtils::MakeMaker</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Methods always loaded</dt> 
<dd>wraplist</dd>
</dl> 
<dl> 
<dt>Methods</dt> 
<dd>guess_name (override)</dd>
</dl>
<p>find_perl (override)</p>
<p>_fixin_replace_shebang (override)</p>
<p>maybe_command (override)</p>
<p>pasthru (override)</p>
<p>pm_to_blib (override)</p>
<p>perl_script (override)</p>
<p>replace_manpage_separator</p>
<p>init_DEST</p>
<p>init_DIRFILESEP</p>
<p>init_main (override)</p>
<p>init_tools (override)</p>
<p>init_platform (override)</p>
<p>platform_constants</p>
<p>init_VERSION (override)</p>
<p>constants (override)</p>
<p>special_targets</p>
<p>cflags (override)</p>
<p>const_cccmd (override)</p>
<p>tools_other (override)</p>
<p>init_dist (override)</p>
<p>c_o (override)</p>
<p>xs_c (override)</p>
<p>xs_o (override)</p>
<p>_xsbuild_replace_macro (override)</p>
<p>_xsbuild_value (override)</p>
<p>dlsyms (override)</p>
<p>xs_obj_opt</p>
<p>dynamic_lib (override)</p>
<p>xs_make_static_lib (override)</p>
<p>static_lib_pure_cmd (override)</p>
<p>xs_static_lib_is_xs</p>
<p>extra_clean_files</p>
<p>zipfile_target, tarfile_target, shdist_target</p>
<p>install (override)</p>
<p>perldepend (override)</p>
<p>makeaperl (override)</p>
<p>maketext_filter (override)</p>
<p>prefixify (override)</p>
<p>cd</p>
<p>oneliner</p>
<p><b>echo</b></p>
<p>quote_literal</p>
<p>escape_dollarsigns</p>
<p>escape_all_dollarsigns</p>
<p>escape_newlines</p>
<p>max_exec_len</p>
<p>init_linker</p>
<p>catdir (override), catfile (override)</p>
<p>eliminate_macros</p>
<p>fixpath</p>
<p>os_flavor</p>
<p>is_make_type (override)</p>
<p>make_type (override)</p>
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>ExtUtils::MM_VOS - VOS specific subclass of ExtUtils::MM_Unix</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Overridden methods</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>ExtUtils::MM_Win32 - methods to override UN*X behaviour in ExtUtils::MakeMaker</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Overridden methods</dt> 
<dd><b>dlsyms</b></dd>
</dl>
<p>xs_dlsyms_ext</p>
<p>replace_manpage_separator</p>
<p><b>maybe_command</b></p>
<p><b>init_DIRFILESEP</b></p>
<p>init_tools</p>
<p>init_others</p>
<p>init_platform, platform_constants</p>
<p>specify_shell</p>
<p>constants</p>
<p>dep_constants</p>
<p>special_targets</p>
<p>static_lib_pure_cmd</p>
<p>dynamic_lib</p>
<p>extra_clean_files</p>
<p>init_linker</p>
<p>perl_script</p>
<p>quote_dep</p>
<p>xs_obj_opt</p>
<p>pasthru</p>
<p>arch_check (override)</p>
<p>oneliner</p>
<p>cd</p>
<p>max_exec_len</p>
<p>os_flavor</p>
<p>dbgoutflag</p>
<p>cflags</p>
<p>make_type</p> <h3>ExtUtils::MM_Win95 - method to customize MakeMaker for Win9X</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Overridden methods</dt> 
<dd>max_exec_len</dd>
</dl> 
<p>os_flavor</p>
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>ExtUtils::MY - ExtUtils::MakeMaker subclass for customization</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>ExtUtils::MakeMaker - Create a module Makefile</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>How To Write A Makefile.PL</dt> 
 
<dt>Default Makefile Behaviour</dt> 
 
<dt>make test</dt> 
 
<dt>make testdb</dt> 
 
<dt>make install</dt> 
 
<dt>INSTALL_BASE</dt> 
 
<dt>PREFIX and LIB attribute</dt> 
 
<dt>AFS users</dt> 
 
<dt>Static Linking of a new Perl Binary</dt> 
 
<dt>Determination of Perl Library and Installation Locations</dt> 
 
<dt>Which architecture dependent directory?</dt> 
 
<dt>Using Attributes and Parameters</dt> 
<dd>ABSTRACT, ABSTRACT_FROM, AUTHOR, BINARY_LOCATION, BUILD_REQUIRES, C, CCFLAGS, CONFIG, CONFIGURE, CONFIGURE_REQUIRES, DEFINE, DESTDIR, DIR, DISTNAME, DISTVNAME, DLEXT, DL_FUNCS, DL_VARS, EXCLUDE_EXT, EXE_FILES, FIRST_MAKEFILE, FULLPERL, FULLPERLRUN, FULLPERLRUNINST, FUNCLIST, H, IMPORTS, INC, INCLUDE_EXT, INSTALLARCHLIB, INSTALLBIN, INSTALLDIRS, INSTALLMAN1DIR, INSTALLMAN3DIR, INSTALLPRIVLIB, INSTALLSCRIPT, INSTALLSITEARCH, INSTALLSITEBIN, INSTALLSITELIB, INSTALLSITEMAN1DIR, INSTALLSITEMAN3DIR, INSTALLSITESCRIPT, INSTALLVENDORARCH, INSTALLVENDORBIN, INSTALLVENDORLIB, INSTALLVENDORMAN1DIR, INSTALLVENDORMAN3DIR, INSTALLVENDORSCRIPT, INST_ARCHLIB, INST_BIN, INST_LIB, INST_MAN1DIR, INST_MAN3DIR, INST_SCRIPT, LD, LDDLFLAGS, LDFROM, LIB, LIBPERL_A, LIBS, LICENSE, LINKTYPE, MAGICXS, MAKE, MAKEAPERL, MAKEFILE_OLD, MAN1PODS, MAN3PODS, MAP_TARGET, META_ADD, META_MERGE, MIN_PERL_VERSION, MYEXTLIB, NAME, NEEDS_LINKING, NOECHO, NORECURS, NO_META, NO_MYMETA, NO_PACKLIST, NO_PERLLOCAL, NO_VC, OBJECT, OPTIMIZE, PERL, PERL_CORE, PERLMAINCC, PERL_ARCHLIB, PERL_LIB, PERL_MALLOC_OK, PERLPREFIX, PERLRUN, PERLRUNINST, PERL_SRC, PERM_DIR, PERM_RW, PERM_RWX, PL_FILES, PM, PMLIBDIRS, PM_FILTER, POLLUTE, PPM_INSTALL_EXEC, PPM_INSTALL_SCRIPT, PPM_UNINSTALL_EXEC, PPM_UNINSTALL_SCRIPT, PREFIX, PREREQ_FATAL, PREREQ_PM, PREREQ_PRINT, PRINT_PREREQ, SITEPREFIX, SIGN, SKIP, TEST_REQUIRES, TYPEMAPS, VENDORPREFIX, VERBINST, VERSION, VERSION_FROM, VERSION_SYM, XS, XSBUILD, XSMULTI, XSOPT, XSPROTOARG, XS_VERSION</dd> 
<dt>Additional lowercase attributes</dt> 
<dd>clean, depend, dist, dynamic_lib, linkext, macro, postamble, realclean, test, tool_autosplit</dd> 
<dt>Overriding MakeMaker Methods</dt> 
 
<dt>The End Of Cargo Cult Programming</dt> 
<dd>&quot;MAN3PODS =&gt; ' '&quot;</dd> 
<dt>Hintsfile support</dt> 
 
<dt>Distribution Support</dt> 
<dd> <pre>   make distcheck,    make skipcheck,    make distclean,    make veryclean,
   make manifest,    make distdir,   make disttest,    make tardist,   
make dist,    make uutardist,    make shdist,    make zipdist,    make ci
    </pre> </dd> 
<dt>Module Meta-Data (META and MYMETA)</dt> 
 
<dt>Disabling an extension</dt> 
 
<dt>Other Handy Functions</dt> 
<dd>prompt, os_unsupported</dd> 
<dt>Supported versions of Perl</dt> 

</dl> 
<dl> 
<dt>ENVIRONMENT</dt> 
<dd>PERL_MM_OPT, PERL_MM_USE_DEFAULT, PERL_CORE</dd> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>ExtUtils::MakeMaker::Config - Wrapper around Config.pm</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>ExtUtils::MakeMaker::FAQ - Frequently Asked Questions About MakeMaker</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Module Installation</dt> 
<dd>How do I install a module into my home directory?, How do I get MakeMaker and Module::Build to install to the same place?, How do I keep from installing man pages?, How do I use a module without installing it?, How can I organize tests into subdirectories and have them run?, PREFIX vs INSTALL_BASE from Module::Build::Cookbook, Generating *.pm files with substitutions eg of $VERSION</dd> 
<dt>Common errors and problems</dt> 
<dd>&quot;No rule to make target `/usr/lib/perl5/CORE/config.h', needed by `Makefile'&quot;</dd> 
<dt>Philosophy and History</dt> 
<dd>Why not just use &lt;insert other build config tool here&gt;?, What is Module::Build and how does it relate to MakeMaker?, pure perl.	no make, no shell commands, easier to customize, cleaner internals, less cruft</dd> 
<dt>Module Writing</dt> 
<dd>How do I keep my $VERSION up to date without resetting it manually?, What's this <i>META.yml</i> thing and how did it get in my <i>MANIFEST</i>?!, How do I delete everything not in my <i>MANIFEST</i>?, Which tar should I use on Windows?, Which zip should I use on Windows for '[ndg]make zipdist'?</dd> 
<dt>XS</dt> 
<dd>How do I prevent &quot;object version X.XX does not match bootstrap parameter Y.YY&quot; errors?, How do I make two or more XS files coexist in the same directory?, XSMULTI, Separate directories, Bootstrapping</dd>
</dl> 
<dl> 
<dt>DESIGN</dt> 

</dl> <dl> 
<dt>MakeMaker object hierarchy (simplified)</dt> 
 
<dt>MakeMaker object hierarchy (real)</dt> 
 
<dt>The MM_* hierarchy</dt> 

</dl> 
<dl> 
<dt>PATCHING</dt> 
<dd>make a pull request on the MakeMaker github repository, raise a issue on the MakeMaker github repository, file an RT ticket, email makemaker@perl.org</dd> 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>ExtUtils::MakeMaker::Locale - bundled Encode::Locale</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>decode_argv( ), decode_argv( Encode::FB_CROAK ), env( $uni_key ), env( $uni_key =&gt; $uni_value ), reinit( ), reinit( $encoding ), $ENCODING_LOCALE, $ENCODING_LOCALE_FS, $ENCODING_CONSOLE_IN, $ENCODING_CONSOLE_OUT</dd> 
<dt>NOTES</dt> 

</dl> <dl> 
<dt>Windows</dt> 
 
<dt>Mac OS X</dt> 
 
<dt>POSIX (Linux and other Unixes)</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>ExtUtils::MakeMaker::Tutorial - Writing a module with MakeMaker</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>The Mantra</dt> 
 
<dt>The Layout</dt> 
<dd>Makefile.PL, MANIFEST, lib/, t/, Changes, README, INSTALL, MANIFEST.SKIP, bin/</dd>
</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>ExtUtils::Manifest - Utilities to write and check a MANIFEST file</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>FUNCTIONS</dt> 

</dl> <dl> 
<dt>mkmanifest</dt> 

</dl> 
<dl> 
<dt>manifind</dt> 
 
<dt>manicheck</dt> 
 
<dt>filecheck</dt> 
 
<dt>fullcheck</dt> 
 
<dt>skipcheck</dt> 
 
<dt>maniread</dt> 
 
<dt>maniskip</dt> 
 
<dt>manicopy</dt> 
 
<dt>maniadd</dt> 
 
<dt>MANIFEST</dt> 
 
<dt>MANIFEST.SKIP</dt> 
<dd>#!include_default, #!include /Path/to/another/manifest.skip</dd> 
<dt>EXPORT_OK</dt> 
 
<dt>GLOBAL VARIABLES</dt> 
 
<dt>DIAGNOSTICS</dt> 
<dd>&quot;Not in MANIFEST:&quot; <i>file</i>, &quot;Skipping&quot; <i>file</i>, &quot;No such file:&quot; <i>file</i>, &quot;MANIFEST:&quot; <i>$!</i>, &quot;Added to MANIFEST:&quot; <i>file</i></dd> 
<dt>ENVIRONMENT</dt> 
<dd><b>PERL_MM_MANIFEST_DEBUG</b></dd> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>ExtUtils::Miniperl - write the C code for miniperlmain.c and perlmain.c</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>ExtUtils::Mkbootstrap - make a bootstrap file for use by DynaLoader</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>ExtUtils::Mksymlists - write linker options files for dynamic extension</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>DLBASE, DL_FUNCS, DL_VARS, FILE, FUNCLIST, IMPORTS, NAME</dd> 
<dt>AUTHOR</dt> 
 
<dt>REVISION</dt> 

</dl> <h3>ExtUtils::PL2Bat - Batch file creation to run perl scripts on Windows</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>OVERVIEW</dt> 
 
<dt>FUNCTIONS</dt> 

</dl> <dl> 
<dt>pl2bat(%opts)</dt> 
<dd>&quot;in&quot;, &quot;out&quot;, &quot;ntargs&quot;, &quot;otherargs&quot;, &quot;stripsuffix&quot;, &quot;usewarnings&quot;, &quot;update&quot;</dd>
</dl> 
<dl> 
<dt>ACKNOWLEDGEMENTS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl>
<p><b>mkfh()</b></p>
<p>__find_relocations</p> <h3>ExtUtils::Packlist - manage .packlist files</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>USAGE</dt> 
 
<dt>FUNCTIONS</dt> 
<dd><b>new()</b>, <b>read()</b>, <b>write()</b>, <b>validate()</b>, <b>packlist_file()</b></dd> 
<dt>EXAMPLE</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>ExtUtils::ParseXS - converts Perl XS code into C code</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>EXPORT</dt> 
 
<dt>METHODS</dt> 
<dd>$pxs-&gt;<b>new()</b>, $pxs-&gt;<b>process_file()</b>, filename, <b>C++</b>, <b>hiertype</b>, <b>except</b>, <b>typemap</b>, <b>prototypes</b>, <b>versioncheck</b>, <b>linenumbers</b>, <b>optimize</b>, <b>inout</b>, <b>argtypes</b>, <b>s</b>, <b>die_on_error</b>, $pxs-&gt;<b>report_error_count()</b></dd> 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>ExtUtils::ParseXS::Constants - Initialization values for some globals</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>ExtUtils::ParseXS::Eval - Clean package to evaluate code in</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>SUBROUTINES</dt> 

</dl> <dl> 
<dt>$pxs-&gt;eval_output_typemap_code($typemapcode, $other_hashref)</dt> 

</dl> 
<dl> 
<dt>$pxs-&gt;eval_input_typemap_code($typemapcode, $other_hashref)</dt> 
 
<dt>TODO</dt> 

</dl> <h3>ExtUtils::ParseXS::Node - Classes for nodes of an ExtUtils::ParseXS AST</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>ExtUtils::ParseXS::Utilities - Subroutines used with ExtUtils::ParseXS</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>SUBROUTINES</dt> 

</dl> <dl> 
<dt>standard_typemap_locations()</dt> 
<dd>Purpose, Arguments, Return Value</dd>
</dl> 
<dl> 
<dt>trim_whitespace()</dt> 
<dd>Purpose, Argument, Return Value</dd> 
<dt>C_string()</dt> 
<dd>Purpose, Arguments, Return Value</dd> 
<dt>valid_proto_string()</dt> 
<dd>Purpose, Arguments, Return Value</dd> 
<dt>process_typemaps()</dt> 
<dd>Purpose, Arguments, Return Value</dd> 
<dt>&quot;map_type($self, $type, $varname)&quot;</dt> 
 
<dt>standard_XS_defs()</dt> 
<dd>Purpose, Arguments, Return Value</dd> 
<dt>analyze_preprocessor_statement()</dt> 
<dd>Purpose, Arguments</dd> 
<dt>set_cond()</dt> 
<dd>Purpose, Arguments, Return Value</dd> 
<dt>current_line_number()</dt> 
<dd>Purpose, Arguments, Return Value</dd> 
<dt>Error handling methods</dt> 
<dd>&quot;$self-&gt;Warn(@messages)&quot;, &quot;$self-&gt;blurt(@messages)&quot;, &quot;$self-&gt;death(@messages)&quot;, &quot;$self-&gt;WarnHint(@messages, $hints)&quot;</dd> 
<dt>check_conditional_preprocessor_statements()</dt> 
<dd>Purpose, Arguments, Return Value</dd> 
<dt>escape_file_for_line_directive()</dt> 
<dd>Purpose, Arguments, Return Value</dd> 
<dt>&quot;report_typemap_failure&quot;</dt> 
<dd>Purpose, Arguments, Return Value</dd>
</dl> <h3>ExtUtils::Typemaps - Read/Write/Modify Perl/XS typemap files</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
 
<dt>new</dt> 
 
<dt>file</dt> 
 
<dt>add_typemap</dt> 
 
<dt>add_inputmap</dt> 
 
<dt>add_outputmap</dt> 
 
<dt>add_string</dt> 
 
<dt>remove_typemap</dt> 
 
<dt>remove_inputmap</dt> 
 
<dt>remove_outputmap</dt> 
 
<dt>get_typemap</dt> 
 
<dt>get_inputmap</dt> 
 
<dt>get_outputmap</dt> 
 
<dt>write</dt> 
 
<dt>as_string</dt> 
 
<dt>as_embedded_typemap</dt> 
 
<dt>merge</dt> 
 
<dt>is_empty</dt> 
 
<dt>list_mapped_ctypes</dt> 
 
<dt>_get_typemap_hash</dt> 
 
<dt>_get_inputmap_hash</dt> 
 
<dt>_get_outputmap_hash</dt> 
 
<dt>_get_prototype_hash</dt> 
 
<dt>clone</dt> 
 
<dt>tidy_type</dt> 
 
<dt>CAVEATS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT &amp; LICENSE</dt> 

</dl> <h3>ExtUtils::Typemaps::Cmd - Quick commands for handling typemaps</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>EXPORTED FUNCTIONS</dt> 

</dl> <dl> 
<dt>embeddable_typemap</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT &amp; LICENSE</dt> 

</dl> <h3>ExtUtils::Typemaps::InputMap - Entry in the INPUT section of a typemap</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
 
<dt>new</dt> 
 
<dt>code</dt> 
 
<dt>xstype</dt> 
 
<dt>cleaned_code</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT &amp; LICENSE</dt> 

</dl> <h3>ExtUtils::Typemaps::OutputMap - Entry in the OUTPUT section of a typemap</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
 
<dt>new</dt> 
 
<dt>code</dt> 
 
<dt>xstype</dt> 
 
<dt>cleaned_code</dt> 
 
<dt>targetable_legacy</dt> 
 
<dt>targetable</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT &amp; LICENSE</dt> 

</dl> <h3>ExtUtils::Typemaps::Type - Entry in the TYPEMAP section of a typemap</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
 
<dt>new</dt> 
 
<dt>proto</dt> 
 
<dt>xstype</dt> 
 
<dt>ctype</dt> 
 
<dt>tidy_ctype</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT &amp; LICENSE</dt> 

</dl> <h3>ExtUtils::testlib - add blib/* directories to @INC</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>Fatal - Replace functions with equivalents which succeed or die</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>BEST PRACTICE</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>DIAGNOSTICS</dt> 
<dd>Bad subroutine name for Fatal: %s, %s is not a Perl subroutine, %s is neither a builtin, nor a Perl subroutine, Cannot make the non-overridable %s fatal, Internal error: %s</dd> 
<dt>BUGS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Fcntl - various flag constants and helper functions from C's fcntl.h</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>EXPORTED SYMBOLS</dt> 

</dl> <dl> 
<dt>Default exports and export tags</dt> 
<dd>&quot;:DEFAULT&quot;, &quot;:flock&quot;, &quot;:mode&quot;, &quot;:seek&quot;, &quot;:Fcompat&quot;</dd> 
<dt>Symbols for use with &quot;fcntl&quot;</dt> 
<dd>&quot;F_ALLOCSP&quot;, &quot;F_ALLOCSP64&quot;, &quot;F_DUP2FD&quot;, &quot;F_DUPFD&quot;, &quot;F_FREESP&quot;, &quot;F_FREESP64&quot;, &quot;F_FSYNC&quot;, &quot;F_FSYNC64&quot;, &quot;F_GETFD&quot;, &quot;FD_CLOEXEC&quot;, &quot;F_GETFL&quot;, &quot;F_GETLEASE&quot;, &quot;F_RDLCK&quot;, &quot;F_WRLCK&quot;, &quot;F_UNLCK&quot;, &quot;F_GETLK&quot;, &quot;F_GETLK64&quot;, &quot;F_GETOWN&quot;, &quot;F_GETPIPE_SZ&quot;, &quot;F_GETSIG&quot;, &quot;F_NOTIFY&quot;, &quot;DN_ACCESS&quot;, &quot;DN_ATTRIB&quot;, &quot;DN_CREATE&quot;, &quot;DN_DELETE&quot;, &quot;DN_MODIFY&quot;, &quot;DN_MULTISHOT&quot;, &quot;DN_RENAME&quot;, &quot;F_SETFD&quot;, &quot;F_SETFL&quot;, &quot;F_SETLEASE&quot;, &quot;F_RDLCK&quot;, &quot;F_WRLCK&quot;, &quot;F_UNLCK&quot;, &quot;F_SETLK&quot;, &quot;F_SETLK64&quot;, &quot;F_SETLKW&quot;, &quot;F_SETLKW64&quot;, &quot;F_SETOWN&quot;, &quot;F_SETPIPE_SZ&quot;, &quot;F_SETSIG&quot;, &quot;F_SHARE&quot;, &quot;F_UNSHARE&quot;, &quot;F_COMPAT&quot;, &quot;F_EXLCK&quot;, &quot;F_NODNY&quot;, &quot;F_POSIX&quot;, &quot;F_RDACC&quot;, &quot;F_RDDNY&quot;, &quot;F_RWACC&quot;, &quot;F_RWDNY&quot;, &quot;F_SHLCK&quot;, &quot;F_WRACC&quot;, &quot;F_WRDNY&quot;</dd> 
<dt>Symbols for use with &quot;flock&quot;</dt> 
<dd>&quot;LOCK_EX&quot;, &quot;LOCK_MAND&quot;, &quot;LOCK_NB&quot;, &quot;LOCK_READ&quot;, &quot;LOCK_RW&quot;, &quot;LOCK_SH&quot;, &quot;LOCK_UN&quot;, &quot;LOCK_WRITE&quot;</dd> 
<dt>Symbols for use with &quot;sysopen&quot;</dt> 
<dd>&quot;O_ACCMODE&quot;, &quot;O_ALIAS&quot;, &quot;O_ALT_IO&quot;, &quot;O_APPEND&quot;, &quot;O_ASYNC&quot;, &quot;O_BINARY&quot;, &quot;O_CREAT&quot;, &quot;O_DEFER&quot;, &quot;O_DIRECT&quot;, &quot;O_DIRECTORY&quot;, &quot;O_DSYNC&quot;, &quot;O_EVTONLY&quot;, &quot;O_EXCL&quot;, &quot;O_EXLOCK&quot;, &quot;O_IGNORE_CTTY&quot;, &quot;O_LARGEFILE&quot;, &quot;O_NDELAY&quot;, &quot;O_NOATIME&quot;, &quot;O_NOCTTY&quot;, &quot;O_NOFOLLOW&quot;, &quot;O_NOINHERIT&quot;, &quot;O_NOLINK&quot;, &quot;O_NONBLOCK&quot;, &quot;O_NOSIGPIPE&quot;, &quot;O_NOTRANS&quot;, &quot;O_RANDOM&quot;, &quot;O_RAW&quot;, &quot;O_RDONLY&quot;, &quot;O_RDWR&quot;, &quot;O_RSRC&quot;, &quot;O_RSYNC&quot;, &quot;O_SEQUENTIAL&quot;, &quot;O_SHLOCK&quot;, &quot;O_SYMLINK&quot;, &quot;O_SYNC&quot;, &quot;O_TEMPORARY&quot;, &quot;O_TEXT&quot;, &quot;O_TMPFILE&quot;, &quot;O_TRUNC&quot;, &quot;O_TTY_INIT&quot;, &quot;O_WRONLY&quot;, &quot;FAPPEND&quot;, &quot;FASYNC&quot;, &quot;FCREAT&quot;, &quot;FDEFER&quot;, &quot;FDSYNC&quot;, &quot;FEXCL&quot;, &quot;FLARGEFILE&quot;, &quot;FNDELAY&quot;, &quot;FNONBLOCK&quot;, &quot;FRSYNC&quot;, &quot;FSYNC&quot;, &quot;FTRUNC&quot;</dd> 
<dt>Symbols for use with &quot;seek&quot; and &quot;sysseek&quot;</dt> 
<dd>&quot;SEEK_CUR&quot;, &quot;SEEK_END&quot;, &quot;SEEK_SET&quot;</dd> 
<dt>Symbols for use with &quot;stat&quot; and &quot;chmod&quot;</dt> 
<dd>&quot;S_ENFMT&quot;, &quot;S_IEXEC&quot;, &quot;S_IFBLK&quot;, &quot;S_IFCHR&quot;, &quot;S_IFDIR&quot;, &quot;S_IFIFO&quot;, &quot;S_IFLNK&quot;, &quot;S_IFMT&quot;, &quot;_S_IFMT&quot;, &quot;S_IFREG&quot;, &quot;S_IFSOCK&quot;, &quot;S_IFWHT&quot;, &quot;S_IMODE&quot;, &quot;S_IREAD&quot;, &quot;S_IRGRP&quot;, &quot;S_IROTH&quot;, &quot;S_IRUSR&quot;, &quot;S_IRWXG&quot;, &quot;S_IRWXO&quot;, &quot;S_IRWXU&quot;, &quot;S_ISBLK&quot;, &quot;S_ISCHR&quot;, &quot;S_ISDIR&quot;, &quot;S_ISFIFO&quot;, &quot;S_ISGID&quot;, &quot;S_ISLNK&quot;, &quot;S_ISREG&quot;, &quot;S_ISSOCK&quot;, &quot;S_ISTXT&quot;, &quot;S_ISUID&quot;, &quot;S_ISVTX&quot;, &quot;S_ISWHT&quot;, &quot;S_IWGRP&quot;, &quot;S_IWOTH&quot;, &quot;S_IWRITE&quot;, &quot;S_IWUSR&quot;, &quot;S_IXGRP&quot;, &quot;S_IXOTH&quot;, &quot;S_IXUSR&quot;</dd>
</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>APPENDIX A</dt> 

</dl> <h3>File::Basename - Parse file paths into directory, filename and suffix.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl>
<p>&quot;fileparse&quot;</p>
<p>&quot;basename&quot;</p>
<p>&quot;dirname&quot;</p>
<p>&quot;fileparse_set_fstype&quot;</p>
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>File::Compare - Compare files or filehandles</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>RETURN</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>File::Copy - Copy files or filehandles</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>copy , move , syscopy , rmscopy($from,$to[,$date_flag])</dd> 
<dt>RETURN</dt> 
 
<dt>NOTES</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>File::DosGlob - DOS like globbing and then some</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>EXPORTS (by request only)</dt> 
 
<dt>BUGS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>HISTORY</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>File::Fetch - A generic file fetching mechanism</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>ACCESSORS</dt> 
<dd>$ff-&gt;uri, $ff-&gt;scheme, $ff-&gt;host, $ff-&gt;vol, $ff-&gt;share, $ff-&gt;path, $ff-&gt;file, $ff-&gt;file_default</dd>
</dl>
<p>$ff-&gt;output_file</p>
<dl> 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>$ff = File::Fetch-&gt;new( uri =&gt; 'http://some.where.com/dir/file.txt' );</dt> 

</dl> 
<dl> 
<dt>$where = $ff-&gt;fetch( [to =&gt; /my/output/dir/ | \$scalar] )</dt> 
 
<dt>$ff-&gt;error([BOOL])</dt> 
 
<dt>HOW IT WORKS</dt> 
 
<dt>GLOBAL VARIABLES</dt> 

</dl> <dl> 
<dt>$File::Fetch::FROM_EMAIL</dt> 
 
<dt>$File::Fetch::USER_AGENT</dt> 
 
<dt>$File::Fetch::FTP_PASSIVE</dt> 
 
<dt>$File::Fetch::TIMEOUT</dt> 
 
<dt>$File::Fetch::WARN</dt> 
 
<dt>$File::Fetch::DEBUG</dt> 
 
<dt>$File::Fetch::BLACKLIST</dt> 
 
<dt>$File::Fetch::METHOD_FAIL</dt> 

</dl> 
<dl> 
<dt>MAPPING</dt> 
 
<dt>FREQUENTLY ASKED QUESTIONS</dt> 

</dl> <dl> 
<dt>So how do I use a proxy with File::Fetch?</dt> 
 
<dt>I used 'lynx' to fetch a file, but its contents is all wrong!</dt> 
 
<dt>Files I'm trying to fetch have reserved characters or non-ASCII characters in them. What do I do?</dt> 

</dl> 
<dl> 
<dt>TODO</dt> 
<dd>Implement $PREFER_BIN</dd> 
<dt>BUG REPORTS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>File::Find - Traverse a directory tree.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd><b>find</b>, <b>finddepth</b></dd>
</dl> <dl> 
<dt>%options</dt> 
<dd>&quot;wanted&quot;, &quot;bydepth&quot;, &quot;preprocess&quot;, &quot;postprocess&quot;, &quot;follow&quot;, &quot;follow_fast&quot;, &quot;follow_skip&quot;, &quot;dangling_symlinks&quot;, &quot;no_chdir&quot;, &quot;untaint&quot;, &quot;untaint_pattern&quot;, &quot;untaint_skip&quot;</dd> 
<dt>The wanted function</dt> 
<dd>$File::Find::dir is the current directory name,, $_ is the current filename within that directory, $File::Find::name is the complete pathname to the file</dd>
</dl> 
<dl> 
<dt>WARNINGS</dt> 
 
<dt>BUGS AND CAVEATS</dt> 
<dd>$dont_use_nlink, Symlinks</dd> 
<dt>HISTORY</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>File::Glob - Perl extension for BSD glob routine</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>META CHARACTERS</dt> 
 
<dt>EXPORTS</dt> 
 
<dt>POSIX FLAGS</dt> 
<dd>&quot;GLOB_ERR&quot;, &quot;GLOB_LIMIT&quot;, &quot;GLOB_MARK&quot;, &quot;GLOB_NOCASE&quot;, &quot;GLOB_NOCHECK&quot;, &quot;GLOB_NOSORT&quot;, &quot;GLOB_BRACE&quot;, &quot;GLOB_NOMAGIC&quot;, &quot;GLOB_QUOTE&quot;, &quot;GLOB_TILDE&quot;, &quot;GLOB_CSH&quot;, &quot;GLOB_ALPHASORT&quot;</dd>
</dl> 
<dl> 
<dt>DIAGNOSTICS</dt> 
<dd>&quot;GLOB_NOSPACE&quot;, &quot;GLOB_ABEND&quot;</dd> 
<dt>NOTES</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>File::GlobMapper - Extend File Glob to Allow Input and Output Files</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Behind The Scenes</dt> 
 
<dt>Limitations</dt> 
 
<dt>Input File Glob</dt> 
<dd><b>~</b>, <b>~user</b>, <b>.</b>, <b>*</b>, <b>?</b>, <b>\</b>, <b>[]</b>, <b>{,}</b>, <b>()</b></dd> 
<dt>Output File Glob</dt> 
<dd>&quot;*&quot;, #1</dd> 
<dt>Returned Data</dt> 

</dl> 
<dl> 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>A Rename script</dt> 
 
<dt>A few example globmaps</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>File::Path - Create or remove directory trees</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>make_path( $dir1, $dir2, .... ), make_path( $dir1, $dir2, ...., \%opts ), mode =&gt; $num, chmod =&gt; $num, verbose =&gt; $bool, error =&gt; \$err, owner =&gt; $owner, user =&gt; $owner, uid =&gt; $owner, group =&gt; $group, mkpath( $dir ), mkpath( $dir, $verbose, $mode ), mkpath( [$dir1, $dir2,...], $verbose, $mode ), mkpath( $dir1, $dir2,..., \%opt ), remove_tree( $dir1, $dir2, .... ), remove_tree( $dir1, $dir2, ...., \%opts ), verbose =&gt; $bool, safe =&gt; $bool, keep_root =&gt; $bool, result =&gt; \$res, error =&gt; \$err, rmtree( $dir ), rmtree( $dir, $verbose, $safe ), rmtree( [$dir1, $dir2,...], $verbose, $safe ), rmtree( $dir1, $dir2,..., \%opt )</dd>
</dl> <dl> 
<dt>ERROR HANDLING</dt> 
<dd><b>NOTE:</b></dd> 
<dt>NOTES</dt> 
<dd>&lt;http://cve.circl.lu/cve/CVE-2004-0452&gt;, &lt;http://cve.circl.lu/cve/CVE-2005-0448&gt;</dd>
</dl> 
<dl> 
<dt>DIAGNOSTICS</dt> 
<dd>mkdir [path]: [errmsg] (SEVERE), No root path(s) specified, No such file or directory, cannot fetch initial working directory: [errmsg], cannot stat initial working directory: [errmsg], cannot chdir to [dir]: [errmsg], directory [dir] changed before chdir, expected dev=[n] ino=[n], actual dev=[n] ino=[n], aborting. (FATAL), cannot make directory [dir] read+writeable: [errmsg], cannot read [dir]: [errmsg], cannot reset chmod [dir]: [errmsg], cannot remove [dir] when cwd is [dir], cannot chdir to [parent-dir] from [child-dir]: [errmsg], aborting. (FATAL), cannot stat prior working directory [dir]: [errmsg], aborting. (FATAL), previous directory [parent-dir] changed before entering [child-dir], expected dev=[n] ino=[n], actual dev=[n] ino=[n], aborting. (FATAL), cannot make directory [dir] writeable: [errmsg], cannot remove directory [dir]: [errmsg], cannot restore permissions of [dir] to [0nnn]: [errmsg], cannot make file [file] writeable: [errmsg], cannot unlink file [file]: [errmsg], cannot restore permissions of [file] to [0nnn]: [errmsg], unable to map [owner] to a uid, ownership not changed&quot;);, unable to map [group] to a gid, group ownership not changed</dd> 
<dt>SEE ALSO</dt> 
 
<dt>BUGS AND LIMITATIONS</dt> 

</dl> <dl> 
<dt>MULTITHREADED APPLICATIONS</dt> 
 
<dt>NFS Mount Points</dt> 
 
<dt>REPORTING BUGS</dt> 

</dl> 
<dl> 
<dt>ACKNOWLEDGEMENTS</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>CONTRIBUTORS</dt> 
<dd>&lt;<i>bulkdd@cpan.org</i>&gt;, Charlie Gonzalez &lt;<i>itcharlie@cpan.org</i>&gt;, Craig A. Berry &lt;<i>craigberry@mac.com</i>&gt;, James E Keenan &lt;<i>jkeenan@cpan.org</i>&gt;, John Lightsey &lt;<i>john@perlsec.org</i>&gt;, Nigel Horne &lt;<i>njh@bandsman.co.uk</i>&gt;, Richard Elberger &lt;<i>riche@cpan.org</i>&gt;, Ryan Yee &lt;<i>ryee@cpan.org</i>&gt;, Skye Shaw &lt;<i>shaw@cpan.org</i>&gt;, Tom Lutz &lt;<i>tommylutz@gmail.com</i>&gt;, Will Sheppard &lt;<i>willsheppard@github</i>&gt;</dd> 
<dt>COPYRIGHT</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>File::Spec - portably perform operations on file names</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
<dd>canonpath , catdir , catfile , curdir , devnull , rootdir , tmpdir , updir , no_upwards, case_tolerant, file_name_is_absolute, path , join , splitpath , splitdir <br/> , <b>catpath()</b>, abs2rel , <b>rel2abs()</b></dd> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>File::Spec::AmigaOS - File::Spec for AmigaOS</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
<dd>tmpdir</dd>
</dl>
<p>file_name_is_absolute</p> <h3>File::Spec::Cygwin - methods for Cygwin file specs</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl>
<p>canonpath</p>
<p>file_name_is_absolute</p>
<p>tmpdir (override)</p>
<p>case_tolerant</p>
<dl> 
<dt>COPYRIGHT</dt> 

</dl> <h3>File::Spec::Epoc - methods for Epoc file specs</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl>
<p><b>canonpath()</b></p>
<dl> 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>File::Spec::Functions - portably perform operations on file names</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Exports</dt> 

</dl> 
<dl> 
<dt>COPYRIGHT</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>File::Spec::Mac - File::Spec for Mac OS (Classic)</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
<dd>canonpath</dd>
</dl>
<p><b>catdir()</b></p>
<p>catfile</p>
<p>curdir</p>
<p>devnull</p>
<p>rootdir</p>
<p>tmpdir</p>
<p>updir</p>
<p>file_name_is_absolute</p>
<p>path</p>
<p>splitpath</p>
<p>splitdir</p>
<p>catpath</p>
<p>abs2rel</p>
<p>rel2abs</p>
<dl> 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>File::Spec::OS2 - methods for OS/2 file specs</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>tmpdir, splitpath</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>File::Spec::Unix - File::Spec for Unix, base for other File::Spec modules</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
<dd><b>canonpath()</b></dd>
</dl>
<p><b>catdir()</b></p>
<p>catfile</p>
<p>curdir</p>
<p>devnull</p>
<p>rootdir</p>
<p>tmpdir</p>
<p>updir</p>
<p>no_upwards</p>
<p>case_tolerant</p>
<p>file_name_is_absolute</p>
<p>path</p>
<p>join</p>
<p>splitpath</p>
<p>splitdir</p>
<p><b>catpath()</b></p>
<p>abs2rel</p>
<p><b>rel2abs()</b></p>
<dl> 
<dt>COPYRIGHT</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>File::Spec::VMS - methods for VMS file specs</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl>
<p>canonpath (override)</p>
<p>catdir (override)</p>
<p>catfile (override)</p>
<p>curdir (override)</p>
<p>devnull (override)</p>
<p>rootdir (override)</p>
<p>tmpdir (override)</p>
<p>updir (override)</p>
<p>case_tolerant (override)</p>
<p>path (override)</p>
<p>file_name_is_absolute (override)</p>
<p>splitpath (override)</p>
<p>splitdir (override)</p>
<p>catpath (override)</p>
<p>abs2rel (override)</p>
<p>rel2abs (override)</p>
<dl> 
<dt>COPYRIGHT</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>File::Spec::Win32 - methods for Win32 file specs</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>devnull</dd>
</dl>
<p>tmpdir</p>
<p>case_tolerant</p>
<p>file_name_is_absolute</p>
<p>catfile</p>
<p>canonpath</p>
<p>splitpath</p>
<p>splitdir</p>
<p>catpath</p>
<dl> 
<dt>Note For File::Spec::Win32 Maintainers</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>File::Temp - return name and handle of a temporary file safely</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>PORTABILITY</dt> 
 
<dt>OBJECT-ORIENTED INTERFACE</dt> 
<dd><b>new</b>, <b>newdir</b>, <b>filename</b>, <b>dirname</b>, <b>unlink_on_destroy</b>, <b>DESTROY</b></dd> 
<dt>FUNCTIONS</dt> 
<dd><b>tempfile</b>, <b>tempdir</b></dd> 
<dt>MKTEMP FUNCTIONS</dt> 
<dd><b>mkstemp</b>, <b>mkstemps</b>, <b>mkdtemp</b>, <b>mktemp</b></dd> 
<dt>POSIX FUNCTIONS</dt> 
<dd><b>tmpnam</b>, <b>tmpfile</b></dd> 
<dt>ADDITIONAL FUNCTIONS</dt> 
<dd><b>tempnam</b></dd> 
<dt>UTILITY FUNCTIONS</dt> 
<dd><b>unlink0</b>, <b>cmpstat</b>, <b>unlink1</b>, <b>cleanup</b></dd> 
<dt>PACKAGE VARIABLES</dt> 
<dd><b>safe_level</b>, STANDARD, MEDIUM, HIGH, TopSystemUID, <b>$KEEP_ALL</b><b></b>, <b></b><b>$DEBUG</b><b></b></dd> 
<dt>WARNING</dt> 

</dl> <dl> 
<dt>Temporary files and NFS</dt> 
 
<dt>Forking</dt> 
 
<dt>Directory removal</dt> 
 
<dt>Taint mode</dt> 
 
<dt>BINMODE</dt> 

</dl> 
<dl> 
<dt>HISTORY</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>CONTRIBUTORS</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>File::stat - by-name interface to Perl's built-in <b>stat()</b> functions</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>BUGS</dt> 
 
<dt>ERRORS</dt> 
<dd>-%s is not implemented on a File::stat object</dd> 
<dt>WARNINGS</dt> 
<dd>File::stat ignores use filetest 'access', File::stat ignores VMS ACLs</dd> 
<dt>NOTE</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>FileCache - keep more files open than the system permits</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>cacheout EXPR, cacheout MODE, EXPR</dd> 
<dt>CAVEATS</dt> 
 
<dt>BUGS</dt> 

</dl> <h3>FileHandle - supply object methods for filehandles</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>$fh-&gt;print, $fh-&gt;printf, $fh-&gt;getline, $fh-&gt;getlines</dd> 
<dt>SEE ALSO</dt> 

</dl> <h3>Filter::Simple - Simplified source filtering</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>The Problem</dt> 
 
<dt>A Solution</dt> 
 
<dt>Disabling or changing &lt;no&gt; behaviour</dt> 
 
<dt>All-in-one interface</dt> 
 
<dt>Filtering only specific components of source code</dt> 
<dd>&quot;code&quot;, &quot;code_no_comments&quot;, &quot;executable&quot;, &quot;executable_no_comments&quot;, &quot;quotelike&quot;, &quot;string&quot;, &quot;regex&quot;, &quot;all&quot;</dd> 
<dt>Filtering only the code parts of source code</dt> 
 
<dt>Using Filter::Simple with an explicit &quot;import&quot; subroutine</dt> 
 
<dt>Using Filter::Simple and Exporter together</dt> 
 
<dt>How it works</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>CONTACT</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>Filter::Util::Call - Perl Source Filter Utility Module</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt><b>use Filter::Util::Call</b></dt> 
 
<dt><b>import()</b></dt> 
 
<dt><b>filter_add()</b></dt> 
 
<dt><b>filter() and anonymous sub</b></dt> 
<dd><b>$_</b><b></b>, <b></b><b>$status</b><b></b>, <b>filter_read</b> and <b>filter_read_exact</b>, <b>filter_del</b>, <i>real_import</i>, <i></i><b><i>unimport()</i></b><i></i></dd>
</dl> 
<dl> 
<dt>LIMITATIONS</dt> 
<dd>__DATA__ is ignored, Max. codesize limited to 32-bit</dd> 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>Example 1: A simple filter.</dt> 
 
<dt>Example 2: Using the context</dt> 
 
<dt>Example 3: Using the context within the filter</dt> 
 
<dt>Example 4: Using filter_del</dt> 

</dl> 
<dl> 
<dt>Filter::Simple</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>DATE</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>FindBin - Locate directory of original Perl script</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>EXPORTABLE VARIABLES</dt> 
<dd>$Bin or $Dir, $Script, $RealBin or $RealDir, $RealScript</dd> 
<dt>KNOWN ISSUES</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>GDBM_File - Perl5 access to the gdbm library.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Tie</dt> 
<dd><b>GDBM_READER</b>, <b>GDBM_WRITER</b>, <b>GDBM_WRCREAT</b>, <b>GDBM_NEWDB</b></dd>
</dl> 
<dl> 
<dt>STATIC METHODS</dt> 

</dl> <dl> 
<dt>GDBM_version</dt> 
<dd>1 - exact guess, 2 - approximate, 3 - rough guess</dd>
</dl> 
<dl> 
<dt>ERROR HANDLING</dt> 

</dl> <dl> 
<dt>$GDBM_File::gdbm_errno</dt> 
 
<dt>gdbm_check_syserr</dt> 

</dl> 
<dl> 
<dt>DATABASE METHODS</dt> 

</dl> <dl> 
<dt>close</dt> 
 
<dt>errno</dt> 
 
<dt>syserrno</dt> 
 
<dt>strerror</dt> 
 
<dt>clear_error</dt> 
 
<dt>needs_recovery</dt> 
 
<dt>reorganize</dt> 
 
<dt>sync</dt> 
 
<dt>count</dt> 
 
<dt>flags</dt> 
 
<dt>dbname</dt> 
 
<dt>cache_size</dt> 
 
<dt>block_size</dt> 
 
<dt>sync_mode</dt> 
 
<dt>centfree</dt> 
 
<dt>coalesce</dt> 
 
<dt>mmap</dt> 
 
<dt>mmapsize</dt> 
 
<dt>recover</dt> 
<dd>err =&gt; sub { ... }, backup =&gt; \$str, max_failed_keys =&gt; $n, max_failed_buckets =&gt; $n, max_failures =&gt; $n, stat =&gt; \%hash, recovered_keys, recovered_buckets, failed_keys, failed_buckets</dd> 
<dt>convert</dt> 
 
<dt>dump</dt> 
<dd><b>binary</b> =&gt; 1, <b>mode</b> =&gt; <i>MODE</i>, <b>overwrite</b> =&gt; 1</dd> 
<dt>load</dt> 
<dd><b>replace</b> =&gt; 1, <b>restore_mode</b> =&gt; 0 | 1, <b>restore_owner</b> =&gt; 0 | 1, <b>strict_errors</b> =&gt; 1</dd>
</dl> 
<dl> 
<dt>CRASH TOLERANCE</dt> 

</dl> <dl> 
<dt>crash_tolerance_status</dt> 
 
<dt>failure_atomic</dt> 
 
<dt>latest_snapshot</dt> 
<dd>GDBM_SNAPSHOT_BAD, GDBM_SNAPSHOT_ERR, GDBM_SNAPSHOT_SAME, GDBM_SNAPSHOT_SUSPICIOUS</dd>
</dl> 
<dl> 
<dt>AVAILABILITY</dt> 
 
<dt>SECURITY AND PORTABILITY</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Getopt::Long - Extended processing of command line options</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Command Line Options, an Introduction</dt> 
 
<dt>Getting Started with Getopt::Long</dt> 

</dl> <dl> 
<dt>Simple options</dt> 
 
<dt>A little bit less simple options</dt> 
 
<dt>Mixing command line option with other arguments</dt> 
 
<dt>Options with values</dt> 
 
<dt>Options with multiple values</dt> 
 
<dt>Options with hash values</dt> 
 
<dt>User-defined subroutines to handle options</dt> 
 
<dt>Options with multiple names</dt> 
 
<dt>Case and abbreviations</dt> 
 
<dt>Summary of Option Specifications</dt> 
<dd>!, +, s, i, o, f, : <i>type</i> [ <i>desttype</i> ], : <i>number</i> [ <i>desttype</i> ], : + [ <i>desttype</i> ]</dd>
</dl> 
<dl> 
<dt>Advanced Possibilities</dt> 

</dl> <dl> 
<dt>Object oriented interface</dt> 
 
<dt>Callback object</dt> 
<dd>name, given</dd> 
<dt>Thread Safety</dt> 
 
<dt>Documentation and help texts</dt> 
 
<dt>Parsing options from an arbitrary array</dt> 
 
<dt>Parsing options from an arbitrary string</dt> 
 
<dt>Storing options values in a hash</dt> 
 
<dt>Bundling</dt> 
 
<dt>The lonesome dash</dt> 
 
<dt>Argument callback</dt> 

</dl> 
<dl> 
<dt>Configuring Getopt::Long</dt> 
<dd>default, posix_default, auto_abbrev, getopt_compat, gnu_compat, gnu_getopt, require_order, permute, bundling (default: disabled), bundling_override (default: disabled), ignore_case (default: enabled), ignore_case_always (default: disabled), auto_version (default:disabled), auto_help (default:disabled), pass_through (default: disabled), prefix, prefix_pattern, long_prefix_pattern, debug (default: disabled)</dd> 
<dt>Exportable Methods</dt> 
<dd>VersionMessage, &quot;-message&quot;, &quot;-msg&quot;, &quot;-exitval&quot;, &quot;-output&quot;, HelpMessage</dd> 
<dt>Return values and Errors</dt> 
 
<dt>Legacy</dt> 

</dl> <dl> 
<dt>Default destinations</dt> 
 
<dt>Alternative option starters</dt> 
 
<dt>Configuration variables</dt> 

</dl> 
<dl> 
<dt>Tips and Techniques</dt> 

</dl> <dl> 
<dt>Pushing multiple values in a hash option</dt> 

</dl> 
<dl> 
<dt>Troubleshooting</dt> 

</dl> <dl> 
<dt>GetOptions does not return a false result when an option is not supplied</dt> 
 
<dt>GetOptions does not split the command line correctly</dt> 
 
<dt>Undefined subroutine &amp;main::GetOptions called</dt> 
 
<dt>How do I put a &quot;-?&quot; option into a Getopt::Long?</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND DISCLAIMER</dt> 

</dl> <h3>Getopt::Long::Parser - Getopt::Long object-oriented interface</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CONSTRUCTOR</dt> 
<dd>config</dd> 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>configure</dt> 

</dl> 
<dl> 
<dt>getoptionsfromarray</dt> 
 
<dt>getoptions</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND DISCLAIMER</dt> 

</dl> <h3>Getopt::Std - Process single-character switches with switch clustering</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>&quot;--help&quot; and &quot;--version&quot;</dt> 

</dl> <h3>HTTP::Tiny - A small, simple, correct HTTP/1.1 client</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>new</dt> 
 
<dt>get|head|put|post|patch|delete</dt> 
 
<dt>post_form</dt> 
 
<dt>mirror</dt> 
 
<dt>request</dt> 
 
<dt>www_form_urlencode</dt> 
 
<dt>can_ssl</dt> 
 
<dt>connected</dt> 

</dl> 
<dl> 
<dt>TLS/SSL SUPPORT</dt> 
 
<dt>PROXY SUPPORT</dt> 
 
<dt>LIMITATIONS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 

</dl> <dl> 
<dt>Bugs / Feature Requests</dt> 
 
<dt>Source Code</dt> 

</dl> 
<dl> 
<dt>AUTHORS</dt> 
 
<dt>CONTRIBUTORS</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>Hash::Util - A selection of general-utility hash subroutines</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Restricted hashes</dt> 
<dd><b>lock_keys</b>, <b>unlock_keys</b></dd>
</dl> 
<p><b>lock_keys_plus</b></p>
<p><b>lock_value</b>, <b>unlock_value</b></p>
<p><b>lock_hash</b>, <b>unlock_hash</b></p>
<p><b>lock_hash_recurse</b>, <b>unlock_hash_recurse</b></p>
<p><b>hashref_locked</b>, <b>hash_locked</b></p>
<p><b>hashref_unlocked</b>, <b>hash_unlocked</b></p>
<p><b>legal_keys</b>, <b>hidden_keys</b>, <b>all_keys</b>, <b>hash_seed</b>, <b>hash_value</b>, <b>bucket_info</b>, <b>bucket_stats</b>, <b>bucket_array</b></p>
<p><b>bucket_stats_formatted</b></p>
<p><b>hv_store</b>, <b>hash_traversal_mask</b>, <b>bucket_ratio</b>, <b>used_buckets</b>, <b>num_buckets</b></p>
<dl> 
<dt>Operating on references to hashes</dt> 
<dd>lock_ref_keys, unlock_ref_keys, lock_ref_keys_plus, lock_ref_value, unlock_ref_value, lock_hashref, unlock_hashref, lock_hashref_recurse, unlock_hashref_recurse, hash_ref_unlocked, legal_ref_keys, hidden_ref_keys</dd> 
<dt>CAVEATS</dt> 
 
<dt>BUGS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Hash::Util::FieldHash - Support for Inside-Out Classes</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>FUNCTIONS</dt> 
<dd>id, id_2obj, register, idhash, idhashes, fieldhash, fieldhashes</dd> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>The Inside-out Technique</dt> 
 
<dt>Problems of Inside-out</dt> 
 
<dt>Solutions</dt> 
 
<dt>More Problems</dt> 
 
<dt>The Generic Object</dt> 
 
<dt>How to use Field Hashes</dt> 
 
<dt>Garbage-Collected Hashes</dt> 

</dl> 
<dl> 
<dt>EXAMPLES</dt> 
<dd>init(), first(), last(), name(), &quot;Name_hash&quot;, &quot;Name_id&quot;, &quot;Name_idhash&quot;, &quot;Name_id_reg&quot;, &quot;Name_idhash_reg&quot;, &quot;Name_fieldhash&quot;</dd>
</dl> <dl> 
<dt>Example 1</dt> 
 
<dt>Example 2</dt> 

</dl> 
<dl> 
<dt>GUTS</dt> 

</dl> <dl> 
<dt>The &quot;PERL_MAGIC_uvar&quot; interface for hashes</dt> 
 
<dt>Weakrefs call uvar magic</dt> 
 
<dt>How field hashes work</dt> 
 
<dt>Internal function Hash::Util::FieldHash::_fieldhash</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>I18N::Collate - compare 8-bit scalar data according to the current locale</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>I18N::LangTags - functions for dealing with RFC3066-style language tags</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl>
<p>the function is_language_tag($lang1)</p>
<p>the function extract_language_tags($whatever)</p>
<p>the function same_language_tag($lang1, $lang2)</p>
<p>the function similarity_language_tag($lang1, $lang2)</p>
<p>the function is_dialect_of($lang1, $lang2)</p>
<p>the function super_languages($lang1)</p>
<p>the function locale2language_tag($locale_identifier)</p>
<p>the function encode_language_tag($lang1)</p>
<p>the function alternate_language_tags($lang1)</p>
<p>the function @langs = panic_languages(@accept_languages)</p>
<p>the function implicate_supers( ...languages... ), the function implicate_supers_strictly( ...languages... )</p>
<dl> 
<dt>ABOUT LOWERCASING</dt> 
 
<dt>ABOUT UNICODE PLAINTEXT LANGUAGE TAGS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>I18N::LangTags::Detect - detect the user's language preferences</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>FUNCTIONS</dt> 
 
<dt>ENVIRONMENT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>I18N::LangTags::List -- tags and names for human languages</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>ABOUT LANGUAGE TAGS</dt> 
 
<dt>LIST OF LANGUAGES</dt> 
<dd>{ab} : Abkhazian, {ace} : Achinese, {ach} : Acoli, {ada} : Adangme, {ady} : Adyghe, {aa} : Afar, {afh} : Afrihili, {af} : Afrikaans, [{afa} : Afro-Asiatic (Other)], {ak} : Akan, {akk} : Akkadian, {sq} : Albanian, {ale} : Aleut, [{alg} : Algonquian languages], [{tut} : Altaic (Other)], {am} : Amharic, {i-ami} : Ami, [{apa} : Apache languages], {ar} : Arabic, {arc} : Aramaic, {arp} : Arapaho, {arn} : Araucanian, {arw} : Arawak, {hy} : Armenian, {an} : Aragonese, [{art} : Artificial (Other)], {ast} : Asturian, {as} : Assamese, [{ath} : Athapascan languages], [{aus} : Australian languages], [{map} : Austronesian (Other)], {av} : Avaric, {ae} : Avestan, {awa} : Awadhi, {ay} : Aymara, {az} : Azerbaijani, {ban} : Balinese, [{bat} : Baltic (Other)], {bal} : Baluchi, {bm} : Bambara, [{bai} : Bamileke languages], {bad} : Banda, [{bnt} : Bantu (Other)], {bas} : Basa, {ba} : Bashkir, {eu} : Basque, {btk} : Batak (Indonesia), {bej} : Beja, {be} : Belarusian, {bem} : Bemba, {bn} : Bengali, [{ber} : Berber (Other)], {bho} : Bhojpuri, {bh} : Bihari, {bik} : Bikol, {bin} : Bini, {bi} : Bislama, {bs} : Bosnian, {bra} : Braj, {br} : Breton, {bug} : Buginese, {bg} : Bulgarian, {i-bnn} : Bunun, {bua} : Buriat, {my} : Burmese, {cad} : Caddo, {car} : Carib, {ca} : Catalan, [{cau} : Caucasian (Other)], {ceb} : Cebuano, [{cel} : Celtic (Other)], [{cai} : Central American Indian (Other)], {chg} : Chagatai, [{cmc} : Chamic languages], {ch} : Chamorro, {ce} : Chechen, {chr} : Cherokee, {chy} : Cheyenne, {chb} : Chibcha, {ny} : Chichewa, {zh} : Chinese, {chn} : Chinook Jargon, {chp} : Chipewyan, {cho} : Choctaw, {cu} : Church Slavic, {chk} : Chuukese, {cv} : Chuvash, {cop} : Coptic, {kw} : Cornish, {co} : Corsican, {cr} : Cree, {mus} : Creek, [{cpe} : English-based Creoles and pidgins (Other)], [{cpf} : French-based Creoles and pidgins (Other)], [{cpp} : Portuguese-based Creoles and pidgins (Other)], [{crp} : Creoles and pidgins (Other)], {hr} : Croatian, [{cus} : Cushitic (Other)], {cs} : Czech, {dak} : Dakota, {da} : Danish, {dar} : Dargwa, {day} : Dayak, {i-default} : Default (Fallthru) Language, {del} : Delaware, {din} : Dinka, {dv} : Divehi, {doi} : Dogri, {dgr} : Dogrib, [{dra} : Dravidian (Other)], {dua} : Duala, {nl} : Dutch, {dum} : Middle Dutch (ca.1050-1350), {dyu} : Dyula, {dz} : Dzongkha, {efi} : Efik, {egy} : Ancient Egyptian, {eka} : Ekajuk, {elx} : Elamite, {en} : English, {enm} : Old English (1100-1500), {ang} : Old English (ca.450-1100), {i-enochian} : Enochian (Artificial), {myv} : Erzya, {eo} : Esperanto, {et} : Estonian, {ee} : Ewe, {ewo} : Ewondo, {fan} : Fang, {fat} : Fanti, {fo} : Faroese, {fj} : Fijian, {fi} : Finnish, [{fiu} : Finno-Ugrian (Other)], {fon} : Fon, {fr} : French, {frm} : Middle French (ca.1400-1600), {fro} : Old French (842-ca.1400), {fy} : Frisian, {fur} : Friulian, {ff} : Fulah, {gaa} : Ga, {gd} : Scots Gaelic, {gl} : Gallegan, {lg} : Ganda, {gay} : Gayo, {gba} : Gbaya, {gez} : Geez, {ka} : Georgian, {de} : German, {gmh} : Middle High German (ca.1050-1500), {goh} : Old High German (ca.750-1050), [{gem} : Germanic (Other)], {gil} : Gilbertese, {gon} : Gondi, {gor} : Gorontalo, {got} : Gothic, {grb} : Grebo, {grc} : Ancient Greek, {el} : Modern Greek, {gn} : Guarani, {gu} : Gujarati, {gwi} : Gwich'in, {hai} : Haida, {ht} : Haitian, {ha} : Hausa, {haw} : Hawaiian, {he} : Hebrew, {hz} : Herero, {hil} : Hiligaynon, {him} : Himachali, {hi} : Hindi, {ho} : Hiri Motu, {hit} : Hittite, {hmn} : Hmong, {hu} : Hungarian, {hup} : Hupa, {iba} : Iban, {is} : Icelandic, {io} : Ido, {ig} : Igbo, {ijo} : Ijo, {ilo} : Iloko, [{inc} : Indic (Other)], [{ine} : Indo-European (Other)], {id} : Indonesian, {inh} : Ingush, {ia} : Interlingua (International Auxiliary Language Association), {ie} : Interlingue, {iu} : Inuktitut, {ik} : Inupiaq, [{ira} : Iranian (Other)], {ga} : Irish, {mga} : Middle Irish (900-1200), {sga} : Old Irish (to 900), [{iro} : Iroquoian languages], {it} : Italian, {ja} : Japanese, {jv} : Javanese, {jrb} : Judeo-Arabic, {jpr} : Judeo-Persian, {kbd} : Kabardian, {kab} : Kabyle, {kac} : Kachin, {kl} : Kalaallisut, {xal} : Kalmyk, {kam} : Kamba, {kn} : Kannada, {kr} : Kanuri, {krc} : Karachay-Balkar, {kaa} : Kara-Kalpak, {kar} : Karen, {ks} : Kashmiri, {csb} : Kashubian, {kaw} : Kawi, {kk} : Kazakh, {kha} : Khasi, {km} : Khmer, [{khi} : Khoisan (Other)], {kho} : Khotanese, {ki} : Kikuyu, {kmb} : Kimbundu, {rw} : Kinyarwanda, {ky} : Kirghiz, {i-klingon} : Klingon, {kv} : Komi, {kg} : Kongo, {kok} : Konkani, {ko} : Korean, {kos} : Kosraean, {kpe} : Kpelle, {kro} : Kru, {kj} : Kuanyama, {kum} : Kumyk, {ku} : Kurdish, {kru} : Kurukh, {kut} : Kutenai, {lad} : Ladino, {lah} : Lahnda, {lam} : Lamba, {lo} : Lao, {la} : Latin, {lv} : Latvian, {lb} : Letzeburgesch, {lez} : Lezghian, {li} : Limburgish, {ln} : Lingala, {lt} : Lithuanian, {nds} : Low German, {art-lojban} : Lojban (Artificial), {loz} : Lozi, {lu} : Luba-Katanga, {lua} : Luba-Lulua, {lui} : Luiseno, {lun} : Lunda, {luo} : Luo (Kenya and Tanzania), {lus} : Lushai, {mk} : Macedonian, {mad} : Madurese, {mag} : Magahi, {mai} : Maithili, {mak} : Makasar, {mg} : Malagasy, {ms} : Malay, {ml} : Malayalam, {mt} : Maltese, {mnc} : Manchu, {mdr} : Mandar, {man} : Mandingo, {mni} : Manipuri, [{mno} : Manobo languages], {gv} : Manx, {mi} : Maori, {mr} : Marathi, {chm} : Mari, {mh} : Marshall, {mwr} : Marwari, {mas} : Masai, [{myn} : Mayan languages], {men} : Mende, {mic} : Micmac, {min} : Minangkabau, {i-mingo} : Mingo, [{mis} : Miscellaneous languages], {moh} : Mohawk, {mdf} : Moksha, {mo} : Moldavian, [{mkh} : Mon-Khmer (Other)], {lol} : Mongo, {mn} : Mongolian, {mos} : Mossi, [{mul} : Multiple languages], [{mun} : Munda languages], {nah} : Nahuatl, {nap} : Neapolitan, {na} : Nauru, {nv} : Navajo, {nd} : North Ndebele, {nr} : South Ndebele, {ng} : Ndonga, {ne} : Nepali, {new} : Newari, {nia} : Nias, [{nic} : Niger-Kordofanian (Other)], [{ssa} : Nilo-Saharan (Other)], {niu} : Niuean, {nog} : Nogai, {non} : Old Norse, [{nai} : North American Indian], {no} : Norwegian, {nb} : Norwegian Bokmal, {nn} : Norwegian Nynorsk, [{nub} : Nubian languages], {nym} : Nyamwezi, {nyn} : Nyankole, {nyo} : Nyoro, {nzi} : Nzima, {oc} : Occitan (post 1500), {oj} : Ojibwa, {or} : Oriya, {om} : Oromo, {osa} : Osage, {os} : Ossetian; Ossetic, [{oto} : Otomian languages], {pal} : Pahlavi, {i-pwn} : Paiwan, {pau} : Palauan, {pi} : Pali, {pam} : Pampanga, {pag} : Pangasinan, {pa} : Panjabi, {pap} : Papiamento, [{paa} : Papuan (Other)], {fa} : Persian, {peo} : Old Persian (ca.600-400 B.C.), [{phi} : Philippine (Other)], {phn} : Phoenician, {pon} : Pohnpeian, {pl} : Polish, {pt} : Portuguese, [{pra} : Prakrit languages], {pro} : Old Provencal (to 1500), {ps} : Pushto, {qu} : Quechua, {rm} : Raeto-Romance, {raj} : Rajasthani, {rap} : Rapanui, {rar} : Rarotongan, [{qaa - qtz} : Reserved for local use.], [{roa} : Romance (Other)], {ro} : Romanian, {rom} : Romany, {rn} : Rundi, {ru} : Russian, [{sal} : Salishan languages], {sam} : Samaritan Aramaic, {se} : Northern Sami, {sma} : Southern Sami, {smn} : Inari Sami, {smj} : Lule Sami, {sms} : Skolt Sami, [{smi} : Sami languages (Other)], {sm} : Samoan, {sad} : Sandawe, {sg} : Sango, {sa} : Sanskrit, {sat} : Santali, {sc} : Sardinian, {sas} : Sasak, {sco} : Scots, {sel} : Selkup, [{sem} : Semitic (Other)], {sr} : Serbian, {srr} : Serer, {shn} : Shan, {sn} : Shona, {sid} : Sidamo, {sgn-...} : Sign Languages, {bla} : Siksika, {sd} : Sindhi, {si} : Sinhalese, [{sit} : Sino-Tibetan (Other)], [{sio} : Siouan languages], {den} : Slave (Athapascan), [{sla} : Slavic (Other)], {sk} : Slovak, {sl} : Slovenian, {sog} : Sogdian, {so} : Somali, {son} : Songhai, {snk} : Soninke, {wen} : Sorbian languages, {nso} : Northern Sotho, {st} : Southern Sotho, [{sai} : South American Indian (Other)], {es} : Spanish, {suk} : Sukuma, {sux} : Sumerian, {su} : Sundanese, {sus} : Susu, {sw} : Swahili, {ss} : Swati, {sv} : Swedish, {syr} : Syriac, {tl} : Tagalog, {ty} : Tahitian, [{tai} : Tai (Other)], {tg} : Tajik, {tmh} : Tamashek, {ta} : Tamil, {i-tao} : Tao, {tt} : Tatar, {i-tay} : Tayal, {te} : Telugu, {ter} : Tereno, {tet} : Tetum, {th} : Thai, {bo} : Tibetan, {tig} : Tigre, {ti} : Tigrinya, {tem} : Timne, {tiv} : Tiv, {tli} : Tlingit, {tpi} : Tok Pisin, {tkl} : Tokelau, {tog} : Tonga (Nyasa), {to} : Tonga (Tonga Islands), {tsi} : Tsimshian, {ts} : Tsonga, {i-tsu} : Tsou, {tn} : Tswana, {tum} : Tumbuka, [{tup} : Tupi languages], {tr} : Turkish, {ota} : Ottoman Turkish (1500-1928), {crh} : Crimean Turkish, {tk} : Turkmen, {tvl} : Tuvalu, {tyv} : Tuvinian, {tw} : Twi, {udm} : Udmurt, {uga} : Ugaritic, {ug} : Uighur, {uk} : Ukrainian, {umb} : Umbundu, {und} : Undetermined, {ur} : Urdu, {uz} : Uzbek, {vai} : Vai, {ve} : Venda, {vi} : Vietnamese, {vo} : Volapuk, {vot} : Votic, [{wak} : Wakashan languages], {wa} : Walloon, {wal} : Walamo, {war} : Waray, {was} : Washo, {cy} : Welsh, {wo} : Wolof, {x-...} : Unregistered (Semi-Private Use), {xh} : Xhosa, {sah} : Yakut, {yao} : Yao, {yap} : Yapese, {ii} : Sichuan Yi, {yi} : Yiddish, {yo} : Yoruba, [{ypk} : Yupik languages], {znd} : Zande, [{zap} : Zapotec], {zen} : Zenaga, {za} : Zhuang, {zu} : Zulu, {zun} : Zuni</dd> 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT AND DISCLAIMER</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>I18N::Langinfo - query locale information</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>&quot;-&quot;, &quot;+&quot;, &quot;.&quot;, &quot;_NL_ADDRESS_POSTAL_FMT&quot;, &quot;_NL_ADDRESS_COUNTRY_NAME&quot;, &quot;_NL_ADDRESS_COUNTRY_POST&quot;, &quot;_NL_ADDRESS_COUNTRY_AB2&quot;, &quot;_NL_ADDRESS_COUNTRY_AB3&quot;, &quot;_NL_ADDRESS_COUNTRY_CAR&quot;, &quot;_NL_ADDRESS_COUNTRY_NUM&quot;, &quot;_NL_ADDRESS_COUNTRY_ISBN&quot;, &quot;_NL_ADDRESS_LANG_NAME&quot;, &quot;_NL_ADDRESS_LANG_AB&quot;, &quot;_NL_ADDRESS_LANG_TERM&quot;, &quot;_NL_ADDRESS_LANG_LIB&quot;, &quot;_NL_IDENTIFICATION_TITLE&quot;, &quot;_NL_IDENTIFICATION_SOURCE&quot;, &quot;_NL_IDENTIFICATION_ADDRESS&quot;, &quot;_NL_IDENTIFICATION_CONTACT&quot;, &quot;_NL_IDENTIFICATION_EMAIL&quot;, &quot;_NL_IDENTIFICATION_TEL&quot;, &quot;_NL_IDENTIFICATION_FAX&quot;, &quot;_NL_IDENTIFICATION_LANGUAGE&quot;, &quot;_NL_IDENTIFICATION_TERRITORY&quot;, &quot;_NL_IDENTIFICATION_AUDIENCE&quot;, &quot;_NL_IDENTIFICATION_APPLICATION&quot;, &quot;_NL_IDENTIFICATION_ABBREVIATION&quot;, &quot;_NL_IDENTIFICATION_REVISION&quot;, &quot;_NL_IDENTIFICATION_DATE&quot;, &quot;_NL_IDENTIFICATION_CATEGORY&quot;, &quot;_NL_MEASUREMENT_MEASUREMENT&quot;, &quot;_NL_NAME_NAME_FMT&quot;, &quot;_NL_NAME_NAME_GEN&quot;, &quot;_NL_NAME_NAME_MR&quot;, &quot;_NL_NAME_NAME_MRS&quot;, &quot;_NL_NAME_NAME_MISS&quot;, &quot;_NL_NAME_NAME_MS&quot;, &quot;_NL_PAPER_HEIGHT&quot;, &quot;_NL_PAPER_WIDTH&quot;, &quot;_NL_TELEPHONE_TEL_INT_FMT&quot;, &quot;_NL_TELEPHONE_TEL_DOM_FMT&quot;, &quot;_NL_TELEPHONE_INT_SELECT&quot;, &quot;_NL_TELEPHONE_INT_PREFIX&quot;</dd>
</dl> <dl> 
<dt>For systems without &quot;nl_langinfo&quot;</dt> 
<dd>&quot;ERA&quot;, &quot;CODESET&quot;, &quot;YESEXPR&quot;, &quot;YESSTR&quot;, &quot;NOEXPR&quot;, &quot;NOSTR&quot;, &quot;ALT_DIGITS&quot;, &quot;D_FMT&quot;, &quot;T_FMT&quot;, &quot;D_T_FMT&quot;, &quot;CRNCYSTR&quot;, &quot;ERA_D_FMT&quot;, &quot;ERA_T_FMT&quot;, &quot;ERA_D_T_FMT&quot;, &quot;T_FMT_AMPM&quot;, All &quot;_NL_<i>foo</i>&quot; items</dd> 
<dt>EXPORT</dt> 

</dl> 
<dl> 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>IO - load various IO modules</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>DEPRECATED</dt> 

</dl> <h3>IO::Compress - read/write compressed data in multiple formats</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>IO::Compress::Base - Base Class for IO::Compress modules</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>MODIFICATION HISTORY</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>IO::Compress::Bzip2 - Write bzip2 files/buffers</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Functional Interface</dt> 

</dl> <dl> 
<dt>bzip2 $input_filename_or_reference =&gt; $output_filename_or_reference [, OPTS]</dt> 
<dd>A filename, A filehandle, A scalar reference, An array reference, An Input FileGlob string, A filename, A filehandle, A scalar reference, An Array Reference, An Output FileGlob</dd> 
<dt>Notes</dt> 
 
<dt>Optional Parameters</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;BinModeIn =&gt; 0|1&quot;, &quot;Append =&gt; 0|1&quot;, A Buffer, A Filename, A Filehandle</dd> 
<dt>Oneshot Examples</dt> 

</dl> 
<dl> 
<dt>OO Interface</dt> 

</dl> <dl> 
<dt>Constructor</dt> 
<dd>A filename, A filehandle, A scalar reference</dd> 
<dt>Constructor Options</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;Append =&gt; 0|1&quot;, A Buffer, A Filename, A Filehandle, &quot;BlockSize100K =&gt; number&quot;, &quot;WorkFactor =&gt; number&quot;, &quot;Strict =&gt; 0|1&quot;</dd> 
<dt>Examples</dt> 

</dl> 
<dl> 
<dt>Methods</dt> 

</dl> <dl> 
<dt>print</dt> 
 
<dt>printf</dt> 
 
<dt>syswrite</dt> 
 
<dt>write</dt> 
 
<dt>flush</dt> 
 
<dt>tell</dt> 
 
<dt>eof</dt> 
 
<dt>seek</dt> 
 
<dt>binmode</dt> 
 
<dt>opened</dt> 
 
<dt>autoflush</dt> 
 
<dt>input_line_number</dt> 
 
<dt>fileno</dt> 
 
<dt>close</dt> 
 
<dt>newStream([OPTS])</dt> 

</dl> 
<dl> 
<dt>Importing</dt> 
<dd>:all</dd> 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>Apache::GZip Revisited</dt> 
 
<dt>Working with Net::FTP</dt> 

</dl> 
<dl> 
<dt>SUPPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>MODIFICATION HISTORY</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>IO::Compress::Deflate - Write RFC 1950 files/buffers</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Functional Interface</dt> 

</dl> <dl> 
<dt>deflate $input_filename_or_reference =&gt; $output_filename_or_reference [, OPTS]</dt> 
<dd>A filename, A filehandle, A scalar reference, An array reference, An Input FileGlob string, A filename, A filehandle, A scalar reference, An Array Reference, An Output FileGlob</dd> 
<dt>Notes</dt> 
 
<dt>Optional Parameters</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;BinModeIn =&gt; 0|1&quot;, &quot;Append =&gt; 0|1&quot;, A Buffer, A Filename, A Filehandle</dd> 
<dt>Oneshot Examples</dt> 

</dl> 
<dl> 
<dt>OO Interface</dt> 

</dl> <dl> 
<dt>Constructor</dt> 
<dd>A filename, A filehandle, A scalar reference</dd> 
<dt>Constructor Options</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;Append =&gt; 0|1&quot;, A Buffer, A Filename, A Filehandle, &quot;Merge =&gt; 0|1&quot;, -Level, -Strategy, &quot;Strict =&gt; 0|1&quot;</dd> 
<dt>Examples</dt> 

</dl> 
<dl> 
<dt>Methods</dt> 

</dl> <dl> 
<dt>print</dt> 
 
<dt>printf</dt> 
 
<dt>syswrite</dt> 
 
<dt>write</dt> 
 
<dt>flush</dt> 
 
<dt>tell</dt> 
 
<dt>eof</dt> 
 
<dt>seek</dt> 
 
<dt>binmode</dt> 
 
<dt>opened</dt> 
 
<dt>autoflush</dt> 
 
<dt>input_line_number</dt> 
 
<dt>fileno</dt> 
 
<dt>close</dt> 
 
<dt>newStream([OPTS])</dt> 
 
<dt>deflateParams</dt> 

</dl> 
<dl> 
<dt>Importing</dt> 
<dd>:all, :constants, :flush, :level, :strategy</dd> 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>Apache::GZip Revisited</dt> 
 
<dt>Working with Net::FTP</dt> 

</dl> 
<dl> 
<dt>SUPPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>MODIFICATION HISTORY</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>IO::Compress::FAQ -- Frequently Asked Questions about IO::Compress</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>GENERAL</dt> 

</dl> <dl> 
<dt>Compatibility with Unix compress/uncompress.</dt> 
 
<dt>Accessing .tar.Z files</dt> 
 
<dt>How do I recompress using a different compression?</dt> 

</dl> 
<dl> 
<dt>ZIP</dt> 

</dl> <dl> 
<dt>What Compression Types do IO::Compress::Zip &amp; IO::Uncompress::Unzip support?</dt> 
<dd>Store (method 0), Deflate (method 8), Bzip2 (method 12), Lzma (method 14)</dd> 
<dt>Can I Read/Write Zip files larger the 4 Gig?</dt> 
 
<dt>Can I write more that 64K entries is a Zip files?</dt> 
 
<dt>Zip Resources</dt> 

</dl> 
<dl> 
<dt>GZIP</dt> 

</dl> <dl> 
<dt>Gzip Resources</dt> 
 
<dt>Dealing with concatenated gzip files</dt> 
 
<dt>Reading bgzip files with IO::Uncompress::Gunzip</dt> 

</dl> 
<dl> 
<dt>ZLIB</dt> 

</dl> <dl> 
<dt>Zlib Resources</dt> 

</dl> 
<dl> 
<dt>Bzip2</dt> 

</dl> <dl> 
<dt>Bzip2 Resources</dt> 
 
<dt>Dealing with Concatenated bzip2 files</dt> 
 
<dt>Interoperating with Pbzip2</dt> 

</dl> 
<dl> 
<dt>HTTP &amp; NETWORK</dt> 

</dl> <dl> 
<dt>Apache::GZip Revisited</dt> 
 
<dt>Compressed files and Net::FTP</dt> 

</dl> 
<dl> 
<dt>MISC</dt> 

</dl> <dl> 
<dt>Using &quot;InputLength&quot; to uncompress data embedded in a larger file/buffer.</dt> 

</dl> 
<dl> 
<dt>SUPPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>MODIFICATION HISTORY</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>IO::Compress::Gzip - Write RFC 1952 files/buffers</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Functional Interface</dt> 

</dl> <dl> 
<dt>gzip $input_filename_or_reference =&gt; $output_filename_or_reference [, OPTS]</dt> 
<dd>A filename, A filehandle, A scalar reference, An array reference, An Input FileGlob string, A filename, A filehandle, A scalar reference, An Array Reference, An Output FileGlob</dd> 
<dt>Notes</dt> 
 
<dt>Optional Parameters</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;BinModeIn =&gt; 0|1&quot;, &quot;Append =&gt; 0|1&quot;, A Buffer, A Filename, A Filehandle</dd> 
<dt>Oneshot Examples</dt> 

</dl> 
<dl> 
<dt>OO Interface</dt> 

</dl> <dl> 
<dt>Constructor</dt> 
<dd>A filename, A filehandle, A scalar reference</dd> 
<dt>Constructor Options</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;Append =&gt; 0|1&quot;, A Buffer, A Filename, A Filehandle, &quot;Merge =&gt; 0|1&quot;, -Level, -Strategy, &quot;Minimal =&gt; 0|1&quot;, &quot;Comment =&gt; $comment&quot;, &quot;Name =&gt; $string&quot;, &quot;Time =&gt; $number&quot;, &quot;TextFlag =&gt; 0|1&quot;, &quot;HeaderCRC =&gt; 0|1&quot;, &quot;OS_Code =&gt; $value&quot;, &quot;ExtraField =&gt; $data&quot;, &quot;ExtraFlags =&gt; $value&quot;, &quot;Strict =&gt; 0|1&quot;</dd> 
<dt>Examples</dt> 

</dl> 
<dl> 
<dt>Methods</dt> 

</dl> <dl> 
<dt>print</dt> 
 
<dt>printf</dt> 
 
<dt>syswrite</dt> 
 
<dt>write</dt> 
 
<dt>flush</dt> 
 
<dt>tell</dt> 
 
<dt>eof</dt> 
 
<dt>seek</dt> 
 
<dt>binmode</dt> 
 
<dt>opened</dt> 
 
<dt>autoflush</dt> 
 
<dt>input_line_number</dt> 
 
<dt>fileno</dt> 
 
<dt>close</dt> 
 
<dt>newStream([OPTS])</dt> 
 
<dt>deflateParams</dt> 

</dl> 
<dl> 
<dt>Importing</dt> 
<dd>:all, :constants, :flush, :level, :strategy</dd> 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>Apache::GZip Revisited</dt> 
 
<dt>Working with Net::FTP</dt> 

</dl> 
<dl> 
<dt>SUPPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>MODIFICATION HISTORY</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>IO::Compress::RawDeflate - Write RFC 1951 files/buffers</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Functional Interface</dt> 

</dl> <dl> 
<dt>rawdeflate $input_filename_or_reference =&gt; $output_filename_or_reference [, OPTS]</dt> 
<dd>A filename, A filehandle, A scalar reference, An array reference, An Input FileGlob string, A filename, A filehandle, A scalar reference, An Array Reference, An Output FileGlob</dd> 
<dt>Notes</dt> 
 
<dt>Optional Parameters</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;BinModeIn =&gt; 0|1&quot;, &quot;Append =&gt; 0|1&quot;, A Buffer, A Filename, A Filehandle</dd> 
<dt>Oneshot Examples</dt> 

</dl> 
<dl> 
<dt>OO Interface</dt> 

</dl> <dl> 
<dt>Constructor</dt> 
<dd>A filename, A filehandle, A scalar reference</dd> 
<dt>Constructor Options</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;Append =&gt; 0|1&quot;, A Buffer, A Filename, A Filehandle, &quot;Merge =&gt; 0|1&quot;, -Level, -Strategy, &quot;Strict =&gt; 0|1&quot;</dd> 
<dt>Examples</dt> 

</dl> 
<dl> 
<dt>Methods</dt> 

</dl> <dl> 
<dt>print</dt> 
 
<dt>printf</dt> 
 
<dt>syswrite</dt> 
 
<dt>write</dt> 
 
<dt>flush</dt> 
 
<dt>tell</dt> 
 
<dt>eof</dt> 
 
<dt>seek</dt> 
 
<dt>binmode</dt> 
 
<dt>opened</dt> 
 
<dt>autoflush</dt> 
 
<dt>input_line_number</dt> 
 
<dt>fileno</dt> 
 
<dt>close</dt> 
 
<dt>newStream([OPTS])</dt> 
 
<dt>deflateParams</dt> 

</dl> 
<dl> 
<dt>Importing</dt> 
<dd>:all, :constants, :flush, :level, :strategy</dd> 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>Apache::GZip Revisited</dt> 
 
<dt>Working with Net::FTP</dt> 

</dl> 
<dl> 
<dt>SUPPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>MODIFICATION HISTORY</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>IO::Compress::Zip - Write zip files/buffers</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>Store (0), Deflate (8), Bzip2 (12), Lzma (14), Zstandard (93), Xz (95)</dd> 
<dt>Functional Interface</dt> 

</dl> <dl> 
<dt>zip $input_filename_or_reference =&gt; $output_filename_or_reference [, OPTS]</dt> 
<dd>A filename, A filehandle, A scalar reference, An array reference, An Input FileGlob string, the full filename contained in $input_filename_or_reference, the file protection attributes, the UID/GID for the file, the file timestamps, A filename, A filehandle, A scalar reference, An Array Reference, An Output FileGlob</dd> 
<dt>Notes</dt> 
 
<dt>Optional Parameters</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;BinModeIn =&gt; 0|1&quot;, &quot;Append =&gt; 0|1&quot;, A Buffer, A Filename, A Filehandle</dd> 
<dt>Oneshot Examples</dt> 

</dl> 
<dl> 
<dt>OO Interface</dt> 

</dl> <dl> 
<dt>Constructor</dt> 
<dd>A filename, A filehandle, A scalar reference</dd> 
<dt>Constructor Options</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;Append =&gt; 0|1&quot;, A Buffer, A Filename, A Filehandle, &quot;Name =&gt; $string&quot;, If the $input parameter is not a filename, the <i>archive member name</i> will be an empty string, &quot;CanonicalName =&gt; 0|1&quot;, &quot;FilterName =&gt; sub { ... }&quot;, &quot;Efs =&gt; 0|1&quot;, &quot;Minimal =&gt; 1|0&quot;, &quot;Stream =&gt; 0|1&quot;, &quot;Zip64 =&gt; 0|1&quot;, -Level, -Strategy, &quot;BlockSize100K =&gt; number&quot;, &quot;WorkFactor =&gt; number&quot;, &quot;Preset =&gt; number&quot;, &quot;Extreme =&gt; 0|1&quot;, &quot;Time =&gt; $number&quot;, &quot;ExtAttr =&gt; $attr&quot;, &quot;exTime =&gt; [$atime, $mtime, $ctime]&quot;, &quot;exUnix2 =&gt; [$uid, $gid]&quot;, &quot;exUnixN =&gt; [$uid, $gid]&quot;, Comment =&gt; $comment, &quot;ZipComment =&gt; $comment&quot;, &quot;Method =&gt; $method&quot;, &quot;TextFlag =&gt; 0|1&quot;, &quot;ExtraFieldLocal =&gt; $data&quot;, &quot;ExtraFieldCentral =&gt; $data&quot;, &quot;Strict =&gt; 0|1&quot;</dd> 
<dt>Examples</dt> 

</dl> 
<dl> 
<dt>Methods</dt> 

</dl> <dl> 
<dt>print</dt> 
 
<dt>printf</dt> 
 
<dt>syswrite</dt> 
 
<dt>write</dt> 
 
<dt>flush</dt> 
 
<dt>tell</dt> 
 
<dt>eof</dt> 
 
<dt>seek</dt> 
 
<dt>binmode</dt> 
 
<dt>opened</dt> 
 
<dt>autoflush</dt> 
 
<dt>input_line_number</dt> 
 
<dt>fileno</dt> 
 
<dt>close</dt> 
 
<dt>newStream([OPTS])</dt> 
 
<dt>deflateParams</dt> 

</dl> 
<dl> 
<dt>Importing</dt> 
<dd>:all, :constants, :flush, :level, :strategy, :zip_method</dd> 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>Apache::GZip Revisited</dt> 
 
<dt>Working with Net::FTP</dt> 

</dl> 
<dl> 
<dt>SUPPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>MODIFICATION HISTORY</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>IO::Dir - supply object methods for directory handles</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>new ( [ DIRNAME ] ), open ( DIRNAME ), read (), seek ( POS ), tell (), rewind (), close (), tie %hash, 'IO::Dir', DIRNAME [, OPTIONS ]</dd> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>IO::File - supply object methods for filehandles</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CONSTRUCTOR</dt> 
<dd>new ( FILENAME [,MODE [,PERMS]] ), new_tmpfile</dd> 
<dt>METHODS</dt> 
<dd>open( FILENAME [,MODE [,PERMS]] ), open( FILENAME, IOLAYERS )</dd> 
<dt>NOTE</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>IO::Handle - supply object methods for I/O handles</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CONSTRUCTOR</dt> 
<dd>new (), new_from_fd ( FD, MODE )</dd> 
<dt>METHODS</dt> 
<dd>$io-&gt;fdopen ( FD, MODE ), $io-&gt;opened, $io-&gt;getline, $io-&gt;getlines, $io-&gt;ungetc ( ORD ), $io-&gt;write ( BUF, LEN [, OFFSET ] ), $io-&gt;error, $io-&gt;clearerr, $io-&gt;sync, $io-&gt;flush, $io-&gt;printflush ( ARGS ), $io-&gt;blocking ( [ BOOL ] ), binmode( [LAYER] ), $io-&gt;untaint</dd> 
<dt>NOTE</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>BUGS</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>IO::Pipe - supply object methods for pipes</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CONSTRUCTOR</dt> 
<dd>new ( [READER, WRITER] )</dd> 
<dt>METHODS</dt> 
<dd>reader ([ARGS]), writer ([ARGS]), handles ()</dd> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>IO::Poll - Object interface to system poll call</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
<dd>mask ( IO [, EVENT_MASK ] ), poll ( [ TIMEOUT ] ), events ( IO ), remove ( IO ), handles( [ EVENT_MASK ] )</dd> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>IO::Seekable - supply seek based methods for I/O objects</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>$io-&gt;getpos, $io-&gt;setpos, $io-&gt;seek ( POS, WHENCE ), WHENCE=0 (SEEK_SET), WHENCE=1 (SEEK_CUR), WHENCE=2 (SEEK_END), $io-&gt;sysseek( POS, WHENCE ), $io-&gt;tell</dd> 
<dt>SEE ALSO</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>IO::Select - OO interface to the &quot;select&quot; system call</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CONSTRUCTOR</dt> 
<dd>new ( [ HANDLES ] )</dd> 
<dt>METHODS</dt> 
<dd>add ( HANDLES ), remove ( HANDLES ), exists ( HANDLE ), handles, can_read ( [ TIMEOUT ] ), can_write ( [ TIMEOUT ] ), has_exception ( [ TIMEOUT ] ), count (), <b>bits()</b>, select ( READ, WRITE, EXCEPTION [, TIMEOUT ] )</dd> 
<dt>EXAMPLE</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>IO::Socket - Object interface to socket communications</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CONSTRUCTOR ARGUMENTS</dt> 

</dl> <dl> 
<dt>Blocking</dt> 
 
<dt>Domain</dt> 
 
<dt>Listen</dt> 
 
<dt>Timeout</dt> 
 
<dt>Type</dt> 

</dl> 
<dl> 
<dt>CONSTRUCTORS</dt> 

</dl> <dl> 
<dt>new</dt> 

</dl> 
<dl> 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>accept</dt> 
 
<dt>atmark</dt> 
 
<dt>autoflush</dt> 
 
<dt>bind</dt> 
 
<dt>connected</dt> 
 
<dt>getsockopt</dt> 
 
<dt>listen</dt> 
 
<dt>peername</dt> 
 
<dt>protocol</dt> 
 
<dt>recv</dt> 
 
<dt>send</dt> 
 
<dt>setsockopt</dt> 
 
<dt>shutdown</dt> 
 
<dt>sockdomain</dt> 
 
<dt>socket</dt> 
 
<dt>socketpair</dt> 
 
<dt>sockname</dt> 
 
<dt>sockopt</dt> 
 
<dt>socktype</dt> 
 
<dt>timeout</dt> 

</dl> 
<dl> 
<dt>EXAMPLES</dt> 
 
<dt>LIMITATIONS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>IO::Socket::INET - Object interface for AF_INET domain sockets</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CONSTRUCTOR</dt> 
<dd>new ( [ARGS] )</dd>
</dl> <dl> 
<dt>METHODS</dt> 
<dd>sockaddr (), sockport (), sockhost (), peeraddr (), peerport (), peerhost ()</dd>
</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>IO::Socket::IP, &quot;IO::Socket::IP&quot; - Family-neutral IP socket supporting both IPv4 and IPv6</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>REPLACING &quot;IO::Socket&quot; DEFAULT BEHAVIOUR</dt> 
 
<dt>CONSTRUCTORS</dt> 
 
<dt>new</dt> 
<dd>PeerHost =&gt; STRING, PeerService =&gt; STRING, PeerAddr =&gt; STRING, PeerPort =&gt; STRING, PeerAddrInfo =&gt; ARRAY, LocalHost =&gt; STRING, LocalService =&gt; STRING, LocalAddr =&gt; STRING, LocalPort =&gt; STRING, LocalAddrInfo =&gt; ARRAY, Family =&gt; INT, Type =&gt; INT, Proto =&gt; STRING or INT, GetAddrInfoFlags =&gt; INT, Listen =&gt; INT, ReuseAddr =&gt; BOOL, ReusePort =&gt; BOOL, Broadcast =&gt; BOOL, Sockopts =&gt; ARRAY, V6Only =&gt; BOOL, MultiHomed, Blocking =&gt; BOOL, Timeout =&gt; NUM</dd> 
<dt>new (one arg)</dt> 
 
<dt>METHODS</dt> 
 
<dt>sockhost_service</dt> 
 
<dt>sockhost</dt> 
 
<dt>sockport</dt> 
 
<dt>sockhostname</dt> 
 
<dt>sockservice</dt> 
 
<dt>sockaddr</dt> 
 
<dt>peerhost_service</dt> 
 
<dt>peerhost</dt> 
 
<dt>peerport</dt> 
 
<dt>peerhostname</dt> 
 
<dt>peerservice</dt> 
 
<dt>peeraddr</dt> 
 
<dt>as_inet</dt> 
 
<dt>NON-BLOCKING</dt> 
 
<dt>&quot;PeerHost&quot; AND &quot;LocalHost&quot; PARSING</dt> 

</dl> <dl> 
<dt>split_addr</dt> 

</dl> 
<dl> 
<dt>join_addr</dt> 
 
<dt>&quot;IO::Socket::INET&quot; INCOMPATIBILITIES</dt> 
 
<dt>TODO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>IO::Socket::UNIX - Object interface for AF_UNIX domain sockets</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CONSTRUCTOR</dt> 
<dd>new ( [ARGS] )</dd> 
<dt>METHODS</dt> 
<dd><b>hostpath()</b>, <b>peerpath()</b></dd> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>IO::Uncompress::AnyInflate - Uncompress zlib-based (zip, gzip) file/buffer</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>RFC 1950, RFC 1951 (optionally), gzip (RFC 1952), zip</dd> 
<dt>Functional Interface</dt> 

</dl> <dl> 
<dt>anyinflate $input_filename_or_reference =&gt; $output_filename_or_reference [, OPTS]</dt> 
<dd>A filename, A filehandle, A scalar reference, An array reference, An Input FileGlob string, A filename, A filehandle, A scalar reference, An Array Reference, An Output FileGlob</dd> 
<dt>Notes</dt> 
 
<dt>Optional Parameters</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;BinModeOut =&gt; 0|1&quot;, &quot;Append =&gt; 0|1&quot;, A Buffer, A Filename, A Filehandle, &quot;MultiStream =&gt; 0|1&quot;, &quot;TrailingData =&gt; $scalar&quot;</dd> 
<dt>OneShot Examples</dt> 

</dl> 
<dl> 
<dt>OO Interface</dt> 

</dl> <dl> 
<dt>Constructor</dt> 
<dd>A filename, A filehandle, A scalar reference</dd> 
<dt>Constructor Options</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;MultiStream =&gt; 0|1&quot;, &quot;Prime =&gt; $string&quot;, &quot;Transparent =&gt; 0|1&quot;, &quot;BlockSize =&gt; $num&quot;, InputLength =&gt; $size, &quot;Append =&gt; 0|1&quot;, &quot;Strict =&gt; 0|1&quot;, &quot;RawInflate =&gt; 0|1&quot;, &quot;ParseExtra =&gt; 0|1&quot; If the gzip FEXTRA header field is present and this option is set, it will force the module to check that it conforms to the sub-field structure as defined in RFC 1952</dd>
</dl> 
<dl> 
<dt>Methods</dt> 

</dl> <dl> 
<dt>read</dt> 
 
<dt>read</dt> 
 
<dt>getline</dt> 
 
<dt>getc</dt> 
 
<dt>ungetc</dt> 
 
<dt>inflateSync</dt> 
 
<dt>getHeaderInfo</dt> 
 
<dt>tell</dt> 
 
<dt>eof</dt> 
 
<dt>seek</dt> 
 
<dt>binmode</dt> 
 
<dt>opened</dt> 
 
<dt>autoflush</dt> 
 
<dt>input_line_number</dt> 
 
<dt>fileno</dt> 
 
<dt>close</dt> 
 
<dt>nextStream</dt> 
 
<dt>trailingData</dt> 

</dl> 
<dl> 
<dt>Importing</dt> 
<dd>:all</dd> 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>Working with Net::FTP</dt> 

</dl> 
<dl> 
<dt>SUPPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>MODIFICATION HISTORY</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>IO::Uncompress::AnyUncompress - Uncompress gzip, zip, bzip2, zstd, xz, lzma, lzip, lzf or lzop file/buffer</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>RFC 1950, RFC 1951 (optionally), gzip (RFC 1952), zip, zstd (Zstandard), bzip2, lzop, lzf, lzma, lzip, xz</dd> 
<dt>Functional Interface</dt> 

</dl> <dl> 
<dt>anyuncompress $input_filename_or_reference =&gt; $output_filename_or_reference [, OPTS]</dt> 
<dd>A filename, A filehandle, A scalar reference, An array reference, An Input FileGlob string, A filename, A filehandle, A scalar reference, An Array Reference, An Output FileGlob</dd> 
<dt>Notes</dt> 
 
<dt>Optional Parameters</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;BinModeOut =&gt; 0|1&quot;, &quot;Append =&gt; 0|1&quot;, A Buffer, A Filename, A Filehandle, &quot;MultiStream =&gt; 0|1&quot;, &quot;TrailingData =&gt; $scalar&quot;</dd> 
<dt>OneShot Examples</dt> 

</dl> 
<dl> 
<dt>OO Interface</dt> 

</dl> <dl> 
<dt>Constructor</dt> 
<dd>A filename, A filehandle, A scalar reference</dd> 
<dt>Constructor Options</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;MultiStream =&gt; 0|1&quot;, &quot;Prime =&gt; $string&quot;, &quot;Transparent =&gt; 0|1&quot;, &quot;BlockSize =&gt; $num&quot;, InputLength =&gt; $size, &quot;Append =&gt; 0|1&quot;, &quot;Strict =&gt; 0|1&quot;, &quot;RawInflate =&gt; 0|1&quot;, &quot;UnLzma =&gt; 0|1&quot;</dd>
</dl> 
<dl> 
<dt>Methods</dt> 

</dl> <dl> 
<dt>read</dt> 
 
<dt>read</dt> 
 
<dt>getline</dt> 
 
<dt>getc</dt> 
 
<dt>ungetc</dt> 
 
<dt>getHeaderInfo</dt> 
 
<dt>tell</dt> 
 
<dt>eof</dt> 
 
<dt>seek</dt> 
 
<dt>binmode</dt> 
 
<dt>opened</dt> 
 
<dt>autoflush</dt> 
 
<dt>input_line_number</dt> 
 
<dt>fileno</dt> 
 
<dt>close</dt> 
 
<dt>nextStream</dt> 
 
<dt>trailingData</dt> 

</dl> 
<dl> 
<dt>Importing</dt> 
<dd>:all</dd> 
<dt>EXAMPLES</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>MODIFICATION HISTORY</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>IO::Uncompress::Base - Base Class for IO::Uncompress modules</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>MODIFICATION HISTORY</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>IO::Uncompress::Bunzip2 - Read bzip2 files/buffers</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Functional Interface</dt> 

</dl> <dl> 
<dt>bunzip2 $input_filename_or_reference =&gt; $output_filename_or_reference [, OPTS]</dt> 
<dd>A filename, A filehandle, A scalar reference, An array reference, An Input FileGlob string, A filename, A filehandle, A scalar reference, An Array Reference, An Output FileGlob</dd> 
<dt>Notes</dt> 
 
<dt>Optional Parameters</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;BinModeOut =&gt; 0|1&quot;, &quot;Append =&gt; 0|1&quot;, A Buffer, A Filename, A Filehandle, &quot;MultiStream =&gt; 0|1&quot;, &quot;TrailingData =&gt; $scalar&quot;</dd> 
<dt>OneShot Examples</dt> 

</dl> 
<dl> 
<dt>OO Interface</dt> 

</dl> <dl> 
<dt>Constructor</dt> 
<dd>A filename, A filehandle, A scalar reference</dd> 
<dt>Constructor Options</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;MultiStream =&gt; 0|1&quot;, &quot;Prime =&gt; $string&quot;, &quot;Transparent =&gt; 0|1&quot;, &quot;BlockSize =&gt; $num&quot;, InputLength =&gt; $size, &quot;Append =&gt; 0|1&quot;, &quot;Strict =&gt; 0|1&quot;, &quot;Small =&gt; 0|1&quot;</dd>
</dl> 
<dl> 
<dt>Methods</dt> 

</dl> <dl> 
<dt>read</dt> 
 
<dt>read</dt> 
 
<dt>getline</dt> 
 
<dt>getc</dt> 
 
<dt>ungetc</dt> 
 
<dt>getHeaderInfo</dt> 
 
<dt>tell</dt> 
 
<dt>eof</dt> 
 
<dt>seek</dt> 
 
<dt>binmode</dt> 
 
<dt>opened</dt> 
 
<dt>autoflush</dt> 
 
<dt>input_line_number</dt> 
 
<dt>fileno</dt> 
 
<dt>close</dt> 
 
<dt>nextStream</dt> 
 
<dt>trailingData</dt> 

</dl> 
<dl> 
<dt>Importing</dt> 
<dd>:all</dd> 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>Working with Net::FTP</dt> 

</dl> 
<dl> 
<dt>SUPPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>MODIFICATION HISTORY</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>IO::Uncompress::Gunzip - Read RFC 1952 files/buffers</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Functional Interface</dt> 

</dl> <dl> 
<dt>gunzip $input_filename_or_reference =&gt; $output_filename_or_reference [, OPTS]</dt> 
<dd>A filename, A filehandle, A scalar reference, An array reference, An Input FileGlob string, A filename, A filehandle, A scalar reference, An Array Reference, An Output FileGlob</dd> 
<dt>Notes</dt> 
 
<dt>Optional Parameters</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;BinModeOut =&gt; 0|1&quot;, &quot;Append =&gt; 0|1&quot;, A Buffer, A Filename, A Filehandle, &quot;MultiStream =&gt; 0|1&quot;, &quot;TrailingData =&gt; $scalar&quot;</dd> 
<dt>OneShot Examples</dt> 

</dl> 
<dl> 
<dt>OO Interface</dt> 

</dl> <dl> 
<dt>Constructor</dt> 
<dd>A filename, A filehandle, A scalar reference</dd> 
<dt>Constructor Options</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;MultiStream =&gt; 0|1&quot;, &quot;Prime =&gt; $string&quot;, &quot;Transparent =&gt; 0|1&quot;, &quot;BlockSize =&gt; $num&quot;, InputLength =&gt; $size, &quot;Append =&gt; 0|1&quot;, &quot;Strict =&gt; 0|1&quot;, &quot;ParseExtra =&gt; 0|1&quot; If the gzip FEXTRA header field is present and this option is set, it will force the module to check that it conforms to the sub-field structure as defined in RFC 1952</dd>
</dl> 
<dl> 
<dt>Methods</dt> 

</dl> <dl> 
<dt>read</dt> 
 
<dt>read</dt> 
 
<dt>getline</dt> 
 
<dt>getc</dt> 
 
<dt>ungetc</dt> 
 
<dt>inflateSync</dt> 
 
<dt>getHeaderInfo</dt> 
<dd>Name, Comment</dd> 
<dt>tell</dt> 
 
<dt>eof</dt> 
 
<dt>seek</dt> 
 
<dt>binmode</dt> 
 
<dt>opened</dt> 
 
<dt>autoflush</dt> 
 
<dt>input_line_number</dt> 
 
<dt>fileno</dt> 
 
<dt>close</dt> 
 
<dt>nextStream</dt> 
 
<dt>trailingData</dt> 

</dl> 
<dl> 
<dt>Importing</dt> 
<dd>:all</dd> 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>Working with Net::FTP</dt> 

</dl> 
<dl> 
<dt>SUPPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>MODIFICATION HISTORY</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>IO::Uncompress::Inflate - Read RFC 1950 files/buffers</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Functional Interface</dt> 

</dl> <dl> 
<dt>inflate $input_filename_or_reference =&gt; $output_filename_or_reference [, OPTS]</dt> 
<dd>A filename, A filehandle, A scalar reference, An array reference, An Input FileGlob string, A filename, A filehandle, A scalar reference, An Array Reference, An Output FileGlob</dd> 
<dt>Notes</dt> 
 
<dt>Optional Parameters</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;BinModeOut =&gt; 0|1&quot;, &quot;Append =&gt; 0|1&quot;, A Buffer, A Filename, A Filehandle, &quot;MultiStream =&gt; 0|1&quot;, &quot;TrailingData =&gt; $scalar&quot;</dd> 
<dt>OneShot Examples</dt> 

</dl> 
<dl> 
<dt>OO Interface</dt> 

</dl> <dl> 
<dt>Constructor</dt> 
<dd>A filename, A filehandle, A scalar reference</dd> 
<dt>Constructor Options</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;MultiStream =&gt; 0|1&quot;, &quot;Prime =&gt; $string&quot;, &quot;Transparent =&gt; 0|1&quot;, &quot;BlockSize =&gt; $num&quot;, InputLength =&gt; $size, &quot;Append =&gt; 0|1&quot;, &quot;Strict =&gt; 0|1&quot;</dd>
</dl> 
<dl> 
<dt>Methods</dt> 

</dl> <dl> 
<dt>read</dt> 
 
<dt>read</dt> 
 
<dt>getline</dt> 
 
<dt>getc</dt> 
 
<dt>ungetc</dt> 
 
<dt>inflateSync</dt> 
 
<dt>getHeaderInfo</dt> 
 
<dt>tell</dt> 
 
<dt>eof</dt> 
 
<dt>seek</dt> 
 
<dt>binmode</dt> 
 
<dt>opened</dt> 
 
<dt>autoflush</dt> 
 
<dt>input_line_number</dt> 
 
<dt>fileno</dt> 
 
<dt>close</dt> 
 
<dt>nextStream</dt> 
 
<dt>trailingData</dt> 

</dl> 
<dl> 
<dt>Importing</dt> 
<dd>:all</dd> 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>Working with Net::FTP</dt> 

</dl> 
<dl> 
<dt>SUPPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>MODIFICATION HISTORY</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>IO::Uncompress::RawInflate - Read RFC 1951 files/buffers</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Functional Interface</dt> 

</dl> <dl> 
<dt>rawinflate $input_filename_or_reference =&gt; $output_filename_or_reference [, OPTS]</dt> 
<dd>A filename, A filehandle, A scalar reference, An array reference, An Input FileGlob string, A filename, A filehandle, A scalar reference, An Array Reference, An Output FileGlob</dd> 
<dt>Notes</dt> 
 
<dt>Optional Parameters</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;BinModeOut =&gt; 0|1&quot;, &quot;Append =&gt; 0|1&quot;, A Buffer, A Filename, A Filehandle, &quot;MultiStream =&gt; 0|1&quot;, &quot;TrailingData =&gt; $scalar&quot;</dd> 
<dt>OneShot Examples</dt> 

</dl> 
<dl> 
<dt>OO Interface</dt> 

</dl> <dl> 
<dt>Constructor</dt> 
<dd>A filename, A filehandle, A scalar reference</dd> 
<dt>Constructor Options</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;MultiStream =&gt; 0|1&quot;, &quot;Prime =&gt; $string&quot;, &quot;Transparent =&gt; 0|1&quot;, &quot;BlockSize =&gt; $num&quot;, InputLength =&gt; $size, &quot;Append =&gt; 0|1&quot;, &quot;Strict =&gt; 0|1&quot;</dd>
</dl> 
<dl> 
<dt>Methods</dt> 

</dl> <dl> 
<dt>read</dt> 
 
<dt>read</dt> 
 
<dt>getline</dt> 
 
<dt>getc</dt> 
 
<dt>ungetc</dt> 
 
<dt>inflateSync</dt> 
 
<dt>getHeaderInfo</dt> 
 
<dt>tell</dt> 
 
<dt>eof</dt> 
 
<dt>seek</dt> 
 
<dt>binmode</dt> 
 
<dt>opened</dt> 
 
<dt>autoflush</dt> 
 
<dt>input_line_number</dt> 
 
<dt>fileno</dt> 
 
<dt>close</dt> 
 
<dt>nextStream</dt> 
 
<dt>trailingData</dt> 

</dl> 
<dl> 
<dt>Importing</dt> 
<dd>:all</dd> 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>Working with Net::FTP</dt> 

</dl> 
<dl> 
<dt>SUPPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>MODIFICATION HISTORY</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>IO::Uncompress::Unzip - Read zip files/buffers</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>Store (0), Deflate (8), Bzip2 (12), Lzma (14), Xz (95), Zstandard (93)</dd> 
<dt>Functional Interface</dt> 

</dl> <dl> 
<dt>unzip $input_filename_or_reference =&gt; $output_filename_or_reference [, OPTS]</dt> 
<dd>A filename, A filehandle, A scalar reference, An array reference, An Input FileGlob string, A filename, A filehandle, A scalar reference, An Array Reference, An Output FileGlob</dd> 
<dt>Notes</dt> 
 
<dt>Optional Parameters</dt> 
<dd>&quot;AutoClose =&gt; 0|1&quot;, &quot;BinModeOut =&gt; 0|1&quot;, &quot;Append =&gt; 0|1&quot;, A Buffer, A Filename, A Filehandle, &quot;MultiStream =&gt; 0|1&quot;, &quot;TrailingData =&gt; $scalar&quot;</dd> 
<dt>OneShot Examples</dt> 

</dl> 
<dl> 
<dt>OO Interface</dt> 

</dl> <dl> 
<dt>Constructor</dt> 
<dd>A filename, A filehandle, A scalar reference</dd> 
<dt>Constructor Options</dt> 
<dd>&quot;Name =&gt; &quot;membername&quot;&quot;, &quot;Efs =&gt; 0| 1&quot;, &quot;AutoClose =&gt; 0|1&quot;, &quot;MultiStream =&gt; 0|1&quot;, &quot;Prime =&gt; $string&quot;, &quot;Transparent =&gt; 0|1&quot;, &quot;BlockSize =&gt; $num&quot;, &quot;InputLength =&gt; $size&quot;, &quot;Append =&gt; 0|1&quot;, &quot;Strict =&gt; 0|1&quot;</dd>
</dl> 
<dl> 
<dt>Methods</dt> 

</dl> <dl> 
<dt>read</dt> 
 
<dt>read</dt> 
 
<dt>getline</dt> 
 
<dt>getc</dt> 
 
<dt>ungetc</dt> 
 
<dt>inflateSync</dt> 
 
<dt>getHeaderInfo</dt> 
 
<dt>tell</dt> 
 
<dt>eof</dt> 
 
<dt>seek</dt> 
 
<dt>binmode</dt> 
 
<dt>opened</dt> 
 
<dt>autoflush</dt> 
 
<dt>input_line_number</dt> 
 
<dt>fileno</dt> 
 
<dt>close</dt> 
 
<dt>nextStream</dt> 
 
<dt>trailingData</dt> 

</dl> 
<dl> 
<dt>Importing</dt> 
<dd>:all</dd> 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>Simple Read</dt> 
 
<dt>Walking through a zip file</dt> 
 
<dt>Unzipping a complete zip file to disk</dt> 
 
<dt>Working with Net::FTP</dt> 

</dl> 
<dl> 
<dt>SUPPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>MODIFICATION HISTORY</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>IO::Zlib - IO:: style interface to Compress::Zlib</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CONSTRUCTOR</dt> 
<dd>new ( [ARGS] )</dd> 
<dt>OBJECT METHODS</dt> 
<dd>open ( FILENAME, MODE ), opened, close, getc, getline, getlines, print ( ARGS... ), read ( BUF, NBYTES, [OFFSET] ), eof, seek ( OFFSET, WHENCE ), tell, setpos ( POS ), getpos ( POS )</dd> 
<dt>USING THE EXTERNAL GZIP</dt> 
 
<dt>CLASS METHODS</dt> 
<dd>has_Compress_Zlib, gzip_external, gzip_used, gzip_read_open, gzip_write_open</dd> 
<dt>DIAGNOSTICS</dt> 
<dd>IO::Zlib::getlines: must be called in list context, IO::Zlib::gzopen_external: mode '...' is illegal, IO::Zlib::import: '...' is illegal, IO::Zlib::import: ':gzip_external' requires an argument, IO::Zlib::import: 'gzip_read_open' requires an argument, IO::Zlib::import: 'gzip_read' '...' is illegal, IO::Zlib::import: 'gzip_write_open' requires an argument, IO::Zlib::import: 'gzip_write_open' '...' is illegal, IO::Zlib::import: no Compress::Zlib and no external gzip, IO::Zlib::open: needs a filename, IO::Zlib::READ: NBYTES must be specified, IO::Zlib::WRITE: too long LENGTH</dd> 
<dt>SEE ALSO</dt> 
 
<dt>HISTORY</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>IPC::Cmd - finding and running system commands made easy</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CLASS METHODS</dt> 

</dl> <dl> 
<dt>$ipc_run_version = IPC::Cmd-&gt;can_use_ipc_run( [VERBOSE] )</dt> 

</dl> 
<dl> 
<dt>$ipc_open3_version = IPC::Cmd-&gt;can_use_ipc_open3( [VERBOSE] )</dt> 
 
<dt>$bool = IPC::Cmd-&gt;can_capture_buffer</dt> 
 
<dt>$bool = IPC::Cmd-&gt;can_use_run_forked</dt> 
 
<dt>FUNCTIONS</dt> 

</dl> <dl> 
<dt>$path = can_run( PROGRAM );</dt> 

</dl> 
<dl> 
<dt>$ok | ($ok, $err, $full_buf, $stdout_buff, $stderr_buff) = run( command =&gt; COMMAND, [verbose =&gt; BOOL, buffer =&gt; \$SCALAR, timeout =&gt; DIGIT] );</dt> 
<dd>command, verbose, buffer, timeout, success, error message, full_buffer, out_buffer, error_buffer</dd> 
<dt>$hashref = run_forked( COMMAND, { child_stdin =&gt; SCALAR, timeout =&gt; DIGIT, stdout_handler =&gt; CODEREF, stderr_handler =&gt; CODEREF} );</dt> 
<dd>&quot;timeout&quot;, &quot;child_stdin&quot;, &quot;stdout_handler&quot;, &quot;stderr_handler&quot;, &quot;wait_loop_callback&quot;, &quot;discard_output&quot;, &quot;terminate_on_parent_sudden_death&quot;, &quot;exit_code&quot;, &quot;timeout&quot;, &quot;stdout&quot;, &quot;stderr&quot;, &quot;merged&quot;, &quot;err_msg&quot;</dd> 
<dt>$q = QUOTE</dt> 
 
<dt>HOW IT WORKS</dt> 
 
<dt>Global Variables</dt> 

</dl> <dl> 
<dt>$IPC::Cmd::VERBOSE</dt> 
 
<dt>$IPC::Cmd::USE_IPC_RUN</dt> 
 
<dt>$IPC::Cmd::USE_IPC_OPEN3</dt> 
 
<dt>$IPC::Cmd::WARN</dt> 
 
<dt>$IPC::Cmd::INSTANCES</dt> 
 
<dt>$IPC::Cmd::ALLOW_NULL_ARGS</dt> 

</dl> 
<dl> 
<dt>Caveats</dt> 
<dd>Whitespace and IPC::Open3 / <b>system()</b>, Whitespace and IPC::Run, IO Redirect, Interleaving STDOUT/STDERR</dd> 
<dt>See Also</dt> 
 
<dt>ACKNOWLEDGEMENTS</dt> 
 
<dt>BUG REPORTS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>IPC::Msg - SysV Msg IPC object class</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
<dd>new ( KEY , FLAGS ), id, rcv ( BUF, LEN [, TYPE [, FLAGS ]] ), remove, set ( STAT ), set ( NAME =&gt; VALUE [, NAME =&gt; VALUE ...] ), snd ( TYPE, MSG [, FLAGS ] ), stat</dd> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>IPC::Open2 - open a process for both reading and writing using <b>open2()</b></h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>WARNING</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>IPC::Open3 - open a process for reading, writing, and error handling using <b>open3()</b></h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>See Also</dt> 
<dd>IPC::Open2, IPC::Run</dd> 
<dt>WARNING</dt> 

</dl> <h3>IPC::Semaphore - SysV Semaphore IPC object class</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
<dd>new ( KEY , NSEMS , FLAGS ), getall, getncnt ( SEM ), getpid ( SEM ), getval ( SEM ), getzcnt ( SEM ), id, op ( OPLIST ), remove, set ( STAT ), set ( NAME =&gt; VALUE [, NAME =&gt; VALUE ...] ), setall ( VALUES ), setval ( N , VALUE ), stat</dd> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>IPC::SharedMem - SysV Shared Memory IPC object class</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
<dd>new ( KEY , SIZE , FLAGS ), id, read ( POS, SIZE ), write ( STRING, POS, SIZE ), remove, is_removed, stat, attach ( [FLAG] ), detach, addr</dd> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>IPC::SysV - System V IPC constants and system calls</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>ftok( PATH ), ftok( PATH, ID ), shmat( ID, ADDR, FLAG ), shmdt( ADDR ), memread( ADDR, VAR, POS, SIZE ), memwrite( ADDR, STRING, POS, SIZE )</dd> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>Internals - Reserved special namespace for internals related functions</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>FUNCTIONS</dt> 
<dd>SvREFCNT(THING [, $value]), SvREADONLY(THING, [, $value]), hv_clear_placeholders(%hash), stack_refcounted</dd>
</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>JSON::PP - JSON::XS compatible pure-Perl module.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>FUNCTIONAL INTERFACE</dt> 

</dl> <dl> 
<dt>encode_json</dt> 
 
<dt>decode_json</dt> 
 
<dt>JSON::PP::is_bool</dt> 

</dl> 
<dl> 
<dt>OBJECT-ORIENTED INTERFACE</dt> 

</dl> <dl> 
<dt>new</dt> 
 
<dt>ascii</dt> 
 
<dt>latin1</dt> 
 
<dt>utf8</dt> 
 
<dt>pretty</dt> 
 
<dt>indent</dt> 
 
<dt>space_before</dt> 
 
<dt>space_after</dt> 
 
<dt>relaxed</dt> 
<dd>list items can have an end-comma, shell-style '#'-comments, C-style multiple-line '/* */'-comments (JSON::PP only), C++-style one-line '//'-comments (JSON::PP only), literal ASCII TAB characters in strings</dd> 
<dt>canonical</dt> 
 
<dt>allow_nonref</dt> 
 
<dt>allow_unknown</dt> 
 
<dt>allow_blessed</dt> 
 
<dt>convert_blessed</dt> 
 
<dt>allow_tags</dt> 
 
<dt>boolean_values</dt> 
 
<dt>core_bools</dt> 
 
<dt>filter_json_object</dt> 
 
<dt>filter_json_single_key_object</dt> 
 
<dt>shrink</dt> 
 
<dt>max_depth</dt> 
 
<dt>max_size</dt> 
 
<dt>encode</dt> 
 
<dt>decode</dt> 
 
<dt>decode_prefix</dt> 

</dl> 
<dl> 
<dt>FLAGS FOR JSON::PP ONLY</dt> 

</dl> <dl> 
<dt>allow_singlequote</dt> 
 
<dt>allow_barekey</dt> 
 
<dt>allow_bignum</dt> 
 
<dt>loose</dt> 
 
<dt>escape_slash</dt> 
 
<dt>indent_length</dt> 
 
<dt>sort_by</dt> 

</dl> 
<dl> 
<dt>INCREMENTAL PARSING</dt> 

</dl> <dl> 
<dt>incr_parse</dt> 
 
<dt>incr_text</dt> 
 
<dt>incr_skip</dt> 
 
<dt>incr_reset</dt> 

</dl> 
<dl> 
<dt>MAPPING</dt> 

</dl> <dl> 
<dt>JSON -&gt; PERL</dt> 
<dd>object, array, string, number, true, false, null, shell-style comments (&quot;# <i>text</i>&quot;), tagged values (&quot;(<i>tag</i>)<i>value</i>&quot;)</dd> 
<dt>PERL -&gt; JSON</dt> 
<dd>hash references, array references, other references, JSON::PP::true, JSON::PP::false, JSON::PP::null, blessed objects, simple scalars</dd> 
<dt>OBJECT SERIALISATION</dt> 
<dd>1. &quot;allow_tags&quot; is enabled and the object has a &quot;FREEZE&quot; method, 2. &quot;convert_blessed&quot; is enabled and the object has a &quot;TO_JSON&quot; method, 3. &quot;allow_bignum&quot; is enabled and the object is a &quot;Math::BigInt&quot; or &quot;Math::BigFloat&quot;, 4. &quot;allow_blessed&quot; is enabled, 5. none of the above</dd>
</dl> 
<dl> 
<dt>ENCODING/CODESET FLAG NOTES</dt> 
<dd>&quot;utf8&quot; flag disabled, &quot;utf8&quot; flag enabled, &quot;latin1&quot; or &quot;ascii&quot; flags enabled</dd> 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>CURRENT MAINTAINER</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>JSON::PP::Boolean - dummy module providing JSON::PP::Boolean</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>List::Util - A selection of general-utility list subroutines</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>LIST-REDUCTION FUNCTIONS</dt> 
 
<dt>reduce</dt> 
 
<dt>reductions</dt> 
 
<dt>any</dt> 
 
<dt>all</dt> 
 
<dt>none</dt> 
 
<dt>notall</dt> 
 
<dt>first</dt> 
 
<dt>max</dt> 
 
<dt>maxstr</dt> 
 
<dt>min</dt> 
 
<dt>minstr</dt> 
 
<dt>product</dt> 
 
<dt>sum</dt> 
 
<dt>sum0</dt> 
 
<dt>KEY/VALUE PAIR LIST FUNCTIONS</dt> 
 
<dt>pairs</dt> 
 
<dt>unpairs</dt> 
 
<dt>pairkeys</dt> 
 
<dt>pairvalues</dt> 
 
<dt>pairgrep</dt> 
 
<dt>pairfirst</dt> 
 
<dt>pairmap</dt> 
 
<dt>OTHER FUNCTIONS</dt> 
 
<dt>shuffle</dt> 
 
<dt>sample</dt> 
 
<dt>uniq</dt> 
 
<dt>uniqint</dt> 
 
<dt>uniqnum</dt> 
 
<dt>uniqstr</dt> 
 
<dt>head</dt> 
 
<dt>tail</dt> 
 
<dt>zip</dt> 
 
<dt>mesh</dt> 
 
<dt>CONFIGURATION VARIABLES</dt> 

</dl> <dl> 
<dt>$RAND</dt> 

</dl> 
<dl> 
<dt>KNOWN BUGS</dt> 

</dl> <dl> 
<dt>RT #95409</dt> 
 
<dt><b>uniqnum()</b> on oversized bignums</dt> 

</dl> 
<dl> 
<dt>SUGGESTED ADDITIONS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>List::Util::XS - Indicate if List::Util was compiled with a C compiler</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>Locale::Maketext - framework for localization</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>QUICK OVERVIEW</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Construction Methods</dt> 
 
<dt>The &quot;maketext&quot; Method</dt> 
<dd>$lh-&gt;fail_with <i>or</i> $lh-&gt;fail_with(<i>PARAM</i>), $lh-&gt;failure_handler_auto, $lh-&gt;denylist(@list) &lt;or&gt; $lh-&gt;blacklist(@list), $lh-&gt;allowlist(@list) &lt;or&gt; $lh-&gt;whitelist(@list)</dd> 
<dt>Utility Methods</dt> 
<dd>$language-&gt;quant($number, $singular), $language-&gt;quant($number, $singular, $plural), $language-&gt;quant($number, $singular, $plural, $negative), $language-&gt;numf($number), $language-&gt;numerate($number, $singular, $plural, $negative), $language-&gt;sprintf($format, @items), $language-&gt;<b>language_tag()</b>, $language-&gt;<b>encoding()</b></dd> 
<dt>Language Handle Attributes and Internals</dt> 

</dl> 
<dl> 
<dt>LANGUAGE CLASS HIERARCHIES</dt> 
 
<dt>ENTRIES IN EACH LEXICON</dt> 
 
<dt>BRACKET NOTATION</dt> 
 
<dt>BRACKET NOTATION SECURITY</dt> 
 
<dt>AUTO LEXICONS</dt> 
 
<dt>READONLY LEXICONS</dt> 
 
<dt>CONTROLLING LOOKUP FAILURE</dt> 
 
<dt>HOW TO USE MAKETEXT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT AND DISCLAIMER</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Locale::Maketext::Cookbook - recipes for using Locale::Maketext</h3>
<dl> 
<dt>INTRODUCTION</dt> 
 
<dt>ONESIDED LEXICONS</dt> 
 
<dt>DECIMAL PLACES IN NUMBER FORMATTING</dt> 

</dl> <h3>Locale::Maketext::Guts - Deprecated module to load Locale::Maketext utf8 code</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>Locale::Maketext::GutsLoader - Deprecated module to load Locale::Maketext utf8 code</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>Locale::Maketext::Simple - Simple interface to Locale::Maketext::Lexicon</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>OPTIONS</dt> 

</dl> <dl> 
<dt>Class</dt> 
 
<dt>Path</dt> 
 
<dt>Style</dt> 
 
<dt>Export</dt> 
 
<dt>Subclass</dt> 
 
<dt>Decode</dt> 
 
<dt>Encoding</dt> 

</dl> 
<dl> 
<dt>ACKNOWLEDGMENTS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <dl> 
<dt>The &quot;MIT&quot; License</dt> 

</dl>  <h3>Locale::Maketext::TPJ13 -- article about software localization</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Localization and Perl: gettext breaks, Maketext fixes</dt> 

</dl> <dl> 
<dt>A Localization Horror Story: It Could Happen To You</dt> 
 
<dt>The Linguistic View</dt> 
 
<dt>Breaking gettext</dt> 
 
<dt>Replacing gettext</dt> 
 
<dt>Buzzwords: Abstraction and Encapsulation</dt> 
 
<dt>Buzzword: Isomorphism</dt> 
 
<dt>Buzzword: Inheritance</dt> 
 
<dt>Buzzword: Concision</dt> 
 
<dt>The Devil in the Details</dt> 
 
<dt>The Proof in the Pudding: Localizing Web Sites</dt> 
 
<dt>References</dt> 

</dl>  <h3>MIME::Base64 - Encoding and decoding of base64 strings</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>encode_base64( $bytes ), encode_base64( $bytes, $eol );, decode_base64( $str ), encode_base64url( $bytes ), decode_base64url( $str ), encoded_base64_length( $bytes ), encoded_base64_length( $bytes, $eol ), decoded_base64_length( $str )</dd> 
<dt>EXAMPLES</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>MIME::QuotedPrint - Encoding and decoding of quoted-printable strings</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>encode_qp( $str), encode_qp( $str, $eol), encode_qp( $str, $eol, $binmode ), decode_qp( $str )</dd> 
<dt>COPYRIGHT</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Math::BigFloat - arbitrary size floating point math package</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Input</dt> 
 
<dt>Output</dt> 

</dl> 
<dl> 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Configuration methods</dt> 
<dd><b>accuracy()</b>, <b>precision()</b></dd> 
<dt>Constructor methods</dt> 
<dd><b>from_dec()</b>, <b>from_hex()</b>, <b>from_oct()</b>, <b>from_bin()</b>, <b>from_bytes()</b>, <b>from_ieee754()</b>, <b>from_base()</b>, <b>bpi()</b>, <b>as_int()</b>, <b>as_rat()</b>, <b>as_float()</b></dd> 
<dt>Arithmetic methods</dt> 
<dd><b>bdiv()</b>, <b>bmod()</b>, <b>bfdiv()</b>, <b>binv()</b>, <b>bmuladd()</b>, <b>bexp()</b>, <b>bnok()</b>, <b>bperm()</b>, <b>bsin()</b>, <b>bcos()</b>, <b>batan()</b>, <b>batan2()</b>, <b>bgcd()</b></dd> 
<dt>String conversion methods</dt> 
<dd><b>bstr()</b>, <b>bsstr()</b>, <b>bnstr()</b>, <b>bestr()</b>, <b>bdstr()</b>, <b>to_bytes()</b>, <b>to_ieee754()</b></dd> 
<dt>ACCURACY AND PRECISION</dt> 
 
<dt>Rounding</dt> 
<dd>bfround ( +$scale ), bfround ( -$scale ), bfround ( 0 ), bround ( +$scale ), bround ( -$scale ) and bround ( 0 )</dd>
</dl> 
<dl> 
<dt>NUMERIC LITERALS</dt> 

</dl> <dl> 
<dt>Hexadecimal, octal, and binary floating point literals</dt> 
 
<dt>Math library</dt> 

</dl> 
<dl> 
<dt>EXPORTS</dt> 
<dd>Modifying and =, <b>precision()</b> vs. <b>accuracy()</b></dd> 
<dt>BUGS</dt> 
 
<dt>SUPPORT</dt> 
<dd>GitHub, RT: CPAN's request tracker, MetaCPAN, CPAN Testers Matrix</dd> 
<dt>LICENSE</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 

</dl> <h3>Math::BigInt - arbitrary size integer math package</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Input</dt> 
 
<dt>Output</dt> 

</dl> 
<dl> 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Configuration methods</dt> 
<dd><b>accuracy()</b>, <b>precision()</b>, <b>round_mode()</b>, <b>div_scale()</b>, <b>trap_inf()</b>, <b>trap_nan()</b>, <b>upgrade()</b>, <b>downgrade()</b>, <b>modify()</b>, <b>config()</b></dd> 
<dt>Constructor methods</dt> 
<dd><b>new()</b>, <b>from_dec()</b>, <b>from_hex()</b>, <b>from_oct()</b>, <b>from_bin()</b>, <b>from_bytes()</b>, <b>from_ieee754()</b>, <b>from_base()</b>, <b>from_base_num()</b>, <b>bzero()</b>, <b>bone()</b>, <b>binf()</b>, <b>bnan()</b>, <b>bpi()</b>, <b>copy()</b>, <b>as_int()</b>, <b>as_rat()</b>, <b>as_float()</b></dd> 
<dt>Boolean methods</dt> 
<dd><b>is_zero()</b>, <b>is_one()</b>, <b>is_finite()</b>, <b>is_inf()</b>, <b>is_nan()</b>, <b>is_positive()</b>, <b>is_pos()</b>, <b>is_negative()</b>, <b>is_neg()</b>, <b>is_non_positive()</b>, <b>is_non_negative()</b>, <b>is_odd()</b>, <b>is_even()</b>, <b>is_int()</b></dd> 
<dt>Comparison methods</dt> 
<dd><b>bcmp()</b>, <b>bacmp()</b>, <b>beq()</b>, <b>bne()</b>, <b>blt()</b>, <b>ble()</b>, <b>bgt()</b>, <b>bge()</b></dd> 
<dt>Arithmetic methods</dt> 
<dd><b>bneg()</b>, <b>babs()</b>, <b>bsgn()</b>, <b>bnorm()</b>, <b>binc()</b>, <b>bdec()</b>, <b>badd()</b>, <b>bsub()</b>, <b>bmul()</b>, <b>bdiv()</b>, <b>bmod()</b>, <b>bfdiv()</b>, <b>bfmod()</b>, <b>btdiv()</b>, <b>btmod()</b>, <b>binv()</b>, <b>bsqrt()</b>, <b>bpow()</b>, <b>broot()</b>, <b>bmuladd()</b>, <b>bmodpow()</b>, <b>bmodinv()</b>, <b>blog()</b>, <b>bexp()</b>, <b>bilog2()</b>, <b>bilog10()</b>, <b>bclog2()</b>, <b>bclog10()</b>, <b>bnok()</b>, <b>bperm()</b>, <b>bhyperop()</b>, <b>hyperop()</b>, <b>buparrow()</b>, <b>uparrow()</b>, <b>backermann()</b>, <b>ackermann()</b>, <b>bsin()</b>, <b>bcos()</b>, <b>batan()</b>, <b>batan2()</b>, <b>bfac()</b>, <b>bdfac()</b>, <b>btfac()</b>, <b>bmfac()</b>, <b>bfib()</b>, <b>blucas()</b>, <b>blsft()</b>, <b>brsft()</b></dd> 
<dt>Bitwise methods</dt> 
<dd><b>bblsft()</b>, <b>bbrsft()</b>, <b>band()</b>, <b>bior()</b>, <b>bxor()</b>, <b>bnot()</b></dd> 
<dt>Rounding methods</dt> 
<dd><b>round()</b>, <b>bround()</b>, <b>bfround()</b>, <b>bfloor()</b>, <b>bceil()</b>, <b>bint()</b></dd> 
<dt>Other mathematical methods</dt> 
<dd><b>bgcd()</b>, <b>blcm()</b></dd> 
<dt>Object property methods</dt> 
<dd><b>sign()</b>, <b>digit()</b>, <b>bdigitsum()</b>, <b>digitsum()</b>, <b>length()</b>, <b>mantissa()</b>, <b>exponent()</b>, <b>parts()</b>, <b>sparts()</b>, <b>nparts()</b>, <b>eparts()</b>, <b>dparts()</b>, <b>fparts()</b>, <b>numerator()</b>, <b>denominator()</b></dd> 
<dt>String conversion methods</dt> 
<dd><b>bstr()</b>, <b>bsstr()</b>, <b>bnstr()</b>, <b>bestr()</b>, <b>bdstr()</b>, <b>bfstr()</b>, <b>to_hex()</b>, <b>to_oct()</b>, <b>to_bin()</b>, <b>to_bytes()</b>, <b>to_ieee754()</b>, <b>to_base()</b>, <b>to_base_num()</b>, <b>as_hex()</b>, <b>as_oct()</b>, <b>as_bin()</b>, <b>as_bytes()</b></dd> 
<dt>Other conversion methods</dt> 
<dd><b>numify()</b></dd> 
<dt>Utility methods</dt> 
<dd><b>dec_str_to_dec_flt_str()</b>, <b>hex_str_to_dec_flt_str()</b>, <b>oct_str_to_dec_flt_str()</b>, <b>bin_str_to_dec_flt_str()</b>, <b>dec_str_to_dec_str()</b>, <b>hex_str_to_dec_str()</b>, <b>oct_str_to_dec_str()</b>, <b>bin_str_to_dec_str()</b></dd>
</dl> 
<dl> 
<dt>ACCURACY AND PRECISION</dt> 

</dl> <dl> 
<dt>Accuracy A</dt> 
 
<dt>Precision P</dt> 
 
<dt>Rounding mode R</dt> 
<dd>'trunc', 'even', 'odd', '+inf', '-inf', 'zero', 'common'</dd> 
<dt>Fallback F</dt> 
 
<dt>More details on rounding</dt> 
<dd>Precision, Accuracy (significant digits), Setting/Accessing, Creating numbers, Usage, Precedence, Overriding globals, Local settings, Rounding, Default values, Remarks</dd>
</dl> 
<dl> 
<dt>INTERNALS</dt> 

</dl> <dl> 
<dt>Math Library</dt> 
 
<dt>Sign</dt> 

</dl> 
<dl> 
<dt>EXAMPLES</dt> 
 
<dt>NUMERIC LITERALS</dt> 

</dl> <dl> 
<dt>Hexadecimal, octal, and binary floating point literals</dt> 

</dl> 
<dl> 
<dt>PERFORMANCE</dt> 

</dl> <dl> 
<dt>Alternative math libraries</dt> 

</dl> 
<dl> 
<dt>SUBCLASSING</dt> 

</dl> <dl> 
<dt>Subclassing Math::BigInt</dt> 

</dl> 
<dl> 
<dt>UPGRADING</dt> 

</dl> <dl> 
<dt>Auto-upgrade</dt> 

</dl> 
<dl> 
<dt>EXPORTS</dt> 
 
<dt>CAVEATS</dt> 
<dd>Comparing numbers as strings, <b>oct()</b>/<b>hex()</b>, <b>int()</b>, Modifying and =, Overloading -$x, Mixing different object types</dd> 
<dt>BUGS</dt> 
 
<dt>SUPPORT</dt> 
<dd>GitHub, RT: CPAN's request tracker, MetaCPAN, CPAN Testers Matrix</dd> 
<dt>LICENSE</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 

</dl> <h3>Math::BigInt::Calc - pure Perl module to support Math::BigInt</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>OPTIONS</dt> 
<dd>base_len, use_int</dd> 
<dt>METHODS</dt> 
<dd><b>_base_len()</b></dd> 
<dt>SEE ALSO</dt> 

</dl> <h3>Math::BigInt::FastCalc - Math::BigInt::Calc with some XS for more speed</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>STORAGE</dt> 
 
<dt>METHODS</dt> 
 
<dt>BUGS</dt> 
 
<dt>SUPPORT</dt> 
<dd>GitHub, RT: CPAN's request tracker, MetaCPAN, CPAN Testers Matrix</dd> 
<dt>LICENSE</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Math::BigInt::Lib - virtual parent class for Math::BigInt libraries</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>General Notes</dt> 
<dd>CLASS-&gt;<b>api_version()</b>, CLASS-&gt;_new(STR), CLASS-&gt;<b>_zero()</b>, CLASS-&gt;<b>_one()</b>, CLASS-&gt;<b>_two()</b>, CLASS-&gt;<b>_ten()</b>, CLASS-&gt;_from_bin(STR), CLASS-&gt;_from_oct(STR), CLASS-&gt;_from_hex(STR), CLASS-&gt;_from_bytes(STR), CLASS-&gt;_from_base(STR, BASE, COLLSEQ), CLASS-&gt;_from_base_num(ARRAY, BASE), CLASS-&gt;_add(OBJ1, OBJ2), CLASS-&gt;_mul(OBJ1, OBJ2), CLASS-&gt;_div(OBJ1, OBJ2), CLASS-&gt;_sub(OBJ1, OBJ2, FLAG), CLASS-&gt;_sub(OBJ1, OBJ2), CLASS-&gt;_sadd(OBJ1, SIGN1, OBJ2, SIGN2), CLASS-&gt;_ssub(OBJ1, SIGN1, OBJ2, SIGN2), CLASS-&gt;_dec(OBJ), CLASS-&gt;_inc(OBJ), CLASS-&gt;_mod(OBJ1, OBJ2), CLASS-&gt;_sqrt(OBJ), CLASS-&gt;_root(OBJ, N), CLASS-&gt;_fac(OBJ), CLASS-&gt;_dfac(OBJ), CLASS-&gt;_pow(OBJ1, OBJ2), CLASS-&gt;_modinv(OBJ1, OBJ2), CLASS-&gt;_modpow(OBJ1, OBJ2, OBJ3), CLASS-&gt;_rsft(OBJ, N, B), CLASS-&gt;_lsft(OBJ, N, B), CLASS-&gt;_log_int(OBJ, B), CLASS-&gt;_ilog2(OBJ), CLASS-&gt;_ilog10(OBJ), CLASS-&gt;_clog2(OBJ), CLASS-&gt;_clog10(OBJ), CLASS-&gt;_gcd(OBJ1, OBJ2), CLASS-&gt;_lcm(OBJ1, OBJ2), CLASS-&gt;_fib(OBJ), CLASS-&gt;_lucas(OBJ), CLASS-&gt;_and(OBJ1, OBJ2), CLASS-&gt;_or(OBJ1, OBJ2), CLASS-&gt;_xor(OBJ1, OBJ2), CLASS-&gt;_sand(OBJ1, OBJ2, SIGN1, SIGN2), CLASS-&gt;_sor(OBJ1, OBJ2, SIGN1, SIGN2), CLASS-&gt;_sxor(OBJ1, OBJ2, SIGN1, SIGN2), CLASS-&gt;_is_zero(OBJ), CLASS-&gt;_is_one(OBJ), CLASS-&gt;_is_two(OBJ), CLASS-&gt;_is_ten(OBJ), CLASS-&gt;_is_even(OBJ), CLASS-&gt;_is_odd(OBJ), CLASS-&gt;_acmp(OBJ1, OBJ2), CLASS-&gt;_scmp(OBJ1, SIGN1, OBJ2, SIGN2), CLASS-&gt;_str(OBJ), CLASS-&gt;_to_bin(OBJ), CLASS-&gt;_to_oct(OBJ), CLASS-&gt;_to_hex(OBJ), CLASS-&gt;_to_bytes(OBJ), CLASS-&gt;_to_base(OBJ, BASE, COLLSEQ), CLASS-&gt;_to_base_num(OBJ, BASE), CLASS-&gt;_as_bin(OBJ), CLASS-&gt;_as_oct(OBJ), CLASS-&gt;_as_hex(OBJ), CLASS-&gt;_as_bytes(OBJ), CLASS-&gt;_num(OBJ), CLASS-&gt;_copy(OBJ), CLASS-&gt;_len(OBJ), CLASS-&gt;_zeros(OBJ), CLASS-&gt;_digit(OBJ, N), CLASS-&gt;_digitsum(OBJ), CLASS-&gt;_check(OBJ), CLASS-&gt;_set(OBJ)</dd> 
<dt>API version 2</dt> 
<dd>CLASS-&gt;_1ex(N), CLASS-&gt;_nok(OBJ1, OBJ2), CLASS-&gt;_alen(OBJ)</dd>
</dl> 
<dl> 
<dt>WRAP YOUR OWN</dt> 
 
<dt>BUGS</dt> 
 
<dt>SUPPORT</dt> 
<dd>GitHub Source Repository, RT: CPAN's request tracker, MetaCPAN, CPAN Testers Matrix</dd> 
<dt>LICENSE</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Math::BigRat - arbitrary size rational number math package</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Math Library</dt> 

</dl> 
<dl> 
<dt>METHODS</dt> 
<dd><b>new()</b>, <b>from_dec()</b>, <b>from_hex()</b>, <b>from_oct()</b>, <b>from_bin()</b>, <b>from_bytes()</b>, <b>from_ieee754()</b>, <b>from_base()</b>, <b>bzero()</b>, <b>bone()</b>, <b>binf()</b>, <b>bnan()</b>, <b>bpi()</b>, <b>copy()</b>, <b>as_int()</b>, <b>as_rat()</b>, <b>as_float()</b>, <b>bround()</b>/<b>round()</b>/<b>bfround()</b>, <b>is_zero()</b>, <b>is_one()</b>, <b>is_finite()</b>, <b>is_positive()</b>, <b>is_pos()</b>, <b>is_negative()</b>, <b>is_neg()</b>, <b>is_odd()</b>, <b>is_even()</b>, <b>is_int()</b></dd>
</dl> <dl> 
<dt>Comparison methods</dt> 
<dd><b>bcmp()</b>, <b>bacmp()</b>, <b>beq()</b>, <b>bne()</b>, <b>blt()</b>, <b>ble()</b>, <b>bgt()</b>, <b>bge()</b>, <b>blsft()</b>/<b>brsft()</b>, <b>bneg()</b>, <b>bnorm()</b>, <b>binc()</b>, <b>bdec()</b>, <b>badd()</b>, <b>bsub()</b>, <b>bmul()</b>, <b>bdiv()</b>, <b>bmod()</b>, <b>binv()</b>, <b>bsqrt()</b>, <b>bpow()</b>, <b>broot()</b>, <b>bmodpow()</b>, <b>bmodinv()</b>, <b>blog()</b>, <b>bexp()</b>, <b>bnok()</b>, <b>bperm()</b>, <b>bfac()</b>, <b>band()</b>, <b>bior()</b>, <b>bxor()</b>, <b>bnot()</b>, <b>bfloor()</b>, <b>bceil()</b>, <b>bint()</b>, <b>bgcd()</b>, <b>digit()</b>, <b>length()</b>, <b>parts()</b>, <b>dparts()</b>, <b>fparts()</b>, <b>numerator()</b>, <b>denominator()</b></dd> 
<dt>String conversion methods</dt> 
<dd><b>bstr()</b>, <b>bnstr()</b>, <b>bestr()</b>, <b>bdstr()</b>, <b>to_bytes()</b>, <b>to_ieee754()</b>, <b>as_hex()</b>, <b>as_oct()</b>, <b>as_bin()</b>, <b>numify()</b>, <b>config()</b></dd>
</dl> 
<dl> 
<dt>NUMERIC LITERALS</dt> 

</dl> <dl> 
<dt>Hexadecimal, octal, and binary floating point literals</dt> 

</dl> 
<dl> 
<dt>BUGS</dt> 
 
<dt>SUPPORT</dt> 
<dd>GitHub, RT: CPAN's request tracker, MetaCPAN, CPAN Testers Matrix</dd> 
<dt>LICENSE</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 

</dl> <h3>Math::Complex - complex numbers and associated mathematical functions</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>OPERATIONS</dt> 
 
<dt>CREATION</dt> 
 
<dt>DISPLAYING</dt> 

</dl> <dl> 
<dt>CHANGED IN PERL 5.6</dt> 

</dl> 
<dl> 
<dt>USAGE</dt> 
 
<dt>CONSTANTS</dt> 

</dl> <dl> 
<dt>PI</dt> 
 
<dt>Inf</dt> 

</dl> 
<dl> 
<dt>ERRORS DUE TO DIVISION BY ZERO OR LOGARITHM OF ZERO</dt> 
 
<dt>ERRORS DUE TO INDIGESTIBLE ARGUMENTS</dt> 
 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>Math::Trig - trigonometric functions</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>ANGLES</dt> 
 
<dt>TRIGONOMETRIC FUNCTIONS</dt> 
<dd><b>tan</b></dd>
</dl> <dl> 
<dt>ERRORS DUE TO DIVISION BY ZERO</dt> 
 
<dt>SIMPLE (REAL) ARGUMENTS, COMPLEX RESULTS</dt> 

</dl> 
<dl> 
<dt>PLANE ANGLE CONVERSIONS</dt> 
<dd>deg2rad, grad2rad, rad2deg, grad2deg, deg2grad, rad2grad, rad2rad, deg2deg, grad2grad</dd> 
<dt>RADIAL COORDINATE CONVERSIONS</dt> 

</dl> <dl> 
<dt>COORDINATE SYSTEMS</dt> 
 
<dt>3-D ANGLE CONVERSIONS</dt> 
<dd>cartesian_to_cylindrical, cartesian_to_spherical, cylindrical_to_cartesian, cylindrical_to_spherical, spherical_to_cartesian, spherical_to_cylindrical</dd>
</dl> 
<dl> 
<dt>GREAT CIRCLE DISTANCES AND DIRECTIONS</dt> 

</dl> <dl> 
<dt>great_circle_distance</dt> 
 
<dt>great_circle_direction</dt> 
 
<dt>great_circle_bearing</dt> 
 
<dt>great_circle_destination</dt> 
 
<dt>great_circle_midpoint</dt> 
 
<dt>great_circle_waypoint</dt> 

</dl> 
<dl> 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>CAVEAT FOR GREAT CIRCLE FORMULAS</dt> 
 
<dt>Real-valued asin and acos</dt> 
<dd>asin_real, acos_real</dd>
</dl> 
<dl> 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>Memoize - Make functions faster by trading space for time</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>EXAMPLE</dt> 
 
<dt>DETAILS</dt> 
 
<dt>OPTIONS</dt> 

</dl> <dl> 
<dt>INSTALL</dt> 
 
<dt>NORMALIZER</dt> 
 
<dt>&quot;SCALAR_CACHE&quot;, &quot;LIST_CACHE&quot;</dt> 
<dd>&quot;MEMORY&quot;, &quot;HASH&quot;, &quot;TIE&quot;, &quot;FAULT&quot;, &quot;MERGE&quot;</dd>
</dl> 
<dl> 
<dt>OTHER FACILITIES</dt> 

</dl> <dl> 
<dt>&quot;unmemoize&quot;</dt> 
 
<dt>&quot;flush_cache&quot;</dt> 

</dl> 
<dl> 
<dt>CAVEATS</dt> 
 
<dt>PERSISTENT CACHE SUPPORT</dt> 
 
<dt>EXPIRATION SUPPORT</dt> 
 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>THANK YOU</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>Memoize::AnyDBM_File - glue to provide EXISTS for AnyDBM_File for Storable use</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <h3>Memoize::Expire - Plug-in module for automatic expiration of memoized values</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>INTERFACE</dt> 
<dd> <pre> TIEHASH,  EXISTS,  STORE
    </pre> </dd> 
<dt>ALTERNATIVES</dt> 
 
<dt>CAVEATS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Memoize::NDBM_File - glue to provide EXISTS for NDBM_File for Storable use</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <h3>Memoize::SDBM_File - DEPRECATED compatibility shim</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <h3>Memoize::Storable - store Memoized data in Storable database</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <h3>Module::CoreList - what modules shipped with versions of perl</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>FUNCTIONS API</dt> 
<dd>first_release( MODULE ), first_release_by_date( MODULE ), &quot;find_modules( REGEX, [ LIST OF PERLS ] )&quot;, find_version( PERL_VERSION ), &quot;is_core( MODULE, [ MODULE_VERSION, [ PERL_VERSION ] ] )&quot;, &quot;is_deprecated( MODULE, PERL_VERSION )&quot;, deprecated_in( MODULE ), removed_from( MODULE ), removed_from_by_date( MODULE ), &quot;changes_between( PERL_VERSION, PERL_VERSION )&quot;</dd> 
<dt>DATA STRUCTURES</dt> 
<dd>%Module::CoreList::version, %Module::CoreList::delta, %Module::CoreList::released, %Module::CoreList::families, %Module::CoreList::deprecated, %Module::CoreList::upstream, %Module::CoreList::bug_tracker</dd> 
<dt>CAVEATS</dt> 
 
<dt>HISTORY</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Module::CoreList::Utils - what utilities shipped with versions of perl</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>FUNCTIONS API</dt> 
<dd>&quot;utilities&quot;, first_release( UTILITY ), first_release_by_date( UTILITY ), removed_from( UTILITY ), removed_from_by_date( UTILITY )</dd> 
<dt>DATA STRUCTURES</dt> 
<dd>%Module::CoreList::Utils::utilities</dd> 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Module::Load - runtime require of both modules and files</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Difference between &quot;load&quot; and &quot;autoload&quot;</dt> 

</dl> 
<dl> 
<dt>FUNCTIONS</dt> 
<dd>load, autoload, load_remote, autoload_remote</dd> 
<dt>Rules</dt> 
 
<dt>IMPORTS THE FUNCTIONS</dt> 
<dd>&quot;load&quot;,&quot;autoload&quot;,&quot;load_remote&quot;,&quot;autoload_remote&quot;, 'all', '','none',undef</dd> 
<dt>Caveats</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>ACKNOWLEDGEMENTS</dt> 
 
<dt>BUG REPORTS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>Module::Load::Conditional - Looking up module information / loading at runtime</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Methods</dt> 

</dl> <dl> 
<dt>$href = check_install( module =&gt; NAME [, version =&gt; VERSION, verbose =&gt; BOOL ] );</dt> 
<dd>module, version, verbose, file, dir, version, uptodate</dd>
</dl> 
<dl> 
<dt>$bool = can_load( modules =&gt; { NAME =&gt; VERSION [,NAME =&gt; VERSION] }, [verbose =&gt; BOOL, nocache =&gt; BOOL, autoload =&gt; BOOL] )</dt> 
<dd>modules, verbose, nocache, autoload</dd> 
<dt>@list = requires( MODULE );</dt> 
 
<dt>Global Variables</dt> 

</dl> <dl> 
<dt>$Module::Load::Conditional::VERBOSE</dt> 
 
<dt>$Module::Load::Conditional::FIND_VERSION</dt> 
 
<dt>$Module::Load::Conditional::CHECK_INC_HASH</dt> 
 
<dt>$Module::Load::Conditional::FORCE_SAFE_INC</dt> 
 
<dt>$Module::Load::Conditional::CACHE</dt> 
 
<dt>$Module::Load::Conditional::ERROR</dt> 
 
<dt>$Module::Load::Conditional::DEPRECATED</dt> 

</dl> 
<dl> 
<dt>See Also</dt> 
 
<dt>BUG REPORTS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>Module::Loaded - mark modules as loaded or unloaded</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>FUNCTIONS</dt> 

</dl> <dl> 
<dt>$bool = mark_as_loaded( PACKAGE );</dt> 

</dl> 
<dl> 
<dt>$bool = mark_as_unloaded( PACKAGE );</dt> 
 
<dt>$loc = is_loaded( PACKAGE );</dt> 
 
<dt>BUG REPORTS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>Module::Metadata - Gather package and POD information from perl module files</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CLASS METHODS</dt> 

</dl> <dl> 
<dt>&quot;new_from_file($filename, collect_pod =&gt; 1, decode_pod =&gt; 1)&quot;</dt> 
 
<dt>&quot;new_from_handle($handle, $filename, collect_pod =&gt; 1, decode_pod =&gt; 1)&quot;</dt> 
 
<dt>&quot;new_from_module($module, collect_pod =&gt; 1, inc =&gt; \@dirs, decode_pod =&gt; 1)&quot;</dt> 
 
<dt>&quot;find_module_by_name($module, \@dirs)&quot;</dt> 
 
<dt>&quot;find_module_dir_by_name($module, \@dirs)&quot;</dt> 
 
<dt>provides( %options )</dt> 
<dd>version <b>(required)</b>, dir, files, prefix</dd> 
<dt>&quot;package_versions_from_directory($dir, \@files?)&quot;</dt> 
 
<dt>&quot;log_info (internal)&quot;</dt> 

</dl> 
<dl> 
<dt>OBJECT METHODS</dt> 

</dl> <dl> 
<dt>name()</dt> 
 
<dt>version($package)</dt> 
 
<dt>filename()</dt> 
 
<dt>packages_inside()</dt> 
 
<dt>pod_inside()</dt> 
 
<dt>contains_pod()</dt> 
 
<dt>pod($section)</dt> 
 
<dt>is_indexable($package) or is_indexable()</dt> 

</dl> 
<dl> 
<dt>SUPPORT</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>CONTRIBUTORS</dt> 
 
<dt>COPYRIGHT &amp; LICENSE</dt> 

</dl> <h3>NDBM_File - Tied access to ndbm files</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>&quot;O_RDONLY&quot;, &quot;O_WRONLY&quot;, &quot;O_RDWR&quot;</dd> 
<dt>DIAGNOSTICS</dt> 

</dl> <dl> 
<dt>&quot;ndbm store returned -1, errno 22, key &quot;...&quot; at ...&quot;</dt> 

</dl> 
<dl> 
<dt>SECURITY AND PORTABILITY</dt> 
 
<dt>BUGS AND WARNINGS</dt> 

</dl> <h3>NEXT - Provide a pseudo-class NEXT (et al) that allows method redispatch</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Enforcing redispatch</dt> 
 
<dt>Avoiding repetitions</dt> 
 
<dt>Invoking all versions of a method with a single call</dt> 
 
<dt>Using &quot;EVERY&quot; methods</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>BUGS AND IRRITATIONS</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>Net::Cmd - Network Command class (as used by FTP, SMTP etc)</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Public Methods</dt> 
<dd>debug($level), message(), code(), ok(), status(), datasend($data), dataend()</dd> 
<dt>Protected Methods</dt> 
<dd>&quot;debug_print($dir, $text)&quot;, &quot;debug_text($dir, $text)&quot;, &quot;command($cmd[, $args, ... ])&quot;, unsupported(), response(), parse_response($text), getline(), ungetline($text), rawdatasend($data), read_until_dot(), tied_fh()</dd> 
<dt>Pseudo Responses</dt> 
<dd>Initial value, Connection closed, Timeout</dd>
</dl> 
<dl> 
<dt>EXPORTS</dt> 
<dd>Default Exports, Optional Exports, Export Tags</dd> 
<dt>KNOWN BUGS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>LICENCE</dt> 
 
<dt>VERSION</dt> 
 
<dt>DATE</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>Net::Config - Local configuration data for libnet</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 
<dd>requires_firewall($host)</dd> 
<dt>NetConfig Values</dt> 
<dd>nntp_hosts, snpp_hosts, pop3_hosts, smtp_hosts, ph_hosts, daytime_hosts, time_hosts, inet_domain, ftp_firewall, ftp_firewall_type, 0, 1, 2, 3, 4, 5, 6, 7, ftp_ext_passive, ftp_int_passive, local_netmask, test_hosts, test_exists</dd>
</dl> 
<dl> 
<dt>EXPORTS</dt> 
<dd>Default Exports, Optional Exports, Export Tags</dd> 
<dt>KNOWN BUGS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>LICENCE</dt> 
 
<dt>VERSION</dt> 
 
<dt>DATE</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>Net::Domain - Attempt to evaluate the current host's internet name and domain</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Functions</dt> 
<dd>hostfqdn(), domainname(), hostname(), hostdomain()</dd>
</dl> 
<dl> 
<dt>EXPORTS</dt> 
<dd>Default Exports, Optional Exports, Export Tags</dd> 
<dt>KNOWN BUGS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>LICENCE</dt> 
 
<dt>VERSION</dt> 
 
<dt>DATE</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>Net::FTP - FTP Client class</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Overview</dt> 
 
<dt>Class Methods</dt> 
<dd>&quot;new([$host][, %options])&quot;</dd> 
<dt>Object Methods</dt> 
<dd>&quot;login([$login[, $password[, $account]]])&quot;, starttls(), stoptls(), prot($level), host(), account($acct), &quot;authorize([$auth[, $resp]])&quot;, site($args), ascii(), binary(), type([$type]), &quot;rename($oldname, $newname)&quot;, delete($filename), cwd([$dir]), cdup(), passive([$passive]), pwd(), restart($where), &quot;rmdir($dir[, $recurse])&quot;, &quot;mkdir($dir[, $recurse])&quot;, &quot;alloc($size[, $record_size])&quot;, ls([$dir]), dir([$dir]), &quot;get($remote_file[, $local_file[, $where]])&quot;, &quot;put($local_file[, $remote_file])&quot;, &quot;put_unique($local_file[, $remote_file])&quot;, &quot;append($local_file[, $remote_file])&quot;, unique_name(), mdtm($file), size($file), supported($cmd), &quot;hash([$filehandle_glob_ref[, $bytes_per_hash_mark]])&quot;, feature($name), nlst([$dir]), list([$dir]), retr($file), stor($file), stou($file), appe($file), port([$port]), eprt([$port]), pasv(), epsv(), &quot;pasv_xfer($src_file, $dest_server[, $dest_file ])&quot;, &quot;pasv_xfer_unique($src_file, $dest_server[, $dest_file ])&quot;, pasv_wait($non_pasv_server), abort(), quit()</dd> 
<dt>Methods for the Adventurous</dt> 
<dd>&quot;quot($cmd[, $args])&quot;, can_inet6(), can_ssl()</dd> 
<dt>The dataconn Class</dt> 
 
<dt>Unimplemented</dt> 
<dd>&quot;SMNT&quot;, &quot;HELP&quot;, &quot;MODE&quot;, &quot;SYST&quot;, &quot;STAT&quot;, &quot;STRU&quot;, &quot;REIN&quot;</dd>
</dl> 
<dl> 
<dt>EXPORTS</dt> 
 
<dt>KNOWN BUGS</dt> 

</dl> <dl> 
<dt>Reporting Bugs</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>ACKNOWLEDGEMENTS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>LICENCE</dt> 
 
<dt>VERSION</dt> 
 
<dt>DATE</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>Net::NNTP - NNTP Client class</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 
<dd>&quot;new([$host][, %options])&quot;</dd> 
<dt>Object Methods</dt> 
<dd>host(), starttls(), &quot;article([{$msgid|$msgnum}[, $fh]])&quot;, &quot;body([{$msgid|$msgnum}[, [$fh]])&quot;, &quot;head([{$msgid|$msgnum}[, [$fh]])&quot;, articlefh([{$msgid|$msgnum}]), bodyfh([{$msgid|$msgnum}]), headfh([{$msgid|$msgnum}]), nntpstat([{$msgid|$msgnum}]), group([$group]), help(), &quot;ihave($msgid[, $message])&quot;, last(), date(), postok(), &quot;authinfo($user, $pass)&quot;, &quot;authinfo_simple($user, $pass)&quot;, list(), &quot;newgroups($since[, $distributions])&quot;, &quot;newnews($since[, $groups[, $distributions]])&quot;, next(), post([$message]), postfh(), slave(), quit(), can_inet6(), can_ssl()</dd> 
<dt>Extension Methods</dt> 
<dd>newsgroups([$pattern]), distributions(), distribution_patterns(), subscriptions(), overview_fmt(), active_times(), active([$pattern]), xgtitle($pattern), &quot;xhdr($header, $message_spec)&quot;, xover($message_spec), xpath($message_id), &quot;xpat($header, $pattern, $message_spec)&quot;, xrover($message_spec), listgroup([$group]), reader()</dd> 
<dt>Unsupported</dt> 
 
<dt>Definitions</dt> 
<dd>$message_spec, $pattern, Examples, &quot;[^]-]&quot;, *bdc, &quot;[0-9a-zA-Z]&quot;, &quot;a??d&quot;</dd>
</dl> 
<dl> 
<dt>EXPORTS</dt> 
 
<dt>KNOWN BUGS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>LICENCE</dt> 
 
<dt>VERSION</dt> 
 
<dt>DATE</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>Net::Netrc - OO interface to users netrc file</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>The <i>.netrc</i> File</dt> 
<dd>machine name, default, login name, password string, account string, macdef name</dd> 
<dt>Class Methods</dt> 
<dd>&quot;lookup($machine[, $login])&quot;</dd> 
<dt>Object Methods</dt> 
<dd>login(), password(), account(), lpa()</dd>
</dl> 
<dl> 
<dt>EXPORTS</dt> 
 
<dt>KNOWN BUGS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>LICENCE</dt> 
 
<dt>VERSION</dt> 
 
<dt>DATE</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>Net::POP3 - Post Office Protocol 3 Client class (RFC1939)</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 
<dd>&quot;new([$host][, %options])&quot;</dd> 
<dt>Object Methods</dt> 
<dd>host(), &quot;auth($username, $password)&quot;, user($user), pass($pass), &quot;login([$user[, $pass]])&quot;, starttls(%sslargs), &quot;apop([$user[, $pass]])&quot;, banner(), capa(), capabilities(), &quot;top($msgnum[, $numlines])&quot;, list([$msgnum]), &quot;get($msgnum[, $fh])&quot;, getfh($msgnum), last(), popstat(), ping($user), uidl([$msgnum]), delete($msgnum), reset(), quit(), can_inet6(), can_ssl()</dd> 
<dt>Notes</dt> 

</dl> 
<dl> 
<dt>EXPORTS</dt> 
 
<dt>KNOWN BUGS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>LICENCE</dt> 
 
<dt>VERSION</dt> 
 
<dt>DATE</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>Net::Ping - check a remote host for reachability</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Functions</dt> 
<dd>Net::Ping-&gt;new([proto, timeout, bytes, device, tos, ttl, family,	 	 host, port, bind, gateway, retrans, pingstring,		 <br/> source_verify econnrefused dontfrag		 IPV6_USE_MIN_MTU IPV6_RECVPATHMTU]) , $p-&gt;ping($host [, $timeout [, $family]]); , $p-&gt;source_verify( { 0 | 1 } ); , $p-&gt;service_check( { 0 | 1 } ); , $p-&gt;tcp_service_check( { 0 | 1 } ); , $p-&gt;hires( { 0 | 1 } ); , $p-&gt;time , $p-&gt;socket_blocking_mode( $fh, $mode ); , $p-&gt;IPV6_USE_MIN_MTU , $p-&gt;IPV6_RECVPATHMTU , $p-&gt;IPV6_HOPLIMIT , $p-&gt;IPV6_REACHCONF <i>NYI</i> , $p-&gt;bind($local_addr); , $p-&gt;message_type([$ping_type]); , $p-&gt;open($host); , $p-&gt;ack( [ $host ] ); , $p-&gt;nack( $failed_ack_host ); , $p-&gt;ack_unfork($host) , $p-&gt;ping_icmp([$host, $timeout, $family]) , $p-&gt;ping_icmpv6([$host, $timeout, $family]) , $p-&gt;ping_stream([$host, $timeout, $family]) , $p-&gt;ping_syn([$host, $ip, $start_time, $stop_time]) , $p-&gt;ping_syn_fork([$host, $timeout, $family]) , $p-&gt;ping_tcp([$host, $timeout, $family]) , $p-&gt;ping_udp([$host, $timeout, $family]) , $p-&gt;ping_external([$host, $timeout, $family]) , $p-&gt;tcp_connect([$ip, $timeout]) , $p-&gt;tcp_echo([$ip, $timeout, $pingstring]) , $p-&gt;<b>close()</b>; , $p-&gt;port_number([$port_number]) , $p-&gt;mselect , $p-&gt;ntop , $p-&gt;checksum($msg) , $p-&gt;icmp_result , pingecho($host [, $timeout]); , wakeonlan($mac, [$host, [$port]])</dd>
</dl> 
<dl> 
<dt>NOTES</dt> 
 
<dt>INSTALL</dt> 
 
<dt>BUGS</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>Net::SMTP - Simple Mail Transfer Protocol Client</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 
<dd>&quot;new([$host][, %options])&quot;</dd>
</dl> 
<dl> 
<dt>Object Methods</dt> 
<dd>banner(), domain(), hello($domain), host(), etrn($domain), starttls(%sslargs), &quot;auth($username, $password)&quot;, auth($sasl), &quot;mail($address[, %options])&quot;, send($address), send_or_mail($address), send_and_mail($address), reset(), &quot;recipient($address[, $address[, ...]][, %options])&quot;, &quot;to($address[, $address[, ...]])&quot;, &quot;cc($address[, $address[, ...]])&quot;, &quot;bcc($address[, $address[, ...]])&quot;, data([$data]), bdat($data), bdatlast($data), expand($address), verify($address), help([$subject]), quit(), can_inet6(), can_ssl()</dd>
</dl> <dl> 
<dt>Addresses</dt> 

</dl> 
<dl> 
<dt>EXAMPLES</dt> 
 
<dt>EXPORTS</dt> 
 
<dt>KNOWN BUGS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>LICENCE</dt> 
 
<dt>VERSION</dt> 
 
<dt>DATE</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>Net::Time - time and daytime network client interface</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Functions</dt> 
<dd>&quot;inet_time([$host[, $protocol[, $timeout]]])&quot;, &quot;inet_daytime([$host[, $protocol[, $timeout]]])&quot;</dd>
</dl> 
<dl> 
<dt>EXPORTS</dt> 
<dd>Default Exports, Optional Exports, Export Tags</dd> 
<dt>KNOWN BUGS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>LICENCE</dt> 
 
<dt>VERSION</dt> 
 
<dt>DATE</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>Net::hostent - by-name interface to Perl's built-in gethost*() functions</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>EXAMPLES</dt> 
 
<dt>NOTE</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Net::libnetFAQ, libnetFAQ - libnet Frequently Asked Questions</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Where to get this document</dt> 
 
<dt>How to contribute to this document</dt> 

</dl> 
<dl> 
<dt>Author and Copyright Information</dt> 

</dl> <dl> 
<dt>Disclaimer</dt> 

</dl> 
<dl> 
<dt>Obtaining and installing libnet</dt> 

</dl> <dl> 
<dt>What is libnet ?</dt> 
 
<dt>Which version of perl do I need ?</dt> 
 
<dt>What other modules do I need ?</dt> 
 
<dt>What machines support libnet ?</dt> 
 
<dt>Where can I get the latest libnet release</dt> 

</dl> 
<dl> 
<dt>Using Net::FTP</dt> 

</dl> <dl> 
<dt>How do I download files from an FTP server ?</dt> 
 
<dt>How do I transfer files in binary mode ?</dt> 
 
<dt>How can I get the size of a file on a remote FTP server ?</dt> 
 
<dt>How can I get the modification time of a file on a remote FTP server ?</dt> 
 
<dt>How can I change the permissions of a file on a remote server ?</dt> 
 
<dt>Can I do a reget operation like the ftp command ?</dt> 
 
<dt>How do I get a directory listing from an FTP server ?</dt> 
 
<dt>Changing directory to &quot;&quot; does not fail ?</dt> 
 
<dt>I am behind a SOCKS firewall, but the Firewall option does not work ?</dt> 
 
<dt>I am behind an FTP proxy firewall, but cannot access machines outside ?</dt> 
 
<dt>My ftp proxy firewall does not listen on port 21</dt> 
 
<dt>Is it possible to change the file permissions of a file on an FTP server ?</dt> 
 
<dt>I have seen scripts call a method message, but cannot find it documented ?</dt> 
 
<dt>Why does Net::FTP not implement mput and mget methods</dt> 

</dl> 
<dl> 
<dt>Using Net::SMTP</dt> 

</dl> <dl> 
<dt>Why can't the part of an Email address after the @ be used as the hostname ?</dt> 
 
<dt>Why does Net::SMTP not do DNS MX lookups ?</dt> 
 
<dt>The verify method always returns true ?</dt> 

</dl> 
<dl> 
<dt>Debugging scripts</dt> 

</dl> <dl> 
<dt>How can I debug my scripts that use Net::* modules ?</dt> 

</dl> 
<dl> 
<dt>AUTHOR AND COPYRIGHT</dt> 

</dl> <h3>Net::netent - by-name interface to Perl's built-in getnet*() functions</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>EXAMPLES</dt> 
 
<dt>NOTE</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Net::protoent - by-name interface to Perl's built-in getproto*() functions</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>NOTE</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Net::servent - by-name interface to Perl's built-in getserv*() functions</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>EXAMPLES</dt> 
 
<dt>NOTE</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>O - Generic interface to Perl Compiler backends</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CONVENTIONS</dt> 
 
<dt>IMPLEMENTATION</dt> 
 
<dt>BUGS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>ODBM_File - Tied access to odbm files</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>&quot;O_RDONLY&quot;, &quot;O_WRONLY&quot;, &quot;O_RDWR&quot;</dd> 
<dt>DIAGNOSTICS</dt> 

</dl> <dl> 
<dt>&quot;odbm store returned -1, errno 22, key &quot;...&quot; at ...&quot;</dt> 

</dl> 
<dl> 
<dt>SECURITY AND PORTABILITY</dt> 
 
<dt>BUGS AND WARNINGS</dt> 

</dl> <h3>Opcode - Disable named opcodes when compiling perl code</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>NOTE</dt> 
 
<dt>WARNING</dt> 
 
<dt>Operator Names and Operator Lists</dt> 
<dd>an operator name (opname), an operator tag name (optag), a negated opname or optag, an operator set (opset)</dd> 
<dt>Opcode Functions</dt> 
<dd>opcodes, opset (OP, ...), opset_to_ops (OPSET), opset_to_hex (OPSET), full_opset, empty_opset, invert_opset (OPSET), verify_opset (OPSET, ...), define_optag (OPTAG, OPSET), opmask_add (OPSET), opmask, opdesc (OP, ...), opdump (PAT)</dd> 
<dt>Manipulating Opsets</dt> 
 
<dt>TO DO (maybe)</dt> 
 
<dt>Predefined Opcode Tags</dt> 
<dd>:base_core, :base_mem, :base_loop, :base_io, :base_orig, :base_math, :base_thread, :default, :filesys_read, :sys_db, :browse, :filesys_open, :filesys_write, :subprocess, :ownprocess, :others, :load, :still_to_be_decided, :dangerous</dd> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 

</dl> <h3>POSIX - Perl interface to IEEE Std 1003.1</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CAVEATS</dt> 
 
<dt>FUNCTIONS</dt> 
<dd>&quot;_exit&quot;, &quot;abort&quot;, &quot;abs&quot;, &quot;access&quot;, &quot;acos&quot;, &quot;acosh&quot;, &quot;alarm&quot;, &quot;asctime&quot;, &quot;asin&quot;, &quot;asinh&quot;, &quot;assert&quot;, &quot;atan&quot;, &quot;atanh&quot;, &quot;atan2&quot;, &quot;atexit&quot;, &quot;atof&quot;, &quot;atoi&quot;, &quot;atol&quot;, &quot;bsearch&quot;, &quot;calloc&quot;, &quot;cbrt&quot;, &quot;ceil&quot;, &quot;chdir&quot;, &quot;chmod&quot;, &quot;chown&quot;, &quot;clearerr&quot;, &quot;clock&quot;, &quot;close&quot;, &quot;closedir&quot;, &quot;cos&quot;, &quot;cosh&quot;, &quot;copysign&quot;, &quot;creat&quot;, &quot;ctermid&quot;, &quot;ctime&quot;, &quot;cuserid&quot; [POSIX.1-1988], &quot;difftime&quot;, &quot;div&quot;, &quot;dup&quot;, &quot;dup2&quot;, &quot;erf&quot;, &quot;erfc&quot;, &quot;errno&quot;, &quot;execl&quot;, &quot;execle&quot;, &quot;execlp&quot;, &quot;execv&quot;, &quot;execve&quot;, &quot;execvp&quot;, &quot;exit&quot;, &quot;exp&quot;, &quot;expm1&quot;, &quot;fabs&quot;, &quot;fcntl&quot;, &quot;fdopen&quot;, &quot;feof&quot;, &quot;ferror&quot;, &quot;fflush&quot;, &quot;fgetc&quot;, &quot;fgetpos&quot;, &quot;fgets&quot;, &quot;fileno&quot;, &quot;floor&quot;, &quot;fdim&quot;, &quot;fegetround&quot;, &quot;fesetround&quot;, &quot;fma&quot;, &quot;fmax&quot;, &quot;fmin&quot;, &quot;fmod&quot;, &quot;fopen&quot;, &quot;fork&quot;, &quot;fpathconf&quot;, &quot;fpclassify&quot;, &quot;fprintf&quot;, &quot;fputc&quot;, &quot;fputs&quot;, &quot;fread&quot;, &quot;free&quot;, &quot;freopen&quot;, &quot;frexp&quot;, &quot;fscanf&quot;, &quot;fseek&quot;, &quot;fsetpos&quot;, &quot;fstat&quot;, &quot;fsync&quot;, &quot;ftell&quot;, &quot;fwrite&quot;, &quot;getc&quot;, &quot;getchar&quot;, &quot;getcwd&quot;, &quot;getegid&quot;, &quot;getenv&quot;, &quot;geteuid&quot;, &quot;getgid&quot;, &quot;getgrgid&quot;, &quot;getgrnam&quot;, &quot;getgroups&quot;, &quot;getlogin&quot;, &quot;getpayload&quot;, &quot;getpgrp&quot;, &quot;getpid&quot;, &quot;getppid&quot;, &quot;getpwnam&quot;, &quot;getpwuid&quot;, &quot;gets&quot;, &quot;getuid&quot;, &quot;gmtime&quot;, &quot;hypot&quot;, &quot;ilogb&quot;, &quot;Inf&quot;, &quot;isalnum&quot;, &quot;isalpha&quot;, &quot;isatty&quot;, &quot;iscntrl&quot;, &quot;isdigit&quot;, &quot;isfinite&quot;, &quot;isgraph&quot;, &quot;isgreater&quot;, &quot;isinf&quot;, &quot;islower&quot;, &quot;isnan&quot;, &quot;isnormal&quot;, &quot;isprint&quot;, &quot;ispunct&quot;, &quot;issignaling&quot;, &quot;isspace&quot;, &quot;isupper&quot;, &quot;isxdigit&quot;, &quot;j0&quot;, &quot;j1&quot;, &quot;jn&quot;, &quot;y0&quot;, &quot;y1&quot;, &quot;yn&quot;, &quot;kill&quot;, &quot;labs&quot;, &quot;lchown&quot;, &quot;ldexp&quot;, &quot;ldiv&quot;, &quot;lgamma&quot;, &quot;log1p&quot;, &quot;log2&quot;, &quot;logb&quot;, &quot;link&quot;, &quot;localeconv&quot;, &quot;localtime&quot;, &quot;log&quot;, &quot;log10&quot;, &quot;longjmp&quot;, &quot;lseek&quot;, &quot;lrint&quot;, &quot;lround&quot;, &quot;malloc&quot;, &quot;mblen&quot;, &quot;mbtowc&quot;, &quot;memchr&quot;, &quot;memcmp&quot;, &quot;memcpy&quot;, &quot;memmove&quot;, &quot;memset&quot;, &quot;mkdir&quot;, &quot;mkfifo&quot;, &quot;mktime&quot;, &quot;modf&quot;, &quot;NaN&quot;, &quot;nan&quot;, &quot;nearbyint&quot;, &quot;nextafter&quot;, &quot;nexttoward&quot;, &quot;nice&quot;, &quot;offsetof&quot;, &quot;open&quot;, &quot;opendir&quot;, &quot;pathconf&quot;, &quot;pause&quot;, &quot;perror&quot;, &quot;pipe&quot;, &quot;pow&quot;, &quot;printf&quot;, &quot;putc&quot;, &quot;putchar&quot;, &quot;puts&quot;, &quot;qsort&quot;, &quot;raise&quot;, &quot;rand&quot;, &quot;read&quot;, &quot;readdir&quot;, &quot;realloc&quot;, &quot;remainder&quot;, &quot;remove&quot;, &quot;remquo&quot;, &quot;rename&quot;, &quot;rewind&quot;, &quot;rewinddir&quot;, &quot;rint&quot;, &quot;rmdir&quot;, &quot;round&quot;, &quot;scalbn&quot;, &quot;scanf&quot;, &quot;setgid&quot;, &quot;setjmp&quot;, &quot;setlocale&quot;, &quot;setpayload&quot;, &quot;setpayloadsig&quot;, &quot;setpgid&quot;, &quot;setsid&quot;, &quot;setuid&quot;, &quot;sigaction&quot;, &quot;siglongjmp&quot;, &quot;signbit&quot;, &quot;sigpending&quot;, &quot;sigprocmask&quot;, &quot;sigsetjmp&quot;, &quot;sigsuspend&quot;, &quot;sin&quot;, &quot;sinh&quot;, &quot;sleep&quot;, &quot;sprintf&quot;, &quot;sqrt&quot;, &quot;srand&quot;, &quot;sscanf&quot;, &quot;stat&quot;, &quot;strcat&quot;, &quot;strchr&quot;, &quot;strcmp&quot;, &quot;strcoll&quot;, &quot;strcpy&quot;, &quot;strcspn&quot;, &quot;strerror&quot;, &quot;strftime&quot;, &quot;strlen&quot;, &quot;strncat&quot;, &quot;strncmp&quot;, &quot;strncpy&quot;, &quot;strpbrk&quot;, &quot;strrchr&quot;, &quot;strspn&quot;, &quot;strstr&quot;, &quot;strtod&quot;, &quot;strtok&quot;, &quot;strtol&quot;, &quot;strtold&quot;, &quot;strtoul&quot;, &quot;strxfrm&quot;, &quot;sysconf&quot;, &quot;system&quot;, &quot;tan&quot;, &quot;tanh&quot;, &quot;tcdrain&quot;, &quot;tcflow&quot;, &quot;tcflush&quot;, &quot;tcgetpgrp&quot;, &quot;tcsendbreak&quot;, &quot;tcsetpgrp&quot;, &quot;tgamma&quot;, &quot;time&quot;, &quot;times&quot;, &quot;tmpfile&quot;, &quot;tmpnam&quot;, &quot;tolower&quot;, &quot;toupper&quot;, &quot;trunc&quot;, &quot;ttyname&quot;, &quot;tzname&quot;, &quot;tzset&quot;, &quot;umask&quot;, &quot;uname&quot;, &quot;ungetc&quot;, &quot;unlink&quot;, &quot;utime&quot;, &quot;vfprintf&quot;, &quot;vprintf&quot;, &quot;vsprintf&quot;, &quot;wait&quot;, &quot;waitpid&quot;, &quot;wctomb&quot;, &quot;write&quot;</dd> 
<dt>CLASSES</dt> 

</dl> <dl> 
<dt>&quot;POSIX::SigAction&quot;</dt> 
<dd>&quot;new&quot;, &quot;handler&quot;, &quot;mask&quot;, &quot;flags&quot;, &quot;safe&quot;</dd> 
<dt>&quot;POSIX::SigRt&quot;</dt> 
<dd>%SIGRT, &quot;SIGRTMIN&quot;, &quot;SIGRTMAX&quot;</dd> 
<dt>&quot;POSIX::SigSet&quot;</dt> 
<dd>&quot;new&quot;, &quot;addset&quot;, &quot;delset&quot;, &quot;emptyset&quot;, &quot;fillset&quot;, &quot;ismember&quot;</dd> 
<dt>&quot;POSIX::Termios&quot;</dt> 
<dd>&quot;new&quot;, &quot;getattr&quot;, &quot;getcc&quot;, &quot;getcflag&quot;, &quot;getiflag&quot;, &quot;getispeed&quot;, &quot;getlflag&quot;, &quot;getoflag&quot;, &quot;getospeed&quot;, &quot;setattr&quot;, &quot;setcc&quot;, &quot;setcflag&quot;, &quot;setiflag&quot;, &quot;setispeed&quot;, &quot;setlflag&quot;, &quot;setoflag&quot;, &quot;setospeed&quot;, Baud rate values, Terminal interface values, &quot;c_cc&quot; field values, &quot;c_cflag&quot; field values, &quot;c_iflag&quot; field values, &quot;c_lflag&quot; field values, &quot;c_oflag&quot; field values</dd>
</dl> 
<dl> 
<dt>PATHNAME CONSTANTS</dt> 
<dd>Constants</dd> 
<dt>POSIX CONSTANTS</dt> 
<dd>Constants</dd> 
<dt>RESOURCE CONSTANTS</dt> 
<dd>Constants</dd> 
<dt>SYSTEM CONFIGURATION</dt> 
<dd>Constants</dd> 
<dt>ERRNO</dt> 
<dd>Constants</dd> 
<dt>FCNTL</dt> 
<dd>Constants</dd> 
<dt>FLOAT</dt> 
<dd>Constants</dd> 
<dt>FLOATING-POINT ENVIRONMENT</dt> 
<dd>Constants</dd> 
<dt>LIMITS</dt> 
<dd>Constants</dd> 
<dt>LOCALE</dt> 
<dd>Constants</dd> 
<dt>MATH</dt> 
<dd>Constants</dd> 
<dt>SIGNAL</dt> 
<dd>Constants</dd> 
<dt>STAT</dt> 
<dd>Constants, Macros</dd> 
<dt>STDLIB</dt> 
<dd>Constants</dd> 
<dt>STDIO</dt> 
<dd>Constants</dd> 
<dt>TIME</dt> 
<dd>Constants</dd> 
<dt>UNISTD</dt> 
<dd>Constants</dd> 
<dt>WAIT</dt> 
<dd>Constants, &quot;WNOHANG&quot;, &quot;WUNTRACED&quot;, Macros, &quot;WIFEXITED&quot;, &quot;WEXITSTATUS&quot;, &quot;WIFSIGNALED&quot;, &quot;WTERMSIG&quot;, &quot;WIFSTOPPED&quot;, &quot;WSTOPSIG&quot;</dd> 
<dt>WINSOCK</dt> 
<dd>Constants</dd>
</dl> <h3>Params::Check - A generic input parsing/checking mechanism.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Template</dt> 
<dd>default, required, strict_type, defined, no_override, store, allow</dd> 
<dt>Functions</dt> 

</dl> <dl> 
<dt>check( \%tmpl, \%args, [$verbose] );</dt> 
<dd>Template, Arguments, Verbose</dd>
</dl> 
<dl> 
<dt>allow( $test_me, \@criteria );</dt> 
<dd>string, regexp, subroutine, array ref</dd> 
<dt><b>last_error()</b></dt> 
 
<dt>Global Variables</dt> 

</dl> <dl> 
<dt>$Params::Check::VERBOSE</dt> 
 
<dt>$Params::Check::STRICT_TYPE</dt> 
 
<dt>$Params::Check::ALLOW_UNKNOWN</dt> 
 
<dt>$Params::Check::STRIP_LEADING_DASHES</dt> 
 
<dt>$Params::Check::NO_DUPLICATES</dt> 
 
<dt>$Params::Check::PRESERVE_CASE</dt> 
 
<dt>$Params::Check::ONLY_ALLOW_DEFINED</dt> 
 
<dt>$Params::Check::SANITY_CHECK_TEMPLATE</dt> 
 
<dt>$Params::Check::WARNINGS_FATAL</dt> 
 
<dt>$Params::Check::CALLER_DEPTH</dt> 

</dl> 
<dl> 
<dt>Acknowledgements</dt> 
 
<dt>BUG REPORTS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>Parse::CPAN::Meta - Parse META.yml and META.json CPAN metadata files</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>load_file</dt> 
 
<dt>load_yaml_string</dt> 
 
<dt>load_json_string</dt> 
 
<dt>load_string</dt> 
 
<dt>yaml_backend</dt> 
 
<dt>json_backend</dt> 
 
<dt>json_decoder</dt> 

</dl> 
<dl> 
<dt>FUNCTIONS</dt> 

</dl> <dl> 
<dt>Load</dt> 
 
<dt>LoadFile</dt> 

</dl> 
<dl> 
<dt>ENVIRONMENT</dt> 

</dl> <dl> 
<dt>CPAN_META_JSON_DECODER</dt> 
 
<dt>CPAN_META_JSON_BACKEND</dt> 
 
<dt>PERL_JSON_BACKEND</dt> 
 
<dt>PERL_YAML_BACKEND</dt> 

</dl> 
<dl> 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>Perl::OSType - Map Perl operating system names to generic types</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>USAGE</dt> 

</dl> <dl> 
<dt><b>os_type()</b></dt> 
 
<dt><b>is_os_type()</b></dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 

</dl> <dl> 
<dt>Bugs / Feature Requests</dt> 
 
<dt>Source Code</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>CONTRIBUTORS</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>PerlIO - On demand loader for PerlIO layers and root of PerlIO::* name space</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Layers</dt> 
<dd>:unix, :stdio, :perlio, :crlf, :utf8, :bytes, :raw, :pop</dd> 
<dt>Custom Layers</dt> 
<dd>:encoding, :mmap, :via, :scalar</dd> 
<dt>Alternatives to raw</dt> 
 
<dt>Defaults and how to override them</dt> 
 
<dt>Querying the layers of filehandles</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>PerlIO::encoding - encoding layer</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>PerlIO::mmap - Memory mapped IO</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>IMPLEMENTATION NOTE</dt> 

</dl> <h3>PerlIO::scalar - in-memory IO, scalar IO</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>IMPLEMENTATION NOTE</dt> 

</dl> <h3>PerlIO::via - Helper class for PerlIO layers implemented in perl</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>EXPECTED METHODS</dt> 
<dd>$class-&gt;PUSHED([$mode,[$fh]]), $obj-&gt;POPPED([$fh]), $obj-&gt;UTF8($belowFlag,[$fh]), $obj-&gt;OPEN($path,$mode,[$fh]), $obj-&gt;BINMODE([$fh]), $obj-&gt;FDOPEN($fd,[$fh]), $obj-&gt;SYSOPEN($path,$imode,$perm,[$fh]), $obj-&gt;FILENO($fh), $obj-&gt;READ($buffer,$len,$fh), $obj-&gt;WRITE($buffer,$fh), $obj-&gt;FILL($fh), $obj-&gt;CLOSE($fh), $obj-&gt;SEEK($posn,$whence,$fh), $obj-&gt;TELL($fh), $obj-&gt;UNREAD($buffer,$fh), $obj-&gt;FLUSH($fh), $obj-&gt;SETLINEBUF($fh), $obj-&gt;CLEARERR($fh), $obj-&gt;ERROR($fh), $obj-&gt;EOF($fh)</dd> 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>Example - a Hexadecimal Handle</dt> 

</dl>  <h3>PerlIO::via::QuotedPrint - PerlIO layer for quoted-printable strings</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>EXPORTS</dt> 
 
<dt>KNOWN BUGS</dt> 
 
<dt>FEEDBACK</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>ACKNOWLEDGEMENTS</dt> 
 
<dt>AVAILABILITY</dt> 
 
<dt>INSTALLATION</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>LICENCE</dt> 
 
<dt>VERSION</dt> 
 
<dt>DATE</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>Pod::Checker - check pod documents for syntax errors</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>OPTIONS/ARGUMENTS</dt> 

</dl> <dl> 
<dt><b>podchecker()</b></dt> 
<dd><b>-warnings</b> =&gt; <i>val</i>, <b>-quiet</b> =&gt; <i>val</i></dd>
</dl> 
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>DIAGNOSTICS</dt> 

</dl> <dl> 
<dt>Errors</dt> 
<dd>empty =headn, =over on line <i>N</i> without closing =back, You forgot a '=back' before '=head<i>N</i>', =over is the last thing in the document?!, '=item' outside of any '=over', =back without =over, Can't have a 0 in =over <i>N</i>, =over should be: '=over' or '=over positive_number', =begin <i>TARGET</i> without matching =end <i>TARGET</i>, =begin without a target?, =end <i>TARGET</i> without matching =begin, '=end' without a target?, '=end <i>TARGET</i>' is invalid, =end <i>CONTENT</i> doesn't match =begin <i>TARGET</i>, =for without a target?, unresolved internal link <i>NAME</i>, Unknown directive: <i>CMD</i>, Deleting unknown formatting code <i>SEQ</i>, Unterminated <i>SEQ</i>&lt;&gt; sequence, An E&lt;...&gt; surrounding strange content, An empty E&lt;&gt;, An empty &quot;L&lt;&gt;&quot;, An empty X&lt;&gt;, Spurious text after =pod / =cut, =back doesn't take any parameters, but you said =back <i>ARGUMENT</i>, =pod directives shouldn't be over one line long! Ignoring all <i>N</i> lines of content, =cut found outside a pod block, Invalid =encoding syntax: <i>CONTENT</i></dd> 
<dt>Warnings</dt> 
<dd>nested commands <i>CMD</i>&lt;...<i>CMD</i>&lt;...&gt;...&gt;, multiple occurrences (<i>N</i>) of link target <i>name</i>, line containing nothing but whitespace in paragraph, =item has no contents, You can't have =items (as at line <i>N</i>) unless the first thing after the =over is an =item, Expected '=item <i>EXPECTED VALUE</i>', Expected '=item *', Possible =item type mismatch: '<i>x</i>' found leading a supposed definition =item, You have '=item x' instead of the expected '=item <i>N</i>', Unknown E content in E&lt;<i>CONTENT</i>&gt;, empty =over/=back block, empty section in previous paragraph, Verbatim paragraph in NAME section, =head<i>n</i> without preceding higher level, A non-empty Z&lt;&gt;</dd> 
<dt>Hyperlinks</dt> 
<dd>ignoring leading/trailing whitespace in link, alternative text/node '%s' contains non-escaped | or /</dd>
</dl> 
<dl> 
<dt>RETURN VALUE</dt> 
 
<dt>EXAMPLES</dt> 
 
<dt>SCRIPTS</dt> 
 
<dt>INTERFACE</dt> 
<dd>end_B, end_C, end_Document, end_F, end_I, end_L, end_Para, end_S, end_X, end_fcode, end_for, end_head, end_head1, end_head2, end_head3, end_head4, end_item, end_item_bullet, end_item_number, end_item_text, handle_pod_and_cut, handle_text, handle_whiteline, hyperlink, scream, start_B, start_C, start_Data, start_F, start_I, start_L, start_Para, start_S, start_Verbatim, start_X, start_fcode, start_for, start_head, start_head1, start_head2, start_head3, start_head4, start_item_bullet, start_item_number, start_item_text, start_over, start_over_block, start_over_bullet, start_over_empty, start_over_number, start_over_text, whine</dd>
</dl>
<p>&quot;Pod::Checker-&gt;new( %options )&quot;</p>
<p>&quot;$checker-&gt;poderror( @args )&quot;, &quot;$checker-&gt;poderror( {%opts}, @args )&quot;</p>
<p>&quot;$checker-&gt;num_errors()&quot;</p>
<p>&quot;$checker-&gt;num_warnings()&quot;</p>
<p>&quot;$checker-&gt;name()&quot;</p>
<p>&quot;$checker-&gt;node()&quot;</p>
<p>&quot;$checker-&gt;idx()&quot;</p>
<p>&quot;$checker-&gt;hyperlinks()&quot;</p>
<p><b>line()</b></p>
<p><b>type()</b></p>
<p><b>page()</b></p>
<p><b>node()</b></p>
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>Pod::Escapes - for resolving Pod E&lt;...&gt; sequences</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>GOODIES</dt> 
<dd>e2char($e_content), e2charnum($e_content), $Name2character{<i>name</i>}, $Name2character_number{<i>name</i>}, $Latin1Code_to_fallback{<i>integer</i>}, $Latin1Char_to_fallback{<i>character</i>}, $Code2USASCII{<i>integer</i>}</dd> 
<dt>CAVEATS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>REPOSITORY</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Pod::Html - module to convert pod files to HTML</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>FUNCTIONS</dt> 

</dl> <dl> 
<dt>pod2html</dt> 
<dd>backlink, cachedir, css, flush, header, help, htmldir, htmlroot, index, infile, outfile, poderrors, podpath, podroot, quiet, recurse, title, verbose</dd> 
<dt>Formerly Exported Auxiliary Functions</dt> 
<dd>htmlify() (by default), anchorify() (upon request), relativize_url() (upon request)</dd>
</dl> 
<dl> 
<dt>ENVIRONMENT</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>Pod::Html::Util - helper functions for Pod-Html</h3>
<dl> 
<dt>SUBROUTINES</dt> 
 
<dt>process_command_line()</dt> 
 
<dt>usage()</dt> 
 
<dt>unixify()</dt> 
 
<dt>relativize_url()</dt> 
 
<dt>html_escape()</dt> 
 
<dt>htmlify()</dt> 
 
<dt>anchorify()</dt> 
 
<dt>trim_leading_whitespace()</dt> 

</dl> <h3>Pod::Man - Convert POD data to formatted *roff input</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CLASS METHODS</dt> 
<dd>new(ARGS), center, date, encoding, errors, fixed, fixedbold, fixeditalic, fixedbolditalic, guesswork, functions, manref, quoting, variables, language, lquote, rquote, name, nourls, quotes, release, section, stderr, utf8</dd> 
<dt>INSTANCE METHODS</dt> 
<dd>output_fh(FH), output_string(REF), parse_file(PATH), parse_from_file(INPUT, OUTPUT), parse_from_filehandle(FH, OUTPUT), parse_lines(LINES[, ...[, undef]]), parse_string_document(INPUT)</dd> 
<dt>ENCODING</dt> 

</dl> <dl> 
<dt>History</dt> 
 
<dt>Testing results</dt> 
<dd>[1], [2], [3]</dd>
</dl> 
<dl> 
<dt>DIAGNOSTICS</dt> 
<dd>roff font should be 1 or 2 chars, not &quot;%s&quot;, Invalid errors setting &quot;%s&quot;, Invalid quote specification &quot;%s&quot;, POD document had syntax errors</dd> 
<dt>ENVIRONMENT</dt> 
<dd>PERL_CORE, POD_MAN_DATE, SOURCE_DATE_EPOCH</dd> 
<dt>COMPATIBILITY</dt> 
 
<dt>BUGS</dt> 
 
<dt>CAVEATS</dt> 

</dl> <dl> 
<dt>Sentence spacing</dt> 
 
<dt>Hyphens and quotes</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Pod::ParseLink - Parse an L&lt;&gt; formatting code in POD text</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Pod::Perldoc - Look up Perl documentation in Pod format.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Pod::Perldoc::BaseTo - Base for Pod::Perldoc formatters</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Pod::Perldoc::GetOptsOO - Customized option parser for Pod::Perldoc</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>Call Pod::Perldoc::GetOptsOO::getopts($object, \@ARGV, $truth), Given -n, if there's a opt_n_with, it'll call $object-&gt;opt_n_with( ARGUMENT ) (e.g., &quot;-n foo&quot; =&gt; $object-&gt;opt_n_with('foo').	Ditto &quot;-nfoo&quot;), Otherwise (given -n) if there's an opt_n, we'll call it $object-&gt;opt_n($truth) (Truth defaults to 1), Otherwise we try calling $object-&gt;handle_unknown_option('n') (and we increment the error count by the return value of it), If there's no handle_unknown_option, then we just warn, and then increment the error counter</dd> 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Pod::Perldoc::ToANSI - render Pod with ANSI color escapes</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CAVEAT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Pod::Perldoc::ToChecker - let Perldoc check Pod for errors</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Pod::Perldoc::ToMan - let Perldoc render Pod as man pages</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CAVEAT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Pod::Perldoc::ToNroff - let Perldoc convert Pod to nroff</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CAVEAT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Pod::Perldoc::ToPod - let Perldoc render Pod as ... Pod!</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Pod::Perldoc::ToRtf - let Perldoc render Pod as RTF</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Pod::Perldoc::ToTerm - render Pod with terminal escapes</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>PAGER FORMATTING</dt> 
 
<dt>CAVEAT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Pod::Perldoc::ToText - let Perldoc render Pod as plaintext</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CAVEAT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Pod::Perldoc::ToTk - let Perldoc use Tk::Pod to render Pod</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Pod::Perldoc::ToXml - let Perldoc render Pod as XML</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Pod::Simple - framework for parsing Pod</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>MAIN METHODS</dt> 
<dd>&quot;$parser = <i>SomeClass</i>-&gt;new();&quot;, &quot;$parser-&gt;output_fh( *OUT );&quot;, &quot;$parser-&gt;output_string( \$somestring );&quot;, &quot;$parser-&gt;parse_file( <i>$some_filename</i> );&quot;, &quot;$parser-&gt;parse_file( *INPUT_FH );&quot;, &quot;$parser-&gt;parse_string_document( <i>$all_content</i> );&quot;, &quot;$parser-&gt;parse_lines( <i>...@lines...</i>, undef );&quot;, &quot;$parser-&gt;content_seen&quot;, &quot;<i>SomeClass</i>-&gt;filter( <i>$filename</i> );&quot;, &quot;<i>SomeClass</i>-&gt;filter( <i>*INPUT_FH</i> );&quot;, &quot;<i>SomeClass</i>-&gt;filter( <i>\$document_content</i> );&quot;</dd> 
<dt>SECONDARY METHODS</dt> 
<dd>&quot;$parser-&gt;parse_characters( <i>SOMEVALUE</i> )&quot;, &quot;$parser-&gt;no_whining( <i>SOMEVALUE</i> )&quot;, &quot;$parser-&gt;no_errata_section( <i>SOMEVALUE</i> )&quot;, &quot;$parser-&gt;complain_stderr( <i>SOMEVALUE</i> )&quot;, &quot;$parser-&gt;source_filename&quot;, &quot;$parser-&gt;doc_has_started&quot;, &quot;$parser-&gt;source_dead&quot;, &quot;$parser-&gt;strip_verbatim_indent( <i>SOMEVALUE</i> )&quot;, &quot;$parser-&gt;expand_verbatim_tabs( <i>n</i> )&quot;</dd> 
<dt>TERTIARY METHODS</dt> 
<dd>&quot;$parser-&gt;abandon_output_fh()&quot;, &quot;$parser-&gt;abandon_output_string()&quot;, &quot;$parser-&gt;accept_code( @codes )&quot;, &quot;$parser-&gt;accept_codes( @codes )&quot;, &quot;$parser-&gt;accept_directive_as_data( @directives )&quot;, &quot;$parser-&gt;accept_directive_as_processed( @directives )&quot;, &quot;$parser-&gt;accept_directive_as_verbatim( @directives )&quot;, &quot;$parser-&gt;accept_target( @targets )&quot;, &quot;$parser-&gt;accept_target_as_text( @targets )&quot;, &quot;$parser-&gt;accept_targets( @targets )&quot;, &quot;$parser-&gt;accept_targets_as_text( @targets )&quot;, &quot;$parser-&gt;any_errata_seen()&quot;, &quot;$parser-&gt;errata_seen()&quot;, &quot;$parser-&gt;detected_encoding()&quot;, &quot;$parser-&gt;encoding()&quot;, &quot;$parser-&gt;parse_from_file( $source, $to )&quot;, &quot;$parser-&gt;scream( @error_messages )&quot;, &quot;$parser-&gt;unaccept_code( @codes )&quot;, &quot;$parser-&gt;unaccept_codes( @codes )&quot;, &quot;$parser-&gt;unaccept_directive( @directives )&quot;, &quot;$parser-&gt;unaccept_directives( @directives )&quot;, &quot;$parser-&gt;unaccept_target( @targets )&quot;, &quot;$parser-&gt;unaccept_targets( @targets )&quot;, &quot;$parser-&gt;version_report()&quot;, &quot;$parser-&gt;whine( @error_messages )&quot;</dd> 
<dt>ENCODING</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;, Karl Williamson &quot;khw@cpan.org&quot;, Gabor Szabo &quot;szabgab@gmail.com&quot;, Shawn H Corey &quot;SHCOREY at cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::Checker -- check the Pod syntax of a document</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::Debug -- put Pod::Simple into trace/debug mode</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CAVEATS</dt> 
 
<dt>GUTS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::DumpAsText -- dump Pod-parsing events as text</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::DumpAsXML -- turn Pod into XML</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::HTML - convert Pod to HTML</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CALLING FROM THE COMMAND LINE</dt> 
 
<dt>CALLING FROM PERL</dt> 

</dl> <dl> 
<dt>Minimal code</dt> 
 
<dt>More detailed example</dt> 

</dl> 
<dl> 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>html_css</dt> 
 
<dt>html_javascript</dt> 
 
<dt>title_prefix</dt> 
 
<dt>title_postfix</dt> 
 
<dt>html_header_before_title</dt> 
 
<dt>top_anchor</dt> 
 
<dt>html_h_level</dt> 
 
<dt>index</dt> 
 
<dt>html_header_after_title</dt> 
 
<dt>html_footer</dt> 

</dl> 
<dl> 
<dt>SUBCLASSING</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>ACKNOWLEDGEMENTS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::HTMLBatch - convert several Pod files to several HTML files</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>FROM THE COMMAND LINE</dt> 

</dl> 
<dl> 
<dt>MAIN METHODS</dt> 
<dd>$batchconv = Pod::Simple::HTMLBatch-&gt;new;, $batchconv-&gt;batch_convert( <i>indirs</i>, <i>outdir</i> );, $batchconv-&gt;batch_convert( undef , ...);, $batchconv-&gt;batch_convert( q{@INC}, ...);, $batchconv-&gt;batch_convert( \@dirs , ...);, $batchconv-&gt;batch_convert( &quot;somedir&quot; , ...);, $batchconv-&gt;batch_convert( 'somedir:someother:also' , ...);, $batchconv-&gt;batch_convert( ... , undef );, $batchconv-&gt;batch_convert( ... , 'somedir' );</dd>
</dl> <dl> 
<dt>ACCESSOR METHODS</dt> 
<dd>$batchconv-&gt;verbose( <i>nonnegative_integer</i> );, $batchconv-&gt;index( <i>true-or-false</i> );, $batchconv-&gt;contents_file( <i>filename</i> );, $batchconv-&gt;contents_page_start( <i>HTML_string</i> );, $batchconv-&gt;contents_page_end( <i>HTML_string</i> );, $batchconv-&gt;add_css( $url );, $batchconv-&gt;add_javascript( $url );, $batchconv-&gt;css_flurry( <i>true-or-false</i> );, $batchconv-&gt;javascript_flurry( <i>true-or-false</i> );, $batchconv-&gt;no_contents_links( <i>true-or-false</i> );, $batchconv-&gt;html_render_class( <i>classname</i> );, $batchconv-&gt;search_class( <i>classname</i> );</dd>
</dl> 
<dl> 
<dt>NOTES ON CUSTOMIZATION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::JustPod -- just the Pod, the whole Pod, and nothing but the Pod</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::LinkSection -- represent &quot;section&quot; attributes of L codes</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::Methody -- turn Pod::Simple events into method calls</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHOD CALLING</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::PullParser -- a pull-parser interface to parsing Pod</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
<dd>my $token = $parser-&gt;get_token, $parser-&gt;unget_token( $token ), $parser-&gt;unget_token( $token1, $token2, ... ), $parser-&gt;set_source( $filename ), $parser-&gt;set_source( $filehandle_object ), $parser-&gt;set_source( \$document_source ), $parser-&gt;set_source( \@document_lines ), $parser-&gt;parse_file(...), $parser-&gt;parse_string_document(...), $parser-&gt;filter(...), $parser-&gt;parse_from_file(...), my $title_string = $parser-&gt;get_title, my $title_string = $parser-&gt;get_short_title, $author_name	 = $parser-&gt;get_author, $description_name = $parser-&gt;get_description, $version_block = $parser-&gt;get_version</dd> 
<dt>NOTE</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::PullParserEndToken -- end-tokens from Pod::Simple::PullParser</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>$token-&gt;tagname, $token-&gt;tagname(<i>somestring</i>), $token-&gt;tag(...), $token-&gt;is_tag(<i>somestring</i>) or $token-&gt;is_tagname(<i>somestring</i>)</dd> 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::PullParserStartToken -- start-tokens from Pod::Simple::PullParser</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>$token-&gt;tagname, $token-&gt;tagname(<i>somestring</i>), $token-&gt;tag(...), $token-&gt;is_tag(<i>somestring</i>) or $token-&gt;is_tagname(<i>somestring</i>), $token-&gt;attr(<i>attrname</i>), $token-&gt;attr(<i>attrname</i>, <i>newvalue</i>), $token-&gt;attr_hash</dd> 
<dt>SEE ALSO</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::PullParserTextToken -- text-tokens from Pod::Simple::PullParser</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>$token-&gt;text, $token-&gt;text(<i>somestring</i>), $token-&gt;<b>text_r()</b></dd> 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::PullParserToken -- tokens from Pod::Simple::PullParser</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>$token-&gt;type, $token-&gt;is_start, $token-&gt;is_text, $token-&gt;is_end, $token-&gt;dump</dd> 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::RTF -- format Pod as RTF</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>FORMAT CONTROL ATTRIBUTES</dt> 
<dd>$parser-&gt;head1_halfpoint_size( <i>halfpoint_integer</i> );, $parser-&gt;head2_halfpoint_size( <i>halfpoint_integer</i> );, $parser-&gt;head3_halfpoint_size( <i>halfpoint_integer</i> );, $parser-&gt;head4_halfpoint_size( <i>halfpoint_integer</i> );, $parser-&gt;codeblock_halfpoint_size( <i>halfpoint_integer</i> );, $parser-&gt;header_halfpoint_size( <i>halfpoint_integer</i> );, $parser-&gt;normal_halfpoint_size( <i>halfpoint_integer</i> );, $parser-&gt;no_proofing_exemptions( <i>true_or_false</i> );, $parser-&gt;doc_lang( <i>microsoft_decimal_language_code</i> )</dd> 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::Search - find POD documents in directory trees</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CONSTRUCTOR</dt> 
 
<dt>ACCESSORS</dt> 
<dd>$search-&gt;inc( <i>true-or-false</i> );, $search-&gt;verbose( <i>nonnegative-number</i> );, $search-&gt;limit_glob( <i>some-glob-string</i> );, $search-&gt;callback( <i>\&amp;some_routine</i> );, $search-&gt;laborious( <i>true-or-false</i> );, $search-&gt;recurse( <i>true-or-false</i> );, $search-&gt;shadows( <i>true-or-false</i> );, $search-&gt;is_case_insensitive( <i>true-or-false</i> );, $search-&gt;limit_re( <i>some-regxp</i> );, $search-&gt;dir_prefix( <i>some-string-value</i> );, $search-&gt;progress( <i>some-progress-object</i> );, $name2path = $self-&gt;name2path;, $path2name = $self-&gt;path2name;</dd> 
<dt>MAIN SEARCH METHODS</dt> 

</dl> <dl> 
<dt>&quot;$search-&gt;survey( @directories )&quot;</dt> 
<dd>&quot;name2path&quot;, &quot;path2name&quot;</dd> 
<dt>&quot;$search-&gt;simplify_name( $str )&quot;</dt> 
 
<dt>&quot;$search-&gt;find( $pod )&quot;</dt> 
 
<dt>&quot;$search-&gt;find( $pod, @search_dirs )&quot;</dt> 
 
<dt>&quot;$self-&gt;contains_pod( $file )&quot;</dt> 

</dl> 
<dl> 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::SimpleTree -- parse Pod into a simple parse tree</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
 
<dt>Tree Contents</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::Subclassing -- write a formatter as a Pod::Simple subclass</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>Pod::Simple, Pod::Simple::Methody, Pod::Simple::PullParser, Pod::Simple::SimpleTree</dd> 
<dt>Events</dt> 
<dd>&quot;$parser-&gt;_handle_element_start( <i>element_name</i>, <i>attr_hashref</i> )&quot;, &quot;$parser-&gt;_handle_element_end( <i>element_name</i> )&quot;, &quot;$parser-&gt;_handle_text(	<i>text_string</i>	)&quot;, events with an element_name of Document, events with an element_name of Para, events with an element_name of B, C, F, or I, events with an element_name of S, events with an element_name of X, events with an element_name of L, events with an element_name of E or Z, events with an element_name of Verbatim, events with an element_name of head1 .. head4, events with an element_name of encoding, events with an element_name of over-bullet, events with an element_name of over-number, events with an element_name of over-text, events with an element_name of over-block, events with an element_name of over-empty, events with an element_name of item-bullet, events with an element_name of item-number, events with an element_name of item-text, events with an element_name of for, events with an element_name of Data</dd> 
<dt>More Pod::Simple Methods</dt> 
<dd>&quot;$parser-&gt;accept_targets( <i>SOMEVALUE</i> )&quot;, &quot;$parser-&gt;accept_targets_as_text( <i>SOMEVALUE</i>	)&quot;, &quot;$parser-&gt;accept_codes( <i>Codename</i>, <i>Codename</i>... )&quot;, &quot;$parser-&gt;accept_directive_as_data( <i>directive_name</i> )&quot;, &quot;$parser-&gt;accept_directive_as_verbatim( <i>directive_name</i> )&quot;, &quot;$parser-&gt;accept_directive_as_processed( <i>directive_name</i> )&quot;, &quot;$parser-&gt;nbsp_for_S( <i>BOOLEAN</i> );&quot;, &quot;$parser-&gt;version_report()&quot;, &quot;$parser-&gt;pod_para_count()&quot;, &quot;$parser-&gt;line_count()&quot;, &quot;$parser-&gt;nix_X_codes( <i>SOMEVALUE</i> )&quot;, &quot;$parser-&gt;keep_encoding_directive( <i>SOMEVALUE</i> )&quot;, &quot;$parser-&gt;merge_text( <i>SOMEVALUE</i> )&quot;, &quot;$parser-&gt;code_handler( <i>CODE_REF</i> )&quot;, &quot;$parser-&gt;cut_handler( <i>CODE_REF</i> )&quot;, &quot;$parser-&gt;pod_handler( <i>CODE_REF</i> )&quot;, &quot;$parser-&gt;whiteline_handler( <i>CODE_REF</i> )&quot;, &quot;$parser-&gt;whine( <i>linenumber</i>, <i>complaint string</i> )&quot;, &quot;$parser-&gt;scream( <i>linenumber</i>, <i>complaint string</i> )&quot;, &quot;$parser-&gt;source_dead(1)&quot;, &quot;$parser-&gt;hide_line_numbers( <i>SOMEVALUE</i> )&quot;, &quot;$parser-&gt;no_whining( <i>SOMEVALUE</i> )&quot;, &quot;$parser-&gt;no_errata_section( <i>SOMEVALUE</i> )&quot;, &quot;$parser-&gt;complain_stderr( <i>SOMEVALUE</i> )&quot;, &quot;$parser-&gt;bare_output( <i>SOMEVALUE</i> )&quot;, &quot;$parser-&gt;preserve_whitespace( <i>SOMEVALUE</i> )&quot;, &quot;$parser-&gt;parse_empty_lists( <i>SOMEVALUE</i> )&quot;</dd> 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::Text -- format Pod as plaintext</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::TextContent -- get the text content of Pod</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::XHTML -- format Pod as validating XHTML</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Minimal code</dt> 

</dl> 
<dl> 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>perldoc_url_prefix</dt> 
 
<dt>perldoc_url_postfix</dt> 
 
<dt>man_url_prefix</dt> 
 
<dt>man_url_postfix</dt> 
 
<dt>title_prefix, title_postfix</dt> 
 
<dt>html_css</dt> 
 
<dt>html_javascript</dt> 
 
<dt>html_doctype</dt> 
 
<dt>html_charset</dt> 
 
<dt>html_header_tags</dt> 
 
<dt>html_h_level</dt> 
 
<dt>default_title</dt> 
 
<dt>force_title</dt> 
 
<dt>html_header, html_footer</dt> 
 
<dt>index</dt> 
 
<dt>anchor_items</dt> 
 
<dt>backlink</dt> 

</dl> 
<dl> 
<dt>SUBCLASSING</dt> 
 
<dt>handle_text</dt> 
 
<dt>handle_code</dt> 
 
<dt>accept_targets_as_html</dt> 
 
<dt>resolve_pod_page_link</dt> 
 
<dt>resolve_man_page_link</dt> 
 
<dt>idify</dt> 
 
<dt>batch_mode_page_object_init</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>ACKNOWLEDGEMENTS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Simple::XMLOutStream -- turn Pod into XML</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>ABOUT EXTENDING POD</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>COPYRIGHT AND DISCLAIMERS</dt> 
 
<dt>AUTHOR</dt> 
<dd>Allison Randal &quot;allison@perl.org&quot;, Hans Dieter Pearcey &quot;hdp@cpan.org&quot;, David E. Wheeler &quot;dwheeler@cpan.org&quot;</dd>
</dl> <h3>Pod::Text - Convert POD data to formatted text</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Encoding</dt> 

</dl> 
<dl> 
<dt>CLASS METHODS</dt> 
<dd>new(ARGS), alt, code, encoding, errors, guesswork, quoting, indent, loose, margin, nourls, quotes, sentence, stderr, utf8, width</dd> 
<dt>INSTANCE METHODS</dt> 
<dd>output_fh(FH), output_string(REF), parse_file(PATH), parse_from_file(INPUT, OUTPUT), parse_from_filehandle(FH, OUTPUT), parse_lines(LINES[, ...[, undef]]), parse_string_document(INPUT)</dd> 
<dt>FUNCTIONS</dt> 
<dd>pod2text([[-a,] [-NNN,]] INPUT[, OUTPUT])</dd> 
<dt>DIAGNOSTICS</dt> 
<dd>Bizarre space in item, Item called without tag, Can't open %s for reading: %s, Invalid errors setting &quot;%s&quot;, Invalid quote specification &quot;%s&quot;, Margin is wider than the output width, POD document had syntax errors</dd> 
<dt>COMPATIBILITY</dt> 
 
<dt>CAVEATS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Pod::Text::Color - Convert POD data to formatted color ASCII text</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>COMPATIBILITY</dt> 
 
<dt>CAVEATS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Pod::Text::Overstrike - Convert POD data to formatted overstrike text</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>BUGS</dt> 
 
<dt>COMPATIBILITY</dt> 
 
<dt>CAVEATS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Pod::Text::Termcap - Convert POD data to ASCII text with format escapes</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>COMPATIBILITY</dt> 
 
<dt>CAVEATS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Pod::Usage - extracts POD documentation and shows usage information</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>ARGUMENTS</dt> 
<dd>&quot;-message&quot; <i>string</i>, &quot;-msg&quot; <i>string</i>, &quot;-exitval&quot; <i>value</i>, &quot;-verbose&quot; <i>value</i>, &quot;-sections&quot; <i>spec</i>, &quot;-output&quot; <i>handle</i>, &quot;-input&quot; <i>handle</i>, &quot;-pathlist&quot; <i>string</i>, &quot;-noperldoc&quot;, &quot;-perlcmd&quot;, &quot;-perldoc&quot; <i>path-to-perldoc</i>, &quot;-perldocopt&quot; <i>string</i></dd>
</dl> <dl> 
<dt>Formatting base class</dt> 
 
<dt>Pass-through options</dt> 

</dl> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Scripts</dt> 

</dl> 
<dl> 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>Recommended Use</dt> 

</dl> 
<dl> 
<dt>CAVEATS</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 
 
<dt>ACKNOWLEDGMENTS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>SDBM_File - Tied access to sdbm files</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Tie</dt> 

</dl> 
<dl> 
<dt>EXPORTS</dt> 
 
<dt>DIAGNOSTICS</dt> 

</dl> <dl> 
<dt>&quot;sdbm store returned -1, errno 22, key &quot;...&quot; at ...&quot;</dt> 

</dl> 
<dl> 
<dt>SECURITY WARNING</dt> 
 
<dt>BUGS AND WARNINGS</dt> 

</dl> <h3>Safe - Compile and execute code in restricted compartments</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>a new namespace, an operator mask</dd> 
<dt>WARNING</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>permit (OP, ...)</dt> 
 
<dt>permit_only (OP, ...)</dt> 
 
<dt>deny (OP, ...)</dt> 
 
<dt>deny_only (OP, ...)</dt> 
 
<dt>trap (OP, ...), untrap (OP, ...)</dt> 
 
<dt>share (NAME, ...)</dt> 
 
<dt>share_from (PACKAGE, ARRAYREF)</dt> 
 
<dt>varglob (VARNAME)</dt> 
 
<dt>reval (STRING, STRICT)</dt> 
 
<dt>rdo (FILENAME)</dt> 
 
<dt>root (NAMESPACE)</dt> 
 
<dt>mask (MASK)</dt> 
 
<dt>wrap_code_ref (CODEREF)</dt> 
 
<dt>wrap_code_refs_within (...)</dt> 

</dl> 
<dl> 
<dt>RISKS</dt> 
<dd>Memory, CPU, Snooping, Signals, State Changes</dd> 
<dt>AUTHOR</dt> 

</dl> <h3>Scalar::List::Utils - A distribution of general-utility subroutines</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>MODULES</dt> 

</dl> <dl> 
<dt>List::Util</dt> 
 
<dt>Scalar::Util</dt> 
 
<dt>Sub::Util</dt> 

</dl>  <h3>Scalar::Util - A selection of general-utility scalar subroutines</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Core Perl &quot;builtin&quot; Functions</dt> 

</dl> 
<dl> 
<dt>FUNCTIONS FOR REFERENCES</dt> 

</dl> <dl> 
<dt>blessed</dt> 
 
<dt>refaddr</dt> 
 
<dt>reftype</dt> 
 
<dt>weaken</dt> 
 
<dt>unweaken</dt> 
 
<dt>isweak</dt> 

</dl> 
<dl> 
<dt>OTHER FUNCTIONS</dt> 

</dl> <dl> 
<dt>dualvar</dt> 
 
<dt>isdual</dt> 
 
<dt>isvstring</dt> 
 
<dt>looks_like_number</dt> 
 
<dt>openhandle</dt> 
 
<dt>readonly</dt> 
 
<dt>set_prototype</dt> 
 
<dt>tainted</dt> 

</dl> 
<dl> 
<dt>DIAGNOSTICS</dt> 
<dd>Vstrings are not implemented in this version of perl</dd> 
<dt>KNOWN BUGS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>Search::Dict - look - search for key in dictionary file</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>SelectSaver - save and restore selected file handle</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>SelfLoader - load functions only on demand</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>The __DATA__ token</dt> 
 
<dt>SelfLoader autoloading</dt> 
 
<dt>Autoloading and package lexicals</dt> 
 
<dt>SelfLoader and AutoLoader</dt> 
 
<dt>__DATA__, __END__, and the FOOBAR::DATA filehandle</dt> 
 
<dt>Classes and inherited methods</dt> 

</dl> 
<dl> 
<dt>Multiple packages and fully qualified subroutine names</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 
<dd>a), b)</dd>
</dl> <h3>Socket, &quot;Socket&quot; - networking constants and support functions</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CONSTANTS</dt> 
 
<dt>PF_INET, PF_INET6, PF_UNIX, ...</dt> 
 
<dt>AF_INET, AF_INET6, AF_UNIX, ...</dt> 
 
<dt>SOCK_STREAM, SOCK_DGRAM, SOCK_RAW, ...</dt> 
 
<dt>SOCK_NONBLOCK. SOCK_CLOEXEC</dt> 
 
<dt>SOL_SOCKET</dt> 
 
<dt>SO_ACCEPTCONN, SO_BROADCAST, SO_ERROR, ...</dt> 
 
<dt>IP_OPTIONS, IP_TOS, IP_TTL, ...</dt> 
 
<dt>IP_PMTUDISC_WANT, IP_PMTUDISC_DONT, ...</dt> 
 
<dt>IPTOS_LOWDELAY, IPTOS_THROUGHPUT, IPTOS_RELIABILITY, ...</dt> 
 
<dt>MSG_BCAST, MSG_OOB, MSG_TRUNC, ...</dt> 
 
<dt>SHUT_RD, SHUT_RDWR, SHUT_WR</dt> 
 
<dt>INADDR_ANY, INADDR_BROADCAST, INADDR_LOOPBACK, INADDR_NONE</dt> 
 
<dt>IPPROTO_IP, IPPROTO_IPV6, IPPROTO_TCP, ...</dt> 
 
<dt>TCP_CORK, TCP_KEEPALIVE, TCP_NODELAY, ...</dt> 
 
<dt>IN6ADDR_ANY, IN6ADDR_LOOPBACK</dt> 
 
<dt>IPV6_ADD_MEMBERSHIP, IPV6_MTU, IPV6_V6ONLY, ...</dt> 
 
<dt>STRUCTURE MANIPULATORS</dt> 
 
<dt>sockaddr_family</dt> 
 
<dt>pack_sockaddr_in</dt> 
 
<dt>unpack_sockaddr_in</dt> 
 
<dt>sockaddr_in</dt> 
 
<dt>pack_sockaddr_in6</dt> 
 
<dt>unpack_sockaddr_in6</dt> 
 
<dt>sockaddr_in6</dt> 
 
<dt>pack_sockaddr_un</dt> 
 
<dt>unpack_sockaddr_un</dt> 
 
<dt>sockaddr_un</dt> 
 
<dt>pack_ip_mreq</dt> 
 
<dt>unpack_ip_mreq</dt> 
 
<dt>pack_ip_mreq_source</dt> 
 
<dt>unpack_ip_mreq_source</dt> 
 
<dt>pack_ipv6_mreq</dt> 
 
<dt>unpack_ipv6_mreq</dt> 
 
<dt>FUNCTIONS</dt> 
 
<dt>inet_aton</dt> 
 
<dt>inet_ntoa</dt> 
 
<dt>inet_pton</dt> 
 
<dt>inet_ntop</dt> 
 
<dt>getaddrinfo</dt> 
<dd>flags =&gt; INT, family =&gt; INT, socktype =&gt; INT, protocol =&gt; INT, family =&gt; INT, socktype =&gt; INT, protocol =&gt; INT, addr =&gt; STRING, canonname =&gt; STRING, AI_PASSIVE, AI_CANONNAME, AI_NUMERICHOST</dd> 
<dt>getnameinfo</dt> 
<dd>NI_NUMERICHOST, NI_NUMERICSERV, NI_NAMEREQD, NI_DGRAM, NIx_NOHOST, NIx_NOSERV</dd> 
<dt><b>getaddrinfo()</b> / <b>getnameinfo()</b> ERROR CONSTANTS</dt> 
<dd>EAI_AGAIN, EAI_BADFLAGS, EAI_FAMILY, EAI_NODATA, EAI_NONAME, EAI_SERVICE</dd> 
<dt>EXAMPLES</dt> 

</dl> <dl> 
<dt>Lookup for <b>connect()</b></dt> 
 
<dt>Making a human-readable string out of an address</dt> 
 
<dt>Resolving hostnames into IP addresses</dt> 
 
<dt>Accessing socket options</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 

</dl> <h3>Storable - persistence for Perl data structures</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>MEMORY STORE</dt> 
 
<dt>ADVISORY LOCKING</dt> 
 
<dt>SPEED</dt> 
 
<dt>CANONICAL REPRESENTATION</dt> 
 
<dt>CODE REFERENCES</dt> 
 
<dt>FORWARD COMPATIBILITY</dt> 
<dd>utf8 data, restricted hashes, huge objects, files from future versions of Storable</dd> 
<dt>ERROR REPORTING</dt> 
 
<dt>WIZARDS ONLY</dt> 

</dl> <dl> 
<dt>Hooks</dt> 
<dd>&quot;STORABLE_freeze&quot; <i>obj</i>, <i>cloning</i>, &quot;STORABLE_thaw&quot; <i>obj</i>, <i>cloning</i>, <i>serialized</i>, .., &quot;STORABLE_attach&quot; <i>class</i>, <i>cloning</i>, <i>serialized</i></dd> 
<dt>Predicates</dt> 
<dd>&quot;Storable::last_op_in_netorder&quot;, &quot;Storable::is_storing&quot;, &quot;Storable::is_retrieving&quot;</dd> 
<dt>Recursion</dt> 
 
<dt>Deep Cloning</dt> 

</dl> 
<dl> 
<dt>Storable magic</dt> 
<dd>$info = Storable::file_magic( $filename ), &quot;version&quot;, &quot;version_nv&quot;, &quot;major&quot;, &quot;minor&quot;, &quot;hdrsize&quot;, &quot;netorder&quot;, &quot;byteorder&quot;, &quot;intsize&quot;, &quot;longsize&quot;, &quot;ptrsize&quot;, &quot;nvsize&quot;, &quot;file&quot;, $info = Storable::read_magic( $buffer ), $info = Storable::read_magic( $buffer, $must_be_file )</dd> 
<dt>EXAMPLES</dt> 
 
<dt>SECURITY WARNING</dt> 
 
<dt>WARNING</dt> 
 
<dt>REGULAR EXPRESSIONS</dt> 
 
<dt>BUGS</dt> 

</dl> <dl> 
<dt>64 bit data in perl 5.6.0 and 5.6.1</dt> 

</dl> 
<dl> 
<dt>CREDITS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Sub::Util - A selection of utility subroutines for subs and CODE references</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>FUNCTIONS</dt> 
 
<dt>prototype</dt> 
 
<dt>set_prototype</dt> 
 
<dt>subname</dt> 
 
<dt>set_subname</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Symbol - manipulate Perl symbols and their names</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>BUGS</dt> 

</dl> <h3>Sys::Hostname - Try every conceivable way to get hostname</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Sys::Syslog - Perl interface to the UNIX <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) calls</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>EXPORTS</dt> 
 
<dt>FUNCTIONS</dt> 
<dd><b>openlog($ident, </b><b>$logopt</b><b>, </b><b>$facility</b><b>)</b>, <b>syslog($priority, </b><b>$message</b><b>)</b>, <b>syslog($priority, </b><b>$format</b><b>, </b><b>@args</b><b>)</b>, <b>Note</b>, <b>setlogmask($mask_priority)</b>, <b>setlogsock()</b>, <b>Note</b>, <b>closelog()</b></dd> 
<dt>THE RULES OF SYS::SYSLOG</dt> 
 
<dt>EXAMPLES</dt> 
 
<dt>CONSTANTS</dt> 

</dl> <dl> 
<dt>Facilities</dt> 
 
<dt>Levels</dt> 

</dl> 
<dl> 
<dt>DIAGNOSTICS</dt> 
<dd>&quot;Invalid argument passed to setlogsock&quot;, &quot;eventlog passed to setlogsock, but no Win32 API available&quot;, &quot;no connection to syslog available&quot;, &quot;stream passed to setlogsock, but %s is not writable&quot;, &quot;stream passed to setlogsock, but could not find any device&quot;, &quot;tcp passed to setlogsock, but tcp service unavailable&quot;, &quot;syslog: expecting argument %s&quot;, &quot;syslog: invalid level/facility: %s&quot;, &quot;syslog: too many levels given: %s&quot;, &quot;syslog: too many facilities given: %s&quot;, &quot;syslog: level must be given&quot;, &quot;udp passed to setlogsock, but udp service unavailable&quot;, &quot;unix passed to setlogsock, but path not available&quot;</dd> 
<dt>HISTORY</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <dl> 
<dt>Other modules</dt> 
 
<dt>Manual Pages</dt> 
 
<dt>RFCs</dt> 
 
<dt>Articles</dt> 
 
<dt>Event Log</dt> 

</dl> 
<dl> 
<dt>AUTHORS &amp; ACKNOWLEDGEMENTS</dt> 
 
<dt>BUGS</dt> 
 
<dt>SUPPORT</dt> 
<dd>Perl Documentation, MetaCPAN, Search CPAN, AnnoCPAN: Annotated CPAN documentation, CPAN Ratings, RT: CPAN's request tracker</dd> 
<dt>COPYRIGHT</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>TAP::Base - Base class that provides common functionality to TAP::Parser and TAP::Harness</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl>  <h3>TAP::Formatter::Base - Base class for harness output delegates</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 
<dd>&quot;verbosity&quot;, &quot;verbose&quot;, &quot;timer&quot;, &quot;failures&quot;, &quot;comments&quot;, &quot;quiet&quot;, &quot;really_quiet&quot;, &quot;silent&quot;, &quot;errors&quot;, &quot;directives&quot;, &quot;stdout&quot;, &quot;color&quot;, &quot;jobs&quot;, &quot;show_count&quot;</dd>
</dl>  <h3>TAP::Formatter::Color - Run Perl test scripts with color</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl>  <h3>TAP::Formatter::Console - Harness output delegate for default console output</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 

</dl> <dl> 
<dt>&quot;open_test&quot;</dt> 

</dl>  <h3>TAP::Formatter::Console::ParallelSession - Harness output delegate for parallel console output</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl>  <h3>TAP::Formatter::Console::Session - Harness output delegate for default console output</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>&quot;clear_for_close&quot;</dt> 
 
<dt>&quot;close_test&quot;</dt> 
 
<dt>&quot;header&quot;</dt> 
 
<dt>&quot;result&quot;</dt> 

</dl> <h3>TAP::Formatter::File - Harness output delegate for file output</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 

</dl> <dl> 
<dt>&quot;open_test&quot;</dt> 

</dl>  <h3>TAP::Formatter::File::Session - Harness output delegate for file output</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>result</dt> 

</dl> 
<dl> 
<dt>close_test</dt> 

</dl> <h3>TAP::Formatter::Session - Abstract base class for harness output delegate</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 
<dd>&quot;formatter&quot;, &quot;parser&quot;, &quot;name&quot;, &quot;show_count&quot;</dd>
</dl>  <h3>TAP::Harness - Run test scripts with statistics</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 
<dd>&quot;verbosity&quot;, &quot;timer&quot;, &quot;failures&quot;, &quot;comments&quot;, &quot;show_count&quot;, &quot;normalize&quot;, &quot;lib&quot;, &quot;switches&quot;, &quot;test_args&quot;, &quot;color&quot;, &quot;exec&quot;, &quot;merge&quot;, &quot;sources&quot;, &quot;aggregator_class&quot;, &quot;version&quot;, &quot;formatter_class&quot;, &quot;multiplexer_class&quot;, &quot;parser_class&quot;, &quot;scheduler_class&quot;, &quot;formatter&quot;, &quot;errors&quot;, &quot;directives&quot;, &quot;ignore_exit&quot;, &quot;jobs&quot;, &quot;rules&quot;, &quot;rulesfiles&quot;, &quot;stdout&quot;, &quot;trap&quot;</dd>
</dl> 
<dl> 
<dt>Instance Methods</dt> 

</dl>
<p>the source name of a test to run, a reference to a [ source name, display name ] array</p>
<dl> 
<dt>CONFIGURING</dt> 

</dl> <dl> 
<dt>Plugins</dt> 
 
<dt>&quot;Module::Build&quot;</dt> 
 
<dt>&quot;ExtUtils::MakeMaker&quot;</dt> 
 
<dt>&quot;prove&quot;</dt> 

</dl> 
<dl> 
<dt>WRITING PLUGINS</dt> 
<dd>Customize how TAP gets into the parser, Customize how TAP results are output from the parser</dd> 
<dt>SUBCLASSING</dt> 

</dl> <dl> 
<dt>Methods</dt> 
<dd>&quot;new&quot; in TAP::Harness, &quot;runtests&quot; in TAP::Harness, &quot;summary&quot; in TAP::Harness</dd>
</dl> 
<dl> 
<dt>REPLACING</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>TAP::Harness::Beyond, Test::Harness::Beyond - Beyond make test</h3>
<dl> 
<dt>Beyond make test</dt> 

</dl> <dl> 
<dt>Saved State</dt> 
 
<dt>Parallel Testing</dt> 
 
<dt>Non-Perl Tests</dt> 
 
<dt>Mixing it up</dt> 
 
<dt>Rolling My Own</dt> 
 
<dt>Deeper Customisation</dt> 
 
<dt>Callbacks</dt> 
 
<dt>Parsing TAP</dt> 
 
<dt>Getting Support</dt> 

</dl>  <h3>TAP::Harness::Env - Parsing harness related environmental variables where appropriate</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
<dd>create( \%args )</dd> 
<dt>ENVIRONMENTAL VARIABLES</dt> 
<dd>&quot;HARNESS_PERL_SWITCHES&quot;, &quot;HARNESS_VERBOSE&quot;, &quot;HARNESS_SUBCLASS&quot;, &quot;HARNESS_OPTIONS&quot;, &quot;j&lt;n&gt;&quot;, &quot;c&quot;, &quot;a&lt;file.tgz&gt;&quot;, &quot;fPackage-With-Dashes&quot;, &quot;HARNESS_TIMER&quot;, &quot;HARNESS_COLOR&quot;, &quot;HARNESS_IGNORE_EXIT&quot;</dd>
</dl> <h3>TAP::Object - Base class that provides common functionality to all &quot;TAP::*&quot; modules</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl> 
<dl> 
<dt>Instance Methods</dt> 

</dl> <h3>TAP::Parser - Parse TAP output</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 
<dd>&quot;source&quot;, &quot;tap&quot;, &quot;exec&quot;, &quot;sources&quot;, &quot;callback&quot;, &quot;switches&quot;, &quot;test_args&quot;, &quot;spool&quot;, &quot;merge&quot;, &quot;grammar_class&quot;, &quot;result_factory_class&quot;, &quot;iterator_factory_class&quot;</dd>
</dl> 
<dl> 
<dt>Instance Methods</dt> 
 
<dt>INDIVIDUAL RESULTS</dt> 

</dl> <dl> 
<dt>Result types</dt> 
<dd>Version, Plan, Pragma, Test, Comment, Bailout, Unknown</dd> 
<dt>Common type methods</dt> 
 
<dt>&quot;plan&quot; methods</dt> 
 
<dt>&quot;pragma&quot; methods</dt> 
 
<dt>&quot;comment&quot; methods</dt> 
 
<dt>&quot;bailout&quot; methods</dt> 
 
<dt>&quot;unknown&quot; methods</dt> 
 
<dt>&quot;test&quot; methods</dt> 

</dl> 
<dl> 
<dt>TOTAL RESULTS</dt> 

</dl> <dl> 
<dt>Individual Results</dt> 

</dl> 
<dl> 
<dt>Pragmas</dt> 
 
<dt>Summary Results</dt> 
 
<dt>&quot;ignore_exit&quot;</dt> 

</dl>
<p>Misplaced plan, No plan, More than one plan, Test numbers out of sequence</p>
<dl> 
<dt>CALLBACKS</dt> 
<dd>&quot;test&quot;, &quot;version&quot;, &quot;plan&quot;, &quot;comment&quot;, &quot;bailout&quot;, &quot;yaml&quot;, &quot;unknown&quot;, &quot;ELSE&quot;, &quot;ALL&quot;, &quot;EOF&quot;</dd> 
<dt>TAP GRAMMAR</dt> 
 
<dt>BACKWARDS COMPATIBILITY</dt> 

</dl> <dl> 
<dt>Differences</dt> 
<dd>TODO plans, 'Missing' tests</dd>
</dl> 
<dl> 
<dt>SUBCLASSING</dt> 

</dl> <dl> 
<dt>Parser Components</dt> 
<dd>option 1, option 2</dd>
</dl> 
<dl> 
<dt>ACKNOWLEDGMENTS</dt> 
<dd>Michael Schwern, Andy Lester, chromatic, GEOFFR, Shlomi Fish, Torsten Schoenfeld, Jerry Gay, Aristotle, Adam Kennedy, Yves Orton, Adrian Howard, Sean &amp; Lil, Andreas J. Koenig, Florian Ragwitz, Corion, Mark Stosberg, Matt Kraai, David Wheeler, Alex Vandiver, Cosimo Streppone, Ville Skyttä</dd> 
<dt>AUTHORS</dt> 
 
<dt>BUGS</dt> 
 
<dt>COPYRIGHT &amp; LICENSE</dt> 

</dl> <h3>TAP::Parser::Aggregator - Aggregate TAP::Parser results</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl> 
<dl> 
<dt>Instance Methods</dt> 
 
<dt>Summary methods</dt> 
<dd>failed, parse_errors, passed, planned, skipped, todo, todo_passed, wait, exit</dd>
</dl>
<p>Failed tests, Parse errors, Bad exit or wait status</p>
<dl> 
<dt>See Also</dt> 

</dl> <h3>TAP::Parser::Grammar - A grammar for the Test Anything Protocol.</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl> 
<dl> 
<dt>Instance Methods</dt> 
 
<dt>TAP GRAMMAR</dt> 
 
<dt>SUBCLASSING</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>TAP::Parser::Iterator - Base class for TAP source iterators</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 
 
<dt>Instance Methods</dt> 

</dl> 
<dl> 
<dt>SUBCLASSING</dt> 

</dl> <dl> 
<dt>Example</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>TAP::Parser::Iterator::Array - Iterator for array-based TAP sources</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 
 
<dt>Instance Methods</dt> 

</dl> 
<dl> 
<dt>ATTRIBUTION</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>TAP::Parser::Iterator::Process - Iterator for process-based TAP sources</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 
 
<dt>Instance Methods</dt> 

</dl> 
<dl> 
<dt>ATTRIBUTION</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>TAP::Parser::Iterator::Stream - Iterator for filehandle-based TAP sources</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl> 
<dl> 
<dt>Instance Methods</dt> 
 
<dt>ATTRIBUTION</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>TAP::Parser::IteratorFactory - Figures out which SourceHandler objects to use for a given Source</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl> 
<dl> 
<dt>Instance Methods</dt> 
 
<dt>SUBCLASSING</dt> 

</dl> <dl> 
<dt>Example</dt> 

</dl> 
<dl> 
<dt>AUTHORS</dt> 
 
<dt>ATTRIBUTION</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>TAP::Parser::Multiplexer - Multiplex multiple TAP::Parsers</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl> 
<dl> 
<dt>Instance Methods</dt> 
 
<dt>See Also</dt> 

</dl> <h3>TAP::Parser::Result - Base class for TAP::Parser output objects</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 

</dl> <dl> 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> 
<dl> 
<dt>Boolean methods</dt> 
<dd>&quot;is_plan&quot;, &quot;is_pragma&quot;, &quot;is_test&quot;, &quot;is_comment&quot;, &quot;is_bailout&quot;, &quot;is_version&quot;, &quot;is_unknown&quot;, &quot;is_yaml&quot;</dd> 
<dt>SUBCLASSING</dt> 

</dl> <dl> 
<dt>Example</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>TAP::Parser::Result::Bailout - Bailout result token.</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>OVERRIDDEN METHODS</dt> 
<dd>&quot;as_string&quot;</dd> 
<dt>Instance Methods</dt> 

</dl> <h3>TAP::Parser::Result::Comment - Comment result token.</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>OVERRIDDEN METHODS</dt> 
<dd>&quot;as_string&quot;</dd> 
<dt>Instance Methods</dt> 

</dl> <h3>TAP::Parser::Result::Plan - Plan result token.</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>OVERRIDDEN METHODS</dt> 
<dd>&quot;as_string&quot;, &quot;raw&quot;</dd> 
<dt>Instance Methods</dt> 

</dl> <h3>TAP::Parser::Result::Pragma - TAP pragma token.</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>OVERRIDDEN METHODS</dt> 
<dd>&quot;as_string&quot;, &quot;raw&quot;</dd> 
<dt>Instance Methods</dt> 

</dl> <h3>TAP::Parser::Result::Test - Test result token.</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>OVERRIDDEN METHODS</dt> 

</dl> <dl> 
<dt>Instance Methods</dt> 

</dl>  <h3>TAP::Parser::Result::Unknown - Unknown result token.</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>OVERRIDDEN METHODS</dt> 
<dd>&quot;as_string&quot;, &quot;raw&quot;</dd>
</dl> <h3>TAP::Parser::Result::Version - TAP syntax version token.</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>OVERRIDDEN METHODS</dt> 
<dd>&quot;as_string&quot;, &quot;raw&quot;</dd> 
<dt>Instance Methods</dt> 

</dl> <h3>TAP::Parser::Result::YAML - YAML result token.</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>OVERRIDDEN METHODS</dt> 
<dd>&quot;as_string&quot;, &quot;raw&quot;</dd> 
<dt>Instance Methods</dt> 

</dl> <h3>TAP::Parser::ResultFactory - Factory for creating TAP::Parser output objects</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>VERSION</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
 
<dt>Class Methods</dt> 
 
<dt>SUBCLASSING</dt> 

</dl> <dl> 
<dt>Example</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>TAP::Parser::Scheduler - Schedule tests during parallel testing</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 
 
<dt>Rules data structure</dt> 
<dd>By default, all tests are eligible to be run in parallel. Specifying any of your own rules removes this one, &quot;First match wins&quot;. The first rule that matches a test will be the one that applies, Any test which does not match a rule will be run in sequence at the end of the run, The existence of a rule does not imply selecting a test. You must still specify the tests to run, Specifying a rule to allow tests to run in parallel does not make the run in parallel. You still need specify the number of parallel &quot;jobs&quot; in your Harness object</dd>
</dl> 
<dl> 
<dt>Instance Methods</dt> 

</dl> <h3>TAP::Parser::Scheduler::Job - A single testing job.</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl> 
<dl> 
<dt>Instance Methods</dt> 
 
<dt>Attributes</dt> 

</dl> <h3>TAP::Parser::Scheduler::Spinner - A no-op job.</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl> 
<dl> 
<dt>Instance Methods</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>TAP::Parser::Source - a TAP source &amp; meta data about it</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl> 
<dl> 
<dt>Instance Methods</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>TAP::Parser::SourceHandler - Base class for different TAP source handlers</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl> 
<dl> 
<dt>SUBCLASSING</dt> 

</dl> <dl> 
<dt>Example</dt> 

</dl> 
<dl> 
<dt>AUTHORS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>TAP::Parser::SourceHandler::Executable - Stream output from an executable TAP source</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl> 
<dl> 
<dt>SUBCLASSING</dt> 

</dl> <dl> 
<dt>Example</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>TAP::Parser::SourceHandler::File - Stream TAP from a text file.</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl> 
<dl> 
<dt>CONFIGURATION</dt> 
 
<dt>SUBCLASSING</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>TAP::Parser::SourceHandler::Handle - Stream TAP from an IO::Handle or a GLOB.</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl> 
<dl> 
<dt>SUBCLASSING</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>TAP::Parser::SourceHandler::Perl - Stream TAP from a Perl executable</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl> 
<dl> 
<dt>SUBCLASSING</dt> 

</dl> <dl> 
<dt>Example</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 

</dl> <h3>TAP::Parser::SourceHandler::RawTAP - Stream output from raw TAP in a scalar/array ref.</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 

</dl> 
<dl> 
<dt>SUBCLASSING</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>TAP::Parser::YAMLish::Reader - Read YAMLish data from iterator</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 
 
<dt>Instance Methods</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>TAP::Parser::YAMLish::Writer - Write YAMLish data</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>Class Methods</dt> 
 
<dt>Instance Methods</dt> 
<dd>a reference to a scalar to append YAML to, the handle of an open file, a reference to an array into which YAML will be pushed, a code reference</dd>
</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>Term::ANSIColor - Color screen output using ANSI escape sequences</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Supported Colors</dt> 
 
<dt>Function Interface</dt> 
<dd>color(ATTR[, ATTR ...]), colored(STRING, ATTR[, ATTR ...]), colored(ATTR-REF, STRING[, STRING...]), uncolor(ESCAPE), colorstrip(STRING[, STRING ...]), colorvalid(ATTR[, ATTR ...]), coloralias(ALIAS[, ATTR ...])</dd> 
<dt>Constant Interface</dt> 
 
<dt>The Color Stack</dt> 
 
<dt>Supporting CLICOLOR</dt> 

</dl> 
<dl> 
<dt>DIAGNOSTICS</dt> 
<dd>Bad color mapping %s, Bad escape sequence %s, Bareword &quot;%s&quot; not allowed while &quot;strict subs&quot; in use, Cannot alias standard color %s, Cannot alias standard color %s in %s, Invalid alias name %s, Invalid alias name %s in %s, Invalid attribute name %s, Invalid attribute name %s in %s, Name &quot;%s&quot; used only once: possible typo, No comma allowed after filehandle, No name for escape sequence %s</dd> 
<dt>ENVIRONMENT</dt> 
<dd>ANSI_COLORS_ALIASES, ANSI_COLORS_DISABLED, NO_COLOR</dd> 
<dt>COMPATIBILITY</dt> 
 
<dt>RESTRICTIONS</dt> 
 
<dt>NOTES</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Term::Cap - Perl termcap interface</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>METHODS</dt> 

</dl> 
<p><b>Tgetent</b>, OSPEED, TERM</p>
<p><b>Tpad</b>, <b>$string</b><b></b>, <b></b><b>$cnt</b><b></b>, <b></b><b>$FH</b><b></b></p>
<p><b>Tputs</b>, <b>$cap</b><b></b>, <b></b><b>$cnt</b><b></b>, <b></b><b>$FH</b><b></b></p>
<p><b>Tgoto</b>, <b>$cap</b><b></b>, <b></b><b>$col</b><b></b>, <b></b><b>$row</b><b></b>, <b></b><b>$FH</b><b></b></p>
<p><b>Trequire</b></p>
<dl> 
<dt>EXAMPLES</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Term::Complete - Perl word completion module</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>&lt;tab&gt;, ^D, ^U, &lt;del&gt;, &lt;bs&gt;</dd> 
<dt>DIAGNOSTICS</dt> 
 
<dt>BUGS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Term::ReadLine - Perl interface to various &quot;readline&quot; packages. If no real package is found, substitutes stubs instead of basic functions.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Minimal set of supported functions</dt> 
<dd>&quot;ReadLine&quot;, &quot;new&quot;, &quot;readline&quot;, &quot;addhistory&quot;, &quot;IN&quot;, &quot;OUT&quot;, &quot;MinLine&quot;, &quot;findConsole&quot;, Attribs, &quot;Features&quot;</dd> 
<dt>Additional supported functions</dt> 
<dd>&quot;tkRunning&quot;, &quot;event_loop&quot;, &quot;ornaments&quot;, &quot;newTTY&quot;</dd> 
<dt>EXPORTS</dt> 
 
<dt>ENVIRONMENT</dt> 

</dl> <h3>Term::Table - Format a header and rows into a table</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>INTERFACE</dt> 

</dl> <dl> 
<dt>OPTIONS</dt> 
<dd>header =&gt; [ ... ], rows =&gt; [ [...], [...], ... ], collapse =&gt; $bool, max_width =&gt; $num, pad =&gt; $num, allow_overflow =&gt; $bool, sanitize =&gt; $bool, mark_tail =&gt; $bool, show_header =&gt; $bool, auto_columns =&gt; $bool, no_collapse =&gt; [ $col_num_a, $col_num_b, ... ], no_collapse =&gt; [ $col_name_a, $col_name_b, ... ], no_collapse =&gt; { $col_num_a =&gt; 1, $col_num_b =&gt; 1, ... }, no_collapse =&gt; { $col_name_a =&gt; 1, $col_name_b =&gt; 1, ... }</dd>
</dl> 
<dl> 
<dt>NOTE ON UNICODE/WIDE CHARACTERS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Term::Table::Cell - Representation of a cell in a table.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Term::Table::CellStack - Combine several cells into one (vertical)</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Term::Table::HashBase - Build hash based classes.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>THIS IS A BUNDLED COPY OF HASHBASE</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>PROVIDED BY HASH BASE</dt> 
<dd>$it = $class-&gt;new(%PAIRS), $it = $class-&gt;new(\%PAIRS), $it = $class-&gt;new(\@ORDERED_VALUES)</dd> 
<dt>HOOKS</dt> 
<dd>$self-&gt;<b>init()</b></dd>
</dl> 
<dl> 
<dt>ACCESSORS</dt> 

</dl> <dl> 
<dt>READ/WRITE</dt> 
<dd><b>foo()</b>, <b>set_foo()</b>, <b>FOO()</b></dd> 
<dt>READ ONLY</dt> 
<dd><b>set_foo()</b></dd> 
<dt>DEPRECATED SETTER</dt> 
<dd><b>set_foo()</b></dd> 
<dt>NO SETTER</dt> 
 
<dt>NO READER</dt> 
 
<dt>CONSTANT ONLY</dt> 

</dl> 
<dl> 
<dt>SUBCLASSING</dt> 
 
<dt>GETTING A LIST OF ATTRIBUTES FOR A CLASS</dt> 
<dd>@list = Term::Table::HashBase::attr_list($class), @list = $class-&gt;<b>Term::Table::HashBase::attr_list()</b></dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Term::Table::LineBreak - Break up lines for use in tables.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Term::Table::Util - Utilities for Term::Table.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>EXPORTS</dt> 

</dl> <dl> 
<dt>CONSTANTS</dt> 
<dd>$bool = USE_GCS, $bool = USE_TERM_READKEY</dd> 
<dt>UTILITIES</dt> 
<dd>$width = <b>term_size()</b>, $width = uni_length($string)</dd>
</dl> 
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test - provides a simple framework for writing test scripts</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>QUICK START GUIDE</dt> 

</dl> <dl> 
<dt>Functions</dt> 
<dd>plan(...), &quot;tests =&gt; <i>number</i>&quot;, &quot;todo =&gt; [<i>1,5,14</i>]&quot;, &quot;onfail =&gt; sub { ... }&quot;, &quot;onfail =&gt; \&amp;some_sub&quot;</dd>
</dl> 
<p><b>_to_value</b></p>
<p>ok(...)</p>
<p>&quot;skip(<i>skip_if_true</i>, <i>args...</i>)&quot;</p>
<dl> 
<dt>TEST TYPES</dt> 
<dd>NORMAL TESTS, SKIPPED TESTS, TODO TESTS</dd> 
<dt>ONFAIL</dt> 
 
<dt>BUGS and CAVEATS</dt> 
 
<dt>ENVIRONMENT</dt> 
 
<dt>NOTE</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Test2 - Framework for writing test tools that all work together.</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>WHAT IS NEW?</dt> 
<dd>Easier to test new testing tools, Better diagnostics capabilities, Event driven, More complete API, Support for output other than TAP, Subtest implementation is more sane, Support for threading/forking</dd>
</dl> 
<dl> 
<dt>GETTING STARTED</dt> 

</dl> <h3>Test2, This describes the namespace layout for the Test2 ecosystem. Not all the namespaces listed here are part of the Test2 distribution, some are implemented in Test2::Suite.</h3>
<dl> 
<dt>Test2::Tools::</dt> 
 
<dt>Test2::Plugin::</dt> 
 
<dt>Test2::Bundle::</dt> 
 
<dt>Test2::Require::</dt> 
 
<dt>Test2::Formatter::</dt> 
 
<dt>Test2::Event::</dt> 
 
<dt>Test2::Hub::</dt> 
 
<dt>Test2::IPC::</dt> 
 
<dt>Test2::Util::</dt> 
 
<dt>Test2::API::</dt> 
 
<dt>Test2::</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>CONTACTING US</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::API - Primary interface for writing Test2 based testing tools.</h3>
<dl> 
<dt>***INTERNALS NOTE***</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 

</dl> <dl> 
<dt>WRITING A TOOL</dt> 
 
<dt>TESTING YOUR TOOLS</dt> 
 
<dt>OTHER API FUNCTIONS</dt> 

</dl> 
<dl> 
<dt>ENVIRONMENT VARIABLES</dt> 
 
<dt>MAIN API EXPORTS</dt> 

</dl> <dl> 
<dt>context(...)</dt> 
<dd>$ctx = <b>context()</b>, $ctx = context(%params), level =&gt; $int, wrapped =&gt; $int, stack =&gt; $stack, hub =&gt; $hub, on_init =&gt; sub { ... }, on_release =&gt; sub { ... }</dd> 
<dt>release($;$)</dt> 
<dd>release $ctx;, release $ctx, ...;</dd> 
<dt>context_do(&amp;;@)</dt> 
 
<dt>no_context(&amp;;$)</dt> 
<dd>no_context { ... };, no_context { ... } $hid;</dd> 
<dt>intercept(&amp;)</dt> 
 
<dt>run_subtest(...)</dt> 
<dd>$NAME, \&amp;CODE, $BUFFERED or \%PARAMS, 'buffered' =&gt; $bool, 'inherit_trace' =&gt; $bool, 'no_fork' =&gt; $bool, @ARGS, Things not affected by this flag, Things that are affected by this flag, Things that are formatter dependent</dd>
</dl> 
<dl> 
<dt>OTHER API EXPORTS</dt> 

</dl> <dl> 
<dt>STATUS AND INITIALIZATION STATE</dt> 
<dd>$bool = <b>test2_init_done()</b>, $bool = <b>test2_load_done()</b>, <b>test2_set_is_end()</b>, test2_set_is_end($bool), $bool = <b>test2_get_is_end()</b>, $stack = <b>test2_stack()</b>, $bool = <b>test2_is_testing_done()</b>, test2_ipc_disable, $bool = test2_ipc_disabled, <b>test2_ipc_wait_enable()</b>, <b>test2_ipc_wait_disable()</b>, $bool = <b>test2_ipc_wait_enabled()</b>, $bool = <b>test2_no_wait()</b>, test2_no_wait($bool), $fh = <b>test2_stdout()</b>, $fh = <b>test2_stderr()</b>, <b>test2_reset_io()</b></dd> 
<dt>BEHAVIOR HOOKS</dt> 
<dd>test2_add_callback_exit(sub { ... }), test2_add_callback_post_load(sub { ... }), test2_add_callback_testing_done(sub { ... }), test2_add_callback_context_acquire(sub { ... }), test2_add_callback_context_init(sub { ... }), test2_add_callback_context_release(sub { ... }), test2_add_callback_pre_subtest(sub { ... }), @list = <b>test2_list_context_acquire_callbacks()</b>, @list = <b>test2_list_context_init_callbacks()</b>, @list = <b>test2_list_context_release_callbacks()</b>, @list = <b>test2_list_exit_callbacks()</b>, @list = <b>test2_list_post_load_callbacks()</b>, @list = <b>test2_list_pre_subtest_callbacks()</b>, test2_add_uuid_via(sub { ... }), $sub = <b>test2_add_uuid_via()</b>, test2_add_pending_diag($diag), test2_add_pending_diag($diag1, $diag2), @diags = <b>test2_get_pending_diags()</b>, @diags = <b>test2_clear_pending_diags()</b></dd> 
<dt>IPC AND CONCURRENCY</dt> 
<dd>$bool = <b>test2_has_ipc()</b>, $ipc = <b>test2_ipc()</b>, test2_ipc_add_driver($DRIVER), @drivers = <b>test2_ipc_drivers()</b>, $bool = <b>test2_ipc_polling()</b>, <b>test2_ipc_enable_polling()</b>, <b>test2_ipc_disable_polling()</b>, <b>test2_ipc_enable_shm()</b>, test2_ipc_set_pending($uniq_val), $pending = <b>test2_ipc_get_pending()</b>, $timeout = <b>test2_ipc_get_timeout()</b>, test2_ipc_set_timeout($timeout)</dd> 
<dt>MANAGING FORMATTERS</dt> 
<dd>$formatter = test2_formatter, test2_formatter_set($class_or_instance), @formatters = <b>test2_formatters()</b>, test2_formatter_add($class_or_instance)</dd> 
<dt>TIME STAMPS</dt> 
<dd><b>test2_enable_trace_stamps()</b>, <b>test2_disable_trace_stamps()</b>, $bool = <b>test2_trace_stamps_enabled()</b></dd>
</dl> 
<dl> 
<dt>OTHER EXAMPLES</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>MAGIC</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::API::Breakage - What breaks at what version</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>FUNCTIONS</dt> 
<dd>%mod_ver = <b>upgrade_suggested()</b>, %mod_ver = Test2::API::Breakage-&gt;<b>upgrade_suggested()</b>, %mod_ver = <b>upgrade_required()</b>, %mod_ver = Test2::API::Breakage-&gt;<b>upgrade_required()</b>, %mod_ver = <b>known_broken()</b>, %mod_ver = Test2::API::Breakage-&gt;<b>known_broken()</b></dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::API::Context - Object to represent a testing context.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>CRITICAL DETAILS</dt> 
<dd>you MUST always use the <b>context()</b> sub from Test2::API, You MUST always release the context when done with it, You MUST NOT pass context objects around, You MUST NOT store or cache a context for later, You SHOULD obtain your context as soon as possible in a given tool</dd> 
<dt>METHODS</dt> 
<dd>$ctx-&gt;done_testing;, $clone = $ctx-&gt;<b>snapshot()</b>, $ctx-&gt;<b>release()</b>, $ctx-&gt;throw($message), $ctx-&gt;alert($message), $stack = $ctx-&gt;<b>stack()</b>, $hub = $ctx-&gt;<b>hub()</b>, $dbg = $ctx-&gt;<b>trace()</b>, $ctx-&gt;do_in_context(\&amp;code, @args);, $ctx-&gt;<b>restore_error_vars()</b>, $! = $ctx-&gt;<b>errno()</b>, $? = $ctx-&gt;<b>child_error()</b>, $@ = $ctx-&gt;<b>eval_error()</b></dd>
</dl> <dl> 
<dt>EVENT PRODUCTION METHODS</dt> 
<dd>$event = $ctx-&gt;<b>pass()</b>, $event = $ctx-&gt;pass($name), $true = $ctx-&gt;<b>pass_and_release()</b>, $true = $ctx-&gt;pass_and_release($name), my $event = $ctx-&gt;<b>fail()</b>, my $event = $ctx-&gt;fail($name), my $event = $ctx-&gt;fail($name, @diagnostics), my $false = $ctx-&gt;<b>fail_and_release()</b>, my $false = $ctx-&gt;fail_and_release($name), my $false = $ctx-&gt;fail_and_release($name, @diagnostics), $event = $ctx-&gt;ok($bool, $name), $event = $ctx-&gt;ok($bool, $name, \@on_fail), $event = $ctx-&gt;note($message), $event = $ctx-&gt;diag($message), $event = $ctx-&gt;plan($max), $event = $ctx-&gt;plan(0, 'SKIP', $reason), $event = $ctx-&gt;skip($name, $reason);, $event = $ctx-&gt;bail($reason), $event = $ctx-&gt;send_ev2(%facets), $event = $ctx-&gt;build_e2(%facets), $event = $ctx-&gt;send_ev2_and_release($Type, %parameters), $event = $ctx-&gt;send_event($Type, %parameters), $event = $ctx-&gt;build_event($Type, %parameters), $event = $ctx-&gt;send_event_and_release($Type, %parameters)</dd>
</dl> 
<dl> 
<dt>HOOKS</dt> 

</dl> <dl> 
<dt>INIT HOOKS</dt> 
 
<dt>RELEASE HOOKS</dt> 

</dl> 
<dl> 
<dt>THIRD PARTY META-DATA</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;, Kent Fredric &lt;kentnl@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::API::Instance - Object used by Test2::API under the hood</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
<dd>$pid = $obj-&gt;pid, $obj-&gt;tid, $obj-&gt;<b>reset()</b>, $obj-&gt;<b>load()</b>, $bool = $obj-&gt;loaded, $arrayref = $obj-&gt;post_load_callbacks, $obj-&gt;add_post_load_callback(sub { ... }), $hashref = $obj-&gt;<b>contexts()</b>, $arrayref = $obj-&gt;context_acquire_callbacks, $arrayref = $obj-&gt;context_init_callbacks, $arrayref = $obj-&gt;context_release_callbacks, $arrayref = $obj-&gt;pre_subtest_callbacks, $obj-&gt;add_context_init_callback(sub { ... }), $obj-&gt;add_context_release_callback(sub { ... }), $obj-&gt;add_pre_subtest_callback(sub { ... }), $obj-&gt;<b>set_exit()</b>, $obj-&gt;set_ipc_pending($val), $pending = $obj-&gt;<b>get_ipc_pending()</b>, $timeout = $obj-&gt;ipc_timeout;, $obj-&gt;set_ipc_timeout($timeout);, $drivers = $obj-&gt;ipc_drivers, $obj-&gt;add_ipc_driver($DRIVER_CLASS), $bool = $obj-&gt;ipc_polling, $obj-&gt;enable_ipc_polling, $obj-&gt;disable_ipc_polling, $bool = $obj-&gt;no_wait, $bool = $obj-&gt;set_no_wait($bool), $arrayref = $obj-&gt;exit_callbacks, $obj-&gt;add_exit_callback(sub { ... }), $bool = $obj-&gt;finalized, $ipc = $obj-&gt;ipc, $obj-&gt;ipc_disable, $bool = $obj-&gt;ipc_disabled, $stack = $obj-&gt;stack, $formatter = $obj-&gt;formatter, $bool = $obj-&gt;<b>formatter_set()</b>, $obj-&gt;add_formatter($class), $obj-&gt;add_formatter($obj), $obj-&gt;set_add_uuid_via(sub { ... }), $sub = $obj-&gt;<b>add_uuid_via()</b></dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::API::InterceptResult - Representation of a list of events.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>CONSTRUCTION</dt> 
<dd>$events = Test2::API::InterceptResult-&gt;new(@EVENTS), $events = Test2::API::InterceptResult-&gt;new_from_ref(\@EVENTS), $clone = $events-&gt;<b>clone()</b></dd> 
<dt>NORMALIZATION</dt> 
<dd>@events = $events-&gt;event_list, $hub = $events-&gt;hub, $state = $events-&gt;state, $new = $events-&gt;upgrade, $events-&gt;upgrade(in_place =&gt; $BOOL), $new = $events-&gt;squash_info, $events-&gt;squash_info(in_place =&gt; $BOOL)</dd> 
<dt>FILTERING</dt> 
<dd>in_place =&gt; $BOOL, args =&gt; \@ARGS, $events-&gt;grep($CALL, %PARAMS), $events-&gt;asserts(%PARAMS), $events-&gt;subtests(%PARAMS), $events-&gt;diags(%PARAMS), $events-&gt;notes(%PARAMS), $events-&gt;errors(%PARAMS), $events-&gt;plans(%PARAMS), $events-&gt;causes_fail(%PARAMS), $events-&gt;causes_failure(%PARAMS)</dd> 
<dt>MAPPING</dt> 
<dd>$arrayref = $events-&gt;map($CALL, %PARAMS), $arrayref = $events-&gt;flatten(%PARAMS), $arrayref = $events-&gt;briefs(%PARAMS), $arrayref = $events-&gt;summaries(%PARAMS), $arrayref = $events-&gt;subtest_results(%PARAMS), $arrayref = $events-&gt;diag_messages(%PARAMS), $arrayref = $events-&gt;note_messages(%PARAMS), $arrayref = $events-&gt;error_messages(%PARAMS)</dd>
</dl> 
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::API::InterceptResult::Event - Representation of an event for use in testing other test tools.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>!!! IMPORTANT NOTES ON DESIGN !!!</dt> 
 
<dt>ATTRIBUTES</dt> 
<dd>$hashref = $event-&gt;facet_data, $class = $event-&gt;result_class</dd> 
<dt>DUPLICATION</dt> 
<dd>$copy = $event-&gt;clone</dd> 
<dt>CONDENSED MULTI-FACET DATA</dt> 
<dd>$bool = $event-&gt;causes_failure, $bool = $event-&gt;causes_fail, STRING_OR_EMPTY_LIST = $event-&gt;brief, $hashref = $event-&gt;flatten, $hashref = $event-&gt;flatten(include_subevents =&gt; 1), always present, Present if the event has a trace facet, If an assertion is present, If a plan is present:, If amnesty facets are present, If Info (note/diag) facets are present, If error facets are present, Present if the event is a subtest, If a bail-out is being requested, $hashref = $event-&gt;<b>summary()</b></dd> 
<dt>DIRECT ARBITRARY FACET ACCESS</dt> 
<dd>@list_of_facets = $event-&gt;facet($name), $undef_or_facet = $event-&gt;the_facet($name)</dd> 
<dt>TRACE FACET</dt> 
<dd>@list_of_facets = $event-&gt;trace, $undef_or_hashref = $event-&gt;the_trace, $undef_or_arrayref = $event-&gt;frame, $undef_or_string = $event-&gt;trace_details, $undef_or_string = $event-&gt;trace_package, $undef_or_string = $event-&gt;trace_file, $undef_or_integer = $event-&gt;trace_line, $undef_or_string = $event-&gt;trace_subname, $undef_or_string = $event-&gt;trace_tool, $undef_or_string = $event-&gt;trace_signature</dd> 
<dt>ASSERT FACET</dt> 
<dd>$bool = $event-&gt;has_assert, $undef_or_hashref = $event-&gt;the_assert, @list_of_facets = $event-&gt;assert, EMPTY_LIST_OR_STRING = $event-&gt;assert_brief</dd> 
<dt>SUBTESTS (PARENT FACET)</dt> 
<dd>$bool = $event-&gt;has_subtest, $undef_or_hashref = $event-&gt;the_subtest, @list_of_facets = $event-&gt;subtest, EMPTY_LIST_OR_OBJECT = $event-&gt;subtest_result</dd> 
<dt>CONTROL FACET (BAILOUT, ENCODING)</dt> 
<dd>$bool = $event-&gt;has_bailout, $undef_hashref = $event-&gt;the_bailout, EMPTY_LIST_OR_HASHREF = $event-&gt;bailout, EMPTY_LIST_OR_STRING = $event-&gt;bailout_brief, EMPTY_LIST_OR_STRING = $event-&gt;bailout_reason</dd> 
<dt>PLAN FACET</dt> 
<dd>$bool = $event-&gt;has_plan, $undef_or_hashref = $event-&gt;the_plan, @list_if_hashrefs = $event-&gt;plan, EMPTY_LIST_OR_STRING $event-&gt;plan_brief</dd> 
<dt>AMNESTY FACET (TODO AND SKIP)</dt> 
<dd>$event-&gt;has_amnesty, $event-&gt;the_amnesty, $event-&gt;amnesty, $event-&gt;amnesty_reasons, $event-&gt;has_todos, $event-&gt;todos, $event-&gt;todo_reasons, $event-&gt;has_skips, $event-&gt;skips, $event-&gt;skip_reasons, $event-&gt;has_other_amnesty, $event-&gt;other_amnesty, $event-&gt;other_amnesty_reasons</dd> 
<dt>ERROR FACET (CAPTURED EXCEPTIONS)</dt> 
<dd>$event-&gt;has_errors, $event-&gt;the_errors, $event-&gt;errors, $event-&gt;error_messages, $event-&gt;error_brief</dd> 
<dt>INFO FACET (DIAG, NOTE)</dt> 
<dd>$event-&gt;has_info, $event-&gt;the_info, $event-&gt;info, $event-&gt;info_messages, $event-&gt;has_diags, $event-&gt;diags, $event-&gt;diag_messages, $event-&gt;has_notes, $event-&gt;notes, $event-&gt;note_messages, $event-&gt;has_other_info, $event-&gt;other_info, $event-&gt;other_info_messages</dd>
</dl> 
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::API::InterceptResult::Hub - Hub used by InterceptResult.</h3>
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::API::InterceptResult::Squasher - Encapsulation of the algorithm that squashes diags into assertions.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::API::Stack - Object to manage a stack of Test2::Hub instances.</h3>
<dl> 
<dt>***INTERNALS NOTE***</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 
<dd>$stack = Test2::API::Stack-&gt;<b>new()</b>, $hub = $stack-&gt;<b>new_hub()</b>, $hub = $stack-&gt;new_hub(%params), $hub = $stack-&gt;new_hub(%params, class =&gt; $class), $hub = $stack-&gt;<b>top()</b>, $hub = $stack-&gt;<b>peek()</b>, $stack-&gt;cull, @hubs = $stack-&gt;all, $stack-&gt;clear, $stack-&gt;push($hub), $stack-&gt;pop($hub)</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::AsyncSubtest - Object representing an async subtest.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>CONSTRUCTION</dt> 
<dd>name =&gt; $name (required), send_to =&gt; $hub (optional), trace =&gt; $trace (optional), hub =&gt; $hub (optional)</dd> 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>SIMPLE ACCESSORS</dt> 
<dd>$bool = $ast-&gt;active, $arrayref = $ast-&gt;children, $arrayref = $ast-&gt;events, $bool = $ast-&gt;finished, $hub = $ast-&gt;hub, $int = $ast-&gt;id, $str = $ast-&gt;name, $pid = $ast-&gt;pid, $tid = $ast-&gt;tid, $hub = $ast-&gt;send_to, $arrayref = $ast-&gt;stack, $trace = $ast-&gt;trace</dd> 
<dt>INTERFACE</dt> 
<dd>$ast-&gt;attach($id), $id = $ast-&gt;cleave, $ctx = $ast-&gt;context, $ast-&gt;detach, $ast-&gt;finish, $ast-&gt;finish(%options), collapse =&gt; 1, silent =&gt; 1, no_plan =&gt; 1, skip =&gt; &quot;reason&quot;, $out = $ast-&gt;fork, $bool = $ast-&gt;pending, $bool = $ast-&gt;ready, $ast-&gt;run(sub { ... }), $pid = $ast-&gt;run_fork(sub { ... }), my $thr = $ast-&gt;run_thread(sub { ... });, $passing = $ast-&gt;start, $ast-&gt;stop, $ast-&gt;wait</dd>
</dl> 
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::AsyncSubtest::Event::Attach - Event to attach a subtest to the parent.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::AsyncSubtest::Event::Detach - Event to detach a subtest from the parent.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::AsyncSubtest::Hub - Hub used by async subtests.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 
<dd>$ast = $hub-&gt;ast</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Bundle - Documentation for bundles.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>FAQ</dt> 
<dd>Should my bundle subclass Test2::Bundle?</dd> 
<dt>HOW DO I WRITE A BUNDLE?</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Bundle::Extended - Old name for Test2::V0</h3>
<dl> 
<dt>*** DEPRECATED ***</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>RESOLVING CONFLICTS WITH MOOSE</dt> 

</dl> <dl> 
<dt>TAGS</dt> 
<dd>:v1, :DEFAULT</dd> 
<dt>RENAMING ON IMPORT</dt> 
<dd>':v1', '!ok', ok =&gt; {-as =&gt; 'my_ok'}</dd>
</dl> 
<dl> 
<dt>PRAGMAS</dt> 

</dl> <dl> 
<dt>STRICT</dt> 
 
<dt>WARNINGS</dt> 
 
<dt>UTF8</dt> 

</dl> 
<dl> 
<dt>PLUGINS</dt> 

</dl> <dl> 
<dt>SRAND</dt> 
 
<dt>UTF8</dt> 
 
<dt>EXIT SUMMARY</dt> 

</dl> 
<dl> 
<dt>API FUNCTIONS</dt> 
<dd>$ctx = <b>context()</b>, $events = intercept { ... }</dd> 
<dt>TOOLS</dt> 

</dl> <dl> 
<dt>TARGET</dt> 
<dd>$CLASS, $class = <b>CLASS()</b></dd> 
<dt>DEFER</dt> 
<dd>def $func =&gt; @args;, <b>do_def()</b></dd> 
<dt>BASIC</dt> 
<dd>ok($bool, $name), pass($name), fail($name), diag($message), note($message), $todo = todo($reason), todo $reason =&gt; sub { ... }, skip($reason, $count), plan($count), skip_all($reason), <b>done_testing()</b>, bail_out($reason)</dd> 
<dt>COMPARE</dt> 
<dd>is($got, $want, $name), isnt($got, $do_not_want, $name), like($got, qr/match/, $name), unlike($got, qr/mismatch/, $name), $check = match(qr/pattern/), $check = mismatch(qr/pattern/), $check = validator(sub { return $bool }), $check = hash { ... }, $check = array { ... }, $check = bag { ... }, $check = object { ... }, $check = meta { ... }, $check = number($num), $check = string($str), $check = check_isa($class_name), $check = in_set(@things), $check = not_in_set(@things), $check = check_set(@things), $check = item($thing), $check = item($idx =&gt; $thing), $check = field($name =&gt; $val), $check = call($method =&gt; $expect), $check = call_list($method =&gt; $expect), $check = call_hash($method =&gt; $expect), $check = prop($name =&gt; $expect), $check = check($thing), $check = T(), $check = F(), $check = D(), $check = <b>DF()</b>, $check = E(), $check = <b>DNE()</b>, $check = <b>FDNE()</b>, $check = U(), $check = L(), $check = exact_ref($ref), <b>end()</b>, <b>etc()</b>, filter_items { grep { ... } @_ }, $check = event $type =&gt; .., @checks = fail_events $type =&gt; ..</dd> 
<dt>CLASSIC COMPARE</dt> 
<dd>cmp_ok($got, $op, $want, $name)</dd> 
<dt>SUBTEST</dt> 
<dd>subtest $name =&gt; sub { ... }</dd> 
<dt>CLASS</dt> 
<dd>can_ok($thing, @methods), isa_ok($thing, @classes), DOES_ok($thing, @roles)</dd> 
<dt>ENCODING</dt> 
<dd>set_encoding($encoding)</dd> 
<dt>EXPORTS</dt> 
<dd>imported_ok('function', '$scalar', ...), not_imported_ok('function', '$scalar', ...)</dd> 
<dt>REF</dt> 
<dd>ref_ok($ref, $type), ref_is($got, $want), ref_is_not($got, $do_not_want)</dd> 
<dt>MOCK</dt> 
<dd>$control = mock .., $bool = mocked($thing)</dd> 
<dt>EXCEPTION</dt> 
<dd>$exception = dies { ... }, $bool = lives { ... }, $bool = try_ok { ... }</dd> 
<dt>WARNINGS</dt> 
<dd>$count = warns { ... }, $warning = warning { ... }, $warnings_ref = warnings { ... }, $bool = no_warnings { ... }</dd>
</dl> 
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Bundle::More - ALMOST a drop-in replacement for Test::More.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>PLUGINS</dt> 
 
<dt>TOOLS</dt> 
<dd>ok($bool, $name), pass($name), fail($name), skip($why, $count), $todo = todo($why), diag($message), note($message), plan($count), skip_all($why), <b>done_testing()</b>, BAIL_OUT($why), is($got, $want, $name), isnt($got, $donotwant, $name), like($got, qr/match/, $name), unlike($got, qr/mismatch/, $name), is_deeply($got, $want, &quot;Deep compare&quot;), cmp_ok($got, $op, $want, $name), isa_ok($thing, @classes), can_ok($thing, @subs), subtest $name =&gt; sub { ... }</dd> 
<dt>KEY DIFFERENCES FROM Test::More</dt> 
<dd>You cannot plan at import, You have three subs imported for use in planning, isa_ok accepts different arguments</dd>
</dl> <dl> 
<dt>THESE FUNCTIONS AND VARIABLES HAVE BEEN REMOVED</dt> 
<dd>$TODO, <b>use_ok()</b>, <b>require_ok()</b>, <b>todo_skip()</b>, <b>eq_array()</b>, <b>eq_hash()</b>, <b>eq_set()</b>, <b>explain()</b>, <b>new_ok()</b></dd>
</dl> 
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Bundle::Simple - ALMOST a drop-in replacement for Test::Simple.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>PLUGINS</dt> 
 
<dt>TOOLS</dt> 
<dd>ok($bool, $name), plan($count), skip_all($reason), <b>done_testing()</b>;</dd> 
<dt>KEY DIFFERENCES FROM Test::Simple</dt> 
<dd>You cannot plan at import, You have three subs imported for use in planning</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare - Test2 extension for writing deep comparison tools.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>EXPORTS</dt> 
<dd>$delta = compare($got, $expect, \&amp;convert), $build = <b>get_build()</b>, push_build($build), $build = pop_build($build), build($class, sub { ... }), $check = convert($thing), $check = convert($thing, $config), implicit_end =&gt; 1, use_regex =&gt; 1, use_code =&gt; 0, $check = strict_convert($thing), implicit_end =&gt; 1, use_code =&gt; 0, use_regex =&gt; 0, $compare = relaxed_convert($thing), implicit_end =&gt; 0, use_code =&gt; 1, use_regex =&gt; 1</dd> 
<dt>WRITING A VARIANT OF IS/LIKE</dt> 
<dd><b>compare()</b>, \&amp;convert, $delta</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Array - Internal representation of an array comparison.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
<dd>$ref = $arr-&gt;<b>inref()</b>, $bool = $arr-&gt;ending, $arr-&gt;set_ending($bool), $hashref = $arr-&gt;<b>items()</b>, $arr-&gt;set_items($hashref), $arrayref = $arr-&gt;<b>order()</b>, $arr-&gt;set_order($arrayref), $name = $arr-&gt;<b>name()</b>, $bool = $arr-&gt;verify(got =&gt; $got, exists =&gt; $bool), $idx = $arr-&gt;<b>top_index()</b>, $arr-&gt;add_item($item), $arr-&gt;add_item($idx =&gt; $item), $arr-&gt;add_filter(sub { ... }), @deltas = $arr-&gt;deltas(got =&gt; $got, convert =&gt; \&amp;convert, seen =&gt; \%seen)</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Bag - Internal representation of a bag comparison.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
<dd>$bool = $arr-&gt;ending, $arr-&gt;set_ending($bool), $arrayref = $arr-&gt;<b>items()</b>, $arr-&gt;set_items($arrayref), $name = $arr-&gt;<b>name()</b>, $bool = $arr-&gt;verify(got =&gt; $got, exists =&gt; $bool), $arr-&gt;add_item($item), @deltas = $arr-&gt;deltas(got =&gt; $got, convert =&gt; \&amp;convert, seen =&gt; \%seen)</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;, Gianni Ceccarelli &lt;dakkar@thenautilus.net&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;, Gianni Ceccarelli &lt;dakkar@thenautilus.net&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Base - Base class for comparison classes.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 
<dd>$dclass = $check-&gt;delta_class, @deltas = $check-&gt;deltas(id =&gt; $id, exists =&gt; $bool, got =&gt; $got, convert =&gt; \&amp;convert, seen =&gt; \%seen), @lines = $check-&gt;got_lines($got), $op = $check-&gt;<b>operator()</b>, $op = $check-&gt;operator($got), $bool = $check-&gt;verify(id =&gt; $id, exists =&gt; $bool, got =&gt; $got, convert =&gt; \&amp;convert, seen =&gt; \%seen), $name = $check-&gt;name, $display = $check-&gt;render, $delta = $check-&gt;run(id =&gt; $id, exists =&gt; $bool, got =&gt; $got, convert =&gt; \&amp;convert, seen =&gt; \%seen)</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Bool - Compare two values as booleans</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Custom - Custom field check for comparisons.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>ARGUMENTS</dt> 
<dd>got, $_, exists, operator, name</dd> 
<dt>METHODS</dt> 
<dd>$code = $cus-&gt;code, $name = $cus-&gt;name, $op = $cus-&gt;operator, $stringify = $cus-&gt;stringify_got, $bool = $cus-&gt;verify(got =&gt; $got, exists =&gt; $bool)</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;, Daniel Böhmer &lt;dboehmer@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::DeepRef - Ref comparison</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Delta - Representation of differences between nested data structures.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>CLASS METHODS</dt> 
<dd>$class-&gt;add_column($NAME =&gt; sub { ... }), $class-&gt;add_column($NAME, %PARAMS), $bool = $class-&gt;remove_column($NAME), $class-&gt;set_column_alias($NAME, $ALIAS)</dd> 
<dt>ATTRIBUTES</dt> 
<dd>$bool = $delta-&gt;verified, $delta-&gt;set_verified($bool), $aref = $delta-&gt;id, $delta-&gt;set_id([$type, $name]), $val = $delta-&gt;got, $delta-&gt;set_got($val), $check = $delta-&gt;chk, $check = $delta-&gt;check, $delta-&gt;set_chk($check), $delta-&gt;set_check($check), $aref = $delta-&gt;children, $delta-&gt;set_children([$delta1, $delta2, ...]), $dne = $delta-&gt;dne, $delta-&gt;set_dne($dne), $e = $delta-&gt;exception, $delta-&gt;set_exception($e)</dd> 
<dt>OTHER</dt> 
<dd>$string = $delta-&gt;render_got, $string = $delta-&gt;render_check, $bool = $delta-&gt;should_show, $aref = $delta-&gt;filter_visible, $aref = $delta-&gt;table_header, $string = $delta-&gt;table_op, $string = $delta-&gt;table_check_lines, $string = $delta-&gt;table_got_lines, $aref = $delta-&gt;table_rows, @table_lines = $delta-&gt;table</dd>
</dl> 
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Event - Event specific Object subclass.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::EventMeta - Meta class for events in deep comparisons</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>DEFINED CHECKS</dt> 
<dd>file, line, package, subname, debug, tid, pid</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Float - Compare two values as numbers with tolerance.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Andrew Grangaard &lt;spazm@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Hash - Representation of a hash in a deep comparison.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Isa - Check if the value is an instance of the class.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;, TOYAMA Nao &lt;nanto@moon.email.ne.jp&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Meta - Check library for meta-checks</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>DEFINED CHECKS</dt> 
<dd>blessed, reftype, isa, this, size</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Negatable - Poor mans 'role' for compare objects that can be negated.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>WHY?</dt> 
 
<dt>ATTRIBUTES</dt> 
<dd>$bool = $obj-&gt;negate, $obj-&gt;set_negate($bool), $attr = <b>NEGATE()</b></dd> 
<dt>METHODS</dt> 
<dd>$clone = $obj-&gt;<b>clone_negate()</b>, $obj-&gt;<b>toggle_negate()</b></dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Number - Compare two values as numbers</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Object - Representation of an object during deep comparison.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
<dd>$class = $obj-&gt;meta_class, $class = $obj-&gt;object_base, $obj-&gt;add_prop(...), $obj-&gt;add_field(...), $obj-&gt;add_item(...), $obj-&gt;add_call($method, $check), $obj-&gt;add_call($method, $check, $name), $obj-&gt;add_call($method, $check, $name, $context)</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::OrderedSubset - Internal representation of an ordered subset.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
<dd>$ref = $arr-&gt;<b>inref()</b>, $arrayref = $arr-&gt;<b>items()</b>, $arr-&gt;set_items($arrayref), $name = $arr-&gt;<b>name()</b>, $bool = $arr-&gt;verify(got =&gt; $got, exists =&gt; $bool), $arr-&gt;add_item($item), @deltas = $arr-&gt;deltas(got =&gt; $got, convert =&gt; \&amp;convert, seen =&gt; \%seen)</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Pattern - Use a pattern to validate values in a deep comparison.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Ref - Ref comparison</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Regex - Regex direct comparison</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Scalar - Representation of a Scalar Ref in deep comparisons</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Set - Allows a field to be matched against a set of checks.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::String - Compare two values as strings</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Undef - Check that something is undefined</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Compare::Wildcard - Placeholder check.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Env - Documentation for environment variables used or set by Test2.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>AUTHOR_TESTING</dt> 
 
<dt>AUTOMATED_TESTING</dt> 
 
<dt>EXTENDED_TESTING</dt> 
 
<dt>HARNESS_ACTIVE</dt> 
 
<dt>NONINTERACTIVE_TESTING</dt> 
 
<dt>RELEASE_TESTING</dt> 
 
<dt>T2_FORMATTER</dt> 
 
<dt>T2_IN_PRELOAD</dt> 
 
<dt>TABLE_TERM_SIZE</dt> 
 
<dt>TEST2_ACTIVE</dt> 
 
<dt>TEST2_ENABLE_PLUGINS</dt> 
 
<dt>TEST_ACTIVE</dt> 
 
<dt>TS_MAX_DELTA</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Event - Base class for events</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>GENERAL</dt> 
<dd>$trace = $e-&gt;trace, $bool_or_undef = $e-&gt;related($e2), $e-&gt;add_amnesty({tag =&gt; $TAG, details =&gt; $DETAILS});, $uuid = $e-&gt;uuid, $class = $e-&gt;load_facet($name), @classes = $e-&gt;<b>FACET_TYPES()</b>, @classes = Test2::Event-&gt;<b>FACET_TYPES()</b></dd> 
<dt>NEW API</dt> 
<dd>$hashref = $e-&gt;<b>common_facet_data()</b>;, $hashref = $e-&gt;<b>facet_data()</b>, $hashref = $e-&gt;<b>facets()</b>, @errors = $e-&gt;<b>validate_facet_data()</b>;, @errors = $e-&gt;validate_facet_data(%params);, @errors = $e-&gt;validate_facet_data(\%facets, %params);, @errors = Test2::Event-&gt;validate_facet_data(%params);, @errors = Test2::Event-&gt;validate_facet_data(\%facets, %params);, require_facet_class =&gt; $BOOL, about =&gt; {...}, assert =&gt; {...}, control =&gt; {...}, meta =&gt; {...}, parent =&gt; {...}, plan =&gt; {...}, trace =&gt; {...}, amnesty =&gt; [{...}, ...], errors =&gt; [{...}, ...], info =&gt; [{...}, ...]</dd> 
<dt>LEGACY API</dt> 
<dd>$bool = $e-&gt;causes_fail, $bool = $e-&gt;increments_count, $e-&gt;callback($hub), $num = $e-&gt;nested, $bool = $e-&gt;global, $code = $e-&gt;terminate, $msg = $e-&gt;summary, ($count, $directive, $reason) = $e-&gt;<b>sets_plan()</b>, $bool = $e-&gt;diagnostics, $bool = $e-&gt;no_display, $id = $e-&gt;in_subtest, $id = $e-&gt;subtest_id</dd>
</dl> 
<dl> 
<dt>THIRD PARTY META-DATA</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Event::Bail - Bailout!</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 
<dd>$reason = $e-&gt;reason</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Event::Diag - Diag event type</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>ACCESSORS</dt> 
<dd>$diag-&gt;message</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Event::Encoding - Set the encoding for the output stream</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 
<dd>$encoding = $e-&gt;encoding</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Event::Exception - Exception event</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 
<dd>$reason = $e-&gt;error</dd> 
<dt>CAVEATS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Event::Fail - Event for a simple failed assertion</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Event::Generic - Generic event type.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 
<dd>$e-&gt;facet_data($data), $data = $e-&gt;facet_data, $e-&gt;callback($hub), $e-&gt;set_callback(sub { ... }), $bool = $e-&gt;causes_fail, $e-&gt;set_causes_fail($bool), $bool = $e-&gt;diagnostics, $e-&gt;set_diagnostics($bool), $bool_or_undef = $e-&gt;global, @bool_or_empty = $e-&gt;global, $e-&gt;set_global($bool_or_undef), $bool = $e-&gt;increments_count, $e-&gt;set_increments_count($bool), $bool = $e-&gt;no_display, $e-&gt;set_no_display($bool), @plan = $e-&gt;sets_plan, $e-&gt;set_sets_plan(\@plan), $summary = $e-&gt;summary, $e-&gt;set_summary($summary_or_undef), $int_or_undef = $e-&gt;terminate, @int_or_empty = $e-&gt;terminate, $e-&gt;set_terminate($int_or_undef)</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Event::Note - Note event type</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>ACCESSORS</dt> 
<dd>$note-&gt;message</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Event::Ok - Ok event type</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>ACCESSORS</dt> 
<dd>$rb = $e-&gt;pass, $name = $e-&gt;name, $b = $e-&gt;effective_pass</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Event::Pass - Event for a simple passing assertion</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Event::Plan - The event of a plan</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>ACCESSORS</dt> 
<dd>$num = $plan-&gt;max, $dir = $plan-&gt;directive, $reason = $plan-&gt;reason</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Event::Skip - Skip event type</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>ACCESSORS</dt> 
<dd>$reason = $e-&gt;reason</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Event::Subtest - Event for subtest types</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>ACCESSORS</dt> 
<dd>$arrayref = $e-&gt;subevents, $bool = $e-&gt;buffered</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Event::TAP::Version - Event for TAP version.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 
<dd>$version = $e-&gt;version</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Event::V2 - Second generation event.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 

</dl> <dl> 
<dt>USING A CONTEXT</dt> 
 
<dt>USING THE CONSTRUCTOR</dt> 

</dl> 
<dl> 
<dt>METHODS</dt> 
<dd>$fd = $e-&gt;<b>facet_data()</b>, $about = $e-&gt;<b>about()</b>, $trace = $e-&gt;<b>trace()</b></dd>
</dl> <dl> 
<dt>MUTATION</dt> 
<dd>$e-&gt;add_amnesty({...}), $e-&gt;add_hub({...}), $e-&gt;set_uuid($UUID), $e-&gt;set_trace($trace)</dd> 
<dt>LEGACY SUPPORT METHODS</dt> 
<dd>causes_fail, diagnostics, global, increments_count, no_display, sets_plan, subtest_id, summary, terminate</dd>
</dl> 
<dl> 
<dt>THIRD PARTY META-DATA</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Event::Waiting - Tell all procs/threads it is time to be done</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::EventFacet - Base class for all event facets.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
<dd>$key = $facet_class-&gt;<b>facet_key()</b>, $bool = $facet_class-&gt;<b>is_list()</b>, $clone = $facet-&gt;<b>clone()</b>, $clone = $facet-&gt;clone(%replace)</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::EventFacet::About - Facet with event details.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>FIELDS</dt> 
<dd>$string = $about-&gt;{details}, $string = $about-&gt;<b>details()</b>, $package = $about-&gt;{package}, $package = $about-&gt;<b>package()</b>, $bool = $about-&gt;{no_display}, $bool = $about-&gt;<b>no_display()</b>, $uuid = $about-&gt;{uuid}, $uuid = $about-&gt;<b>uuid()</b>, $uuid = $about-&gt;{eid}, $uuid = $about-&gt;<b>eid()</b></dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::EventFacet::Amnesty - Facet for assertion amnesty.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>NOTES</dt> 
 
<dt>FIELDS</dt> 
<dd>$string = $amnesty-&gt;{details}, $string = $amnesty-&gt;<b>details()</b>, $short_string = $amnesty-&gt;{tag}, $short_string = $amnesty-&gt;<b>tag()</b>, $bool = $amnesty-&gt;{inherited}, $bool = $amnesty-&gt;<b>inherited()</b></dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::EventFacet::Assert - Facet representing an assertion.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>FIELDS</dt> 
<dd>$string = $assert-&gt;{details}, $string = $assert-&gt;<b>details()</b>, $bool = $assert-&gt;{pass}, $bool = $assert-&gt;<b>pass()</b>, $bool = $assert-&gt;{no_debug}, $bool = $assert-&gt;<b>no_debug()</b>, $int = $assert-&gt;{number}, $int = $assert-&gt;<b>number()</b></dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::EventFacet::Control - Facet for hub actions and behaviors.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>FIELDS</dt> 
<dd>$string = $control-&gt;{details}, $string = $control-&gt;<b>details()</b>, $bool = $control-&gt;{global}, $bool = $control-&gt;<b>global()</b>, $exit = $control-&gt;{terminate}, $exit = $control-&gt;<b>terminate()</b>, $bool = $control-&gt;{halt}, $bool = $control-&gt;<b>halt()</b>, $bool = $control-&gt;{has_callback}, $bool = $control-&gt;<b>has_callback()</b>, $encoding = $control-&gt;{encoding}, $encoding = $control-&gt;<b>encoding()</b>, $phase = $control-&gt;{phase}, $phase = $control-&gt;<b>phase()</b></dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::EventFacet::Error - Facet for errors that need to be shown.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>NOTES</dt> 
 
<dt>FIELDS</dt> 
<dd>$string = $error-&gt;{details}, $string = $error-&gt;<b>details()</b>, $short_string = $error-&gt;{tag}, $short_string = $error-&gt;<b>tag()</b>, $bool = $error-&gt;{fail}, $bool = $error-&gt;<b>fail()</b></dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::EventFacet::Hub - Facet for the hubs an event passes through.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>FACET FIELDS</dt> 
<dd>$string = $trace-&gt;{details}, $string = $trace-&gt;<b>details()</b>, $int = $trace-&gt;{pid}, $int = $trace-&gt;<b>pid()</b>, $int = $trace-&gt;{tid}, $int = $trace-&gt;<b>tid()</b>, $hid = $trace-&gt;{hid}, $hid = $trace-&gt;<b>hid()</b>, $huuid = $trace-&gt;{huuid}, $huuid = $trace-&gt;<b>huuid()</b>, $int = $trace-&gt;{nested}, $int = $trace-&gt;<b>nested()</b>, $bool = $trace-&gt;{buffered}, $bool = $trace-&gt;<b>buffered()</b></dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::EventFacet::Info - Facet for information a developer might care about.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>NOTES</dt> 
 
<dt>FIELDS</dt> 
<dd>$string_or_structure = $info-&gt;{details}, $string_or_structure = $info-&gt;<b>details()</b>, $structure = $info-&gt;{table}, $structure = $info-&gt;<b>table()</b>, $short_string = $info-&gt;{tag}, $short_string = $info-&gt;<b>tag()</b>, $bool = $info-&gt;{debug}, $bool = $info-&gt;<b>debug()</b>, $bool = $info-&gt;{important}, $bool = $info-&gt;important</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::EventFacet::Info::Table - Intermediary representation of a table.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>ATTRIBUTES</dt> 
<dd>$header_aref = $t-&gt;<b>header()</b>, $rows_aref = $t-&gt;<b>rows()</b>, $bool = $t-&gt;<b>collapse()</b>, $aref = $t-&gt;<b>no_collapse()</b>, $str = $t-&gt;<b>as_string()</b>, $href = $t-&gt;<b>as_hash()</b>, %args = $t-&gt;<b>info_args()</b></dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::EventFacet::Meta - Facet for meta-data</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS AND FIELDS</dt> 
<dd>$anything = $meta-&gt;{anything}, $anything = $meta-&gt;<b>anything()</b></dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::EventFacet::Parent - Facet for events contains other events</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>FIELDS</dt> 
<dd>$string = $parent-&gt;{details}, $string = $parent-&gt;<b>details()</b>, $hid = $parent-&gt;{hid}, $hid = $parent-&gt;<b>hid()</b>, $arrayref = $parent-&gt;{children}, $arrayref = $parent-&gt;<b>children()</b>, $bool = $parent-&gt;{buffered}, $bool = $parent-&gt;<b>buffered()</b></dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::EventFacet::Plan - Facet for setting the plan</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>FIELDS</dt> 
<dd>$string = $plan-&gt;{details}, $string = $plan-&gt;<b>details()</b>, $positive_int = $plan-&gt;{count}, $positive_int = $plan-&gt;<b>count()</b>, $bool = $plan-&gt;{skip}, $bool = $plan-&gt;<b>skip()</b>, $bool = $plan-&gt;{none}, $bool = $plan-&gt;<b>none()</b></dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::EventFacet::Render - Facet that dictates how to render an event.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>FIELDS</dt> 
<dd>$string = $render-&gt;[#]-&gt;{details}, $string = $render-&gt;[#]-&gt;<b>details()</b>, $string = $render-&gt;[#]-&gt;{tag}, $string = $render-&gt;[#]-&gt;<b>tag()</b>, $string = $render-&gt;[#]-&gt;{facet}, $string = $render-&gt;[#]-&gt;<b>facet()</b>, $mode = $render-&gt;[#]-&gt;{mode}, $mode = $render-&gt;[#]-&gt;<b>mode()</b>, calculated, replace</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::EventFacet::Trace - Debug information for events</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>FACET FIELDS</dt> 
<dd>$string = $trace-&gt;{details}, $string = $trace-&gt;<b>details()</b>, $frame = $trace-&gt;{frame}, $frame = $trace-&gt;<b>frame()</b>, $int = $trace-&gt;{pid}, $int = $trace-&gt;<b>pid()</b>, $int = $trace-&gt;{tid}, $int = $trace-&gt;<b>tid()</b>, $id = $trace-&gt;{cid}, $id = $trace-&gt;<b>cid()</b>, $uuid = $trace-&gt;{uuid}, $uuid = $trace-&gt;<b>uuid()</b>, ($pkg, $file, $line, $subname) = $trace-&gt;call, @caller = $trace-&gt;full_call, $warning_bits = $trace-&gt;warning_bits</dd>
</dl> <dl> 
<dt>DISCOURAGED HUB RELATED FIELDS</dt> 
<dd>$hid = $trace-&gt;{hid}, $hid = $trace-&gt;<b>hid()</b>, $huuid = $trace-&gt;{huuid}, $huuid = $trace-&gt;<b>huuid()</b>, $int = $trace-&gt;{nested}, $int = $trace-&gt;<b>nested()</b>, $bool = $trace-&gt;{buffered}, $bool = $trace-&gt;<b>buffered()</b></dd>
</dl> 
<dl> 
<dt>METHODS</dt> 
<dd>$trace-&gt;set_detail($msg), $msg = $trace-&gt;detail, $str = $trace-&gt;debug, $trace-&gt;alert($MESSAGE), $trace-&gt;throw($MESSAGE), ($package, $file, $line, $subname) = $trace-&gt;<b>call()</b>, $pkg = $trace-&gt;package, $file = $trace-&gt;file, $line = $trace-&gt;line, $subname = $trace-&gt;subname, $sig = trace-&gt;signature</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Formatter - Namespace for formatters.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>CREATING FORMATTERS</dt> 
<dd>The number of tests that were planned, The number of tests actually seen, The number of tests which failed, A boolean indicating whether or not the test suite passed, A boolean indicating whether or not this call is for a subtest</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Formatter::TAP - Standard TAP formatter</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 
<dd>$bool = $tap-&gt;no_numbers, $tap-&gt;set_no_numbers($bool), $arrayref = $tap-&gt;handles, $tap-&gt;set_handles(\@handles);, $encoding = $tap-&gt;encoding, $tap-&gt;encoding($encoding), $tap-&gt;write($e, $num)</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;, Kent Fredric &lt;kentnl@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Hub - The conduit through which all events flow.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>COMMON TASKS</dt> 

</dl> <dl> 
<dt>SENDING EVENTS</dt> 
 
<dt>ALTERING OR REMOVING EVENTS</dt> 
 
<dt>LISTENING FOR EVENTS</dt> 
 
<dt>POST-TEST BEHAVIORS</dt> 
 
<dt>SETTING THE FORMATTER</dt> 

</dl> 
<dl> 
<dt>METHODS</dt> 
<dd>$hub-&gt;send($event), $hub-&gt;process($event), $old = $hub-&gt;format($formatter), $sub = $hub-&gt;listen(sub { ... }, %optional_params), $hub-&gt;unlisten($sub), $sub = $hub-&gt;filter(sub { ... }, %optional_params), $sub = $hub-&gt;pre_filter(sub { ... }, %optional_params), $hub-&gt;unfilter($sub), $hub-&gt;pre_unfilter($sub), $hub-&gt;follow_op(sub { ... }), $sub = $hub-&gt;add_context_acquire(sub { ... });, $hub-&gt;remove_context_acquire($sub);, $sub = $hub-&gt;add_context_init(sub { ... });, $hub-&gt;remove_context_init($sub);, $sub = $hub-&gt;add_context_release(sub { ... });, $hub-&gt;remove_context_release($sub);, $hub-&gt;<b>cull()</b>, $pid = $hub-&gt;<b>pid()</b>, $tid = $hub-&gt;<b>tid()</b>, $hud = $hub-&gt;<b>hid()</b>, $uuid = $hub-&gt;<b>uuid()</b>, $ipc = $hub-&gt;<b>ipc()</b>, $hub-&gt;set_no_ending($bool), $bool = $hub-&gt;no_ending, $bool = $hub-&gt;active, $hub-&gt;set_active($bool)</dd>
</dl> <dl> 
<dt>STATE METHODS</dt> 
<dd>$hub-&gt;<b>reset_state()</b>, $num = $hub-&gt;count, $num = $hub-&gt;failed, $bool = $hub-&gt;ended, $bool = $hub-&gt;is_passing, $hub-&gt;is_passing($bool), $hub-&gt;plan($plan), $plan = $hub-&gt;plan, $bool = $hub-&gt;check_plan</dd>
</dl> 
<dl> 
<dt>THIRD PARTY META-DATA</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Hub::Interceptor - Hub used by interceptor to grab results.</h3>
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Hub::Interceptor::Terminator - Exception class used by Test2::Hub::Interceptor</h3>
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Hub::Subtest - Hub used by subtests</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>TOGGLES</dt> 
<dd>$bool = $hub-&gt;manual_skip_all, $hub-&gt;set_manual_skip_all($bool)</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::IPC - Turn on IPC for threading or forking support.</h3>
<dl> 
<dt>SYNOPSIS</dt> 

</dl> <dl> 
<dt>DISABLING IT</dt> 

</dl> 
<dl> 
<dt>EXPORTS</dt> 
<dd><b>cull()</b></dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::IPC::Driver - Base class for Test2 IPC drivers.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>METHODS</dt> 
<dd>$self-&gt;abort($msg), $self-&gt;abort_trace($msg)</dd> 
<dt>LOADING DRIVERS</dt> 
 
<dt>WRITING DRIVERS</dt> 

</dl> <dl> 
<dt>METHODS SUBCLASSES MUST IMPLEMENT</dt> 
<dd>$ipc-&gt;is_viable, $ipc-&gt;add_hub($hid), $ipc-&gt;drop_hub($hid), $ipc-&gt;send($hid, $event);, $ipc-&gt;send($hid, $event, $global);, @events = $ipc-&gt;cull($hid), $ipc-&gt;<b>waiting()</b></dd> 
<dt>METHODS SUBCLASSES MAY IMPLEMENT OR OVERRIDE</dt> 
<dd>$ipc-&gt;driver_abort($msg)</dd>
</dl> 
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::IPC::Driver::Files - Temp dir + Files concurrency model.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>ENVIRONMENT VARIABLES</dt> 
<dd>T2_KEEP_TEMPDIR=0, T2_TEMPDIR_TEMPLATE='test2-XXXXXX'</dd> 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual - Documentation hub for Test2 and Test2-Suite.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>WRITING TESTS</dt> 
 
<dt>WRITING TOOLS</dt> 
 
<dt>GUTS AND INNER WORKINGS</dt> 
 
<dt>A NOTE ON CONCURRENCY (SUPPORT FOR FORKING AND THREADING)</dt> 
 
<dt>CONTRIBUTING</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Anatomy - The hub for documentation of the inner workings of Test2 components.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>END TO END</dt> 
 
<dt>EVENTS</dt> 
 
<dt>THE CONTEXT</dt> 
 
<dt>THE API AND THE API INSTANCE</dt> 
 
<dt>HUBS</dt> 
 
<dt>THE IPC SYSTEM</dt> 
 
<dt>INTERNAL UTILITIES</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Anatomy::API - Internals documentation for the API.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>IMPLEMENTATION DETAILS</dt> 

</dl> <dl> 
<dt>Test2::API</dt> 
 
<dt>Test2::API::Instance</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Anatomy::Context - Internals documentation for the Context objects.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>WHAT IS THE CONTEXT OBJECT?</dt> 

</dl> <dl> 
<dt>PRIMARY INTERFACE FOR TEST TOOLS</dt> 
 
<dt>TRACK FILE AND LINE NUMBERS FOR ERROR REPORTING</dt> 
 
<dt>PRESERVE $?, $!, $^E AND $@</dt> 
 
<dt>FINALIZE THE API STATE</dt> 
 
<dt>FIND/CREATE THE CURRENT/ROOT HUB</dt> 
 
<dt>PROVIDE HOOKS</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Anatomy::EndToEnd - Overview of Test2 from load to finish.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>WHAT HAPPENS WHEN I LOAD THE API?</dt> 
<dd>A singleton instance of Test2::API::Instance is created, Several API functions are defined that use the singleton instance, Then what?</dd> 
<dt>WHAT HAPPENS WHEN I USE A TOOL?</dt> 
<dd>A tool function is run, The tool acquires a context object, The tool uses the context object to create, send, and return events, When done the tool MUST release the context, The tool returns</dd> 
<dt>WHAT HAPPENS WHEN I ACQUIRE A CONTEXT?</dt> 
<dd>$!, $@, $? and $^E are captured and preserved, The API state is changed to 'loaded', The current hub is found, Context acquire hooks fire, Any existing context is found, Stack depth is measured, A new context is created (if no existing context was found), Context init hooks fire (if no existing context was found), $!, $@, $?, and $^E are restored, The context is returned</dd> 
<dt>WHAT HAPPENS WHEN I SEND AN EVENT?</dt> 
<dd>The Test2::Event::Ok module is loaded, A new instance of Test2::Event::Ok is created, The event object is sent to the hub, The hub runs the event through any filters, The global test state is updated to reflect the event, The event is sent to the formatter, The event is sent to all listeners</dd> 
<dt>WHAT HAPPENS WHEN I RELEASE A CONTEXT?</dt> 
<dd>The current context clone is released, If this was the canonical context, it will actually release, Release hooks are called, The context is cleared, $!, $@, $?, and $^E are restored</dd> 
<dt>WHAT HAPPENS WHEN I USE <b>done_testing()</b>?</dt> 
<dd>Any pending IPC events will be culled, Follow-up hooks are run, The final plan event is generated and processed, The current hub is finalized</dd> 
<dt>WHAT HAPPENS WHEN A TEST SCRIPT IS DONE?</dt> 
<dd>API Versions are checked, Any remaining context objects are cleaned up, Child processes are sent a 'waiting' event, The script will wait for all child processes and/or threads to complete, The hub stack is cleaned up, The root hub is finalized, Exit callbacks are called, The scripts exit value ($?) is set, Broken module diagnostics</dd> 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Anatomy::Event - The internals of events</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>HISTORY</dt> 
 
<dt>THE EVENT OBJECT</dt> 
 
<dt>THE FACET API</dt> 
<dd>assert =&gt; {details =&gt; $name, pass =&gt; $bool, no_debug =&gt; $bool, number =&gt; $maybe_int}, about =&gt; {details =&gt; $string, no_display =&gt; $bool, package =&gt; $pkg}, amnesty =&gt; [{details =&gt; $string, tag =&gt; $short_string, inherited =&gt; $bool}], control =&gt; {details =&gt; $string, global =&gt; $bool, terminate =&gt; $maybe_int, halt =&gt; $bool, has_callback =&gt; $bool, encoding =&gt; $enc}, errors =&gt; [{details =&gt; $string, tag =&gt; $short_string, fail =&gt; $bool}], info =&gt; [{details =&gt; $string, tag =&gt; $short_string, debug =&gt; $bool, important =&gt; $bool}], parent =&gt; {details =&gt; $string, hid =&gt; $hid, children =&gt; [...], buffered =&gt; 1}, plan =&gt; {details =&gt; $string, count =&gt; $int, skip =&gt; $bool, none =&gt; $bool}, trace =&gt; {details =&gt; $string, frame =&gt; [$pkg, $file, $line, $sub], pid =&gt; $int, tid =&gt; $int, cid =&gt; $cid, hid =&gt; $hid, nested =&gt; $int, buffered =&gt; $bool}</dd>
</dl> <dl> 
<dt>CUSTOM FACETS</dt> 
<dd>$string = $facet_class-&gt;facet_key, $bool = $facet_class-&gt;is_list</dd>
</dl> 
<dl> 
<dt>THE OLD API</dt> 
<dd>$bool = $e-&gt;causes_fail, $bool = $e-&gt;increments_count, $e-&gt;callback($hub), $num = $e-&gt;nested, $bool = $e-&gt;global, $code = $e-&gt;terminate, $msg = $e-&gt;summary, ($count, $directive, $reason) = $e-&gt;<b>sets_plan()</b>, $bool = $e-&gt;diagnostics, $bool = $e-&gt;no_display</dd> 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Anatomy::Hubs - Internals documentation for the hub stack, and hubs.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>WHAT IS A HUB?</dt> 
 
<dt>WHY DO WE HAVE A HUB STACK?</dt> 
<dd>subtests, testing your test tools</dd> 
<dt>WHEN SHOULD I ADD A HUB TO THE STACK?</dt> 
 
<dt>WHERE IS THE STACK?</dt> 
 
<dt>WHAT ABOUT THE ROOT HUB?</dt> 
 
<dt>HOW DO HUBS HANDLE IPC?</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Anatomy::IPC - Manual for the IPC system.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>WHAT IS THE IPC SYSTEM</dt> 
 
<dt>HOW DOES THE IPC SYSTEM AFFECT EVERYTHING?</dt> 
 
<dt>WHAT DOES AN IPC DRIVER DO?</dt> 
 
<dt>HOW DOES THE DEFAULT IPC DRIVER WORK?</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Anatomy::Utilities - Overview of utilities for Test2.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>Test2::Util</dt> 
 
<dt>Test2::Util::ExternalMeta</dt> 
 
<dt>Test2::Util::Facets2Legacy</dt> 
 
<dt>Test2::Util::HashBase</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Concurrency - Documentation for Concurrency support.</h3>
<dl> 
<dt>FORKING</dt> 

</dl> <dl> 
<dt>Test2</dt> 
 
<dt>Test::Builder</dt> 
 
<dt>Test2::Suite</dt> 
 
<dt>Test::SharedFork</dt> 
 
<dt>Others</dt> 

</dl> 
<dl> 
<dt>THREADING</dt> 

</dl> <dl> 
<dt>Test2</dt> 
 
<dt>Test::Builder</dt> 
 
<dt>Test2::Suite</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Contributing - How to contribute to the Test2 project.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>WAYS TO HELP</dt> 

</dl> <dl> 
<dt>REPORT BUGS</dt> 
<dd>Test2/Test-Builder/Test-More/test-more, Test2-Harness</dd> 
<dt>SUBMIT PATCHES</dt> 
 
<dt>ADD/UPDATE DOCUMENTATION</dt> 
 
<dt>ANSWER QUESTIONS ON IRC/SLACK</dt> 
 
<dt>WRITE NEW TOOLS USING TEST2</dt> 
 
<dt>PORT OLD TOOLS TO TEST2</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Testing - Hub for documentation about writing tests with Test2.</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <h3>Test2::Manual::Testing, When writing tests there are a couple namespaces to focus on:</h3>
<p>Test2::Tools::*, Test2::Plugins::*, Test2::Bundle::*, Test2::Require::*</p>
<dl> 
<dt>LISTING DEPENDENCIES</dt> 
 
<dt>TUTORIALS</dt> 

</dl> <dl> 
<dt>SIMPLE/INTRODUCTION TUTORIAL</dt> 
 
<dt>MIGRATING FROM TEST::BUILDER and TEST::MORE</dt> 
 
<dt>ADVANCED PLANNING</dt> 
 
<dt>TODO TESTS</dt> 
 
<dt>SUBTESTS</dt> 
 
<dt>COMPARISONS</dt> 
 
<dt>TESTING EXPORTERS</dt> 
 
<dt>TESTING CLASSES</dt> 
 
<dt>TRAPPING</dt> 
 
<dt>DEFERRED TESTING</dt> 
 
<dt>MANAGING ENCODINGS</dt> 
 
<dt>AUTO-ABORT ON FAILURE</dt> 
 
<dt>CONTROLLING RANDOM BEHAVIOR</dt> 
 
<dt>WRITING YOUR OWN BUNDLE</dt> 

</dl> 
<dl> 
<dt>TOOLSET DOCUMENTATION</dt> 
 
<dt>PLUGIN DOCUMENTATION</dt> 
 
<dt>BUNDLE DOCUMENTATION</dt> 
 
<dt>REQUIRE DOCUMENTATION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Testing::Introduction - Introduction to testing with Test2.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>BOILERPLATE</dt> 

</dl> <dl> 
<dt>THE TEST FILE</dt> 
<dd>use Test2::V0;, done_testing;</dd> 
<dt>DIST CONFIG</dt> 

</dl> 
<dl> 
<dt>MAKING ASSERTIONS</dt> 
 
<dt>RUNNING THE TEST</dt> 

</dl> <dl> 
<dt>RUN DIRECTLY</dt> 
 
<dt>USING YATH</dt> 
 
<dt>USING PROVE</dt> 

</dl> 
<dl> 
<dt>THE &quot;PLAN&quot;</dt> 
<dd><b>done_testing()</b>, plan($COUNT)</dd> 
<dt>ADDITIONAL ASSERTION TOOLS</dt> 
<dd>is($a, $b, $description), like($a, $b, $description)</dd> 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Testing::Migrating - How to migrate existing tests from Test::More to Test2.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>LEGACY TEST</dt> 
 
<dt>BOILERPLATE</dt> 
<dd>Replace Test::More with Test2::V0, NOTE: srand, Stop using <b>use_ok()</b>, Stop using <b>require_ok()</b>, Remove strict/warnings (optional), Change where the plan is set</dd> 
<dt>SIMPLE ASSERTIONS</dt> 
 
<dt>TODO</dt> 
<dd>todo $reason =&gt; sub { ... }, { my $TODO = todo $reason; ... }</dd> 
<dt>DEEP COMPARISONS</dt> 
 
<dt>COMPARING REFERENCES</dt> 
 
<dt>TOOLS THAT ARE GONE</dt> 
 
<dt>TOOLS THAT HAVE CHANGED</dt> 
 
<dt>FINAL VERSION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Testing::Planning - The many ways to set a plan.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>TEST COUNT</dt> 
 
<dt>DONE TESTING</dt> 
 
<dt>SKIP ALL</dt> 
 
<dt>CUSTOM PLAN EVENT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Testing::Todo - Tutorial for marking tests as TODO.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>THE TOOL</dt> 

</dl> <dl> 
<dt>TODO BLOCK</dt> 
 
<dt>TODO VARIABLE</dt> 

</dl> 
<dl> 
<dt>MANUAL TODO EVENTS</dt> 
 
<dt>HOW THE TODO TOOLS WORK UNDER THE HOOD</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Tooling - Manual page for tool authors.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>TOOL TUTORIALS</dt> 

</dl> <dl> 
<dt>FIRST TOOL</dt> 
 
<dt>MOVING FROM Test::Builder</dt> 
 
<dt>NESTING TOOLS</dt> 
 
<dt>TOOLS WITH SUBTESTS</dt> 
 
<dt>TESTING YOUR TEST TOOLS</dt> 

</dl> 
<dl> 
<dt>PLUGIN TUTORIALS</dt> 

</dl> <dl> 
<dt>TAKING ACTION WHEN A NEW TOOL STARTS</dt> 
 
<dt>TAKING ACTION AFTER A TOOL IS DONE</dt> 
 
<dt>TAKING ACTION AT THE END OF TESTING</dt> 
 
<dt>TAKING ACTION JUST BEFORE EXIT</dt> 

</dl> 
<dl> 
<dt>WRITING A SIMPLE JSONL FORMATTER</dt> 
 
<dt>WHERE TO FIND HOOKS AND APIS</dt> 
<dd>global API, In hubs</dd> 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Tooling::FirstTool - Write your first tool with Test2.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>COMPLETE CODE UP FRONT</dt> 
 
<dt>LINE BY LINE</dt> 
<dd>sub ok($;$@) {, my ($bool, $name, @diag) = @_;, my $ctx = <b>context()</b>;, return $ctx-&gt;pass_and_release($name) if $bool;, return $ctx-&gt;fail_and_release($name, @diag);</dd> 
<dt>CONTEXT OBJECT DOCUMENTATION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Tooling::Formatter - How to write a custom formatter, in our case a JSONL formatter.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>COMPLETE CODE UP FRONT</dt> 
 
<dt>LINE BY LINE</dt> 
<dd>use base qw/Test2::Formatter/;, sub new { bless {}, shift }, sub encoding {};, sub write { ... }, my ($self, $e, $num, $f) = @_;, $self, $e, $num, $f, $f ||= $e-&gt;facet_data;, print encode_json($f), &quot;\n&quot;;</dd> 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Tooling::Nesting - Tutorial for using other tools within your own.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>NAIVE WAY</dt> 

</dl> <dl> 
<dt>WHATS WRONG WITH IT?</dt> 
 
<dt>HOW TO FIX IT</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Tooling::Plugin::TestExit - How to safely add pre-exit behaviors.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>COMPLETE CODE UP FRONT</dt> 
 
<dt>LINE BY LINE</dt> 
<dd>use Test2::API qw{test2_add_callback_exit};, test2_add_callback_exit(sub { ... });, my ($ctx, $orig_code, $new_exit_code_ref) = @_, return if $orig_code == 42, $$new_exit_code_ref = 42</dd> 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Tooling::Plugin::TestingDone - Run code when the test file is finished, or when done_testing is called.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>COMPLETE CODE UP FRONT</dt> 
 
<dt>LINE BY LINE</dt> 
<dd>use Test2::API qw{test2_add_callback_testing_done};, test2_add_callback_testing_done(sub { ... });, ok(!$some_global, '$some_global was not set'), print &quot;The test file is done, or done_testing was just called\n&quot;</dd> 
<dt>UNDER THE HOOD</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Tooling::Plugin::ToolCompletes - How to add behaviors that occur when a tool completes work.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>COMPLETE CODE UP FRONT</dt> 
 
<dt>LINE BY LINE</dt> 
<dd>use Test2::API qw{test2_add_callback_context_release};, test2_add_callback_context_release(sub { ... }), my $ctx_ref = shift, print &quot;Context was released\n&quot;</dd> 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Tooling::Plugin::ToolStarts - How to add behaviors that occur when a tool starts work.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>COMPLETE CODE UP FRONT</dt> 
 
<dt>LINE BY LINE</dt> 
<dd>use Test2::API qw{test2_add_callback_context_init test2_add_callback_context_acquire};, test2_add_callback_context_acquire(sub { ... }), my $params_ref = shift, print &quot;A tool has requested the context\n&quot;, test2_add_callback_context_init(sub { ... }), my $ctx_ref = shift, print &quot;A new context was created\n&quot;</dd> 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Tooling::Subtest - How to implement a tool that makes use of subtests.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>WHICH TYPE OF SUBTEST DO I NEED?</dt> 

</dl> <dl> 
<dt>SUBTEST WITH USER SUPPLIED CODEREF</dt> 
<dd>@args, \%params, buffered =&gt; $bool, inherit_trace =&gt; $bool, no_fork =&gt; $bool</dd> 
<dt>SUBTEST WITH TOOL-SIDE CODEREF</dt> 

</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Tooling::TestBuilder - This section maps Test::Builder methods to Test2 concepts.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>CONTEXT</dt> 
 
<dt>TEST BUILDER METHODS</dt> 
<dd>$tb-&gt;BAIL_OUT($reason), $tb-&gt;diag($string), $tb-&gt;note($string), $tb-&gt;done_testing, $tb-&gt;like, $tb-&gt;unlike, $tb-&gt;ok($bool, $name), $tb-&gt;subtest, $tb-&gt;todo_start, $tb-&gt;todo_end, $tb-&gt;output, $tb-&gt;failure_output, and $tb-&gt;todo_output</dd> 
<dt>LEVEL</dt> 
 
<dt>TODO</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Manual::Tooling::Testing - Tutorial on how to test your testing tools.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>THE HOLY GRAIL OF TESTING YOUR TOOLS</dt> 
 
<dt>ADDITIONAL HELPERS</dt> 

</dl> <dl> 
<dt>Test2::Tools::Tester</dt> 
 
<dt>Test2::Tools::HarnessTester</dt> 
 
<dt>Test2::Tools::Compare</dt> 
<dd>event $TYPE =&gt; .., fail_events $TYPE =&gt; ..</dd>
</dl> 
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Mock - Module for managing mocked classes and instances.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>CONSTRUCTION</dt> 
 
<dt>METHODS</dt> 
<dd>$mock = Test2::Mock-&gt;new(class =&gt; $CLASS, ...), $mock-&gt;track($bool), $hashref = $mock-&gt;sub_tracking, $arrayref = $mock-&gt;call_tracking, $mock-&gt;<b>clear_sub_tracking()</b>, $mock-&gt;clear_sub_tracking(\@subnames), $mock-&gt;<b>clear_call_tracking()</b>, $mock-&gt;add('symbol' =&gt; ..., 'symbol2' =&gt; ...), $mock-&gt;override('symbol1' =&gt; ..., 'symbol2' =&gt; ...), $mock-&gt;set('symbol1' =&gt; ..., 'symbol2' =&gt; ...), $mock-&gt;restore($SYMBOL), $mock-&gt;reset($SYMBOL), $mock-&gt;orig($SYMBOL), $mock-&gt;current($SYMBOL), $mock-&gt;reset_all, $mock-&gt;add_constructor($NAME =&gt; $TYPE), $mock-&gt;override_constructor($NAME =&gt; $TYPE), $mock-&gt;before($NAME, sub { ... }), $mock-&gt;after($NAME, sub { ... }), $mock-&gt;around($NAME, sub { ... }), $mock-&gt;autoload, $mock-&gt;block_load, $pm_file = $mock-&gt;file, $bool = $mock-&gt;purge_on_destroy($bool), $stash = $mock-&gt;stash, $class = $mock-&gt;class, $p = $mock-&gt;parent, $c = $mock-&gt;child</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Plugin - Documentation for plugins</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>FAQ</dt> 
<dd>Should I subclass Test2::Plugin?</dd> 
<dt>HOW DO I WRITE A PLUGIN?</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Plugin::BailOnFail - Automatically bail out of testing on the first test failure.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Plugin::DieOnFail - Automatically die on the first test failure.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Plugin::ExitSummary - Add extra diagnostics on failure at the end of the test.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Plugin::SRand - Control the random seed for more controlled test environments.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>NOTE ON LOAD ORDER</dt> 
 
<dt>CAVEATS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Plugin::Times - Output timing data at the end of the test.</h3>
<dl> 
<dt>CAVEAT</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Plugin::UTF8 - Test2 plugin to test with utf8.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>import options</dt> 

</dl> <dl> 
<dt>encoding_only</dt> 

</dl> 
<dl> 
<dt>NOTES</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Require - Base class and documentation for skip-unless type test packages.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>HOW DO I WRITE A 'REQUIRE' MODULE?</dt> 

</dl> <dl> 
<dt>AS A SUBCLASS</dt> 
 
<dt>STAND-ALONE</dt> 

</dl> 
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Require::AuthorTesting - Only run a test when the AUTHOR_TESTING environment variable is set.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Require::AutomatedTesting - Only run a test when the AUTOMATED_TESTING environment variable is set.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Require::EnvVar - Only run a test when a specific environment variable is set.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Require::ExtendedTesting - Only run a test when the EXTENDED_TESTING environment variable is set.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Require::Fork - Skip a test file unless the system supports forking</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>EXPLANATION</dt> 
 
<dt>SEE ALSO</dt> 
<dd>Test2::Require::RealFork, Test2::Require::Threads</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Require::Module - Skip tests if certain packages are not installed, or insufficient versions.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Require::NonInteractiveTesting - Only run a test when the NONINTERACTIVE_TESTING environment variable is set.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Require::Perl - Skip the test unless the necessary version of Perl is installed.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Require::RealFork - Skip a test file unless the system supports true forking</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SEE ALSO</dt> 
<dd>Test2::Require::Fork, Test2::Require::Threads</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Require::ReleaseTesting - Only run a test when the RELEASE_TESTING environment variable is set.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Require::Threads - Skip a test file unless the system supports threading</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>EXPLANATION</dt> 
 
<dt>SEE ALSO</dt> 
<dd>Test2::Require::Fork, Test2</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Suite - Distribution with a rich set of tools built upon the Test2 framework.</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>WHAT ARE TOOLS, PLUGINS, AND BUNDLES?</dt> 
<dd>TOOLS, PLUGINS, BUNDLES</dd>
</dl> 
<dl> 
<dt>INCLUDED BUNDLES</dt> 
<dd>Test2::V#, Extended, More, Simple</dd> 
<dt>INCLUDED TOOLS</dt> 
<dd>Basic, Compare, ClassicCompare, Class, Defer, Encoding, Exports, Mock, Ref, Spec, Subtest, Target</dd> 
<dt>INCLUDED PLUGINS</dt> 
<dd>BailOnFail, DieOnFail, ExitSummary, SRand, UTF8</dd> 
<dt>INCLUDED REQUIREMENT CHECKERS</dt> 
<dd>AuthorTesting, EnvVar, Fork, RealFork, Module, Perl, Threads</dd> 
<dt>SEE ALSO</dt> 
 
<dt>CONTACTING US</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Todo - TODO extension for Test2.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>CONSTRUCTION OPTIONS</dt> 
<dd>reason (required), hub (optional)</dd> 
<dt>INSTANCE METHODS</dt> 
<dd>$todo-&gt;end</dd> 
<dt>CLASS METHODS</dt> 
<dd>$count = Test2::Todo-&gt;hub_in_todo($hub)</dd> 
<dt>OTHER NOTES</dt> 

</dl> <dl> 
<dt>How it works</dt> 
 
<dt>$todo-&gt;end is called at destruction</dt> 
 
<dt>Can I use multiple instances?</dt> 

</dl> 
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools - Documentation for Tools.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>FAQ</dt> 
<dd>Why is it called Test2::Tools, and not Test2::Tool?, Should my tools subclass Test2::Tools?</dd> 
<dt>HOW DO I WRITE A 'TOOLS' MODULE?</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools::AsyncSubtest - Tools for writing async subtests.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>EXPORTS</dt> 
<dd>$ast = async_subtest $name, $ast = async_subtest $name =&gt; sub { ... }, $ast = async_subtest $name =&gt; \%hub_params, sub { ... }, $ast = fork_subtest $name =&gt; sub { ... }, $ast = fork_subtest $name =&gt; \%hub_params, sub { ... }, $ast = thread_subtest $name =&gt; sub { ... }, $ast = thread_subtest $name =&gt; \%hub_params, sub { ... }</dd> 
<dt>NOTES</dt> 
<dd>Async Subtests are always buffered, Do not use <b>done_testing()</b> yourself</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools::Basic - Test2 implementation of the basic testing tools.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>EXPORTS</dt> 

</dl> <dl> 
<dt>PLANNING</dt> 
<dd>plan($num), plan('tests' =&gt; $num), plan('skip_all' =&gt; $reason), skip_all($reason), done_testing, bail_out($reason)</dd> 
<dt>ASSERTIONS</dt> 
<dd>ok($bool), ok($bool, $name), ok($bool, $name, @diag), <b>pass()</b>, pass($name), <b>fail()</b>, fail($name), fail($name, @diag)</dd> 
<dt>DIAGNOSTICS</dt> 
<dd>diag(@messages), note(@messages)</dd> 
<dt>META</dt> 
<dd>$todo = todo($reason), todo $reason =&gt; sub { ... }, skip($why), skip($why, $count)</dd>
</dl> 
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools::Class - Test2 implementation of the tools for testing classes.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>EXPORTS</dt> 
<dd>can_ok($thing, @methods), can_ok($thing, \@methods, $test_name), isa_ok($thing, @classes), isa_ok($thing, \@classes, $test_name), DOES_ok($thing, @roles), DOES_ok($thing, \@roles, $test_name)</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools::ClassicCompare - Classic (Test::More style) comparison tools.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>EXPORTS</dt> 
<dd>$bool = is($got, $expect), $bool = is($got, $expect, $name), $bool = is($got, $expect, $name, @diag), $bool = isnt($got, $dont_expect), $bool = isnt($got, $dont_expect, $name), $bool = isnt($got, $dont_expect, $name, @diag), $bool = like($got, $pattern), $bool = like($got, $pattern, $name), $bool = like($got, $pattern, $name, @diag), $bool = unlike($got, $pattern), $bool = unlike($got, $pattern, $name), $bool = unlike($got, $pattern, $name, @diag), $bool = is_deeply($got, $expect), $bool = is_deeply($got, $expect, $name), $bool = is_deeply($got, $expect, $name, @diag), cmp_ok($got, $op, $expect), cmp_ok($got, $op, $expect, $name), cmp_ok($got, $op, $expect, $name, @diag), != (num), &gt;= (num), &lt;= (num), &gt; (num), &lt; <br/> (num), &lt;=&gt; (num), eq (str), ne (str), gt (str), lt	(str), ge (str), le (str), cmp (str), !~ (str), &amp;&amp;, ||, xor, or, and, //, &amp;, |, ~~</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools::Compare - Tools for comparing deep data structures.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 

</dl> <dl> 
<dt>ADVANCED</dt> 

</dl> 
<dl> 
<dt>COMPARISON TOOLS</dt> 
<dd>$bool = is($got, $expect), $bool = is($got, $expect, $name), $bool = is($got, $expect, $name, @diag), $bool = isnt($got, $expect), $bool = isnt($got, $expect, $name), $bool = isnt($got, $expect, $name, @diag), $bool = like($got, $expect), $bool = like($got, $expect, $name), $bool = like($got, $expect, $name, @diag), $bool = unlike($got, $expect), $bool = unlike($got, $expect, $name), $bool = unlike($got, $expect, $name, @diag)</dd>
</dl> <dl> 
<dt>QUICK CHECKS</dt> 
<dd>$check = T(), $check = F(), $check = D(), $check = U(), $check = <b>DF()</b>, $check = E(), $check = <b>DNE()</b>, $check = <b>FDNE()</b>, $check = L()</dd> 
<dt>VALUE SPECIFICATIONS</dt> 
<dd>$check = string &quot;...&quot;, $check = !string &quot;...&quot;, $check = number ...;, $check = !number ...;, $check = number_lt ...;, $check = number_le ...;, $check = number_ge ...;, $check = number_gt ...;, $check = float ...;, $check = !float ...;, $check = within($num, $tolerance);, $check = !within($num, $tolerance);, $check = rounded($num, $precision);, $check = !rounded($num, $precision);, $check = bool ...;, $check = !bool ...;, $check = check_isa ...;, $check = !check_isa ...;, $check = match qr/.../, $check = !mismatch qr/.../, $check = !match qr/.../, $check = mismatch qr/.../, $check = validator(sub{ ... }), $check = validator($NAME =&gt; sub{ ... }), $check = validator($OP, $NAME, sub{ ... }), $check = exact_ref($ref)</dd> 
<dt>SET BUILDERS</dt> 
<dd>my $check = check_set($check1, $check2, ...), my $check = in_set($check1, $check2, ...), not_in_set($check1, $check2, ...), check $thing</dd> 
<dt>HASH BUILDER</dt> 
<dd>$check = hash { ... }, field $NAME =&gt; $VAL, field $NAME =&gt; $CHECK, all_keys($CHECK1, $CHECK2, ...), all_vals($CHECK1, $CHECK2, ...), all_values($CHECK1, $CHECK2, ...), <b>end()</b>, <b>etc()</b>, <b>DNE()</b></dd> 
<dt>ARRAY BUILDER</dt> 
<dd>$check = array { ... }, item $VAL, item $CHECK, item $IDX, $VAL, item $IDX, $CHECK, filter_items { my @remaining = @_; ...; return @filtered }, all_items($CHECK1, $CHECK2, ...), <b>end()</b>, <b>etc()</b>, <b>DNE()</b></dd> 
<dt>BAG BUILDER</dt> 
<dd>$check = bag { ... }, item $VAL, item $CHECK, all_items($CHECK1, $CHECK2, ...), <b>end()</b>, <b>etc()</b></dd> 
<dt>ORDERED SUBSET BUILDER</dt> 
<dd>$check = subset { ... }, item $VAL, item $CHECK</dd> 
<dt>META BUILDER</dt> 
<dd>meta { ... }, meta_check { ... }, prop $NAME =&gt; $VAL, prop $NAME =&gt; $CHECK, 'blessed', 'reftype', 'isa', 'this', 'size'</dd> 
<dt>OBJECT BUILDER</dt> 
<dd>$check = object { ... }, call $METHOD_NAME =&gt; $RESULT, call $METHOD_NAME =&gt; $CHECK, call [$METHOD_NAME, @METHOD_ARGS] =&gt; $RESULT, call [$METHOD_NAME, @METHOD_ARGS] =&gt; $CHECK, call sub { ... }, $RESULT, call sub { ... }, $CHECK, call_list $METHOD_NAME =&gt; $RESULT, call_list $METHOD_NAME =&gt; $CHECK, call_list [$METHOD_NAME, @METHOD_ARGS] =&gt; $RESULT, call_list [$METHOD_NAME, @METHOD_ARGS] =&gt; $CHECK, call_list sub { ... }, $RESULT, call_list sub { ... }, $CHECK, call_hash $METHOD_NAME =&gt; $RESULT, call_hash $METHOD_NAME =&gt; $CHECK, call_hash [$METHOD_NAME, @METHOD_ARGS] =&gt; $RESULT, call_hash [$METHOD_NAME, @METHOD_ARGS] =&gt; $CHECK, call_hash sub { ... }, $RESULT, call_hash sub { ... }, $CHECK, field $NAME =&gt; $VAL, item $VAL, item $IDX, $VAL, prop $NAME =&gt; $VAL, prop $NAME =&gt; $CHECK, 'blessed', 'reftype', 'isa', 'this', 'size', <b>DNE()</b>, <b>end()</b>, <b>etc()</b></dd> 
<dt>EVENT BUILDERS</dt> 
<dd>$check = event $TYPE;, $check = event $TYPE =&gt; sub { ... };, $check = event $TYPE =&gt; { ... };, 'file', 'line', 'package', 'subname', 'skip', 'todo', 'trace', 'tid', 'pid', @checks = fail_events $TYPE;, @checks = fail_events $TYPE =&gt; sub { ... };, @checks = fail_events $TYPE =&gt; { ... };</dd>
</dl> 
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools::Defer - Write tests that get executed at a later time</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>EXPORTS</dt> 
<dd>def function =&gt; @args;, <b>do_def()</b></dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools::Encoding - Tools for managing the encoding of Test2 based tests.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>EXPORTS</dt> 
<dd>set_encoding($encoding)</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools::Event - Tools for generating test events.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>EXPORTS</dt> 
<dd>$e = gen_event($TYPE), $e = gen_event($TYPE, %FIELDS), $e = gen_event 'Ok';, $e = gen_event Ok =&gt; ( ... ), $e = gen_event '+Test2::Event::Ok' =&gt; ( ... )</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools::Exception - Test2 based tools for checking exceptions</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>EXPORTS</dt> 
<dd>$e = dies { ... }, $bool = lives { ... }, $bool = try_ok { ... }, $bool = try_ok { ... } &quot;Test Description&quot;</dd> 
<dt>DIFFERENCES FROM TEST::FATAL</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools::Exports - Tools for validating exporters.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>EXPORTS</dt> 
<dd>imported_ok(@SYMBOLS), not_imported_ok(@SYMBOLS)</dd> 
<dt>CAVEATS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools::GenTemp - Tool for generating a populated temp directory.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>EXPORTS</dt> 
<dd>gen_temp(file =&gt; 'content', subdir =&gt; [ sub_dir_file =&gt; 'content', ...], ...), gen_temp(-tempdir =&gt; \@TEMPDIR_ARGS, file =&gt; 'content', subdir =&gt; [ sub_dir_file =&gt; 'content', ...], ...)</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools::Grab - Temporarily intercept all events without adding a scope level.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>EXPORTS</dt> 
<dd>$grab = <b>grab()</b></dd> 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools::Mock - Class/Instance mocking for Test2.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>EXPORTS</dt> 

</dl> <dl> 
<dt>DEFAULT</dt> 
<dd>mock, @mocks = mocked($object), @mocks = mocked($class), $mock = mock $class =&gt; ( ... );, $mock = mock $instance =&gt; ( ... ), $mock = mock 'class', $class =&gt; ( ... ), $obj = <b>mock()</b>, $obj = mock { ... }, $obj = mock 'obj', ...;, mock $mock =&gt; sub { ... }, mock $method =&gt; ( ... )</dd> 
<dt>BY REQUEST</dt> 
<dd>$obj = mock_obj( ... ), $obj = mock_obj { ... } =&gt; ( ... ), $obj = mock_obj sub { ... }, $obj = mock_obj { ... } =&gt; sub { ... }, $mock = mock_class $class =&gt; ( ... ), $mock = mock_class $instance =&gt; ( ... ), $mock = mock_class ... =&gt; sub { ... }, mock_build $mock =&gt; sub { ... }, $mock = <b>mock_building()</b>, mock_do $method =&gt; $args, $sub = mock_accessor $field, $sub = mock_getter $field, $sub = mock_setter $field, %pairs = mock_accessors(qw/name1 name2 name3/), %pairs = mock_getters(qw/name1 name2 name3/), %pairs = mock_setters(qw/name1 name2 name3/)</dd>
</dl> 
<dl> 
<dt>MOCK CONTROL OBJECTS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools::Ref - Tools for validating references.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>EXPORTS</dt> 
<dd>ref_ok($thing), ref_ok($thing, $type), ref_ok($thing, $type, $name), ref_is($ref1, $ref2, $name), ref_is_not($ref1, $ref2, $name)</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools::Refcount, &quot;Test2::Tools::Refcount&quot; - assert reference counts on objects</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>FUNCTIONS</dt> 
 
<dt>is_refcount</dt> 
 
<dt>is_oneref</dt> 
 
<dt>refcount</dt> 
 
<dt>EXAMPLE</dt> 
 
<dt>BUGS</dt> 
<dd>Temporaries created on the stack</dd> 
<dt>ACKNOWLEDGEMENTS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Test2::Tools::Spec - RSPEC implementation on top of Test2::Workflow</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>EXPORTS</dt> 
<dd>NAME, PARAMS, flat =&gt; $bool, async =&gt; $bool, iso =&gt; $bool, todo =&gt; $reason, skip =&gt; $reason, CODEREF</dd>
</dl> <dl> 
<dt>ESSENTIALS</dt> 
<dd>tests NAME =&gt; sub { ... }, tests NAME =&gt; \%params, sub { ... }, tests($NAME, \%PARAMS, \&amp;CODE), it NAME =&gt; sub { ... }, it NAME =&gt; \%params, sub { ... }, it($NAME, \%PARAMS, \&amp;CODE), case NAME =&gt; sub { ... }, case NAME =&gt; \%params, sub { ... }, case($NAME, \%PARAMS, \&amp;CODE), before_each NAME =&gt; sub { ... }, before_each NAME =&gt; \%params, sub { ... }, before_each($NAME, \%PARAMS, \&amp;CODE), before_case NAME =&gt; sub { ... }, before_case NAME =&gt; \%params, sub { ... }, before_case($NAME, \%PARAMS, \&amp;CODE), before_all NAME =&gt; sub { ... }, before_all NAME =&gt; \%params, sub { ... }, before_all($NAME, \%PARAMS, \&amp;CODE), around_each NAME =&gt; sub { ... }, around_each NAME =&gt; \%params, sub { ... }, around_each($NAME, \%PARAMS, \&amp;CODE), around_case NAME =&gt; sub { ... }, around_case NAME =&gt; \%params, sub { ... }, around_case($NAME, \%PARAMS, \&amp;CODE), around_all NAME =&gt; sub { ... }, around_all NAME =&gt; \%params, sub { ... }, around_all($NAME, \%PARAMS, \&amp;CODE), after_each NAME =&gt; sub { ... }, after_each NAME =&gt; \%params, sub { ... }, after_each($NAME, \%PARAMS, \&amp;CODE), after_case NAME =&gt; sub { ... }, after_case NAME =&gt; \%params, sub { ... }, after_case($NAME, \%PARAMS, \&amp;CODE), after_all NAME =&gt; sub { ... }, after_all NAME =&gt; \%params, sub { ... }, after_all($NAME, \%PARAMS, \&amp;CODE)</dd> 
<dt>SHORTCUTS</dt> 
<dd>mini NAME =&gt; sub { ... }, iso NAME =&gt; sub { ... }, miso NAME =&gt; sub { ... }, async NAME =&gt; sub { ... }, masync NAME =&gt; sub { ... }</dd> 
<dt>CUSTOM ATTRIBUTE DEFAULTS</dt> 

</dl> 
<dl> 
<dt>EXECUTION ORDER</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools::Subtest - Tools for writing subtests</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 

</dl> <dl> 
<dt>BUFFERED</dt> 
 
<dt>STREAMED</dt> 

</dl> 
<dl> 
<dt>IMPORTANT NOTE</dt> 
 
<dt>EXPORTS</dt> 
<dd>subtest_streamed $name =&gt; $sub, subtest_streamed($name, $sub, @args), subtest_streamed $name =&gt; \%params, $sub, subtest_streamed($name, \%params, $sub, @args), subtest_buffered $name =&gt; $sub, subtest_buffered($name, $sub, @args), subtest_buffered $name =&gt; \%params, $sub, subtest_buffered($name, \%params, $sub, @args)</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools::Target - Alias the testing target package.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools::Tester - Tools to help you test other testing tools.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>EXPORTS</dt> 
<dd>$array_ref = filter $events =&gt; $PACKAGE, $array_ref = filter $events =&gt; $PACKAGE1, $PACKAGE2, $array_ref = filter $events =&gt; qr/match/, $array_ref = filter $events =&gt; qr/match/, $PACKAGE, $grouped = group_events($events), $arrayref = facets TYPE =&gt; $events</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools::Tiny - Tiny set of tools for unfortunate souls who cannot use Test2::Suite.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>USE Test2::Suite INSTEAD</dt> 
 
<dt>EXPORTS</dt> 
<dd>ok($bool, $name), ok($bool, $name, @diag), is($got, $want, $name), is($got, $want, $name, @diag), isnt($got, $do_not_want, $name), isnt($got, $do_not_want, $name, @diag), like($got, $regex, $name), like($got, $regex, $name, @diag), unlike($got, $regex, $name), unlike($got, $regex, $name, @diag), is_deeply($got, $want, $name), is_deeply($got, $want, $name, @diag), diag($msg), note($msg), skip_all($reason), todo $reason =&gt; sub { ... }, plan($count), <b>done_testing()</b>, $warnings = warnings { ... }, $exception = exception { ... }, tests $name =&gt; sub { ... }, $output = capture { ... }</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Tools::Warnings - Tools to verify warnings.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>EXPORTS</dt> 
<dd>$count = warns { ... }, $warning = warning { ... }, $warnings_ref = warnings { ... }, $bool = no_warnings { ... }</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Transition - Transition notes when upgrading to Test2</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>THINGS THAT BREAK</dt> 

</dl> <dl> 
<dt>Test::Builder1.5/2 conditionals</dt> 
 
<dt>Replacing the Test::Builder singleton</dt> 
 
<dt>Directly Accessing Hash Elements</dt> 
 
<dt>Subtest indentation</dt> 

</dl> 
<dl> 
<dt>DISTRIBUTIONS THAT BREAK OR NEED TO BE UPGRADED</dt> 

</dl> <dl> 
<dt>WORKS BUT TESTS WILL FAIL</dt> 
<dd>Test::DBIx::Class::Schema, Device::Chip</dd> 
<dt>UPGRADE SUGGESTED</dt> 
<dd>Test::Exception, Data::Peek, circular::require, Test::Module::Used, Test::Moose::More, Test::FITesque, Test::Kit, autouse</dd> 
<dt>NEED TO UPGRADE</dt> 
<dd>Test::SharedFork, Test::Builder::Clutch, Test::Dist::VersionSync, Test::Modern, Test::UseAllModules, Test::More::Prefix</dd> 
<dt>STILL BROKEN</dt> 
<dd>Test::Aggregate, Test::Wrapper, Test::ParallelSubtest, Test::Pretty, Net::BitTorrent, Test::Group, Test::Flatten, Log::Dispatch::Config::TestLog, Test::Able</dd>
</dl> 
<dl> 
<dt>MAKE ASSERTIONS -&gt; SEND EVENTS</dt> 

</dl> <dl> 
<dt>LEGACY</dt> 
 
<dt>TEST2</dt> 
<dd>ok($bool, $name), diag(@messages), note(@messages), subtest($name, $code)</dd>
</dl> 
<dl> 
<dt>WRAP EXISTING TOOLS</dt> 

</dl> <dl> 
<dt>LEGACY</dt> 
 
<dt>TEST2</dt> 

</dl> 
<dl> 
<dt>USING UTF8</dt> 

</dl> <dl> 
<dt>LEGACY</dt> 
 
<dt>TEST2</dt> 

</dl> 
<dl> 
<dt>AUTHORS, CONTRIBUTORS AND REVIEWERS</dt> 
<dd>Chad Granum (EXODIST) &lt;exodist@cpan.org&gt;</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINER</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Util - Tools used by Test2 and friends.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>EXPORTS</dt> 
<dd>($success, $error) = try { ... }, protect { ... }, CAN_FORK, CAN_REALLY_FORK, CAN_THREAD, USE_THREADS, get_tid, my $file = pkg_to_file($package), $string = <b>ipc_separator()</b>, $string = <b>gen_uid()</b>, ($ok, $err) = do_rename($old_name, $new_name), ($ok, $err) = do_unlink($filename)</dd> 
<dt>NOTES &amp;&amp; CAVEATS</dt> 
<dd>Devel::Cover</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;, Kent Fredric &lt;kentnl@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Util::ExternalMeta - Allow third party tools to safely attach meta-data to your instances.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>WHERE IS THE DATA STORED?</dt> 
 
<dt>EXPORTS</dt> 
<dd>$val = $obj-&gt;meta($key), $val = $obj-&gt;meta($key, $default), $val = $obj-&gt;get_meta($key), $val = $obj-&gt;delete_meta($key), $obj-&gt;set_meta($key, $val)</dd> 
<dt>META-KEY RESTRICTIONS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Util::Facets2Legacy - Convert facet data to the legacy event API.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 

</dl> <dl> 
<dt>AS METHODS</dt> 
 
<dt>AS FUNCTIONS</dt> 

</dl> 
<dl> 
<dt>NOTE ON CYCLES</dt> 
 
<dt>EXPORTS</dt> 
<dd>$bool = $e-&gt;<b>causes_fail()</b>, $bool = causes_fail($f), $bool = $e-&gt;<b>diagnostics()</b>, $bool = diagnostics($f), $bool = $e-&gt;<b>global()</b>, $bool = global($f), $bool = $e-&gt;<b>increments_count()</b>, $bool = increments_count($f), $bool = $e-&gt;<b>no_display()</b>, $bool = no_display($f), ($max, $directive, $reason) = $e-&gt;<b>sets_plan()</b>, ($max, $directive, $reason) = sets_plan($f), $id = $e-&gt;<b>subtest_id()</b>, $id = subtest_id($f), $string = $e-&gt;<b>summary()</b>, $string = summary($f), $undef_or_int = $e-&gt;<b>terminate()</b>, $undef_or_int = terminate($f), $uuid = $e-&gt;<b>uuid()</b>, $uuid = uuid($f)</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Util::Grabber - Object used to temporarily intercept all events.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>EXPORTS</dt> 
<dd>$grab = <b>grab()</b></dd> 
<dt>METHODS</dt> 
<dd>$grab = $class-&gt;<b>new()</b>, $ar = $grab-&gt;<b>flush()</b>, $ar = $grab-&gt;<b>events()</b>, $ar = $grab-&gt;<b>finish()</b>, $hub = $grab-&gt;<b>hub()</b></dd> 
<dt>ENDING BEHAVIOR</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Util::Guard - Inline copy of Scope::Guard</h3>
<dl> 
<dt>SEE ALSO</dt> 
 
<dt>ORIGINAL AUTHOR</dt> 
<dd>chocolateboy &lt;chocolate@cpan.org&gt;</dd>
</dl> <dl> 
<dt>INLINE AND MODIFICATION AUTHOR</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd>
</dl> 
<dl> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Util::HashBase - Build hash based classes.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>THIS IS A BUNDLED COPY OF HASHBASE</dt> 
 
<dt>METHODS</dt> 

</dl> <dl> 
<dt>PROVIDED BY HASH BASE</dt> 
<dd>$it = $class-&gt;new(%PAIRS), $it = $class-&gt;new(\%PAIRS), $it = $class-&gt;new(\@ORDERED_VALUES)</dd> 
<dt>HOOKS</dt> 
<dd>$self-&gt;<b>init()</b></dd>
</dl> 
<dl> 
<dt>ACCESSORS</dt> 

</dl> <dl> 
<dt>READ/WRITE</dt> 
<dd><b>foo()</b>, <b>set_foo()</b>, <b>FOO()</b></dd> 
<dt>READ ONLY</dt> 
<dd><b>set_foo()</b></dd> 
<dt>DEPRECATED SETTER</dt> 
<dd><b>set_foo()</b></dd> 
<dt>NO SETTER</dt> 
 
<dt>NO READER</dt> 
 
<dt>CONSTANT ONLY</dt> 

</dl> 
<dl> 
<dt>SUBCLASSING</dt> 
 
<dt>GETTING A LIST OF ATTRIBUTES FOR A CLASS</dt> 
<dd>@list = Test2::Util::HashBase::attr_list($class), @list = $class-&gt;<b>Test2::Util::HashBase::attr_list()</b></dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Util::Importer - Inline copy of Importer.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Util::Ref - Tools for inspecting or manipulating references.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>EXPORTS</dt> 
<dd>$type = rtype($ref), $addr_str = render_ref($ref)</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;, Kent Fredric &lt;kentnl@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Util::Sig - Signal tools used by Test2 and friends.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>EXPORTS</dt> 
<dd>($ok, $err) = try_sig_mask { ... }, SIGINT, SIGALRM, SIGHUP, SIGTERM, SIGUSR1, SIGUSR2</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;, Kent Fredric &lt;kentnl@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Util::Stash - Utilities for manipulating stashes and globs.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>EXPORTS</dt> 
<dd>$stash = get_stash($package), $sym_spec = parse_symbol($symbol), $sym_spec = parse_symbol($symbol, $package), $glob_ref = get_glob($symbol), $glob_ref = get_glob($symbol, $package), $ref = get_symbol($symbol), $ref = get_symbol($symbol, $package), $ref = purge_symbol($symbol), $ref = purge_symbol($symbol, $package), $sig = slot_to_sig($slot), $slot = sig_to_slot($sig)</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Util::Sub - Tools for inspecting and manipulating subs.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>EXPORTS</dt> 
<dd>$name = sub_name(\&amp;sub), my $hr = sub_info(\&amp;code), $info-&gt;{ref} =&gt; \&amp;code, $info-&gt;{cobj} =&gt; $cobj, $info-&gt;{name} =&gt; &quot;Some::Mod::code&quot;, $info-&gt;{file} =&gt; &quot;Some/Mod.pm&quot;, $info-&gt;{package} =&gt; &quot;Some::Mod&quot;, $info-&gt;{start_line} =&gt; 22, $info-&gt;{end_line} =&gt; 42, $info-&gt;{lines} =&gt; [22, 42], $info-&gt;{all_lines} =&gt; [23, 25, ..., 39, 41]</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;, Kent Fredric &lt;kentnl@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Util::Table - Format a header and rows into a table</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>EXPORTS</dt> 

</dl> <dl> 
<dt>@rows = table(...)</dt> 
<dd>header =&gt; [ ... ], rows =&gt; [ [...], [...], ... ], collapse =&gt; $bool, max_width =&gt; $num, sanitize =&gt; $bool, mark_tail =&gt; $bool</dd> 
<dt>my $cols = <b>term_size()</b></dt> 

</dl> 
<dl> 
<dt>NOTE ON UNICODE/WIDE CHARACTERS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Util::Table::LineBreak - Break up lines for use in tables.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Util::Times - Format timing/benchmark information.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>EXPORTS</dt> 
<dd>$str = render_bench($start, $end, $user, $system, $cuser, $csystem), $str = render_bench($start, <b>time()</b>, <b>times()</b>)</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Util::Trace - Legacy wrapper for Test2::EventFacet::Trace.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::V0 - 0Th edition of the Test2 recommended bundle.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>NAMING, USING, DEPENDING</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>RESOLVING CONFLICTS WITH MOOSE</dt> 

</dl> <dl> 
<dt>TAGS</dt> 
<dd>:DEFAULT</dd> 
<dt>RENAMING ON IMPORT</dt> 
<dd>'!ok', ok =&gt; {-as =&gt; 'my_ok'}</dd>
</dl> 
<dl> 
<dt>PRAGMAS</dt> 

</dl> <dl> 
<dt>STRICT</dt> 
 
<dt>WARNINGS</dt> 
 
<dt>UTF8</dt> 

</dl> 
<dl> 
<dt>PLUGINS</dt> 

</dl> <dl> 
<dt>SRAND</dt> 
 
<dt>UTF8</dt> 
 
<dt>EXIT SUMMARY</dt> 

</dl> 
<dl> 
<dt>ENVIRONMENT VARIABLES</dt> 
 
<dt>API FUNCTIONS</dt> 
<dd>$ctx = <b>context()</b>, $events = intercept { ... }</dd> 
<dt>TOOLS</dt> 

</dl> <dl> 
<dt>TARGET</dt> 
<dd>$CLASS, $class = <b>CLASS()</b></dd> 
<dt>DEFER</dt> 
<dd>def $func =&gt; @args;, <b>do_def()</b></dd> 
<dt>BASIC</dt> 
<dd>ok($bool, $name), ok($bool, $name, @diag), pass($name), pass($name, @diag), fail($name), fail($name, @diag), diag($message), note($message), $todo = todo($reason), todo $reason =&gt; sub { ... }, skip($reason, $count), plan($count), skip_all($reason), <b>done_testing()</b>, bail_out($reason)</dd> 
<dt>COMPARE</dt> 
<dd>is($got, $want, $name), isnt($got, $do_not_want, $name), like($got, qr/match/, $name), unlike($got, qr/mismatch/, $name), $check = match(qr/pattern/), $check = mismatch(qr/pattern/), $check = validator(sub { return $bool }), $check = hash { ... }, $check = array { ... }, $check = bag { ... }, $check = object { ... }, $check = meta { ... }, $check = number($num), $check = string($str), $check = bool($bool), $check = check_isa($class_name), $check = in_set(@things), $check = not_in_set(@things), $check = check_set(@things), $check = item($thing), $check = item($idx =&gt; $thing), $check = field($name =&gt; $val), $check = call($method =&gt; $expect), $check = call_list($method =&gt; $expect), $check = call_hash($method =&gt; $expect), $check = prop($name =&gt; $expect), $check = check($thing), $check = T(), $check = F(), $check = D(), $check = <b>DF()</b>, $check = E(), $check = <b>DNE()</b>, $check = <b>FDNE()</b>, $check = U(), $check = L(), $check = exact_ref($ref), <b>end()</b>, <b>etc()</b>, filter_items { grep { ... } @_ }, $check = event $type =&gt; .., @checks = fail_events $type =&gt; ..</dd> 
<dt>CLASSIC COMPARE</dt> 
<dd>cmp_ok($got, $op, $want, $name)</dd> 
<dt>SUBTEST</dt> 
<dd>subtest $name =&gt; sub { ... };</dd> 
<dt>CLASS</dt> 
<dd>can_ok($thing, @methods), isa_ok($thing, @classes), DOES_ok($thing, @roles)</dd> 
<dt>ENCODING</dt> 
<dd>set_encoding($encoding)</dd> 
<dt>EXPORTS</dt> 
<dd>imported_ok('function', '$scalar', ...), not_imported_ok('function', '$scalar', ...)</dd> 
<dt>REF</dt> 
<dd>ref_ok($ref, $type), ref_is($got, $want), ref_is_not($got, $do_not_want), is_refcount($ref, $count, $description), is_oneref($ref, $description), $count = refcount($ref)</dd> 
<dt>MOCK</dt> 
<dd>$control = mock .., $bool = mocked($thing)</dd> 
<dt>EXCEPTION</dt> 
<dd>$exception = dies { ... }, $bool = lives { ... }, $bool = try_ok { ... }</dd> 
<dt>WARNINGS</dt> 
<dd>$count = warns { ... }, $warning = warning { ... }, $warnings_ref = warnings { ... }, $bool = no_warnings { ... }</dd>
</dl> 
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Workflow - A test workflow is a way of structuring tests using composable units.</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>IMPORTANT CONCEPTS</dt> 

</dl> <dl> 
<dt>BUILD</dt> 
 
<dt>RUNNER</dt> 
 
<dt>TASK</dt> 

</dl> 
<dl> 
<dt>EXPORTS</dt> 
<dd>$parsed = parse_args(args =&gt; \@args), $parsed = parse_args(args =&gt; \@args, level =&gt; $L), $parsed = parse_args(args =&gt; \@args, caller =&gt; [caller($L)]), $build = init_root($pkg, %args), $build = root_build($pkg), $build = <b>current_build()</b>, $build = build($name, \%params, sub { ... })</dd> 
<dt>SEE ALSO</dt> 
<dd>Test2::Tools::Spec</dd> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Workflow::BlockBase - Base class for all workflow blocks.</h3>
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Workflow::Build - Represents a build in progress.</h3>
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Workflow::Runner - Runs the workflows.</h3>
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Workflow::Task - Encapsulation of a Task</h3>
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Workflow::Task::Action - Encapsulation of an action.</h3>
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test2::Workflow::Task::Group - Encapsulation of a group (describe).</h3>
<dl> 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test::Builder - Backend for building test libraries</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Construction</dt> 
<dd><b>new</b>, <b>create</b>, <b>subtest</b>, <b>name</b>, <b>reset</b></dd> 
<dt>Setting up tests</dt> 
<dd><b>plan</b>, <b>expected_tests</b>, <b>no_plan</b>, <b>done_testing</b>, <b>has_plan</b>, <b>skip_all</b>, <b>exported_to</b></dd> 
<dt>Running tests</dt> 
<dd><b>ok</b>, <b>is_eq</b>, <b>is_num</b>, <b>isnt_eq</b>, <b>isnt_num</b>, <b>like</b>, <b>unlike</b>, <b>cmp_ok</b></dd> 
<dt>Other Testing Methods</dt> 
<dd><b>BAIL_OUT</b>, <b>skip</b>, <b>todo_skip</b>, <b>skip_rest</b></dd> 
<dt>Test building utility methods</dt> 
<dd><b>maybe_regex</b>, <b>is_fh</b></dd>
</dl> 
<dl> 
<dt>Test style</dt> 
<dd><b>level</b>, <b>use_numbers</b>, <b>no_diag</b>, <b>no_ending</b>, <b>no_header</b></dd> 
<dt>Output</dt> 
<dd><b>diag</b>, <b>note</b>, <b>explain</b>, <b>output</b>, <b>failure_output</b>, <b>todo_output</b>, reset_outputs, carp, croak</dd> 
<dt>Test Status and Info</dt> 
<dd><b>no_log_results</b>, <b>current_test</b>, <b>is_passing</b>, <b>summary</b>, <b>details</b>, <b>todo</b>, <b>find_TODO</b>, <b>in_todo</b>, <b>todo_start</b>, &quot;todo_end&quot;, <b>caller</b></dd> 
<dt>EXIT CODES</dt> 
 
<dt>THREADS</dt> 
 
<dt>MEMORY</dt> 
 
<dt>EXAMPLES</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <dl> 
<dt>INTERNALS</dt> 
 
<dt>LEGACY</dt> 
 
<dt>EXTERNAL</dt> 

</dl> 
<dl> 
<dt>AUTHORS</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test::Builder::Formatter - Test::Builder subclass of Test2::Formatter::TAP</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test::Builder::Module - Base class for test modules</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Importing</dt> 

</dl> 
<dl> 
<dt>Builder</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Test::Builder::Tester - test testsuites that have been built with Test::Builder</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Functions</dt> 
<dd>test_out, test_err</dd>
</dl>
<p>test_fail</p>
<p>test_diag</p>
<p>test_test, title (synonym 'name', 'label'), skip_out, skip_err</p>
<p>line_num</p>
<p>color</p>
<dl> 
<dt>BUGS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>NOTES</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Test::Builder::Tester::Color - turn on colour in Test::Builder::Tester</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Test::Builder::TodoDiag - Test::Builder subclass of Test2::Event::Diag</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>AUTHORS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test::Harness - Run Perl standard test scripts with statistics</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>FUNCTIONS</dt> 

</dl> <dl> 
<dt>runtests( @test_files )</dt> 

</dl> 
<dl> 
<dt>execute_tests( tests =&gt; \@test_files, out =&gt; \*FH )</dt> 
 
<dt>EXPORT</dt> 
 
<dt>ENVIRONMENT VARIABLES THAT TAP::HARNESS::COMPATIBLE SETS</dt> 
<dd>&quot;HARNESS_ACTIVE&quot;, &quot;HARNESS_VERSION&quot;</dd> 
<dt>ENVIRONMENT VARIABLES THAT AFFECT TEST::HARNESS</dt> 
<dd>&quot;HARNESS_PERL_SWITCHES&quot;, &quot;HARNESS_TIMER&quot;, &quot;HARNESS_VERBOSE&quot;, &quot;HARNESS_OPTIONS&quot;, &quot;j&lt;n&gt;&quot;, &quot;c&quot;, &quot;a&lt;file.tgz&gt;&quot;, &quot;fPackage-With-Dashes&quot;, &quot;HARNESS_SUBCLASS&quot;, &quot;HARNESS_SUMMARY_COLOR_SUCCESS&quot;, &quot;HARNESS_SUMMARY_COLOR_FAIL&quot;</dd> 
<dt>Taint Mode</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>BUGS</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>LICENCE AND COPYRIGHT</dt> 

</dl> <h3>Test::More - yet another framework for writing test scripts</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>I love it when a plan comes together</dt> 

</dl> 
<p><b>done_testing</b></p>
<dl> 
<dt>Test names</dt> 
 
<dt>I'm ok, you're not ok.</dt> 
<dd><b>ok</b></dd>
</dl>
<p><b>is</b>, <b>isnt</b></p>
<p><b>like</b></p>
<p><b>unlike</b></p>
<p><b>cmp_ok</b></p>
<p><b>can_ok</b></p>
<p><b>isa_ok</b></p>
<p><b>new_ok</b></p>
<p><b>subtest</b></p>
<p><b>pass</b>, <b>fail</b></p>
<dl> 
<dt>Module tests</dt> 
<dd><b>require_ok</b></dd>
</dl>
<p><b>use_ok</b></p>
<dl> 
<dt>Complex data structures</dt> 
<dd><b>is_deeply</b></dd> 
<dt>Diagnostics</dt> 
<dd><b>diag</b>, <b>note</b></dd>
</dl>
<p><b>explain</b></p>
<dl> 
<dt>Conditional tests</dt> 
<dd><b>SKIP: BLOCK</b></dd>
</dl>
<p><b>TODO: BLOCK</b>, <b>todo_skip</b></p>
<p>When do I use SKIP vs. TODO?</p>
<dl> 
<dt>Test control</dt> 
<dd><b>BAIL_OUT</b></dd> 
<dt>Discouraged comparison functions</dt> 
<dd><b>eq_array</b></dd>
</dl>
<p><b>eq_hash</b></p>
<p><b>eq_set</b></p>
<dl> 
<dt>Extending and Embedding Test::More</dt> 
<dd><b>builder</b></dd> 
<dt>EXIT CODES</dt> 
 
<dt>COMPATIBILITY</dt> 
<dd>subtests, done_testing(), cmp_ok(), new_ok() note() and explain()</dd> 
<dt>CAVEATS and NOTES</dt> 
<dd>UTF-8 / &quot;Wide character in print&quot;, Overloaded objects, Threads</dd> 
<dt>HISTORY</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <dl> 
<dt>ALTERNATIVES</dt> 
 
<dt>ADDITIONAL LIBRARIES</dt> 
 
<dt>OTHER COMPONENTS</dt> 
 
<dt>BUNDLES</dt> 

</dl> 
<dl> 
<dt>ENVIRONMENT VARIABLES</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>BUGS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test::Simple - Basic utilities for writing tests.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd><b>ok</b></dd> 
<dt>EXAMPLE</dt> 
 
<dt>CAVEATS</dt> 
 
<dt>NOTES</dt> 
 
<dt>HISTORY</dt> 
 
<dt>SEE ALSO</dt> 
<dd>Test::More</dd> 
<dt>AUTHORS</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test::Tester - Ease testing test modules built with Test::Builder</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>HOW TO USE (THE EASY WAY)</dt> 
 
<dt>HOW TO USE (THE HARD WAY)</dt> 
 
<dt>TEST RESULTS</dt> 
<dd>ok, actual_ok, name, type, reason, diag, depth</dd> 
<dt>SPACES AND TABS</dt> 
 
<dt>COLOUR</dt> 
 
<dt>EXPORTED FUNCTIONS</dt> 
 
<dt>HOW IT WORKS</dt> 
 
<dt>CAVEATS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>Test::Tester::Capture - Help testing test modules built with Test::Builder</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>Test::Tester::CaptureRunner - Help testing test modules built with Test::Builder</h3>
<dl> 
<dt>DESCRIPTION</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>Test::Tutorial - A tutorial about writing really basic tests</h3>
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Nuts and bolts of testing.</dt> 
 
<dt>Where to start?</dt> 
 
<dt>Names</dt> 
 
<dt>Test the manual</dt> 
 
<dt>Sometimes the tests are wrong</dt> 
 
<dt>Testing lots of values</dt> 
 
<dt>Informative names</dt> 
 
<dt>Skipping tests</dt> 
 
<dt>Todo tests</dt> 
 
<dt>Testing with taint mode.</dt> 

</dl> 
<dl> 
<dt>FOOTNOTES</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>MAINTAINERS</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>COPYRIGHT</dt> 

</dl> <h3>Test::use::ok - Alternative to Test::More::use_ok</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>MAINTAINER</dt> 
<dd>Chad Granum &lt;exodist@cpan.org&gt;</dd> 
<dt>CC0 1.0 Universal</dt> 

</dl> <h3>Text::Abbrev - abbrev - create an abbreviation table from a list</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>EXAMPLE</dt> 

</dl> <h3>Text::Balanced - Extract delimited text sequences from strings.</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>General Behaviour in List Contexts</dt> 
<dd>[0], [1], [2]</dd> 
<dt>General Behaviour in Scalar and Void Contexts</dt> 
 
<dt>A Note About Prefixes</dt> 
 
<dt>Functions</dt> 
<dd>&quot;extract_delimited&quot;, &quot;extract_bracketed&quot;, &quot;extract_variable&quot;, [0], [1], [2], &quot;extract_tagged&quot;, &quot;reject =&gt; $listref&quot;, ignore =&gt; $listref, &quot;fail =&gt; $str&quot;, [0], [1], [2], [3], [4], [5], &quot;gen_extract_tagged&quot;, &quot;extract_quotelike&quot;, [0], [1], [2], [3], [4], [5], [6], [7], [8], [9], [10], &quot;extract_quotelike&quot;, [0], [1], [2], [3], [4], [5], [6], [7..10], &quot;extract_codeblock&quot;, &quot;extract_multiple&quot;, &quot;gen_delimited_pat&quot;, &quot;delimited_pat&quot;</dd>
</dl> 
<dl> 
<dt>DIAGNOSTICS</dt> 
<dd> <pre> C&lt;Did not find a suitable bracket: &quot;%s&quot;&gt;,  C&lt;Did not find prefix: /%s/&gt;, 
C&lt;Did not find opening bracket after prefix: &quot;%s&quot;&gt;,  C&lt;No quotelike
operator found after prefix: &quot;%s&quot;&gt;,  C&lt;Unmatched closing bracket: &quot;%c&quot;&gt;, 
C&lt;Unmatched opening bracket(s): &quot;%s&quot;&gt;, C&lt;Unmatched embedded quote (%s)&gt;,
C&lt;Did not find closing delimiter to match '%s'&gt;,  C&lt;Mismatched closing
bracket: expected &quot;%c&quot; but found &quot;%s&quot;&gt;,  C&lt;No block delimiter found after
quotelike &quot;%s&quot;&gt;, C&lt;Did not find leading dereferencer&gt;, C&lt;Bad identifier
after dereferencer&gt;, C&lt;Did not find expected opening bracket at %s&gt;,
C&lt;Improperly nested codeblock at %s&gt;,  C&lt;Missing second block for quotelike
&quot;%s&quot;&gt;, C&lt;No match found for opening bracket&gt;, C&lt;Did not find opening tag:
/%s/&gt;, C&lt;Unable to construct closing tag to match: /%s/&gt;, C&lt;Found invalid
nested tag: %s&gt;, C&lt;Found unbalanced nested tag: %s&gt;, C&lt;Did not find closing
tag&gt;
    </pre> </dd> 
<dt>EXPORTS</dt> 
<dd>Default Exports, Optional Exports, Export Tags, &quot;:ALL&quot;</dd> 
<dt>KNOWN BUGS</dt> 
 
<dt>FEEDBACK</dt> 
 
<dt>AVAILABILITY</dt> 
 
<dt>INSTALLATION</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT</dt> 
 
<dt>LICENCE</dt> 
 
<dt>VERSION</dt> 
 
<dt>DATE</dt> 
 
<dt>HISTORY</dt> 

</dl> <h3>Text::ParseWords - parse text into an array of tokens or array of arrays</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>true, false, &quot;delimiters&quot;</dd> 
<dt>EXAMPLES</dt> 
<dd>0, 1, 2, 3, 4, 5</dd> 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>Text::Tabs - expand and unexpand tabs like unix <b><a href="/docs/linux/man/1-expand/">expand</a></b>(1) and <b><a href="/docs/linux/man/1-unexpand/">unexpand</a></b>(1)</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>EXPORTS</dt> 
<dd>expand, unexpand, $tabstop</dd> 
<dt>EXAMPLE</dt> 
 
<dt>BUGS</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>Text::Wrap - line wrapping to form simple paragraphs</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>OVERRIDES</dt> 
 
<dt>EXAMPLES</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>Thread - Manipulate threads in Perl (for old code only)</h3>
<dl> 
<dt>DEPRECATED</dt> 
 
<dt>HISTORY</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>FUNCTIONS</dt> 
<dd>$thread = Thread-&gt;new(\&amp;start_sub), $thread = Thread-&gt;new(\&amp;start_sub, LIST), lock VARIABLE, async BLOCK;, Thread-&gt;self, Thread-&gt;list, cond_wait VARIABLE, cond_signal VARIABLE, cond_broadcast VARIABLE, yield</dd> 
<dt>METHODS</dt> 
<dd>join, detach, equal, tid, done</dd> 
<dt>DEFUNCT</dt> 
<dd>lock(\&amp;sub), eval, flags</dd> 
<dt>SEE ALSO</dt> 

</dl> <h3>Thread::Queue - Thread-safe queues</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>Ordinary scalars, Array refs, Hash refs, Scalar refs, Objects based on the above</dd> 
<dt>QUEUE CREATION</dt> 
<dd>-&gt;<b>new()</b>, -&gt;new(LIST)</dd> 
<dt>BASIC METHODS</dt> 
<dd>-&gt;enqueue(LIST), -&gt;<b>dequeue()</b>, -&gt;dequeue(COUNT), -&gt;<b>dequeue_nb()</b>, -&gt;dequeue_nb(COUNT), -&gt;dequeue_timed(TIMEOUT), -&gt;dequeue_timed(TIMEOUT, COUNT), -&gt;<b>pending()</b>, -&gt;limit, -&gt;<b>end()</b></dd> 
<dt>ADVANCED METHODS</dt> 
<dd>-&gt;<b>peek()</b>, -&gt;peek(INDEX), -&gt;insert(INDEX, LIST), -&gt;<b>extract()</b>, -&gt;extract(INDEX), -&gt;extract(INDEX, COUNT)</dd> 
<dt>NOTES</dt> 
 
<dt>LIMITATIONS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>MAINTAINER</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>Thread::Semaphore - Thread-safe semaphores</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
<dd>-&gt;<b>new()</b>, -&gt;new(NUMBER), -&gt;<b>down()</b>, -&gt;down(NUMBER), -&gt;<b>down_nb()</b>, -&gt;down_nb(NUMBER), -&gt;<b>down_force()</b>, -&gt;down_force(NUMBER), -&gt;down_timed(TIMEOUT), -&gt;down_timed(TIMEOUT, NUMBER), -&gt;<b>up()</b>, -&gt;up(NUMBER)</dd> 
<dt>NOTES</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>MAINTAINER</dt> 
 
<dt>LICENSE</dt> 

</dl> <h3>Tie::Array - base class for tied arrays</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>TIEARRAY classname, LIST, STORE this, index, value, FETCH this, index, FETCHSIZE this, STORESIZE this, count, EXTEND this, count, EXISTS this, key, DELETE this, key, CLEAR this, DESTROY this, PUSH this, LIST, POP this, SHIFT this, UNSHIFT this, LIST, SPLICE this, offset, length, LIST</dd> 
<dt>CAVEATS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Tie::File - Access the lines of a disk file via a Perl array</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>&quot;unicode&quot;</dt> 
 
<dt>&quot;recsep&quot;</dt> 
 
<dt>&quot;autochomp&quot;</dt> 
 
<dt>&quot;mode&quot;</dt> 
 
<dt>&quot;memory&quot;</dt> 
 
<dt>&quot;dw_size&quot;</dt> 
 
<dt>Option Format</dt> 

</dl> 
<dl> 
<dt>Public Methods</dt> 

</dl> <dl> 
<dt>&quot;flock&quot;</dt> 
 
<dt>&quot;autochomp&quot;</dt> 
 
<dt>&quot;defer&quot;, &quot;flush&quot;, &quot;discard&quot;, and &quot;autodefer&quot;</dt> 
 
<dt>&quot;offset&quot;</dt> 

</dl> 
<dl> 
<dt>Tying to an already-opened filehandle</dt> 
 
<dt>Deferred Writing</dt> 

</dl> <dl> 
<dt>Autodeferring</dt> 

</dl> 
<dl> 
<dt>CONCURRENT ACCESS TO FILES</dt> 
 
<dt>CAVEATS</dt> 
 
<dt>SUBCLASSING</dt> 
 
<dt>WHAT ABOUT &quot;DB_File&quot;?</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 
 
<dt>WARRANTY</dt> 
 
<dt>THANKS</dt> 
 
<dt>TODO</dt> 

</dl> <h3>Tie::Handle - base class definitions for tied handles</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>TIEHANDLE classname, LIST, WRITE this, scalar, length, offset, PRINT this, LIST, PRINTF this, format, LIST, READ this, scalar, length, offset, READLINE this, GETC this, CLOSE this, OPEN this, filename, BINMODE this, EOF this, TELL this, SEEK this, offset, whence, DESTROY this</dd> 
<dt>MORE INFORMATION</dt> 
 
<dt>COMPATIBILITY</dt> 

</dl> <h3>Tie::Hash, Tie::StdHash, Tie::ExtraHash - base class definitions for tied hashes</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>TIEHASH classname, LIST, STORE this, key, value, FETCH this, key, FIRSTKEY this, NEXTKEY this, lastkey, EXISTS this, key, DELETE this, key, CLEAR this, SCALAR this</dd> 
<dt>Inheriting from <b>Tie::StdHash</b></dt> 
 
<dt>Inheriting from <b>Tie::ExtraHash</b></dt> 
 
<dt>&quot;SCALAR&quot;, &quot;UNTIE&quot; and &quot;DESTROY&quot;</dt> 
 
<dt>MORE INFORMATION</dt> 

</dl> <h3>Tie::Hash::NamedCapture - Named regexp capture buffers</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 

</dl> <h3>Tie::Memoize - add data to hash when needed</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>Inheriting from <b>Tie::Memoize</b></dt> 
 
<dt>EXAMPLE</dt> 
 
<dt>BUGS</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Tie::RefHash - Use references as hash keys</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>EXAMPLE</dt> 
 
<dt>THREAD SUPPORT</dt> 
 
<dt>STORABLE SUPPORT</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>SUPPORT</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>CONTRIBUTORS</dt> 
 
<dt>COPYRIGHT AND LICENCE</dt> 

</dl> <h3>Tie::Scalar, Tie::StdScalar - base class definitions for tied scalars</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>TIESCALAR classname, LIST, FETCH this, STORE this, value, DESTROY this</dd>
</dl> <dl> 
<dt>Tie::Scalar vs Tie::StdScalar</dt> 

</dl> 
<dl> 
<dt>MORE INFORMATION</dt> 

</dl> <h3>Tie::StdHandle - base class definitions for tied handles</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <h3>Tie::SubstrHash - Fixed-table-size, fixed-key-length hashing</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CAVEATS</dt> 

</dl> <h3>Time::HiRes - High resolution alarm, sleep, gettimeofday, interval timers</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>gettimeofday (), usleep ( $useconds ), nanosleep ( $nanoseconds ), ualarm ( $useconds [, $interval_useconds ] ), tv_interval, time (), sleep ( $floating_seconds ), alarm ( $floating_seconds [, $interval_floating_seconds ] ), setitimer ( $which, $floating_seconds [, $interval_floating_seconds ] ), getitimer ( $which ), clock_gettime ( $which ), clock_getres ( $which ), clock_nanosleep ( $which, $nanoseconds, $flags = 0), <b>clock()</b>, stat, stat FH, stat EXPR, lstat, lstat FH, lstat EXPR, utime LIST</dd> 
<dt>EXAMPLES</dt> 
 
<dt>C API</dt> 
 
<dt>DIAGNOSTICS</dt> 

</dl> <dl> 
<dt>useconds or interval more than ...</dt> 
 
<dt>negative time not invented yet</dt> 
 
<dt>internal error: useconds &lt; 0 (unsigned ... signed ...)</dt> 
 
<dt>useconds or uinterval equal to or more than 1000000</dt> 
 
<dt>unimplemented in this platform</dt> 

</dl> 
<dl> 
<dt>CAVEATS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>Time::Local - Efficiently compute time from local and GMT time</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>FUNCTIONS</dt> 

</dl> <dl> 
<dt>timelocal_posix() and timegm_posix()</dt> 
 
<dt>timelocal_modern() and timegm_modern()</dt> 
 
<dt>timelocal() and timegm()</dt> 
 
<dt>timelocal_nocheck() and timegm_nocheck()</dt> 
 
<dt>Year Value Interpretation</dt> 
 
<dt>Limits of time_t</dt> 
 
<dt>Ambiguous Local Times (DST)</dt> 
 
<dt>Non-Existent Local Times (DST)</dt> 
 
<dt>Negative Epoch Values</dt> 

</dl> 
<dl> 
<dt>IMPLEMENTATION</dt> 
 
<dt>AUTHORS EMERITUS</dt> 
 
<dt>BUGS</dt> 
 
<dt>SOURCE</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>CONTRIBUTORS</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 

</dl> <h3>Time::Piece - Object Oriented time objects</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>USAGE</dt> 

</dl> <dl> 
<dt>Local Locales</dt> 
 
<dt>Date Calculations</dt> 
 
<dt>Truncation</dt> 
 
<dt>Date Comparisons</dt> 
 
<dt>Date Parsing</dt> 
 
<dt>YYYY-MM-DDThh:mm:ss</dt> 
 
<dt>Week Number</dt> 
 
<dt>Global Overriding</dt> 

</dl> 
<dl> 
<dt>CAVEATS</dt> 

</dl> <dl> 
<dt>Setting $ENV{TZ} in Threads on Win32</dt> 
 
<dt>Use of epoch seconds</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>BUGS</dt> 

</dl> <h3>Time::Seconds - a simple API to convert seconds to other date values</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>METHODS</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>COPYRIGHT AND LICENSE</dt> 
 
<dt>Bugs</dt> 

</dl> <h3>Time::gmtime - by-name interface to Perl's built-in <b>gmtime()</b> function</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>NOTE</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Time::localtime - by-name interface to Perl's built-in <b>localtime()</b> function</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>NOTE</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>Time::tm - internal object used by Time::gmtime and Time::localtime</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>UNIVERSAL - base class for ALL classes (blessed references)</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
<dd>&quot;$obj-&gt;isa( TYPE )&quot;, &quot;CLASS-&gt;isa( TYPE )&quot;, &quot;eval { VAL-&gt;isa( TYPE ) }&quot;, &quot;TYPE&quot;, $obj, &quot;CLASS&quot;, &quot;VAL&quot;, &quot;$obj-&gt;DOES( ROLE )&quot;, &quot;CLASS-&gt;DOES( ROLE )&quot;, &quot;$obj-&gt;can( METHOD )&quot;, &quot;CLASS-&gt;can( METHOD )&quot;, &quot;eval { VAL-&gt;can( METHOD ) }&quot;, &quot;VERSION ( [ REQUIRE ] )&quot;</dd> 
<dt>WARNINGS</dt> 
 
<dt>EXPORTS</dt> 

</dl> <h3>Unicode::Collate - Unicode Collation Algorithm</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Constructor and Tailoring</dt> 
<dd>UCA_Version, alternate, backwards, entry, hangul_terminator, highestFFFF, identical, ignoreChar, ignoreName, ignore_level2, katakana_before_hiragana, level, long_contraction, minimalFFFE, normalization, overrideCJK, overrideHangul, overrideOut, preprocess, rearrange, rewrite, suppress, table, undefChar, undefName, upper_before_lower, variable</dd> 
<dt>Methods for Collation</dt> 
<dd>&quot;@sorted = $Collator-&gt;sort(@not_sorted)&quot;, &quot;$result = $Collator-&gt;cmp($a, $b)&quot;, &quot;$result = $Collator-&gt;eq($a, $b)&quot;, &quot;$result = $Collator-&gt;ne($a, $b)&quot;, &quot;$result = $Collator-&gt;lt($a, $b)&quot;, &quot;$result = $Collator-&gt;le($a, $b)&quot;, &quot;$result = $Collator-&gt;gt($a, $b)&quot;, &quot;$result = $Collator-&gt;ge($a, $b)&quot;, &quot;$sortKey = $Collator-&gt;getSortKey($string)&quot;, &quot;$sortKeyForm = $Collator-&gt;viewSortKey($string)&quot;</dd> 
<dt>Methods for Searching</dt> 
<dd>&quot;$position = $Collator-&gt;index($string, $substring[, $position])&quot;, &quot;($position, $length) = $Collator-&gt;index($string, $substring[, $position])&quot;, &quot;$match_ref = $Collator-&gt;match($string, $substring)&quot;, &quot;($match) = $Collator-&gt;match($string, $substring)&quot;, &quot;@match = $Collator-&gt;gmatch($string, $substring)&quot;, &quot;$count = $Collator-&gt;subst($string, $substring, $replacement)&quot;, &quot;$count = $Collator-&gt;gsubst($string, $substring, $replacement)&quot;</dd> 
<dt>Other Methods</dt> 
<dd>&quot;%old_tailoring = $Collator-&gt;change(%new_tailoring)&quot;, &quot;$modified_collator = $Collator-&gt;change(%new_tailoring)&quot;, &quot;$version = $Collator-&gt;version()&quot;, UCA_Version(), Base_Unicode_Version()</dd>
</dl> 
<dl> 
<dt>EXPORT</dt> 
 
<dt>INSTALL</dt> 
 
<dt>CAVEATS</dt> 
<dd>Normalization, Conformance Test</dd> 
<dt>AUTHOR, COPYRIGHT AND LICENSE</dt> 
 
<dt>SEE ALSO</dt> 
<dd>Unicode Collation Algorithm - UTS #10, The Default Unicode Collation Element Table (DUCET), The conformance test for the UCA, Hangul Syllable Type, Unicode Normalization Forms - UAX #15, Unicode Locale Data Markup Language (LDML) - UTS #35</dd>
</dl> <h3>Unicode::Collate::CJK::Big5 - weighting CJK Unified Ideographs for Unicode::Collate</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
<dd>CLDR - Unicode Common Locale Data Repository, Unicode Locale Data Markup Language (LDML) - UTS #35, Unicode::Collate, Unicode::Collate::Locale</dd>
</dl> <h3>Unicode::Collate::CJK::GB2312 - weighting CJK Unified Ideographs for Unicode::Collate</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CAVEAT</dt> 
 
<dt>SEE ALSO</dt> 
<dd>CLDR - Unicode Common Locale Data Repository, Unicode Locale Data Markup Language (LDML) - UTS #35, Unicode::Collate, Unicode::Collate::Locale</dd>
</dl> <h3>Unicode::Collate::CJK::JISX0208 - weighting JIS KANJI for Unicode::Collate</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
<dd>Unicode::Collate, Unicode::Collate::Locale</dd>
</dl> <h3>Unicode::Collate::CJK::Korean - weighting CJK Unified Ideographs for Unicode::Collate</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>SEE ALSO</dt> 
<dd>CLDR - Unicode Common Locale Data Repository, Unicode Locale Data Markup Language (LDML) - UTS #35, Unicode::Collate, Unicode::Collate::Locale</dd>
</dl> <h3>Unicode::Collate::CJK::Pinyin - weighting CJK Unified Ideographs for Unicode::Collate</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CAVEAT</dt> 
 
<dt>SEE ALSO</dt> 
<dd>CLDR - Unicode Common Locale Data Repository, Unicode Locale Data Markup Language (LDML) - UTS #35, Unicode::Collate, Unicode::Collate::Locale</dd>
</dl> <h3>Unicode::Collate::CJK::Stroke - weighting CJK Unified Ideographs for Unicode::Collate</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CAVEAT</dt> 
 
<dt>SEE ALSO</dt> 
<dd>CLDR - Unicode Common Locale Data Repository, Unicode Locale Data Markup Language (LDML) - UTS #35, Unicode::Collate, Unicode::Collate::Locale</dd>
</dl> <h3>Unicode::Collate::CJK::Zhuyin - weighting CJK Unified Ideographs for Unicode::Collate</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>CAVEAT</dt> 
 
<dt>SEE ALSO</dt> 
<dd>CLDR - Unicode Common Locale Data Repository, Unicode Locale Data Markup Language (LDML) - UTS #35, Unicode::Collate, Unicode::Collate::Locale</dd>
</dl> <h3>Unicode::Collate::Locale - Linguistic tailoring for DUCET via Unicode::Collate</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Constructor</dt> 
 
<dt>Methods</dt> 
<dd>&quot;$Collator-&gt;getlocale&quot;, &quot;$Collator-&gt;locale_version&quot;</dd> 
<dt>A list of tailorable locales</dt> 
 
<dt>A list of variant codes and their aliases</dt> 

</dl> 
<dl> 
<dt>INSTALL</dt> 
 
<dt>CAVEAT</dt> 
<dd>Tailoring is not maximum, Collation reordering is not supported</dd>
</dl> <dl> 
<dt>Reference</dt> 

</dl> 
<dl> 
<dt>AUTHOR</dt> 
 
<dt>SEE ALSO</dt> 
<dd>Unicode Collation Algorithm - UTS #10, The Default Unicode Collation Element Table (DUCET), Unicode Locale Data Markup Language (LDML) - UTS #35, CLDR - Unicode Common Locale Data Repository, Unicode::Collate, Unicode::Normalize</dd>
</dl> <h3>Unicode::Normalize - Unicode Normalization Forms</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Normalization Forms</dt> 
<dd>&quot;$NFD_string = NFD($string)&quot;, &quot;$NFC_string = NFC($string)&quot;, &quot;$NFKD_string = NFKD($string)&quot;, &quot;$NFKC_string = NFKC($string)&quot;, &quot;$FCD_string = FCD($string)&quot;, &quot;$FCC_string = FCC($string)&quot;, &quot;$normalized_string = normalize($form_name, $string)&quot;</dd> 
<dt>Decomposition and Composition</dt> 
<dd>&quot;$decomposed_string = decompose($string [, $useCompatMapping])&quot;, &quot;$reordered_string = reorder($string)&quot;, $composed_string = compose($string), ($processed, $unprocessed) = splitOnLastStarter($normalized), &quot;$processed = normalize_partial($form, $unprocessed)&quot;, &quot;$processed = NFD_partial($unprocessed)&quot;, $processed = NFC_partial($unprocessed), &quot;$processed = NFKD_partial($unprocessed)&quot;, &quot;$processed = NFKC_partial($unprocessed)&quot;</dd> 
<dt>Quick Check</dt> 
<dd>&quot;$result = checkNFD($string)&quot;, &quot;$result = checkNFC($string)&quot;, $result = checkNFKD($string), &quot;$result = checkNFKC($string)&quot;, $result = checkFCD($string), &quot;$result = checkFCC($string)&quot;, &quot;$result = check($form_name, $string)&quot;</dd> 
<dt>Character Data</dt> 
<dd>&quot;$canonical_decomposition = getCanon($code_point)&quot;, &quot;$compatibility_decomposition = getCompat($code_point)&quot;, &quot;$code_point_composite = getComposite($code_point_here, $code_point_next)&quot;, &quot;$combining_class = getCombinClass($code_point)&quot;, &quot;$may_be_composed_with_prev_char = isComp2nd($code_point)&quot;, &quot;$is_exclusion = isExclusion($code_point)&quot;, $is_singleton = isSingleton($code_point), $is_non_starter_decomposition = isNonStDecomp($code_point), $is_Full_Composition_Exclusion = isComp_Ex($code_point), &quot;$NFD_is_NO = isNFD_NO($code_point)&quot;, &quot;$NFC_is_NO = isNFC_NO($code_point)&quot;, $NFC_is_MAYBE = isNFC_MAYBE($code_point), &quot;$NFKD_is_NO = isNFKD_NO($code_point)&quot;, &quot;$NFKC_is_NO = isNFKC_NO($code_point)&quot;, $NFKC_is_MAYBE = isNFKC_MAYBE($code_point)</dd>
</dl> 
<dl> 
<dt>EXPORT</dt> 
 
<dt>CAVEATS</dt> 
<dd>Perl's version vs. Unicode version, Correction of decomposition mapping, Revised definition of canonical composition</dd> 
<dt>AUTHOR</dt> 
 
<dt>LICENSE</dt> 
 
<dt>SEE ALSO</dt> 
<dd>&lt;http://www.unicode.org/reports/tr15/&gt;, &lt;http://www.unicode.org/Public/UNIDATA/CompositionExclusions.txt&gt;, &lt;http://www.unicode.org/Public/UNIDATA/DerivedNormalizationProps.txt&gt;, &lt;http://www.unicode.org/Public/UNIDATA/NormalizationCorrections.txt&gt;, &lt;http://www.unicode.org/review/pr-29.html&gt;, &lt;http://www.unicode.org/notes/tn5/&gt;</dd>
</dl> <h3>Unicode::UCD - Unicode character database</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>code point argument</dt> 

</dl> 
<dl> 
<dt><b>charinfo()</b></dt> 
<dd><b>code</b>, <b>name</b>, <b>category</b>, <b>combining</b>, <b>bidi</b>, <b>decomposition</b>, <b>decimal</b>, <b>digit</b>, <b>numeric</b>, <b>mirrored</b>, <b>unicode10</b>, <b>comment</b>, <b>upper</b>, <b>lower</b>, <b>title</b>, <b>block</b>, <b>script</b></dd> 
<dt><b>charprop()</b></dt> 
<dd>Block, Decomposition_Mapping, Name_Alias, Numeric_Value, Script_Extensions</dd> 
<dt><b>charprops_all()</b></dt> 
 
<dt><b>charblock()</b></dt> 
 
<dt><b>charscript()</b></dt> 
 
<dt><b>charblocks()</b></dt> 
 
<dt><b>charscripts()</b></dt> 
 
<dt><b>charinrange()</b></dt> 
 
<dt><b>general_categories()</b></dt> 
 
<dt><b>bidi_types()</b></dt> 
 
<dt><b>compexcl()</b></dt> 
 
<dt><b>casefold()</b></dt> 
<dd><b>code</b>, <b>full</b>, <b>simple</b>, <b>mapping</b>, <b>status</b>, <b>*</b> If you use this &quot;I&quot; mapping, <b>*</b> If you exclude this &quot;I&quot; mapping, <b>turkic</b></dd> 
<dt><b>all_casefolds()</b></dt> 
 
<dt><b>casespec()</b></dt> 
<dd><b>code</b>, <b>lower</b>, <b>title</b>, <b>upper</b>, <b>condition</b></dd> 
<dt><b>namedseq()</b></dt> 
 
<dt><b>num()</b></dt> 
 
<dt><b>prop_aliases()</b></dt> 
 
<dt><b>prop_values()</b></dt> 
 
<dt><b>prop_value_aliases()</b></dt> 
 
<dt><b>prop_invlist()</b></dt> 
 
<dt><b>prop_invmap()</b></dt> 
<dd><b>&quot;s&quot;</b><b></b>, <b></b><b>&quot;sl&quot;</b><b></b>, &quot;correction&quot;, &quot;control&quot;, &quot;alternate&quot;, &quot;figment&quot;, &quot;abbreviation&quot;, <b></b><b>&quot;a&quot;</b><b></b>, <b></b><b>&quot;al&quot;</b><b></b>, <b></b><b>&quot;ae&quot;</b><b></b>, <b></b><b>&quot;ale&quot;</b><b></b>, <b></b><b>&quot;ar&quot;</b><b></b>, <b></b><b>&quot;n&quot;</b><b></b>, <b></b><b>&quot;ad&quot;</b><b></b></dd> 
<dt><b>search_invlist()</b></dt> 
 
<dt>Unicode::UCD::UnicodeVersion</dt> 
 
<dt><b>Blocks versus Scripts</b></dt> 
 
<dt><b>Matching Scripts and Blocks</b></dt> 
 
<dt>Old-style versus new-style block names</dt> 
 
<dt>Use with older Unicode versions</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>User::grent - by-name interface to Perl's built-in getgr*() functions</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 
 
<dt>NOTE</dt> 
 
<dt>AUTHOR</dt> 

</dl> <h3>User::pwent - by-name interface to Perl's built-in getpw*() functions</h3>
<dl> 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>System Specifics</dt> 

</dl> 
<dl> 
<dt>NOTE</dt> 
 
<dt>AUTHOR</dt> 
 
<dt>HISTORY</dt> 
<dd>March 18th, 2000</dd>
</dl> <h3>XSLoader - Dynamically load C libraries into Perl code</h3>
<dl> 
<dt>VERSION</dt> 
 
<dt>SYNOPSIS</dt> 
 
<dt>DESCRIPTION</dt> 

</dl> <dl> 
<dt>Migration from &quot;DynaLoader&quot;</dt> 
 
<dt>Backward compatible boilerplate</dt> 

</dl> 
<dl> 
<dt>Order of initialization: early <b>load()</b></dt> 

</dl> <dl> 
<dt>The most hairy case</dt> 

</dl> 
<dl> 
<dt>DIAGNOSTICS</dt> 
<dd>&quot;Can't find '%s' symbol in %s&quot;, &quot;Can't load '%s' for module %s: %s&quot;, &quot;Undefined symbols present after loading %s: %s&quot;</dd> 
<dt>LIMITATIONS</dt> 
 
<dt>KNOWN BUGS</dt> 
 
<dt>BUGS</dt> 
 
<dt>SEE ALSO</dt> 
 
<dt>AUTHORS</dt> 
 
<dt>COPYRIGHT &amp; LICENSE</dt> 

</dl> <h2>AUXILIARY DOCUMENTATION</h2>
<p>Here should be listed all the extra programs' documentation, but they don't all have manual pages yet:</p>
<dl> 
<dt>h2ph</dt> 
 
<dt>h2xs</dt> 
 
<dt>perlbug</dt> 
 
<dt>pl2pm</dt> 
 
<dt>pod2html</dt> 
 
<dt>pod2man</dt> 
 
<dt>splain</dt> 
 
<dt>xsubpp</dt> 

</dl> <h2>AUTHOR</h2>
<p>Larry Wall &lt;<i>larry@wall.org</i>&gt;, with the help of oodles of other folks.</p>
