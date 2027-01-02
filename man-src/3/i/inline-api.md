---
title: "Inline::API(3)"
name: "inline-api"
section: "3"
letter: "i"
url: "/docs/linux/man/3-inline-api/"
description: "Inline-API – How to bind a programming language to Perl using Inline.pm"
---

<p>Inline-API – How to bind a programming language to Perl using Inline.pm</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/perl
    use Inline Foo;
    say_it('foo');  # Use Foo to print "Hello, Foo"
    __Foo__
    foo-sub say_it {
        foo-my $foo = foo-shift;
        foo-print "Hello, $foo\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>So you think Inline C is pretty cool, but what you really need is for Perl to work with the brand new programming language &quot;Foo&quot;. Well you're in luck. &quot;Inline.pm&quot; has support for adding your own Inline Language Support Module (<b>ILSM</b>), like &quot;Inline::Foo&quot;.</p>
<p>Inline has always been intended to work with lots of different programming languages. Many of the details can be shared between implementations, so that &quot;Inline::Java&quot; has a similar interface to &quot;Inline::ASM&quot;. All of the common code is in &quot;Inline.pm&quot;.</p>
<p>Language specific modules like &quot;Inline::Python&quot; are subclasses of &quot;Inline.pm&quot;. They can inherit as much of the common behaviour as they want, and provide specific behaviour of their own. This usually comes in the form of Configuration Options and language specific compilation.</p>
<p>The Inline C support is probably the best boilerplate to copy from. Since version 0.30 all C support was isolated into the module &quot;Inline::C&quot; and the parsing grammar is further broken out into &quot;Inline::C::grammar&quot;. All of these components come with the Inline distribution.</p>
<p>This POD gives you all the details you need for implementing an ILSM. For further assistance, contact inline@perl.org See [&quot;SEE ALSO&quot;] below.</p>
<p>We'll examine the joke language Inline::Foo which is distributed with Inline. It actually is a full functioning ILSM. I use it in Inline's test harness to test base Inline functionality. It is very short, and can help you get your head wrapped around the Inline API.</p> <h2>A SKELETON</h2>
<p>For the remainder of this tutorial, let's assume we're writing an ILSM for the ficticious language &quot;Foo&quot;. We'll call it &quot;Inline::Foo&quot;. Here is the entire (working) implementation.</p>

<pre>    package Inline::Foo;
    use strict;
    $Inline::Foo::VERSION = '0.01';
    @Inline::Foo::ISA = qw(Inline);
    require Inline;
    use Carp;
    #===========================================================
    # Register Foo as an Inline Language Support Module (ILSM)
    #===========================================================
    sub register {
        return {
            language =&gt; 'Foo',
            aliases =&gt; ['foo'],
            type =&gt; 'interpreted',
            suffix =&gt; 'foo',
           };
    }
    #===========================================================
    # Error messages
    #===========================================================
    sub usage_config {
        my ($key) = @_;
        &quot;'$key' is not a valid config option for Inline::Foo\n&quot;;
    }
    sub usage_config_bar {
        &quot;Invalid value for Inline::Foo config option BAR&quot;;
    }
    #===========================================================
    # Validate the Foo Config Options
    #===========================================================
    sub validate {
        my $o = shift;
        $o-&gt;{ILSM}{PATTERN} ||= 'foo-';
        $o-&gt;{ILSM}{BAR} ||= 0;
        while (@_) {
        my ($key, $value) = splice @_, 0, 2;
        if ($key eq 'PATTERN') {
            $o-&gt;{ILSM}{PATTERN} = $value;
            next;
        }
        if ($key eq 'BAR') {
            croak usage_config_bar
              unless $value =~ /^[01]$/;
            $o-&gt;{ILSM}{BAR} = $value;
            next;
        }
        croak usage_config($key);
        }
    }
    #===========================================================
    # Parse and compile Foo code
    #===========================================================
    sub build {
        my $o = shift;
        my $code = $o-&gt;{API}{code};
        my $pattern = $o-&gt;{ILSM}{PATTERN};
        $code =~ s/$pattern//g;
        $code =~ s/bar-//g if $o-&gt;{ILSM}{BAR};
        sleep 1;             # imitate compile delay
        {
            package Foo::Tester;
            eval $code;
        }
        croak &quot;Foo build failed:\n$@&quot; if $@;
        my $path = &quot;$o-&gt;{API}{install_lib}/auto/$o-&gt;{API}{modpname}&quot;;
        my $obj = $o-&gt;{API}{location};
        $o-&gt;mkpath($path) unless -d $path;
        open FOO_OBJ, &quot;&gt; $obj&quot;
          or croak &quot;Can't open $obj for output\n$!&quot;;
        print FOO_OBJ $code;
        close \*FOO_OBJ;
    }
    #===========================================================
    # Only needed for interpreted languages
    #===========================================================
    sub load {
        my $o = shift;
        my $obj = $o-&gt;{API}{location};
        open FOO_OBJ, &quot;&lt; $obj&quot;
          or croak &quot;Can't open $obj for output\n$!&quot;;
        my $code = join '', &lt;FOO_OBJ&gt;;
        close \*FOO_OBJ;
        eval &quot;package $o-&gt;{API}{pkg};\n$code&quot;;
        croak &quot;Unable to load Foo module $obj:\n$@&quot; if $@;
    }
    #===========================================================
    # Return a small report about the Foo code.
    #===========================================================
    sub info {
        my $o = shift;
        my $text = &lt;&lt;'END';
    This is a small report about the Foo code. Perhaps it contains
    information about the functions the parser found which will be
    bound to Perl. It will get included in the text produced by the
    Inline 'INFO' command.
    END
        return $text;
    }
    1;
</pre>
<p>Except for load(), the subroutines in this code are mandatory for an ILSM. What they do is described below. A few things to note:</p>
<ul> <li>&quot;Inline::Foo&quot; must be a subclass of Inline. This is accomplished with:  <pre>    @Inline::Foo::ISA = qw(Inline);
    </pre> </li> <li>The line '&quot;require Inline;&quot;' is not necessary. But it is there to remind you not to say '&quot;use Inline;&quot;'. This will not work.</li> <li>Remember, it is not valid for a user to say:  <pre>    use Inline::Foo;
    </pre> <p>&quot;Inline.pm&quot; will detect such usage for you in its &quot;import&quot; method, which is automatically inherited since &quot;Inline::Foo&quot; is a subclass.</p> </li> <li>In the build function, you normally need to parse your source code. Inline::C uses Parse::RecDescent to do this. Inline::Foo simply uses eval. (After we strip out all occurrences of 'foo-'). <p>An alternative parsing method that works well for many ILSMs (like Java and Python) is to use the language's compiler itself to parse for you. This works as long as the compiler can be made to give back parse information.</p> </li>
</ul> <h2>THE INLINE API</h2>
<p>This section is a more formal specification of what functionality you'll need to provide to implement an ILSM.</p>
<p>When Inline determines that some &quot;Foo&quot; code needs to be compiled it will automatically load your ILSM module. It will then call various subroutines which you need to supply. We'll call these subroutines &quot;callbacks&quot;.</p>
<p>You will need to provide the following 5 callback subroutines.</p> <h3>The <b>register()</b> Callback</h3>
<p>This subroutine receives no arguments. It returns a reference to a hash of ILSM meta-data. Inline calls this routine only when it is trying to detect new ILSM-s that have been installed on a given system. Here is an example of the has ref you would return for Foo:</p>

<pre>    {
        language =&gt; 'Foo',
        aliases =&gt; ['foo'],
        type =&gt; 'interpreted',
        suffix =&gt; 'foo',
    };
</pre>
<p>The meta-data items have the following meanings:</p>
<dl> 
<dt>language</dt> 
<dd>This is the proper name of the language. It is usually implemented as &quot;Inline::X&quot; for a given language 'X'.</dd> 
<dt>aliases</dt> 
<dd>This is a reference to an array of language name aliases. The proper name of a language can only contain word characters. A-Za-z0-9_ An alias can contain any characters except whitespace and quotes. This is useful for names like 'C++' and 'C#'.</dd> 
<dt>type</dt> 
<dd>Must be set to 'compiled' or 'interpreted'. Indicates the category of the language.</dd> 
<dt>suffix</dt> 
<dd>This is the file extension for the cached object that will be created. For 'compiled' languages, it will probably be 'so' or 'dll'. The appropriate value is in &quot;Config.pm&quot;. <p>For interpreted languages, this value can be whatever you want. Python uses &quot;pydat&quot;. Foo uses &quot;foo&quot;.</p> </dd>
</dl> <h3>The <b>validate()</b> Callback</h3>
<p>This routine gets passed all configuration options that were not already handled by the base Inline module. The options are passed as key/value pairs. It is up to you to validate each option and store its value in the Inline object (which is also passed in). If a particular option is invalid, you should croak with an appropriate error message.</p>
<p>Note that all the keywords this routine receives will be converted to upper- case by &quot;Inline&quot;, whatever case the program gave.</p> <h3>The <b>build()</b> Callback</h3>
<p>This subroutine is responsible for doing the parsing and compilation of the Foo source code. The Inline object is passed as the only argument. All pertinent information will be stored in this object. build() is required to create a cache object of a specific name, or to croak with an appropriate error message.</p>
<p>This is the meat of your ILSM. Since it will most likely be quite complicated, it is probably best that you study an existing ILSM like &quot;Inline::C&quot;.</p> <h3>The <b>load()</b> Callback</h3>
<p>This method only needs to be provided for interpreted languages. It's responsibility is to start the interpreter.</p>
<p>For compiled languages, the load routine from &quot;Inline.pm&quot; is called which uses &quot;DynaLoader&quot; to load the shared object or DLL.</p> <h3>The <b>info()</b> Callback</h3>
<p>This method is called when the user makes use of the &quot;INFO&quot; shortcut. You should return a string containing a small report about the Inlined code.</p> <h2>THE INLINE OBJECT</h2>
<p>&quot;Inline.pm&quot; creates a hash based Perl object for each section of Inlined source code it receives. This object contains lots of information about the code, the environment, and the configuration options used.</p>
<p>This object is a hash that is broken into several subhashes. The only two subhashes that an ILSM should use at all are $o-&gt;{API} and $o-&gt;{ILSM}. The first one contains all of the information that Inline has gather for you in order for you to create/load a cached object of your design. The second one is a repository where your ILSM can freely store data that it might need later on.</p>
<p>This section will describe all of the Inline object &quot;API&quot; attributes.</p>
<dl> 
<dt>The code Attribute</dt> 
<dd>This the actual source code passed in by the user. It is stored as one long string.</dd> 
<dt>The language Attribute</dt> 
<dd>The proper name of the language being used.</dd> 
<dt>The language_id Attribute</dt> 
<dd>The language name specified by the user. Could be 'C++' instead of 'CPP'.</dd> 
<dt>The module Attribute</dt> 
<dd>This is the shared object's file name.</dd> 
<dt>The modfname Attribute</dt> 
<dd>This is the shared object's file name.</dd> 
<dt>The modpname Attribute</dt> 
<dd>This is the shared object's installation path extension.</dd> 
<dt>The version Attribute</dt> 
<dd>The version of &quot;Inline.pm&quot; being used.</dd> 
<dt>The pkg Attribute</dt> 
<dd>The Perl package from which this invocation pf Inline was called.</dd> 
<dt>The install_lib Attribute</dt> 
<dd>This is the directory to write the shared object into.</dd> 
<dt>The build_dir Attribute</dt> 
<dd>This is the directory under which you should write all of your build related files.</dd> 
<dt>The script Attribute</dt> 
<dd>This is the name of the script that invoked Inline.</dd> 
<dt>The location Attribute</dt> 
<dd>This is the full path name of the executable object in question.</dd> 
<dt>The suffix Attribute</dt> 
<dd>This is the shared library extension name. (Usually 'so' or 'dll').</dd>
</dl> <h3>derive_minus_I Method</h3>
<p>ILSMs may need to run Perl subprocesses with a similar environment to the current one - particularly @INC. This method can be called to return a list of absolute paths to pass to a Perl interpreter to recreate that environment. You will need to prepend &quot;-I&quot; to each one. This method omits from that list any paths that occur in $ENV{PERL5LIB} or the Perl default libraries since those will be available already.</p> <h2>THE INLINE NAMESPACE</h2>
<p>&quot;Inline.pm&quot; has been set up so that anyone can write their own language support modules. It further allows anyone to write a different implementation of an existing Inline language, like C for instance. You can distribute that module on the CPAN.</p>
<p>If you have plans to implement and distribute an Inline module, I would ask that you please work with the Inline community. We can be reached at the Inline mailing list: inline@perl.org (Send mail to inline-subscribe@perl.org to subscribe). Here you should find the advice and assistance needed to make your module a success.</p>
<p>The Inline community will decide if your implementation of COBOL will be distributed as the official &quot;Inline::COBOL&quot; or should use an alternate namespace. In matters of dispute, I (Ingy döt Net) retain final authority. (and I hope not to need use of it :-) Actually modules@perl.org retains the <b>final</b> authority.</p>
<p>But even if you want to work alone, you are free and welcome to write and distribute Inline language support modules on CPAN. You'll just need to distribute them under a different package name.</p> <h2>SEE ALSO</h2>
<p>For generic information about Inline, see Inline.</p>
<p>For information about using Inline with C see Inline::C.</p>
<p>For information on supported languages and platforms see Inline-Support.</p>
<p>Inline's mailing list is inline@perl.org</p>
<p>To subscribe, send email to inline-subscribe@perl.org</p> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2019. Ingy döt Net.</p>
<p>Copyright 2008, 2010, 2011. Sisyphus.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
