---
title: "Attribute::Handlers(3)"
name: "attribute-handlers"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attribute-handlers/"
description: "Attribute::Handlers – Simpler definition of attribute handlers"
---

<p>Attribute::Handlers – Simpler definition of attribute handlers</p> <h2>VERSION</h2>
<p>This document describes version 1.03 of Attribute::Handlers.</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyClass;
    require 5.006;
    use Attribute::Handlers;
    no warnings 'redefine';
    sub Good : ATTR(SCALAR) {
        my ($package, $symbol, $referent, $attr, $data) = @_;
        # Invoked for any scalar variable with a :Good attribute,
        # provided the variable was declared in MyClass (or
        # a derived class) or typed to MyClass.
        # Do whatever to $referent here (executed in CHECK phase).
        ...
    }
    sub Bad : ATTR(SCALAR) {
        # Invoked for any scalar variable with a :Bad attribute,
        # provided the variable was declared in MyClass (or
        # a derived class) or typed to MyClass.
        ...
    }
    sub Good : ATTR(ARRAY) {
        # Invoked for any array variable with a :Good attribute,
        # provided the variable was declared in MyClass (or
        # a derived class) or typed to MyClass.
        ...
    }
    sub Good : ATTR(HASH) {
        # Invoked for any hash variable with a :Good attribute,
        # provided the variable was declared in MyClass (or
        # a derived class) or typed to MyClass.
        ...
    }
    sub Ugly : ATTR(CODE) {
        # Invoked for any subroutine declared in MyClass (or a 
        # derived class) with an :Ugly attribute.
        ...
    }
    sub Omni : ATTR {
        # Invoked for any scalar, array, hash, or subroutine
        # with an :Omni attribute, provided the variable or
        # subroutine was declared in MyClass (or a derived class)
        # or the variable was typed to MyClass.
        # Use ref($_[2]) to determine what kind of referent it was.
        ...
    }
    use Attribute::Handlers autotie =&gt; { Cycle =&gt; Tie::Cycle };
    my $next : Cycle(['A'..'Z']);</code></pre><h2>DESCRIPTION</h2>
<p>This module, when inherited by a package, allows that package's class to define attribute handler subroutines for specific attributes. Variables and subroutines subsequently defined in that package, or in packages derived from that package may be given attributes with the same names as the attribute handler subroutines, which will then be called in one of the compilation phases (i.e. in a &quot;BEGIN&quot;, &quot;CHECK&quot;, &quot;INIT&quot;, or &quot;END&quot; block). (&quot;UNITCHECK&quot; blocks don't correspond to a global compilation phase, so they can't be specified here.)</p>
<p>To create a handler, define it as a subroutine with the same name as the desired attribute, and declare the subroutine itself with the attribute &quot;:ATTR&quot;. For example:</p>

<pre>    package LoudDecl;
    use Attribute::Handlers;
    sub Loud :ATTR {
        my ($package, $symbol, $referent, $attr, $data, $phase,
            $filename, $linenum) = @_;
        print STDERR
            ref($referent), &quot; &quot;,
            *{$symbol}{NAME}, &quot; &quot;,
            &quot;($referent) &quot;, &quot;was just declared &quot;,
            &quot;and ascribed the ${attr} attribute &quot;,
            &quot;with data ($data)\n&quot;,
            &quot;in phase $phase\n&quot;,
            &quot;in file $filename at line $linenum\n&quot;;
    }
</pre>
<p>This creates a handler for the attribute &quot;:Loud&quot; in the class LoudDecl. Thereafter, any subroutine declared with a &quot;:Loud&quot; attribute in the class LoudDecl:</p>

<pre>    package LoudDecl;
    sub foo: Loud {...}
