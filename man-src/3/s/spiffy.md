---
title: "Spiffy(3)"
name: "spiffy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spiffy/"
description: "Spiffy – Spiffy Perl Interface Framework For You"
---

<p>Spiffy – Spiffy Perl Interface Framework For You</p> <h2>SYNOPSIS</h2>
<pre><code>    package Keen;
    use Spiffy -Base;
    field 'mirth';
    const mood =&gt; ':-)';
    sub happy {
        if ($self-&gt;mood eq ':-(') {
            $self-&gt;mirth(-1);
            print "Cheer up!";
        }
        super;
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Spiffy&quot; is a framework and methodology for doing object oriented (OO) programming in Perl. Spiffy combines the best parts of Exporter.pm, base.pm, mixin.pm and SUPER.pm into one magic foundation class. It attempts to fix all the nits and warts of traditional Perl OO, in a clean, straightforward and (perhaps someday) standard way.</p>
<p>Spiffy borrows ideas from other OO languages like Python, Ruby, Java and Perl 6. It also adds a few tricks of its own.</p>
<p>If you take a look on CPAN, there are a ton of OO related modules. When starting a new project, you need to pick the set of modules that makes most sense, and then you need to use those modules in each of your classes. Spiffy, on the other hand, has everything you'll probably need in one module, and you only need to use it once in one of your classes. If you make Spiffy.pm the base class of the basest class in your project, Spiffy will automatically pass all of its magic to all of your subclasses. You may eventually forget that you're even using it!</p>
<p>The most striking difference between Spiffy and other Perl object oriented base classes, is that it has the ability to export things. If you create a subclass of Spiffy, all the things that Spiffy exports will automatically be exported by your subclass, in addition to any more things that you want to export. And if someone creates a subclass of your subclass, all of those things will be exported automatically, and so on. Think of it as &quot;Inherited Exportation&quot;, and it uses the familiar Exporter.pm specification syntax.</p>
<p>To use Spiffy or any subclass of Spiffy as a base class of your class, you specify the &quot;-base&quot; argument to the &quot;use&quot; command.</p>

<pre>    use MySpiffyBaseModule -base;
</pre>
<p>You can also use the traditional &quot;use base 'MySpiffyBaseModule';&quot; syntax and everything will work exactly the same. The only caveat is that Spiffy.pm must already be loaded. That's because Spiffy rewires base.pm on the fly to do all the Spiffy magics.</p>
<p>Spiffy has support for Ruby-like mixins with Perl6-like roles. Just like &quot;base&quot; you can use either of the following invocations:</p>

<pre>    use mixin 'MySpiffyBaseModule';
    use MySpiffyBaseModule -mixin;
</pre>
<p>The second version will only work if the class being mixed in is a subclass of Spiffy. The first version will work in all cases, as long as Spiffy has already been loaded.</p>
<p>To limit the methods that get mixed in, use roles. (Hint: they work just like an Exporter list):</p>

<pre>    use MySpiffyBaseModule -mixin =&gt; qw(:basics x y !foo);
</pre>
<p>In object oriented Perl almost every subroutine is a method. Each method gets the object passed to it as its first argument. That means practically every subroutine starts with the line:</p>

<pre>    my $self = shift;
</pre>
<p>Spiffy provides a simple, optional filter mechanism to insert that line for you, resulting in cleaner code. If you figure an average method has 10 lines of code, that's 10% of your code! To turn this option on, you just use the &quot;- Base&quot; option instead of the &quot;-base&quot; option, or add the &quot;-selfless&quot; option. If source filtering makes you queazy, don't use the feature. I personally find it addictive in my quest for writing squeaky clean, maintainable code.</p>
<p>A useful feature of Spiffy is that it exports two functions: &quot;field&quot; and &quot;const&quot; that can be used to declare the attributes of your class, and automatically generate accessor methods for them. The only difference between the two functions is that &quot;const&quot; attributes can not be modified; thus the accessor is much faster.</p>
<p>One interesting aspect of OO programming is when a method calls the same method from a parent class. This is generally known as calling a super method. Perl's facility for doing this is butt ugly:</p>

<pre>    sub cleanup {
        my $self = shift;
        $self-&gt;scrub;
        $self-&gt;SUPER::cleanup(@_);
    }
</pre>
<p>Spiffy makes it, er, super easy to call super methods. You just use the &quot;super&quot; function. You don't need to pass it any arguments because it automatically passes them on for you. Here's the same function with Spiffy:</p>

<pre>    sub cleanup {
        $self-&gt;scrub;
        super;
    }
</pre>
<p>Spiffy has a special method for parsing arguments called &quot;parse_arguments&quot;, that it also uses for parsing its own arguments. You declare which arguments are boolean (singletons) and which ones are paired, with two special methods called &quot;boolean_arguments&quot; and &quot;paired_arguments&quot;. Parse arguments pulls out the booleans and pairs and returns them in an anonymous hash, followed by a list of the unmatched arguments.</p>
<p>Finally, Spiffy can export a few debugging functions &quot;WWW&quot;, &quot;XXX&quot;, &quot;YYY&quot; and &quot;ZZZ&quot;. Each of them produces a YAML dump of its arguments. WWW warns the output, XXX dies with the output, YYY prints the output, and ZZZ confesses the output. If YAML doesn't suit your needs, you can switch all the dumps to Data::Dumper format with the &quot;-dumper&quot; option.</p>
<p>That's Spiffy!</p> <h2>EXPORTING</h2>
<p>Spiffy implements a completely new idea in Perl. Modules that act both as object oriented classes and that also export functions. But it takes the concept of Exporter.pm one step further; it walks the entire @ISA path of a class and honors the export specifications of each module. Since Spiffy calls on the Exporter module to do this, you can use all the fancy interface features that Exporter has, including tags and negation.</p>
<p>Spiffy considers all the arguments that don't begin with a dash to comprise the export specification.</p>

<pre>    package Vehicle;
    use Spiffy -base;
    our $SERIAL_NUMBER = 0;
    our @EXPORT = qw($SERIAL_NUMBER);
    our @EXPORT_BASE = qw(tire horn);
    package Bicycle;
    use Vehicle -base, '!field';
    $self-&gt;inflate(tire);
</pre>
<p>In this case, &quot;Bicycle-&gt;isa('Vehicle')&quot; and also all the things that &quot;Vehicle&quot; and &quot;Spiffy&quot; export, will go into &quot;Bicycle&quot;, except &quot;field&quot;.</p>
<p>Exporting can be very helpful when you've designed a system with hundreds of classes, and you want them all to have access to some functions or constants</p>

<pre>      or variables. Just export them in your main base class and every subclass
</pre>
<p>will get the functions they need.</p>
<p>You can do almost everything that Exporter does because Spiffy delegates the job to Exporter (after adding some Spiffy magic). Spiffy offers a @EXPORT_BASE variable which is like @EXPORT, but only for usages that use &quot;-base&quot;.</p> <h2>MIXINS &amp; ROLES</h2>
<p>If you've done much OO programming in Perl you've probably used Multiple Inheritance (MI), and if you've done much MI you've probably run into weird problems and headaches. Some languages like Ruby, attempt to resolve MI issues using a technique called mixins. Basically, all Ruby classes use only Single Inheritance (SI), and then <i>mixin</i> functionality from other modules if they need to.</p>
<p>Mixins can be thought of at a simplistic level as <i>importing</i> the methods of another class into your subclass. But from an implementation standpoint that's not the best way to do it. Spiffy does what Ruby does. It creates an empty anonymous class, imports everything into that class, and then chains the new class into your SI ISA path. In other words, if you say:</p>

<pre>    package AAA;
    use BBB -base;
    use CCC -mixin;
    use DDD -mixin;
</pre>
<p>You end up with a single inheritance chain of classes like this:</p>

<pre>    AAA &lt;&lt; AAA-DDD &lt;&lt; AAA-CCC &lt;&lt; BBB;
</pre>
<p>&quot;AAA-DDD&quot; and &quot;AAA-CCC&quot; are the actual package names of the generated classes. The nice thing about this style is that mixing in CCC doesn't clobber any methods in AAA, and DDD doesn't conflict with AAA or CCC either. If you mixed in a method in CCC that was also in AAA, you can still get to it by using &quot;super&quot;.</p>
<p>When Spiffy mixes in CCC, it pulls in all the methods in CCC that do not begin with an underscore. Actually it goes farther than that. If CCC is a subclass it will pull in every method that CCC &quot;can&quot; do through inheritance. This is very powerful, maybe too powerful.</p>
<p>To limit what you mixin, Spiffy borrows the concept of Roles from Perl6. The term role is used more loosely in Spiffy though. It's much like an import list that the Exporter module uses, and you can use groups (tags) and negation. If the first element of your list uses negation, Spiffy will start with all the methods that your mixin class can do.</p>

<pre>    use EEE -mixin =&gt; qw(:tools walk !run !:sharp_tools);
</pre>
<p>In this example, &quot;walk&quot; and &quot;run&quot; are methods that EEE can do, and &quot;tools&quot; and &quot;sharp_tools&quot; are roles of class EEE. How does class EEE define these roles? It very simply defines methods called &quot;_role_tools&quot; and &quot;_role_sharp_tools&quot; which return lists of more methods. (And possibly other roles!) The neat thing here is that since roles are just methods, they too can be inherited. Take <b>that</b> Perl6!</p> <h2>FILTERING</h2>
<p>By using the &quot;-Base&quot; flag instead of &quot;-base&quot; you never need to write the line:</p>

<pre>    my $self = shift;
</pre>
<p>This statement is added to every subroutine in your class by using a source filter. The magic is simple and fast, so there is litte performance penalty for creating clean code on par with Ruby and Python.</p>

<pre>    package Example;
    use Spiffy -Base;
    sub crazy {
        $self-&gt;nuts;
    }
    sub wacky { }
    sub new() {
        bless [], shift;
    }
</pre>
<p>is exactly the same as:</p>

<pre>    package Example;
    use Spiffy -base;
    use strict;use warnings;
    sub crazy {my $self = shift;
        $self-&gt;nuts;
    }
    sub wacky {my $self = shift; }
    sub new {
        bless [], shift;
    }
    ;1;
</pre>
<p>Note that the empty parens after the subroutine &quot;new&quot; keep it from having a $self added. Also note that the extra code is added to existing lines to ensure that line numbers are not altered.</p>
<p>&quot;-Base&quot; also turns on the strict and warnings pragmas, and adds that annoying '1;' line to your module.</p> <h2>PRIVATE METHODS</h2>
<p>Spiffy now has support for private methods when you use the '-Base' filter mechanism. You just declare the subs with the &quot;my&quot; keyword, and call them with a '$' in front. Like this:</p>

<pre>    package Keen;
    use SomethingSpiffy -Base;
    # normal public method
    sub swell {
        $self-&gt;$stinky;
    }
    # private lexical method. uncallable from outside this file.
    my sub stinky {
        ...
    }
</pre> <h2>SPIFFY DEBUGGING</h2>
<p>The XXX function is very handy for debugging because you can insert it almost anywhere, and it will dump your data in nice clean YAML. Take the following statement:</p>

<pre>    my @stuff = grep { /keen/ } $self-&gt;find($a, $b);
</pre>
<p>If you have a problem with this statement, you can debug it in any of the following ways:</p>

<pre>    XXX my @stuff = grep { /keen/ } $self-&gt;find($a, $b);
    my @stuff = XXX grep { /keen/ } $self-&gt;find($a, $b);
    my @stuff = grep { /keen/ } XXX $self-&gt;find($a, $b);
    my @stuff = grep { /keen/ } $self-&gt;find(XXX $a, $b);
</pre>
<p>XXX is easy to insert and remove. It is also a tradition to mark uncertain areas of code with XXX. This will make the debugging dumpers easy to spot if you forget to take them out.</p>
<p>WWW and YYY are nice because they dump their arguments and then return the arguments. This way you can insert them into many places and still have the code run as before. Use ZZZ when you need to die with both a YAML dump and a full stack trace.</p>
<p>The debugging functions are exported by default if you use the &quot;-base&quot; option, but only if you have previously used the &quot;-XXX&quot; option. To export all 4 functions use the export tag:</p>

<pre>    use SomeSpiffyModule ':XXX';
</pre>
<p>To force the debugging functions to use Data::Dumper instead of YAML:</p>

<pre>    use SomeSpiffyModule -dumper;
</pre> <h2>SPIFFY FUNCTIONS</h2>
<p>This section describes the functions the Spiffy exports. The &quot;field&quot;, &quot;const&quot;, &quot;stub&quot; and &quot;super&quot; functions are only exported when you use the &quot;-base&quot; or &quot;-Base&quot; options.</p>
<dl> 
<dt>field</dt> 
<dd>Defines accessor methods for a field of your class:  <pre>    package Example;
    use Spiffy -Base;
    field 'foo';
    field bar =&gt; [];
    sub lalala {
        $self-&gt;foo(42);
        push @{$self-&gt;{bar}}, $self-&gt;foo;
    }
    </pre> <p>The first parameter passed to &quot;field&quot; is the name of the attribute being defined. Accessors can be given an optional default value. This value will be returned if no value for the field has been set in the object.</p> </dd> 
<dt>const</dt> 
<dd> <pre>    const bar =&gt; 42;
    </pre> <p>The &quot;const&quot; function is similar to &lt;field&gt; except that it is immutable. It also does not store data in the object. You probably always want to give a &quot;const&quot; a default value, otherwise the generated method will be somewhat useless.</p> </dd> 
<dt>stub</dt> 
<dd> <pre>    stub 'cigar';
    </pre> <p>The &quot;stub&quot; function generates a method that will die with an appropriate message. The idea is that subclasses must implement these methods so that the stub methods don't get called.</p> </dd> 
<dt>super</dt> 
<dd>If this function is called without any arguments, it will call the same method that it is in, higher up in the ISA tree, passing it all the same arguments. If it is called with arguments, it will use those arguments with $self in the front. In other words, it just works like you'd expect.  <pre>    sub foo {
        super;             # Same as $self-&gt;SUPER::foo(@_);
        super('hello');    # Same as $self-&gt;SUPER::foo('hello');
        $self-&gt;bar(42);
    }
    sub new() {
        my $self = super;
        $self-&gt;init;
        return $self;
    }
    </pre> <p>&quot;super&quot; will simply do nothing if there is no super method. Finally, &quot;super&quot; does the right thing in AUTOLOAD subroutines.</p> </dd>
