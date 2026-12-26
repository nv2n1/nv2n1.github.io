---

title: "perlmod(1)"
name: "perlmod"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlmod/"
description: "perlmod – Perl modules (packages and symbol tables)"
---

<p>perlmod – Perl modules (packages and symbol tables)</p> <h2>DESCRIPTION</h2> <h3>Is this the document you were after?</h3>
<p>There are other documents which might contain the information that you're looking for:</p>
<dl> 
<dt>This doc</dt> 
<dd>Perl's packages, namespaces, and some info on classes.</dd> 
<dt>perlnewmod</dt> 
<dd>Tutorial on making a new module.</dd> 
<dt>perlmodstyle</dt> 
<dd>Best practices for making a new module.</dd>
</dl> <h3>Packages</h3>
<p>Unlike Perl 4, in which all the variables were dynamic and shared one global name space, causing maintainability problems, Perl 5 provides two mechanisms for protecting code from having its variables stomped on by other code: lexically scoped variables created with &quot;my&quot; or &quot;state&quot; and namespaced global variables, which are exposed via the &quot;vars&quot; pragma, or the &quot;our&quot; keyword. Any global variable is considered to be part of a namespace and can be accessed via a &quot;fully qualified form&quot;. Conversely, any lexically scoped variable is considered to be part of that lexical-scope, and does not have a &quot;fully qualified form&quot;.</p>
<p>In perl namespaces are called &quot;packages&quot; and the &quot;package&quot; declaration tells the compiler which namespace to prefix to &quot;our&quot; variables and unqualified dynamic names. This both protects against accidental stomping and provides an interface for deliberately clobbering global dynamic variables declared and used in other scopes or packages, when that is what you want to do.</p>
<p>The scope of the &quot;package&quot; declaration is from the declaration itself through the end of the enclosing block, &quot;eval&quot;, or file, whichever comes first (the same scope as the <b>my()</b>, <b>our()</b>, <b>state()</b>, and <b>local()</b> operators, and also the effect of the experimental &quot;reference aliasing,&quot; which may change), or until the next &quot;package&quot; declaration. Unqualified dynamic identifiers will be in this namespace, except for those few identifiers that, if unqualified, default to the main package instead of the current one as described below. A &quot;package&quot; statement affects only dynamic global symbols, including subroutine names, and variables you've used <b>local()</b> on, but <i>not</i> lexical variables created with <b>my()</b>, <b>our()</b> or <b>state()</b>.</p>
<p>Typically, a &quot;package&quot; statement is the first declaration in a file included in a program by one of the &quot;do&quot;, &quot;require&quot;, or &quot;use&quot; operators. You can switch into a package in more than one place: &quot;package&quot; has no effect beyond specifying which symbol table the compiler will use for dynamic symbols for the rest of that block or until the next &quot;package&quot; statement. You can refer to variables and filehandles in other packages by prefixing the identifier with the package name and a double colon: $Package::Variable. If the package name is null, the &quot;main&quot; package is assumed. That is, $::sail is equivalent to $main::sail.</p>
<p>The old package delimiter was a single quote, but double colon is now the preferred delimiter, in part because it's more readable to humans, and in part because it's more readable to <b>emacs</b> macros. It also makes C++ programmers feel like they know what's going on--as opposed to using the single quote as separator, which was there to make Ada programmers feel like they knew what was going on. Because the old-fashioned syntax is still supported for backwards compatibility, if you try to use a string like &quot;This is $owner's house&quot;, you'll be accessing $owner::s; that is, the $s variable in package &quot;owner&quot;, which is probably not what you meant. Use braces to disambiguate, as in &quot;This is ${owner}'s house&quot;.</p>
<p>Use of &quot;'&quot; as a package delimiter can be disabled with:</p>