</pre>
<p>causes the above handler to be invoked, and passed:</p>
<dl> 
<dt>[0]</dt> 
<dd>the name of the package into which it was declared;</dd> 
<dt>[1]</dt> 
<dd>a reference to the symbol table entry (typeglob) containing the subroutine;</dd> 
<dt>[2]</dt> 
<dd>a reference to the subroutine;</dd> 
<dt>[3]</dt> 
<dd>the name of the attribute;</dd> 
<dt>[4]</dt> 
<dd>any data associated with that attribute;</dd> 
<dt>[5]</dt> 
<dd>the name of the phase in which the handler is being invoked;</dd> 
<dt>[6]</dt> 
<dd>the filename in which the handler is being invoked;</dd> 
<dt>[7]</dt> 
<dd>the line number in this file.</dd>
</dl>
<p>Likewise, declaring any variables with the &quot;:Loud&quot; attribute within the package:</p>

<pre>    package LoudDecl;
    my $foo :Loud;
    my @foo :Loud;
    my %foo :Loud;
</pre>
<p>will cause the handler to be called with a similar argument list (except, of course, that $_[2] will be a reference to the variable).</p>
<p>The package name argument will typically be the name of the class into which the subroutine was declared, but it may also be the name of a derived class (since handlers are inherited).</p>
<p>If a lexical variable is given an attribute, there is no symbol table to which it belongs, so the symbol table argument ($_[1]) is set to the string 'LEXICAL' in that case. Likewise, ascribing an attribute to an anonymous subroutine results in a symbol table argument of 'ANON'.</p>
<p>The data argument passes in the value (if any) associated with the attribute. For example, if &amp;foo had been declared:</p>

<pre>        sub foo :Loud(&quot;turn it up to 11, man!&quot;) {...}
</pre>
<p>then a reference to an array containing the string &quot;turn it up to 11, man!&quot; would be passed as the last argument.</p>
<p>Attribute::Handlers makes strenuous efforts to convert the data argument ($_[4]) to a usable form before passing it to the handler (but see &quot;Non-interpretive attribute handlers&quot;). If those efforts succeed, the interpreted data is passed in an array reference; if they fail, the raw data is passed as a string. For example, all of these:</p>

<pre>    sub foo :Loud(till=&gt;ears=&gt;are=&gt;bleeding) {...}
    sub foo :Loud(qw/till ears are bleeding/) {...}
    sub foo :Loud(qw/till, ears, are, bleeding/) {...}
    sub foo :Loud(till,ears,are,bleeding) {...}
</pre>
<p>causes it to pass &quot;['till','ears','are','bleeding']&quot; as the handler's data argument. While:</p>

<pre>    sub foo :Loud(['till','ears','are','bleeding']) {...}
</pre>
<p>causes it to pass &quot;[ ['till','ears','are','bleeding'] ]&quot;; the array reference specified in the data being passed inside the standard array reference indicating successful interpretation.</p>
<p>However, if the data can't be parsed as valid Perl, then it is passed as an uninterpreted string. For example:</p>

<pre>    sub foo :Loud(my,ears,are,bleeding) {...}
    sub foo :Loud(qw/my ears are bleeding) {...}
</pre>
<p>cause the strings 'my,ears,are,bleeding' and 'qw/my ears are bleeding' respectively to be passed as the data argument.</p>
<p>If no value is associated with the attribute, &quot;undef&quot; is passed.</p> <h3>Typed lexicals</h3>
<p>Regardless of the package in which it is declared, if a lexical variable is ascribed an attribute, the handler that is invoked is the one belonging to the package to which it is typed. For example, the following declarations:</p>

<pre>    package OtherClass;
    my LoudDecl $loudobj : Loud;
    my LoudDecl @loudobjs : Loud;
    my LoudDecl %loudobjex : Loud;
</pre>
<p>causes the LoudDecl::Loud handler to be invoked (even if OtherClass also defines a handler for &quot;:Loud&quot; attributes).</p> <h3>Type-specific attribute handlers</h3>
<p>If an attribute handler is declared and the &quot;:ATTR&quot; specifier is given the name of a built-in type (&quot;SCALAR&quot;, &quot;ARRAY&quot;, &quot;HASH&quot;, or &quot;CODE&quot;), the handler is only applied to declarations of that type. For example, the following definition:</p>

<pre>    package LoudDecl;
    sub RealLoud :ATTR(SCALAR) { print &quot;Yeeeeow!&quot; }
</pre>
<p>creates an attribute handler that applies only to scalars:</p>