</dl> <h2>METHODS</h2>
<p>This section lists all of the methods that any subclass of Spiffy automatically inherits.</p>
<dl> 
<dt>mixin</dt> 
<dd>A method to mixin a class at runtime. Takes the same arguments as &quot;use mixin ...&quot;. Makes the target class a mixin of the caller.  <pre>    $self-&gt;mixin('SomeClass');
    $object-&gt;mixin('SomeOtherClass' =&gt; 'some_method');
    </pre> </dd> 
<dt>parse_arguments</dt> 
<dd>This method takes a list of arguments and groups them into pairs. It allows for boolean arguments which may or may not have a value (defaulting to 1). The method returns a hash reference of all the pairs as keys and values in the hash. Any arguments that cannot be paired, are returned as a list. Here is an example:  <pre>    sub boolean_arguments { qw(-has_spots -is_yummy) }
    sub paired_arguments { qw(-name -size) }
    my ($pairs, @others) = $self-&gt;parse_arguments(
        'red', 'white',
        -name =&gt; 'Ingy',
        -has_spots =&gt;
        -size =&gt; 'large',
        'black',
        -is_yummy =&gt; 0,
    );
    </pre> <p>After this call, $pairs will contain:</p>  <pre>    {
        -name =&gt; 'Ingy',
        -has_spots =&gt; 1,
        -size =&gt; 'large',
        -is_yummy =&gt; 0,
    }
    </pre> <p>and @others will contain 'red', 'white', and 'black'.</p> </dd> 