<pre>  no feature 'apostrophe_as_package_separator';
</pre>
<p>and is also disabled by &quot;use v5.42;&quot; or later.</p>
<p>Packages may themselves contain package separators, as in $OUTER::INNER::var. This implies nothing about the order of name lookups, however. There are no relative packages: all symbols are either local to the current package, or must be fully qualified from the outer package name down. For instance, there is nowhere within package &quot;OUTER&quot; that $INNER::var refers to $OUTER::INNER::var. &quot;INNER&quot; refers to a totally separate global package. The custom of treating package names as a hierarchy is very strong, but the language in no way enforces it.</p>
<p>Only identifiers starting with letters (or underscore) are stored in a package's symbol table. All other symbols are kept in package &quot;main&quot;, including all punctuation variables, like $_. In addition, when unqualified, the identifiers STDIN, STDOUT, STDERR, ARGV, ARGVOUT, ENV, INC, and SIG are forced to be in package &quot;main&quot;, even when used for other purposes than their built-in ones. If you have a package called &quot;m&quot;, &quot;s&quot;, or &quot;y&quot;, then you can't use the qualified form of an identifier because it would be instead interpreted as a pattern match, a substitution, or a transliteration.</p>
<p>Variables beginning with underscore used to be forced into package main, but we decided it was more useful for package writers to be able to use leading underscore to indicate private variables and method names. However, variables and functions named with a single &quot;_&quot;, such as $_ and &quot;sub _&quot;, are still forced into the package &quot;main&quot;. See also &quot;The Syntax of Variable Names&quot; in perlvar.</p>
<p>&quot;eval&quot;ed strings are compiled in the package in which the <b>eval()</b> was compiled. (Assignments to &quot;$SIG{}&quot;, however, assume the signal handler specified is in the &quot;main&quot; package. Qualify the signal handler name if you wish to have a signal handler in a package.) For an example, examine <i>perldb.pl</i> in the Perl library. It initially switches to the &quot;DB&quot; package so that the debugger doesn't interfere with variables in the program you are trying to debug. At various points, however, it temporarily switches back to the &quot;main&quot; package to evaluate various expressions in the context of the &quot;main&quot; package (or wherever you came from). See perldebug.</p>
<p>The special symbol &quot;__PACKAGE__&quot; contains the current package, but cannot (easily) be used to construct variable names. After my($foo) has hidden package variable $foo, it can still be accessed, without knowing what package you are in, as &quot;${__PACKAGE__.'::foo'}&quot;.</p>
<p>See perlsub for other scoping issues related to <b>my()</b> and <b>local()</b>, and perlref regarding closures.</p> <h3>Symbol Tables</h3>
<p>The symbol table for a package happens to be stored in the hash of that name with two colons appended. The main symbol table's name is thus %main::, or %:: for short. Likewise the symbol table for the nested package mentioned earlier is named %OUTER::INNER::.</p>
<p>The value in each entry of the hash is what you are referring to when you use the *name typeglob notation.</p>

<pre>    local *main::foo    = *main::bar;
</pre>
<p>You can use this to print out all the variables in a package, for instance. The standard but antiquated <i>dumpvar.pl</i> library and the CPAN module Devel::Symdump make use of this.</p>
<p>The results of creating new symbol table entries directly or modifying any entries that are not already typeglobs are undefined and subject to change between releases of perl.</p>
<p>Assignment to a typeglob performs an aliasing operation, i.e.,</p>

<pre>    *dick = *richard;
</pre>
<p>causes variables, subroutines, formats, and file and directory handles accessible via the identifier &quot;richard&quot; also to be accessible via the identifier &quot;dick&quot;. If you want to alias only a particular variable or subroutine, assign a reference instead:</p>

<pre>    *dick = \$richard;
</pre>
<p>Which makes $richard and $dick the same variable, but leaves @richard and @dick as separate arrays. Tricky, eh?</p>
<p>There is one subtle difference between the following statements:</p>

<pre>    *foo = *bar;
    *foo = \$bar;
</pre>
<p>&quot;*foo = *bar&quot; makes the typeglobs themselves synonymous while &quot;*foo = \$bar&quot; makes the SCALAR portions of two distinct typeglobs refer to the same scalar value. This means that the following code:</p>

<pre>    $bar = 1;
    *foo = \$bar;       # Make $foo an alias for $bar
    {
        local $bar = 2; # Restrict changes to block
        print $foo;     # Prints '1'!
    }
