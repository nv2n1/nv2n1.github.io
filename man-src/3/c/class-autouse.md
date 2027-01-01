---
title: "Class::Autouse(3)"
name: "class-autouse"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-autouse/"
description: "Class::Autouse – Run-time load a class the first time you call a method in it."
---

<p>Class::Autouse – Run-time load a class the first time you call a method in it.</p> <h2>SYNOPSIS</h2>
<pre><code>    ##################################################################
    # SAFE FEATURES
    # Debugging (if you go that way) must be set before the first use
    BEGIN {
        $Class::Autouse::DEBUG = 1;
    }
    # Turn on developer mode (always load immediately)
    use Class::Autouse qw{:devel};
    # Load a class on method call
    use Class::Autouse;
    Class::Autouse-&gt;autouse( 'CGI' );
    print CGI-&gt;b('Wow!');
    # Use as a pragma
    use Class::Autouse qw{CGI};
    # Use a whole module tree
    Class::Autouse-&gt;autouse_recursive('Acme');
    # Disable module-existance check, and thus one additional 'stat'
    # per module, at autouse-time if loading modules off a remote
    # network drive such as NFS or SMB.
    # (See below for other performance optimizations.)
    use Class::Autouse qw{:nostat};
    ##################################################################
    # UNSAFE FEATURES
    # Turn on the Super Loader (load all classes on demand)
    use Class::Autouse qw{:superloader};
    # Autouse classes matching a given regular expression
    use Class::Autouse qr/::Test$/;
    # Install a class generator (instead of overriding UNIVERSAL::AUTOLOAD)
    # (See below for a detailed example)
    use Class::Autouse \&amp;my_class_generator;
    # Add a manual callback to UNIVERSAL::AUTOLOAD for syntactic sugar
    Class::Autouse-&gt;sugar(\&amp;my_magic);</code></pre><h2>DESCRIPTION</h2>
<p><b>Class::Autouse</b> is a runtime class loader that allows you to specify classes that will only load when a method of that class is called.</p>
<p>For large classes or class trees that might not be used during the running of a program, such as Date::Manip, this can save you large amounts of memory, and decrease the script load time a great deal.</p>
<p><b>Class::Autouse</b> also provides a number of &quot;unsafe&quot; features for runtime generation of classes and implementation of syntactic sugar. These features make use of (evil) UNIVERSAL::AUTOLOAD hooking, and are implemented in this class because these hooks can only be done by a one module, and Class::Autouse serves as a useful place to centralise this kind of evil :)</p> <h3>Class, not Module</h3>
<p>The terminology &quot;class loading&quot; instead of &quot;module loading&quot; is used intentionally. Modules will only be loaded if they are acting as a class.</p>
<p>That is, they will only be loaded during a Class-&gt;method call. If you try to use a subroutine directly, say with Class::method(), the class will not be loaded and a fatal error will mostly likely occur.</p>
<p>This limitation is made to allow more powerful features in other areas, because we can focus on just loading the modules, and not have to deal with importing.</p>
<p>And really, if you are doing OO Perl, you should be avoiding importing wherever possible.</p> <h3>Use as a pragma</h3>
<p>Class::Autouse can be used as a pragma, specifying a list of classes to load as the arguments. For example</p>

<pre>   use Class::Autouse qw{CGI Data::Manip This::That};
</pre>
<p>is equivalent to</p>

<pre>   use Class::Autouse;
   Class::Autouse-&gt;autouse( 'CGI'         );
   Class::Autouse-&gt;autouse( 'Data::Manip' );
   Class::Autouse-&gt;autouse( 'This::That'  );