<dt>boolean_arguments</dt> 
<dd>Returns the list of arguments that are recognized as being boolean. Override this method to define your own list.</dd> 
<dt>paired_arguments</dt> 
<dd>Returns the list of arguments that are recognized as being paired. Override this method to define your own list.</dd>
</dl> <h2>ARGUMENTS</h2>
<p>When you &quot;use&quot; the Spiffy module or a subclass of it, you can pass it a list of arguments. These arguments are parsed using the &quot;parse_arguments&quot; method described above. The special argument &quot;-base&quot;, is used to make the current package a subclass of the Spiffy module being used.</p>
<p>Any non-paired parameters act like a normal import list; just like those used with the Exporter module.</p> <h2>USING SPIFFY WITH BASE.PM</h2>
<p>The proper way to use a Spiffy module as a base class is with the &quot;-base&quot; parameter to the &quot;use&quot; statement. This differs from typical modules where you would want to &quot;use base&quot;.</p>

<pre>    package Something;
    use Spiffy::Module -base;
    use base 'NonSpiffy::Module';
</pre>
<p>Now it may be hard to keep track of what's Spiffy and what is not. Therefore Spiffy has actually been made to work with base.pm. You can say:</p>

<pre>    package Something;
    use base 'Spiffy::Module';
    use base 'NonSpiffy::Module';