</pre>
<p>would print '1', because $foo holds a reference to the <i>original</i> $bar. The one that was stuffed away by local() and which will be restored when the block ends. Because variables are accessed through the typeglob, you can use &quot;*foo = *bar&quot; to create an alias which can be localized. (But be aware that this means you can't have a separate @foo and @bar, etc.)</p>
<p>What makes all of this important is that the Exporter module uses glob aliasing as the import/export mechanism. Whether or not you can properly localize a variable that has been exported from a module depends on how it was exported:</p>

<pre>    @EXPORT = qw($FOO); # Usual form, can't be localized
    @EXPORT = qw(*FOO); # Can be localized
</pre>
<p>You can work around the first case by using the fully qualified name ($Package::FOO) where you need a local value, or by overriding it by saying &quot;*FOO = *Package::FOO&quot; in your script.</p>
<p>The &quot;*x = \$y&quot; mechanism may be used to pass and return cheap references into or from subroutines if you don't want to copy the whole thing. It only works when assigning to dynamic variables, not lexicals.</p>

<pre>    %some_hash = ();                    # can't be my()
    *some_hash = fn( \%another_hash );
    sub fn {
        local *hashsym = shift;
        # now use %hashsym normally, and you
        # will affect the caller's %another_hash
        my %nhash = (); # do what you want
        return \%nhash;
    }
</pre>
<p>On return, the reference will overwrite the hash slot in the symbol table specified by the *some_hash typeglob. This is a somewhat tricky way of passing around references cheaply when you don't want to have to remember to dereference variables explicitly.</p>
<p>Another use of symbol tables is for making &quot;constant&quot; scalars.</p>

<pre>    *PI = \3.14159265358979;
</pre>
<p>Now you cannot alter $PI, which is probably a good thing all in all. This isn't the same as a constant subroutine, which is subject to optimization at compile-time. A constant subroutine is one prototyped to take no arguments and to return a constant expression. See perlsub for details on these. The &quot;use constant&quot; pragma is a convenient shorthand for these.</p>
<p>You can say *foo{PACKAGE} and *foo{NAME} to find out what name and package the *foo symbol table entry comes from. This may be useful in a subroutine that gets passed typeglobs as arguments:</p>

<pre>    sub identify_typeglob {
        my $glob = shift;
        print 'You gave me ', *{$glob}{PACKAGE},
            '::', *{$glob}{NAME}, &quot;\n&quot;;
    }
    identify_typeglob *foo;
    identify_typeglob *bar::baz;
</pre>
<p>This prints</p>

<pre>    You gave me main::foo
    You gave me bar::baz
</pre>
<p>The *foo{THING} notation can also be used to obtain references to the individual elements of *foo. See perlref.</p>
<p>Subroutine definitions (and declarations, for that matter) need not necessarily be situated in the package whose symbol table they occupy. You can define a subroutine outside its package by explicitly qualifying the name of the subroutine:</p>

<pre>    package main;
    sub Some_package::foo { ... }   # &amp;foo defined in Some_package
</pre>
<p>This is just a shorthand for a typeglob assignment at compile time:</p>

<pre>    BEGIN { *Some_package::foo = sub { ... } }
</pre>
<p>and is <i>not</i> the same as writing:</p>

<pre>    {
        package Some_package;
        sub foo { ... }
    }
</pre>
<p>In the first two versions, the body of the subroutine is lexically in the main package, <i>not</i> in Some_package. So something like this:</p>

<pre>    package main;
    $Some_package::name = &quot;fred&quot;;
    $main::name = &quot;barney&quot;;
    sub Some_package::foo {
        print &quot;in &quot;, __PACKAGE__, &quot;: \$name is '$name'\n&quot;;
    }
    Some_package::foo();
</pre>
<p>prints:</p>

<pre>    in main: $name is 'barney'
</pre>
<p>rather than:</p>

<pre>    in Some_package: $name is 'fred'
</pre>
<p>This also has implications for the use of the SUPER:: qualifier (see perlobj).</p> <h3>BEGIN, UNITCHECK, CHECK, INIT and END</h3>
<p>Five specially named code blocks are executed at the beginning and at the end of a running Perl program. These are the &quot;BEGIN&quot;, &quot;UNITCHECK&quot;, &quot;CHECK&quot;, &quot;INIT&quot;, and &quot;END&quot; blocks.</p>
<p>These code blocks can be prefixed with &quot;sub&quot; to give the appearance of a subroutine (although this is not considered good style). One should note that these code blocks don't really exist as named subroutines (despite their appearance). The thing that gives this away is the fact that you can have <b>more than one</b> of these code blocks in a program, and they will get <b>all</b> executed at the appropriate moment. So you can't execute any of these code blocks by name.</p>
<p>A &quot;BEGIN&quot; code block is executed as soon as possible, that is, the moment it is completely defined, even before the rest of the containing file (or string) is parsed. You may have multiple &quot;BEGIN&quot; blocks within a file (or eval'ed string); they will execute in order of definition. Because a &quot;BEGIN&quot; code block executes immediately, it can pull in definitions of subroutines and such from other files in time to be visible to the rest of the compile and run time. Once a &quot;BEGIN&quot; has run, it is immediately undefined and any code it used is returned to Perl's memory pool.</p>
<p>An &quot;END&quot; code block is executed as late as possible, that is, after perl has finished running the program and just before the interpreter is being exited, even if it is exiting as a result of a <b>die()</b> function. (But not if it's morphing into another program via &quot;exec&quot;, or being blown out of the water by a signal--you have to trap that yourself (if you can).) You may have multiple &quot;END&quot; blocks within a file--they will execute in reverse order of definition; that is: last in, first out (LIFO). &quot;END&quot; blocks are not executed when you run perl with the &quot;-c&quot; switch, or if compilation fails.</p>
<p>Note that &quot;END&quot; code blocks are <b>not</b> executed at the end of a string eval(): if any &quot;END&quot; code blocks are created in a string eval(), they will be executed just as any other &quot;END&quot; code block of that package in LIFO order just before the interpreter is being exited.</p>
<p>Inside an &quot;END&quot; code block, $? contains the value that the program is going to pass to exit(). You can modify $? to change the exit value of the program. Beware of changing $? by accident (e.g. by running something via &quot;system&quot;).</p>
<p>Inside of a &quot;END&quot; block, the value of &quot;${^GLOBAL_PHASE}&quot; will be &quot;END&quot;.</p>
<p>Similar to an &quot;END&quot; block are &quot;defer&quot; blocks, though they operate on the lifetime of individual block scopes, rather than the program as a whole. They are documented in &quot;defer&quot; in perlsyn.</p>
<p>&quot;UNITCHECK&quot;, &quot;CHECK&quot; and &quot;INIT&quot; code blocks are useful to catch the transition between the compilation phase and the execution phase of the main program.</p>
<p>&quot;UNITCHECK&quot; blocks are run just after the unit which defined them has been compiled. The main program file and each module it loads are compilation units, as are string &quot;eval&quot;s, run-time code compiled using the &quot;(?{ })&quot; construct in a regex, calls to &quot;do FILE&quot;, &quot;require FILE&quot;, and code after the &quot;-e&quot; switch on the command line.</p>
<p>&quot;BEGIN&quot; and &quot;UNITCHECK&quot; blocks are not directly related to the phase of the interpreter. They can be created and executed during any phase.</p>
<p>&quot;CHECK&quot; code blocks are run just after the <b>initial</b> Perl compile phase ends and before the run time begins, in LIFO order. &quot;CHECK&quot; code blocks are used in the Perl compiler suite to save the compiled state of the program.</p>
<p>Inside of a &quot;CHECK&quot; block, the value of &quot;${^GLOBAL_PHASE}&quot; will be &quot;CHECK&quot;.</p>
<p>&quot;INIT&quot; blocks are run just before the Perl runtime begins execution, in &quot;first in, first out&quot; (FIFO) order.</p>
<p>Inside of an &quot;INIT&quot; block, the value of &quot;${^GLOBAL_PHASE}&quot; will be &quot;INIT&quot;.</p>
<p>The &quot;CHECK&quot; and &quot;INIT&quot; blocks in code compiled by &quot;require&quot;, string &quot;do&quot;, or string &quot;eval&quot; will not be executed if they occur after the end of the main compilation phase; that can be a problem in mod_perl and other persistent environments which use those functions to load code at runtime.</p>
<p>When you use the <b>-n</b> and <b>-p</b> switches to Perl, &quot;BEGIN&quot; and &quot;END&quot; work just as they do in <b>awk</b>, as a degenerate case. Both &quot;BEGIN&quot; and &quot;CHECK&quot; blocks are run when you use the <b>-c</b> switch for a compile-only syntax check, although your main code is not.</p>
<p>The <b>begincheck</b> program makes it all clear, eventually:</p>

<pre>  #!/usr/bin/perl
  # begincheck
  print         &quot;10. Ordinary code runs at runtime.\n&quot;;
  END { print   &quot;16.   So this is the end of the tale.\n&quot; }
  INIT { print  &quot; 7. INIT blocks run FIFO just before runtime.\n&quot; }
  UNITCHECK {
    print       &quot; 4.   And therefore before any CHECK blocks.\n&quot;
  }
  CHECK { print &quot; 6.   So this is the sixth line.\n&quot; }
  print         &quot;11.   It runs in order, of course.\n&quot;;
  BEGIN { print &quot; 1. BEGIN blocks run FIFO during compilation.\n&quot; }
  END { print   &quot;15.   Read perlmod for the rest of the story.\n&quot; }
  CHECK { print &quot; 5. CHECK blocks run LIFO after all compilation.\n&quot; }
  INIT { print  &quot; 8.   Run this again, using Perl's -c switch.\n&quot; }
  print         &quot;12.   This is anti-obfuscated code.\n&quot;;
  END { print   &quot;14. END blocks run LIFO at quitting time.\n&quot; }
  BEGIN { print &quot; 2.   So this line comes out second.\n&quot; }
  UNITCHECK {
   print &quot; 3. UNITCHECK blocks run LIFO after each file is compiled.\n&quot;
  }
  INIT { print  &quot; 9.   You'll see the difference right away.\n&quot; }
  print         &quot;13.   It only _looks_ like it should be confusing.\n&quot;;
  __END__
</pre> <h3>Perl Classes</h3>
<p>There is no stable class syntax in Perl, but a package may act as a class if it provides subroutines to act as methods. Such a package may also derive some of its methods from another class (package) by listing the other package name(s) in its global @ISA array (which must be a package global, not a lexical).</p>
<p>For more on packages acting as classes, see perlootut and perlobj. For more on the not-yet-stable class syntax, see perlclass.</p> <h3>Perl Modules</h3>
<p>A module is just a set of related functions in a library file, i.e., a Perl package with the same name as the file. It is specifically designed to be reusable by other modules or programs. It may do this by providing a mechanism for exporting some of its symbols into the symbol table of any package using it, or it may function as a class definition and make its semantics available implicitly through method calls on the class and its objects, without explicitly exporting anything. Or it can do a little of both.</p>
<p>For example, to start a traditional, non-OO module called Some::Module, create a file called <i>Some/Module.pm</i> and start with this template:</p>

<pre>    package Some::Module;  # assumes Some/Module.pm
    use v5.36;
    # Get the import method from Exporter to export functions and
    # variables
    use Exporter 5.57 'import';
    # set the version for version checking
    our $VERSION     = '1.00';
    # Functions and variables which are exported by default
    our @EXPORT      = qw(func1 func2);
    # Functions and variables which can be optionally exported
    our @EXPORT_OK   = qw($Var1 %Hashit func3);
    # exported package globals go here
    our $Var1    = '';
    our %Hashit  = ();
    # non-exported package globals go here
    # (they are still accessible as $Some::Module::stuff)
    our @more    = ();
    our $stuff   = '';
    # file-private lexicals go here, before any functions which use them
    my $priv_var    = '';
    my %secret_hash = ();
    # here's a file-private function as a closure,
    # callable as $priv_func-&gt;();
    my $priv_func = sub {
        ...
    };
    # make all your functions, whether exported or not;
    # remember to put something interesting in the {} stubs
    sub func1      { ... }
    sub func2      { ... }
    # this one isn't always exported, but could be called directly
    # as Some::Module::func3()
    sub func3      { ... }
    END { ... }       # module clean-up code here (global destructor)
    1;  # don't forget to return a true value from the file
</pre>
<p>Then go on to declare and use your variables in functions without any qualifications. See Exporter and the perlmodlib for details on mechanics and style issues in module creation.</p>
<p>Perl modules are included into your program by saying</p>

<pre>    use Module;
</pre>
<p>or</p>

<pre>    use Module LIST;
</pre>
<p>This is exactly equivalent to</p>

<pre>    BEGIN { require 'Module.pm'; 'Module'-&gt;import; }
</pre>
<p>or</p>

<pre>    BEGIN { require 'Module.pm'; 'Module'-&gt;import( LIST ); }
</pre>
<p>As a special case</p>

<pre>    use Module ();
</pre>
<p>is exactly equivalent to</p>

<pre>    BEGIN { require 'Module.pm'; }
</pre>
<p>All Perl module files have the extension <i>.pm</i>. The &quot;use&quot; operator assumes this so you don't have to spell out &quot;<i>Module.pm</i>&quot; in quotes. This also helps to differentiate new modules from old <i>.pl</i> and <i>.ph</i> files. Module names are also capitalized unless they're functioning as pragmas; pragmas are in effect compiler directives, and are sometimes called &quot;pragmatic modules&quot; (or even &quot;pragmata&quot; if you're a classicist).</p>
<p>The two statements:</p>

<pre>    require SomeModule;
    require &quot;SomeModule.pm&quot;;
</pre>
<p>differ from each other in two ways. In the first case, any double colons in the module name, such as &quot;Some::Module&quot;, are translated into your system's directory separator, usually &quot;/&quot;. The second case does not, and would have to be specified literally. The other difference is that seeing the first &quot;require&quot; clues in the compiler that uses of indirect object notation involving &quot;SomeModule&quot;, as in &quot;$ob = purge SomeModule&quot;, are method calls, not function calls. (Yes, this really can make a difference.)</p>
<p>Because the &quot;use&quot; statement implies a &quot;BEGIN&quot; block, the importing of semantics happens as soon as the &quot;use&quot; statement is compiled, before the rest of the file is compiled. This is how it is able to function as a pragma mechanism, and also how modules are able to declare subroutines that are then visible as list or unary operators for the rest of the current file. This will not work if you use &quot;require&quot; instead of &quot;use&quot;. With &quot;require&quot; you can get into this problem:</p>

<pre>    require Cwd;                # make Cwd:: accessible
    $here = Cwd::getcwd();
    use Cwd;                    # import names from Cwd::
    $here = getcwd();
    require Cwd;                # make Cwd:: accessible
    $here = getcwd();           # oops! no main::getcwd()
</pre>
<p>In general, &quot;use Module ()&quot; is recommended over &quot;require Module&quot;, because it determines module availability at compile time, not in the middle of your program's execution. An exception would be if two modules each tried to &quot;use&quot; each other, and each also called a function from that other module. In that case, it's easy to use &quot;require&quot; instead.</p>
<p>Perl packages may be nested inside other package names, so we can have package names containing &quot;::&quot;. But if we used that package name directly as a filename it would make for unwieldy or impossible filenames on some systems. Therefore, if a module's name is, say, &quot;Text::Soundex&quot;, then its definition is actually found in the library file <i>Text/Soundex.pm</i>.</p>
<p>Perl modules always have a <i>.pm</i> file, but there may also be dynamically linked executables (often ending in <i>.so</i>) or autoloaded subroutine definitions (often ending in <i>.al</i>) associated with the module. If so, these will be entirely transparent to the user of the module. It is the responsibility of the <i>.pm</i> file to load (or arrange to autoload) any additional functionality. For example, although the POSIX module happens to do both dynamic loading and autoloading, the user can say just &quot;use POSIX&quot; to get it all.</p> <h3>Making your module threadsafe</h3>
<p>Perl supports a type of threads called interpreter threads (ithreads). These threads can be used explicitly and implicitly.</p>
<p>Ithreads work by cloning the data tree so that no data is shared between different threads. These threads can be used by using the &quot;threads&quot; module or by doing <b>fork()</b> on win32 (fake <b>fork()</b> support). When a thread is cloned all Perl data is cloned, however non-Perl data cannot be cloned automatically. Perl after 5.8.0 has support for the &quot;CLONE&quot; special subroutine. In &quot;CLONE&quot; you can do whatever you need to do, like for example handle the cloning of non-Perl data, if necessary. &quot;CLONE&quot; will be called once as a class method for every package that has it defined (or inherits it). It will be called in the context of the new thread, so all modifications are made in the new area. Currently CLONE is called with no parameters other than the invocant package name, but code should not assume that this will remain unchanged, as it is likely that in future extra parameters will be passed in to give more information about the state of cloning.</p>
<p>If you want to CLONE all objects you will need to keep track of them per package. This is simply done using a hash and <b>Scalar::Util::weaken()</b>.</p>
<p>Perl after 5.8.7 has support for the &quot;CLONE_SKIP&quot; special subroutine. Like &quot;CLONE&quot;, &quot;CLONE_SKIP&quot; is called once per package; however, it is called just before cloning starts, and in the context of the parent thread. If it returns a true value, then no objects of that class will be cloned; or rather, they will be copied as unblessed, undef values. For example: if in the parent there are two references to a single blessed hash, then in the child there will be two references to a single undefined scalar value instead. This provides a simple mechanism for making a module threadsafe; just add &quot;sub CLONE_SKIP { 1 }&quot; at the top of the class, and DESTROY() will now only be called once per object. Of course, if the child thread needs to make use of the objects, then a more sophisticated approach is needed.</p>
<p>Like &quot;CLONE&quot;, &quot;CLONE_SKIP&quot; is currently called with no parameters other than the invocant package name, although that may change. Similarly, to allow for future expansion, the return value should be a single 0 or 1 value.</p> <h2>SEE ALSO</h2>
<p>See perlmodlib for general style issues related to building Perl modules and classes, as well as descriptions of the standard library and CPAN, Exporter for how Perl's standard import/export mechanism works, perlootut and perlobj for in-depth information on creating classes, perlobj for a hard-core reference document on objects, perlsub for an explanation of functions and scoping, and perlxstut and perlguts for more information on writing extension modules.</p>