</pre> <h3>Developer Mode</h3>
<p>&quot;Class::Autouse&quot; features a developer mode. In developer mode, classes are loaded immediately, just like they would be with a normal 'use' statement (although the import sub isn't called).</p>
<p>This allows error checking to be done while developing, at the expense of a larger memory overhead. Developer mode is turned on either with the &quot;devel&quot; method, or using :devel in any of the pragma arguments. For example, this would load CGI.pm immediately</p>

<pre>    use Class::Autouse qw{:devel CGI};
</pre>
<p>While developer mode is roughly equivalent to just using a normal use command, for a large number of modules it lets you use autoloading notation, and just comment or uncomment a single line to turn developer mode on or off. You can leave it on during development, and turn it off for speed reasons when deploying.</p> <h3>Recursive Loading</h3>
<p>As an alternative to the super loader, the &quot;autouse_recursive&quot; and &quot;load_recursive&quot; methods can be used to autouse or load an entire tree of classes.</p>
<p>For example, the following would give you access to all the URI related classes installed on the machine.</p>

<pre>    Class::Autouse-&gt;autouse_recursive( 'URI' );
</pre>
<p>Please note that the loadings will only occur down a single branch of the include path, whichever the top class is located in.</p> <h3>No-Stat Mode</h3>
<p>For situations where a module exists on a remote disk or another relatively expensive location, you can call &quot;Class::Autouse&quot; with the :nostat param to disable initial file existance checking at hook time.</p>

<pre>  # Disable autoload-time file existance checking
  use Class::Autouse qw{:nostat};
</pre> <h3>Super Loader Mode</h3>
<p>Turning on the &quot;Class::Autouse&quot; super loader allows you to automatically load <b>ANY</b> class without specifying it first. Thus, the following will work and is completely legal.</p>

<pre>    use Class::Autouse qw{:superloader};
    print CGI-&gt;b('Wow!');
</pre>
<p>The super loader can be turned on with either the &quot;Class::Autouse-&gt;&quot;superloader&gt; method, or the &quot;:superloader&quot; pragma argument.</p>
<p>Please note that unlike the normal one-at-a-time autoloading, the super-loader makes global changes, and so is not completely self-contained.</p>
<p>It has the potential to cause unintended effects at a distance. If you encounter unusual behaviour, revert to autousing one-at-a-time, or use the recursive loading.</p>
<p>Use of the Super Loader is highly discouraged for widely distributed public applications or modules unless unavoidable. <b>Do not use</b> just to be lazy and save a few lines of code.</p> <h3>Loading with Regular Expressions</h3>
<p>As another alternative to the superloader and recursive loading, a compiled regular expression (qr//) can be supplied as a loader. Note that this loader implements UNIVERSAL::AUTOLOAD, and has the same side effects as the superloader.</p> <h3>Registering a Callback for Dynamic Class Creation</h3>
<p>If none of the above are sufficient, a CODE reference can be given to Class::Autouse. Any attempt to call a method on a missing class will launch each registered callback until one returns true.</p>
<p>Since overriding UNIVERSAL::AUTOLOAD can be done only once in a given Perl application, this feature allows UNIVERSAL::AUTOLOAD to be shared. Please use this instead of implementing your own UNIVERSAL::AUTOLOAD.</p>
<p>See the warnings under the &quot;Super Loader Module&quot; above which apply to all of the features which override UNIVERSAL::AUTOLOAD.</p>
<p>It is up to the callback to define the class, the details of which are beyond the scope of this document. See the example below for a quick reference:</p>
<p><i>Callback Example</i></p>
<p>Any use of a class like Foo::Wrapper autogenerates that class as a proxy around Foo.</p>

<pre>    use Class::Autouse sub {
        my ($class) = @_;
        if ($class =~ /(^.*)::Wrapper/) {
            my $wrapped_class = $1;
            eval &quot;package $class; use Class::AutoloadCAN;&quot;;
            die $@ if $@;
            no strict 'refs';
            *{$class . '::new' } = sub {
                my $class = shift;
                my $proxy = $wrapped_class-&gt;new(@_);
                my $self = bless({proxy =&gt; $proxy},$class);
                return $self;
            };
            *{$class . '::CAN' } = sub {
                my ($obj,$method) = @_;
                my $delegate = $wrapped_class-&gt;can($method);
                return unless $delegate;
                my $delegator = sub {
                    my $self = shift;
                    if (ref($self)) {
                        return $self-&gt;{proxy}-&gt;$method(@_);
                    }
                    else {
                        return $wrapped_class-&gt;$method(@_);
                    }
                };
                return *{ $class . '::' . $method } = $delegator;
            };
            return 1;
        }
        return;
    };
    package Foo;
    sub new { my $class = shift; bless({@_},$class); }
    sub class_method { 123 }
    sub instance_method {
        my ($self,$v) = @_;
        return $v * $self-&gt;some_property
    }
    sub some_property { shift-&gt;{some_property} }
    package main;
    my $x = Foo::Wrapper-&gt;new(
        some_property =&gt; 111,
    );
    print $x-&gt;some_property,&quot;\n&quot;;
    print $x-&gt;instance_method(5),&quot;\n&quot;;
    print Foo::Wrapper-&gt;class_method,&quot;\n&quot;;
</pre> <h3>sugar</h3>
<p>This method is provided to support &quot;syntactic sugar&quot;: allowing the developer to put things into Perl which do not look like regular Perl. There are several ways to do this in Perl. Strategies which require overriding UNIVERSAL::AUTOLOAD can use this interface instead to share that method with the superloader, and with class gnerators.</p>
<p>When Perl is unable to find a subroutine/method, and all of the class loaders are exhausted, callbacks registered via <b>sugar()</b> are called. The callbacks receive the class name, method name, and parameters of the call.</p>
<p>If the callback returns nothing, Class::Autouse will continue to iterate through other callbacks. The first callback which returns a true value will end iteration. That value is expected to be a CODE reference which will respond to the AUTOLOAD call.</p>
<p>Note: The sugar callback(s) will only be fired by UNIVERSAL::AUTOLOAD after all other attempts at loading the class are done, and after attempts to use regular AUTOLOAD to handle the method call. It is never fired by <b>isa()</b> or <b>can()</b>. It will fire repatedly for the same class. To generate classes, use the regular CODE ref support in <b>autouse()</b>.</p>
<p><i>Syntactic Sugar Example</i></p>

<pre>    use Class::Autouse;
    Class::Autouse-&gt;sugar(
        sub {
            my $caller = caller(1);
            my ($class,$method,@params) = @_;
            shift @params;
            my @words = ($method,$class,@params);
            my $sentence = join(&quot; &quot;,@words);
            return sub { $sentence };
        }
    );
    $x = trolls have big ugly hairy feet;
    print $x,&quot;\n&quot;;
    # trolls have big ugly hairy feet
</pre> <h3>mod_perl</h3>
<p>The mechanism that &quot;Class::Autouse&quot; uses is not compatible with mod_perl. In particular with reloader modules like Apache::Reload. &quot;Class::Autouse&quot; detects the presence of mod_perl and acts as normal, but will always load all classes immediately, equivalent to having developer mode enabled.</p>
<p>This is actually beneficial, as under mod_perl classes should be preloaded in the parent mod_perl process anyway, to prevent them having to be loaded by the Apache child classes. It also saves HUGE amounts of memory.</p>
<p>Note that dynamically generated classes and classes loaded via regex CANNOT be pre-loaded automatically before forking child processes. They will still be loaded on demand, often in the child process. See prefork below.</p> <h3>prefork</h3>
<p>As with mod_perl, &quot;Class::Autouse&quot; is compatible with the prefork module, and all modules specifically autoloaded will be loaded before forking correctly, when requested by prefork.</p>
<p>Since modules generated via callback or regex cannot be loaded automatically by prefork in a generic way, it's advised to use prefork directly to load/generate classes when using mod_perl.</p> <h3>Performance Optimizatons</h3>
<dl> 
<dt>:nostat</dt> 
<dd>Described above, this option is useful when the module in question is on remote disk.</dd> 
<dt>:noprebless</dt> 
<dd>When set, Class::Autouse presumes that objects which are already blessed have their class loaded. <p>This is true in most cases, but will break if the developer intends to reconstitute serialized objects from Data::Dumper, FreezeThaw or its cousins, and has configured Class::Autouse to load the involved classes just-in-time.</p> </dd> 
<dt>:staticisa</dt> 
<dd>When set, presumes that @ISA will not change for a class once it is loaded. The greatest grandparent of a class will be given back the original can/isa implementations which are faster than those Class::Autouse installs into UNIVERSAL. This is a performance tweak useful in most cases, but is left off by default to prevent obscure bugs.</dd>
</dl> <h3>The Internal Debugger</h3>
<p>Class::Autouse provides an internal debugger, which can be used to debug any weird edge cases you might encounter when using it.</p>
<p>If the $Class::Autouse::DEBUG variable is true when &quot;Class::Autouse&quot; is first loaded, debugging will be compiled in. This debugging prints output like the following to STDOUT.</p>

<pre>    Class::Autouse::autouse_recursive( 'Foo' )
        Class::Autouse::_recursive( 'Foo', 'load' )
            Class::Autouse::load( 'Foo' )
            Class::Autouse::_children( 'Foo' )
            Class::Autouse::load( 'Foo::Bar' )
                Class::Autouse::_file_exists( 'Foo/Bar.pm' )
                Class::Autouse::load -&gt; Loading in Foo/Bar.pm
            Class::Autouse::load( 'Foo::More' )
                etc...
</pre>
<p>Please note that because this is optimised out if not used, you can no longer (since 1.20) enable debugging at run-time. This decision was made to remove a large number of unneeded branching and speed up loading.</p> <h2>METHODS</h2> <h3>autouse $class, ...</h3>
<p>The autouse method sets one or more classes to be loaded as required.</p> <h3>load $class</h3>
<p>The load method loads one or more classes into memory. This is functionally equivalent to using require to load the class list in, except that load will detect and remove the autoloading hook from a previously autoused class, whereas as use effectively ignore the class, and not load it.</p> <h3>devel</h3>
<p>The devel method sets development mode on (argument of 1) or off (argument of 0).</p>
<p>If any classes have previously been autouse'd and not loaded when this method is called, they will be loaded immediately.</p> <h3>superloader</h3>
<p>The superloader method turns on the super loader.</p>
<p>Please note that once you have turned the superloader on, it cannot be turned off. This is due to code that might be relying on it being there not being able to autoload its classes when another piece of code decides they don't want it any more, and turns the superloader off.</p> <h3>class_exists $class</h3>
<p>Handy method when doing the sort of jobs that &quot;Class::Autouse&quot; does. Given a class name, it will return true if the class can be loaded ( i.e. in @INC ), false if the class can't be loaded, and undef if the class name is invalid.</p>
<p>Note that this does not actually load the class, just tests to see if it can be loaded. Loading can still fail. For a more comprehensive set of methods of this nature, see Class::Inspector.</p> <h3>autouse_recursive $class</h3>
<p>The same as the &quot;autouse&quot; method, but autouses recursively.</p> <h3>load_recursive $class</h3>
<p>The same as the &quot;load&quot; method, but loads recursively. Great for checking that a large class tree that might not always be loaded will load correctly.</p> <h2>SUPPORT</h2>
<p>Bugs should be always be reported via the CPAN bug tracker at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Class-Autouse&gt;</p>
<p>For other issues, or commercial enhancement or support, contact the author.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;cpan@ali.as&gt;</p>
<p>Scott Smith &lt;sakoht@cpan.org&gt;</p>
<p>Rob Napier &lt;rnapier@employees.org&gt;</p> <h2>SEE ALSO</h2>
<p>autoload, autoclass</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002 - 2012 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