</pre>
<p>&quot;use base&quot; is also very useful when your class is not an actual module (a separate file) but just a package in some file that has already been loaded. &quot;base&quot; will work whether the class is a module or not, while the &quot;-base&quot; syntax cannot work that way, since &quot;use&quot; always tries to load a module.</p> <h3>base.pm Caveats</h3>
<p>To make Spiffy work with base.pm, a dirty trick was played. Spiffy swaps &quot;base::import&quot; with its own version. If the base modules are not Spiffy, Spiffy calls the original base::import. If the base modules are Spiffy, then Spiffy does its own thing.</p>
<p>There are two caveats.</p>
<dl> 
<dt>Spiffy must be loaded first.</dt> 
<dd>If Spiffy is not loaded and &quot;use base&quot; is invoked on a Spiffy module, Spiffy will die with a useful message telling the author to read this documentation. That's because Spiffy needed to do the import swap beforehand. <p>If you get this error, simply put a statement like this up front in your code:</p>  <pre>    use Spiffy ();
    </pre> </dd> 
<dt>No Mixing</dt> 
<dd>&quot;base.pm&quot; can take multiple arguments. And this works with Spiffy as long as all the base classes are Spiffy, or they are all non-Spiffy. If they are mixed, Spiffy will die. In this case just use separate &quot;use base&quot; statements.</dd>
</dl> <h2>SPIFFY TODO LIST</h2>
<p>Spiffy is a wonderful way to do OO programming in Perl, but it is still a work in progress. New things will be added, and things that don't work well, might be removed.</p> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004-2014. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