<pre>    package Painful;
    use base LoudDecl;
    my $metal : RealLoud;           # invokes &amp;LoudDecl::RealLoud
    my @metal : RealLoud;           # error: unknown attribute
    my %metal : RealLoud;           # error: unknown attribute
    sub metal : RealLoud {...}      # error: unknown attribute
</pre>
<p>You can, of course, declare separate handlers for these types as well (but you'll need to specify &quot;no warnings 'redefine'&quot; to do it quietly):</p>

<pre>    package LoudDecl;
    use Attribute::Handlers;
    no warnings 'redefine';
    sub RealLoud :ATTR(SCALAR) { print &quot;Yeeeeow!&quot; }
    sub RealLoud :ATTR(ARRAY) { print &quot;Urrrrrrrrrr!&quot; }
    sub RealLoud :ATTR(HASH) { print &quot;Arrrrrgggghhhhhh!&quot; }
    sub RealLoud :ATTR(CODE) { croak &quot;Real loud sub torpedoed&quot; }
</pre>
<p>You can also explicitly indicate that a single handler is meant to be used for all types of referents like so:</p>

<pre>    package LoudDecl;
    use Attribute::Handlers;
    sub SeriousLoud :ATTR(ANY) { warn &quot;Hearing loss imminent&quot; }
</pre>
<p>(I.e. ATTR(ANY) is a synonym for &quot;:ATTR&quot;).</p> <h3>Non-interpretive attribute handlers</h3>
<p>Occasionally the strenuous efforts Attribute::Handlers makes to convert the data argument ($_[4]) to a usable form before passing it to the handler get in the way.</p>
<p>You can turn off that eagerness-to-help by declaring an attribute handler with the keyword &quot;RAWDATA&quot;. For example:</p>

<pre>    sub Raw          : ATTR(RAWDATA) {...}
    sub Nekkid       : ATTR(SCALAR,RAWDATA) {...}
    sub Au::Naturale : ATTR(RAWDATA,ANY) {...}
</pre>
<p>Then the handler makes absolutely no attempt to interpret the data it receives and simply passes it as a string:</p>

<pre>    my $power : Raw(1..100);        # handlers receives &quot;1..100&quot;
</pre> <h3>Phase-specific attribute handlers</h3>
<p>By default, attribute handlers are called at the end of the compilation phase (in a &quot;CHECK&quot; block). This seems to be optimal in most cases because most things that can be defined are defined by that point but nothing has been executed.</p>
<p>However, it is possible to set up attribute handlers that are called at other points in the program's compilation or execution, by explicitly stating the phase (or phases) in which you wish the attribute handler to be called. For example:</p>

<pre>    sub Early    :ATTR(SCALAR,BEGIN) {...}
    sub Normal   :ATTR(SCALAR,CHECK) {...}
    sub Late     :ATTR(SCALAR,INIT) {...}
    sub Final    :ATTR(SCALAR,END) {...}
    sub Bookends :ATTR(SCALAR,BEGIN,END) {...}
</pre>
<p>As the last example indicates, a handler may be set up to be (re)called in two or more phases. The phase name is passed as the handler's final argument.</p>
<p>Note that attribute handlers that are scheduled for the &quot;BEGIN&quot; phase are handled as soon as the attribute is detected (i.e. before any subsequently defined &quot;BEGIN&quot; blocks are executed).</p> <h3>Attributes as &quot;tie&quot; interfaces</h3>
<p>Attributes make an excellent and intuitive interface through which to tie variables. For example:</p>

<pre>    use Attribute::Handlers;
    use Tie::Cycle;
    sub UNIVERSAL::Cycle : ATTR(SCALAR) {
        my ($package, $symbol, $referent, $attr, $data, $phase) = @_;
        $data = [ $data ] unless ref $data eq 'ARRAY';
        tie $$referent, 'Tie::Cycle', $data;
    }
    # and thereafter...
    package main;
    my $next : Cycle('A'..'Z');     # $next is now a tied variable
    while (&lt;&gt;) {
        print $next;
    }
</pre>
<p>Note that, because the &quot;Cycle&quot; attribute receives its arguments in the $data variable, if the attribute is given a list of arguments, $data will consist of a single array reference; otherwise, it will consist of the single argument directly. Since Tie::Cycle requires its cycling values to be passed as an array reference, this means that we need to wrap non-array-reference arguments in an array constructor:</p>

<pre>    $data = [ $data ] unless ref $data eq 'ARRAY';
</pre>
<p>Typically, however, things are the other way around: the tieable class expects its arguments as a flattened list, so the attribute looks like:</p>

<pre>    sub UNIVERSAL::Cycle : ATTR(SCALAR) {
        my ($package, $symbol, $referent, $attr, $data, $phase) = @_;
        my @data = ref $data eq 'ARRAY' ? @$data : $data;
        tie $$referent, 'Tie::Whatever', @data;
    }
</pre>
<p>This software pattern is so widely applicable that Attribute::Handlers provides a way to automate it: specifying 'autotie' in the &quot;use Attribute::Handlers&quot; statement. So, the cycling example, could also be written:</p>

<pre>    use Attribute::Handlers autotie =&gt; { Cycle =&gt; 'Tie::Cycle' };
    # and thereafter...
    package main;
    my $next : Cycle(['A'..'Z']);     # $next is now a tied variable
    while (&lt;&gt;) {
        print $next;
    }
</pre>
<p>Note that we now have to pass the cycling values as an array reference, since the &quot;autotie&quot; mechanism passes &quot;tie&quot; a list of arguments as a list (as in the Tie::Whatever example), <i>not</i> as an array reference (as in the original Tie::Cycle example at the start of this section).</p>
<p>The argument after 'autotie' is a reference to a hash in which each key is the name of an attribute to be created, and each value is the class to which variables ascribed that attribute should be tied.</p>
<p>Note that there is no longer any need to import the Tie::Cycle module -- Attribute::Handlers takes care of that automagically. You can even pass arguments to the module's &quot;import&quot; subroutine, by appending them to the class name. For example:</p>

<pre>    use Attribute::Handlers
         autotie =&gt; { Dir =&gt; 'Tie::Dir qw(DIR_UNLINK)' };
</pre>
<p>If the attribute name is unqualified, the attribute is installed in the current package. Otherwise it is installed in the qualifier's package:</p>

<pre>    package Here;
    use Attribute::Handlers autotie =&gt; {
         Other::Good =&gt; Tie::SecureHash, # tie attr installed in Other::
                 Bad =&gt; Tie::Taxes,      # tie attr installed in Here::
     UNIVERSAL::Ugly =&gt; Software::Patent # tie attr installed everywhere
    };
</pre>
<p>Autoties are most commonly used in the module to which they actually tie, and need to export their attributes to any module that calls them. To facilitate this, Attribute::Handlers recognizes a special &quot;pseudo-class&quot; -- &quot;__CALLER__&quot;, which may be specified as the qualifier of an attribute:</p>

<pre>    package Tie::Me::Kangaroo::Down::Sport;
    use Attribute::Handlers autotie =&gt;
         { '__CALLER__::Roo' =&gt; __PACKAGE__ };
</pre>
<p>This causes Attribute::Handlers to define the &quot;Roo&quot; attribute in the package that imports the Tie::Me::Kangaroo::Down::Sport module.</p>
<p>Note that it is important to quote the __CALLER__::Roo identifier because a bug in perl 5.8 will refuse to parse it and cause an unknown error.</p>
<p><i>Passing the tied object to </i><i>&quot;tie&quot;</i></p>
<p>Occasionally it is important to pass a reference to the object being tied to the TIESCALAR, TIEHASH, etc. that ties it.</p>
<p>The &quot;autotie&quot; mechanism supports this too. The following code:</p>

<pre>    use Attribute::Handlers autotieref =&gt; { Selfish =&gt; Tie::Selfish };
    my $var : Selfish(@args);
</pre>
<p>has the same effect as:</p>

<pre>    tie my $var, 'Tie::Selfish', @args;
</pre>
<p>But when &quot;autotieref&quot; is used instead of &quot;autotie&quot;:</p>

<pre>    use Attribute::Handlers autotieref =&gt; { Selfish =&gt; Tie::Selfish };
    my $var : Selfish(@args);
</pre>
<p>the effect is to pass the &quot;tie&quot; call an extra reference to the variable being tied:</p>

<pre>    tie my $var, 'Tie::Selfish', \$var, @args;
</pre> <h2>EXAMPLES</h2>
<p>If the class shown in &quot;SYNOPSIS&quot; were placed in the MyClass.pm module, then the following code:</p>

<pre>    package main;
    use MyClass;
    my MyClass $slr :Good :Bad(1**1-1) :Omni(-vorous);
    package SomeOtherClass;
    use base MyClass;
    sub tent { 'acle' }
    sub fn :Ugly(sister) :Omni('po',tent()) {...}
    my @arr :Good :Omni(s/cie/nt/);
    my %hsh :Good(q/bye/) :Omni(q/bus/);
</pre>
<p>would cause the following handlers to be invoked:</p>

<pre>    # my MyClass $slr :Good :Bad(1**1-1) :Omni(-vorous);
    MyClass::Good:ATTR(SCALAR)( 'MyClass',          # class
                                'LEXICAL',          # no typeglob
                                \$slr,              # referent
                                'Good',             # attr name
                                undef               # no attr data
                                'CHECK',            # compiler phase
                              );
    MyClass::Bad:ATTR(SCALAR)( 'MyClass',           # class
                               'LEXICAL',           # no typeglob
                               \$slr,               # referent
                               'Bad',               # attr name
                               0                    # eval'd attr data
                               'CHECK',             # compiler phase
                             );
    MyClass::Omni:ATTR(SCALAR)( 'MyClass',          # class
                                'LEXICAL',          # no typeglob
                                \$slr,              # referent
                                'Omni',             # attr name
                                '-vorous'           # eval'd attr data
                                'CHECK',            # compiler phase
                              );
    # sub fn :Ugly(sister) :Omni('po',tent()) {...}
    MyClass::UGLY:ATTR(CODE)( 'SomeOtherClass',     # class
                              \*SomeOtherClass::fn, # typeglob
                              \&amp;SomeOtherClass::fn, # referent
                              'Ugly',               # attr name
                              'sister'              # eval'd attr data
                              'CHECK',              # compiler phase
                            );
    MyClass::Omni:ATTR(CODE)( 'SomeOtherClass',     # class
                              \*SomeOtherClass::fn, # typeglob
                              \&amp;SomeOtherClass::fn, # referent
                              'Omni',               # attr name
                              ['po','acle']         # eval'd attr data
                              'CHECK',              # compiler phase
                            );
    # my @arr :Good :Omni(s/cie/nt/);
    MyClass::Good:ATTR(ARRAY)( 'SomeOtherClass',    # class
                               'LEXICAL',           # no typeglob
                               \@arr,               # referent
                               'Good',              # attr name
                               undef                # no attr data
                               'CHECK',             # compiler phase
                             );
    MyClass::Omni:ATTR(ARRAY)( 'SomeOtherClass',    # class
                               'LEXICAL',           # no typeglob
                               \@arr,               # referent
                               'Omni',              # attr name
                               &quot;&quot;                   # eval'd attr data 
                               'CHECK',             # compiler phase
                             );
    # my %hsh :Good(q/bye) :Omni(q/bus/);
    MyClass::Good:ATTR(HASH)( 'SomeOtherClass',     # class
                              'LEXICAL',            # no typeglob
                              \%hsh,                # referent
                              'Good',               # attr name
                              'q/bye'               # raw attr data
                              'CHECK',              # compiler phase
                            );
    MyClass::Omni:ATTR(HASH)( 'SomeOtherClass',     # class
                              'LEXICAL',            # no typeglob
                              \%hsh,                # referent
                              'Omni',               # attr name
                              'bus'                 # eval'd attr data
                              'CHECK',              # compiler phase
                            );
</pre>
<p>Installing handlers into UNIVERSAL, makes them...err..universal. For example:</p>

<pre>    package Descriptions;
    use Attribute::Handlers;
    my %name;
    sub name { return $name{$_[2]}||*{$_[1]}{NAME} }
    sub UNIVERSAL::Name :ATTR {
        $name{$_[2]} = $_[4];
    }
    sub UNIVERSAL::Purpose :ATTR {
        print STDERR &quot;Purpose of &quot;, &amp;name, &quot; is $_[4]\n&quot;;
    }
    sub UNIVERSAL::Unit :ATTR {
        print STDERR &amp;name, &quot; measured in $_[4]\n&quot;;
    }
</pre>
<p>Let's you write:</p>

<pre>    use Descriptions;
    my $capacity : Name(capacity)
                 : Purpose(to store max storage capacity for files)
                 : Unit(Gb);
    package Other;
    sub foo : Purpose(to foo all data before barring it) { }
    # etc.
</pre> <h2>UTILITY FUNCTIONS</h2>
<p>This module offers a single utility function, findsym().</p>
<dl> 
<dt>findsym</dt> 
<dd> <pre>    my $symbol = Attribute::Handlers::findsym($package, $referent);
    </pre> <p>The function looks in the symbol table of $package for the typeglob for $referent, which is a reference to a variable or subroutine (SCALAR, ARRAY, HASH, or CODE). If it finds the typeglob, it returns it. Otherwise, it returns undef. Note that &quot;findsym&quot; memoizes the typeglobs it has previously successfully found, so subsequent calls with the same arguments should be much faster.</p> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Bad attribute type: ATTR(%s)&quot;</dt> 
<dd>An attribute handler was specified with an :ATTR(<i>ref_type</i>), but the type of referent it was defined to handle wasn't one of the five permitted: &quot;SCALAR&quot;, &quot;ARRAY&quot;, &quot;HASH&quot;, &quot;CODE&quot;, or &quot;ANY&quot;.</dd> 
<dt>&quot;Attribute handler %s doesn't handle %s attributes&quot;</dt> 
<dd>A handler for attributes of the specified name <i>was</i> defined, but not for the specified type of declaration. Typically encountered when trying to apply a &quot;VAR&quot; attribute handler to a subroutine, or a &quot;SCALAR&quot; attribute handler to some other type of variable.</dd> 
<dt>&quot;Declaration of %s attribute in package %s may clash with future reserved word&quot;</dt> 
<dd>A handler for an attributes with an all-lowercase name was declared. An attribute with an all-lowercase name might have a meaning to Perl itself some day, even though most don't yet. Use a mixed-case attribute name, instead.</dd> 
<dt>&quot;Can't have two ATTR specifiers on one subroutine&quot;</dt> 
<dd>You just can't, okay? Instead, put all the specifications together with commas between them in a single ATTR(<i>specification</i>).</dd> 
<dt>&quot;Can't autotie a %s&quot;</dt> 
<dd>You can only declare autoties for types &quot;SCALAR&quot;, &quot;ARRAY&quot;, and &quot;HASH&quot;. They're the only things (apart from typeglobs -- which are not declarable) that Perl can tie.</dd> 
<dt>&quot;Internal error: %s symbol went missing&quot;</dt> 
<dd>Something is rotten in the state of the program. An attributed subroutine ceased to exist between the point it was declared and the point at which its attribute handler(s) would have been called.</dd> 
<dt>&quot;Won't be able to apply END handler&quot;</dt> 
<dd>You have defined an END handler for an attribute that is being applied to a lexical variable. Since the variable may not be available during END this won't happen.</dd>
</dl> <h2>AUTHOR</h2>
<p>Damian Conway (damian@conway.org). The maintainer of this module is now Rafael Garcia-Suarez (rgarciasuarez@gmail.com).</p>
<p>Maintainer of the CPAN release is Steffen Mueller (smueller@cpan.org). Contact him with technical difficulties with respect to the packaging of the CPAN module.</p> <h2>BUGS</h2>
<p>There are undoubtedly serious bugs lurking somewhere in code this funky :-) Bug reports and other feedback are most welcome.</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre>         Copyright (c) 2001-2014, Damian Conway. All Rights Reserved.
       This module is free software. It may be used, redistributed
           and/or modified under the same terms as Perl itself.
</pre>
