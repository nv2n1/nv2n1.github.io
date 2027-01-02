---
title: "Badger::Class(3)"
name: "badger-class"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-class/"
description: "Badger::Class – class metaprogramming module"
---

<p>Badger::Class – class metaprogramming module</p> <h2>SYNOPSIS</h2>
<pre><code>    # composing a new module
    package Your::Module;
    use Badger::Class
        base        =&gt; 'Badger::Base',  # define base class(es)
        version     =&gt; 1.00,            # sets $VERSION
        debug       =&gt; 0,               # sets $DEBUG
        throws      =&gt; 'wobbler',       # sets $THROWS error type
        import      =&gt; 'class',         # import class() subroutine
        utils       =&gt; 'blessed params',# imports from Badger::Utils
        codec       =&gt; 'storable',      # imports from Badger::Codecs
        codecs      =&gt; 'base64 utf8'    # codecs do encode/decode
        constants   =&gt; 'TRUE FALSE',    # imports from Badger::Constants
        constant    =&gt; {                # define your own constants
            pi      =&gt; 3.14,
            e       =&gt; 2.718,
        },
        words       =&gt; 'yes no quit',   # define constant words
        accessors   =&gt; 'foo bar',       # create accessor methods
        mutators    =&gt; 'wiz bang',      # create mutator methods
        as_text     =&gt; 'text',          # auto-stringify via text() method
        is_true     =&gt; 1,               # overload boolean operator
        overload    =&gt; {                # overload other operators
            '&gt;'     =&gt; 'more_than',
            '&lt;'     =&gt; 'less_than',
        },
        vars        =&gt; {
            '$FOO'  =&gt; 'Hello World',   # defines $FOO package var
            '@BAR'  =&gt; [10,20,30],      # defines @BAR
            '%BAZ'  =&gt; {x=&gt;10, y=&gt;20},  # defines %BAZ
            # leading '$' is optional for scalar package vars
            WIZ     =&gt; 'Hello World',   # defines $WIZ as scalar value
            WAZ     =&gt; [10,20,30],      # defines $WAZ as list ref
            WOZ     =&gt; {a=&gt;10,y=&gt;20},   # defines $WOZ as hash ref
            WUZ     =&gt; sub { ... },     # defines $WUZ as code ref
        },
        methods     =&gt; {                # create/bind methods
            wam     =&gt; sub { ... },
            bam     =&gt; sub { ... },
        },
        exports     =&gt; {                # exports via Badger::Exporter
            all     =&gt; '$X $Y wibble',  # like @EXPORTS
            any     =&gt; '$P $Q pi e',    # like @EXPORT_OK
            tags    =&gt; {                # like %EXPORT_TAGS
                xy  =&gt; '$X $Y',         #   NOTE: 'X Y Z' is syntactic
                pq  =&gt; '$P $Q',         #   sugar for ['X', 'Y', 'Z']
            },
            hooks   =&gt; {                # export hooks - this synopsis
                one =&gt; sub { ... },     # shows the various hooks that
                two =&gt; sub { ... },     # Badger::Class defines: base,
            },                          # version, debug, etc.
        },
        messages    =&gt; {                # define messages, e.g. for
            missing =&gt; 'Not found: %s', # errors, warnings, prompts, etc.
            have_u  =&gt; 'Have you %s my %s?',
            volume  =&gt; 'This %s goes up to %s',
        };                              # Phew!
    # the rest of your module follows...
    our $X = 10;
    our $Y = 20;
    sub whatever { ... }
    # Other Badger::Class tricks
    use Badger::Class 'class';
    # compose a new class on the fly
    class('Amplifier')
        -&gt;base('Badger::Base')
        -&gt;constant( max_volume =&gt; 10 )
        -&gt;methods( about =&gt; sub {
              "This amp goes up to " . shift-&gt;max_volume
          } );
    Amplifier-&gt;about;                   # This amp goes up to 10
    # when you need that push over the cliff...
    class('Nigels::Amplifier')
        -&gt;base('Amplifier')
        -&gt;constant( max_volume =&gt; 11 );
    Nigels::Amplifier-&gt;about;           # This amp goes up to 11</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Badger::Class&quot; is a class metaprogramming module. It provides methods for defining, extending and manipulating object classes and related metadata in a relatively clean and simple way.</p>
<p>Using the &quot;Badger::Class&quot; module will automatically enable the &quot;strict&quot; and &quot;warnings&quot; pragmata in your module (thx Moose!). No exceptions. No questions asked. No answers given. It's for your own good.</p> <h3>USING Badger::Class IMPORT HOOKS</h3>
<p>&quot;Badger::Class&quot; provides a number of import hooks that you can specify when you &quot;use&quot; the module. These are mapped to &quot;Badger::Class&quot; methods that perform various tasks to help in the construction of object classes.</p>
<p>For example, instead of writing something like this:</p>

<pre>    package Your::Module;
    use strict;
    use warnings;
    use base qw( Exporter Class::Base Class::Accessor::Fast );
    use constant {
        name =&gt; 'Badger',
        foo  =&gt; 'Nuts',
        bar  =&gt; 'Berries',
    };
    use Scalar::Util 'blessed';
    our $VERSION   = 3.14;
    our $DEBUG     = 0 unless defined $DEBUG;
    our @EXPORTS   = qw( name );
    our @EXPORT_OK = qw( foo bar );
    __PACKAGE__-&gt;mk_accessors(qw(nuts berries));
</pre>
<p>You can write something like this:</p>

<pre>    package Your::Module;
    use Badger::Class
        base      =&gt; 'Badger::Base',
        version   =&gt; 3.14,
        debug     =&gt; 0,
        accessors =&gt; 'nuts berries',
        utils     =&gt; 'blessed',
        constant  =&gt; {
            name  =&gt; 'Badger',
            foo   =&gt; 'Nuts',
            bar   =&gt; 'Berries',
        },
        exports   =&gt; {
            all   =&gt; 'name',
            any   =&gt; 'foo bar',
        };
</pre>
<p>There are a number of benefits to this approach. First and foremost, it allows you to forget about much of the messy detail typically involved in class housekeeping and adopt a more declarative style of programming. You don't have to worry about the details of exporting symbols, for example. Simply declare what the module exports and leave it up to the corresponding &quot;Badger::Class&quot; method to make sure that the Badger::Exporter module is added as a subclass and the right package variables are defined. This makes life easier for you and the code more robust by reducing the chances of you doing something silly. Thus, the job gets done quicker and you get to go home early where you can be as silly as you like in your own time.</p>
<p>Another benefit is that it brings a degree of consistency to your code. Having <i>more than one way to do it</i> is all well and good for the Perl community at large. However, it's not so good when you're writing the boilerplate code for a module and are forced to use five different ways (count 'em: subclassing, import flags, imported subroutines, package variables and class methods) in the space of ten lines of code.</p>
<p>&quot;Badger::Class&quot; allows you to do away with all that and use a single, uniform syntax to perform all (or most) of your class metaprogramming tasks. It allows you to collect similar code in one place where it's easy to read (when you want to) and easy to ignore (when you don't). Ask Schwern about the value of skimmable code if you don't agree that it's a Good Thing[tm].</p>
<p>IMPORTANT: if you have a non-trivial class declaration then you should add &quot;use strict&quot; and &quot;use warnings&quot; <i>before</i> you &quot;use Badger::Class&quot;. Although &quot;Badger::Class&quot; will enable them both in your module, the arguments passed to &quot;Badger::Class&quot; will be evaluated before &quot;strict&quot; and &quot;warnings&quot; get enabled so any errors may go unreported.</p> <h3>CLASS METAPROGRAMMING</h3>
<p>The import hooks shown above are syntactic sugar. They're mapped to &quot;Badger::Class&quot; methods. You can call those methods yourself using the importable &quot;class&quot; subroutine.</p>

<pre>    package Your::Module;
    use Badger::Module 'class';     # import class subroutine
</pre>
<p>You can also specify this using the &quot;import&quot; parameter.</p>

<pre>    use Badger::Class import =&gt; 'class';
</pre>
<p>The &quot;class&quot; subroutine returns a &quot;Badger::Class&quot; object for the current package. (NOTE: we use the term <i>package</i> when we're talking specifically about Perl's symbol tables - but the term is generally synonymous with <i>class</i>).</p>
<p>A &quot;Badger::Class&quot; object provides a number of methods that allow you to modify the class. For example, you can add base classes, generate accessor and mutator methods, define exportable items, and so on.</p>

<pre>    class-&gt;version(3.14);           # define $VERSION
    class-&gt;base('Another::Class');  # add base class
    class-&gt;accessors('foo bar');    # generate accessors
    class-&gt;exports(                 # define exports
        all =&gt; '$X $Y',
    )
</pre>
<p>All the class metaprogramming methods return $self so that you can chain them together like this:</p>

<pre>    class-&gt;version(3.14)
         -&gt;base('Another::Class')
         -&gt;accessors('foo bar')
         -&gt;exports( all =&gt; '$X $Y' );
</pre>
<p>The above are the explicit equivalents of using the following import hooks.</p>

<pre>    use Badger::Class
        version   =&gt; 3.14,
        base      =&gt; 'Another::Class';
        accessors =&gt; 'foo bar',
        exports   =&gt; {
            all   =&gt; '$X $Y',
        };
</pre>
<p>One important benefit of using import hooks is that the methods are called at compile time. That means that any symbols defined by the hooks/methods will be available immediately. For example, the debug hook and corresponding <b>debug()</b> method defines a $DEBUG variable (amongst other things).</p>

<pre>    use Badger::Class
        debug =&gt; 0;
    # no need to declare 'our $DEBUG' - the above import hook did that
    print $DEBUG;           # 0
</pre>
<p>You can also use the class subroutine to modify remote classes, i.e. classes other than the current one.</p>

<pre>    class-&gt;('Existing::Class')-&gt;methods(
        wiz =&gt; sub {
            # new wiz() method for Existing::Class
        }
    );
</pre>
<p>You can construct entirely new classes on-the-fly.</p>

<pre>    class('Amplifier')
        -&gt;base('Badger::Base')
        -&gt;constant( max_volume =&gt; 10 )
        -&gt;methods( about =&gt; sub {
              &quot;This amp goes up to &quot; . shift-&gt;max_volume
          } );
    Amplifier-&gt;about;                   # This amp goes up to 10
</pre>
<p>And subclasses of your new subclasses.</p>

<pre>    class('Nigels::Amplifier')
        -&gt;base('Amplifier')
        -&gt;constant( max_volume =&gt; 11 );
    Nigels::Amplifier-&gt;about;           # This amp goes up to 11
</pre>
<p>Being able to define new class on the fly using nothing more than a handful of methods is really quite useful. You can take an existing class, subclass it, tweak it, attach some custom methods, instantiate it and then call a method on it, all in a single expression. You don't need to use any Perl statements or keywords to get the job done, so there's no need to &quot;eval&quot; any code (this should make you feel warm and fuzzy in that special Badger place if auto-generating classes is your thing).</p> <h3>CLASS INSPECTION</h3>
<p>The &quot;Badger::Class&quot; object provides a number of methods for inspecting and manipulating the current class. For example, there are methods to set and get package variables for class.</p>

<pre>    class-&gt;var( X =&gt; 10 );          # same as: $X = 10
    class-&gt;var('X');                # same as: $X
</pre>
<p>In this simple example, the effect is exactly the same as modifying the $X <i>package</i> variable directly. However, this method (and related methods) provides an abstraction of <i>class</i> variables that works correctly with respect to subclassing. That is, accessing a <i>class</i> variable in a subclass of &quot;Your::Module&quot; will resolve to the <i>package</i> variable in the subclass, rather than the base class. If instead you write $X then you'll always get the variable in the base class package (which may be what you want, of course).</p>
<p>A form of inheritance for class variables can be implemented using the <b>any_var()</b> method. This looks for a package variable in the current class or in any of the base classes.</p>

<pre>    class-&gt;any_var('X');            # $X with @ISA inheritance
</pre>
<p>This idiom is particularly useful to provide default values for a class that you might want to re-define later in a subclass. We'll look at some examples of that shortly.</p> <h3>SUBCLASSING Badger::Class</h3>
<p>The Badger::Class module can itself be subclassed, allowing you to create more specialised class metaprogramming modules to suit your own needs. For a simple example, you can create a class module for a particular project that hooks into your own modules that define constants, utility functions, and so on.</p>

<pre>    # defining a Badger::Class subclass...
    package My::Class;
    # ...using Badger::Class, of course
    use Badger::Class
        uber     =&gt; 'Badger::Class',
        constant =&gt; {
            CONSTANTS =&gt; 'My::Constants',
            UTILS     =&gt; 'My::Utils',
        };
</pre>
<p>The trick here is to use the &quot;uber&quot; hook instead of &quot;base&quot;. This is a special case that applies only when you're subclassing &quot;Badger::Class&quot; (or another module derived from &quot;Badger::Class&quot;). In addition to adding &quot;Badger::Class&quot; (or whatever class module you specify) as a base class of the current module, it also performs some extra magic to ensure that the <b>class()</b> and <b>classes()</b> subroutines return objects of your new class (e.g. &quot;My::Class&quot;) instead of &quot;Badger::Class&quot;. You don't need to worry too much about the details. Just use &quot;uber&quot; instead of &quot;base&quot; when you subclass a &quot;Badger::Class&quot; module and we'll take care of everything for you. See the <b>uber()</b> and <b>UBER()</b> methods for further details.</p>
<p>Once your class module is defined, you can use it to generate new classes for your application.</p>

<pre>    # defining classes using your new class module
    package My::Example;
    use My::Class
        version   =&gt;  2,                     # inherited Badger::Class options
        base      =&gt; 'My::Base',
        constants =&gt; 'black white blue',     # imported from My::Constants
        utils     =&gt; 'wibble frusset pouch'; # imported from My::Utils
</pre>
<p>You can easily create your own methods and corresponding import hooks to implement whatever metaprogramming functionality you require for a particular project. Here's a trivial example which defines a method to set a $FOO package variable in the target class.</p>

<pre>    package My::Class;
    use Badger::Class
        uber  =&gt; 'Badger::Class',
        hooks =&gt; 'foo';
    sub foo {
        my ($self, $value) = @_;
        $self-&gt;var( FOO =&gt; $value );
    }
</pre>
<p>Now you can use your class module with the &quot;foo&quot; import hook and it'll define the $FOO package variable at compile time.</p>

<pre>    package My::Example;
    use My::Class
        version =&gt;  3,
        base    =&gt; 'My::Base',
        foo     =&gt; 'Default foo value';
    print $FOO;     # Default foo value
</pre>
<p>Here's a slightly more advanced example which sets the $FOO package variable as above and additionally generates a foo() method in the target class. The foo() method being generated (not to be confused with the foo() method generating it) is a simple mutator method to get or set the &quot;$this-&gt;{foo}&quot; item. We use $this to represent the object in our target class that will have the the generated foo() method called against it to avoid confusion with the $self reference which is the &quot;Badger::Class&quot; metaprogramming object. If the method doesn't find a &quot;foo&quot; value set in $this then it uses the default value defined in the $FOO package variable.</p>

<pre>    package My::Class;
    use Badger::Class
        uber  =&gt; 'Badger::Class',
        hooks =&gt; 'foo';
    sub foo {                                   # metaprogramming method
        my ($self, $value) = @_;
        $self-&gt;var( FOO =&gt; $value );            # define $FOO pkg var
        $self-&gt;method(
            foo =&gt; sub {                        # generate foo() method
                my $this = shift;               # object in target class
                return @_
                    ? $this-&gt;{ foo } = shift    # set
                    : $this-&gt;{ foo }            # get
                   || $this-&gt;var('FOO');        # default
            }
        );
    }
</pre>
<p>It is a little confusing at first to have methods in one class generating methods in another, especially when they share the same name. However, it's probably <i>less</i> confusing than deliberating giving your generating and generated method different names. The &quot;hook&quot; mechanism shown above is deliberately simple, but you can roll your own more extensive mechanism using the Badger::Exporter (see the exports hook and <b>exports()</b> method) if you want to do something more advanced.</p> <h2>EXPORTABLE SUBROUTINES</h2>
<p>The subroutines listed in this section can be imported into your module in the usual way:</p>

<pre>    # single argument
    use Badger::Class 'class';
    # multiple arguments
    use Badger::Class 'class', 'CLASS';
</pre>
<p>You can also use the short form where multiple items are concatenated into a whitespace delimited string.</p>

<pre>    # single argument, multiple symbols
    use Badger::Class 'class CLASS';
</pre>
<p>We won't complain if you accidentally put commas between the items, either with or without whitespace following. It's such a common &quot;mistake&quot; to make (and one which is entirely unambiguous given that commas shouldn't ever be part of a symbol or module name) so we treat it as officially supported syntax.</p>

<pre>    # this is OK
    use Badger::Class 'class,CLASS';
    # so is this
    use Badger::Class 'class, CLASS';
</pre>
<p>You can also use the explicit &quot;import&quot; flag if you prefer:</p>

<pre>    # single argument
    use Badger::Class import =&gt; 'class';
    # single argument, multiple symbols
    use Badger::Class import =&gt; 'class CLASS';
    # multiple arguments
    use Badger::Class import =&gt; ['class', 'CLASS'];
</pre> <h3>BCLASS</h3>
<p>This constant subroutine is an alias for &quot;Badger::Class&quot;.</p> <h3>CLASS($pkg)</h3>
<p>This subroutine returns the class name (i.e. package) of the class or object it was called against, or the package of the caller if no argument is specified.</p>

<pre>    CLASS-&gt;method;          # same as __PACKAGE__-&gt;method
    $object-&gt;CLASS-&gt;method; # same as ref($object)-&gt;method
</pre>
<p>There's nothing special about the class name returned. It's just a plain text string. This is currently implemented as a runtime subroutine but will probably be changed at some point to be a compile-time constant subroutine.</p> <h3>class($pkg)</h3>
<p>This subroutine returns a &quot;Badger::Class&quot; object for the package name or object passed as an argument. If no argument is passed then it uses the package of the caller.</p>

<pre>    # Badger::Class object for current __PACKAGE__
    my $class = class;
    # Badger::Class object for another package
    my $class = class('Another::Class');
</pre>
<p>Be aware that the &quot;Badger::Class&quot; object returns the package name when stringified (i.e. printed, appended to another string, etc). That means that you can treat it like a string for most practical purposes, even though it's actually an object.</p>

<pre>    print class;            # Your::Module
</pre>
<p>You can also call &quot;class&quot; as an object method. Perl implicitly passes the object reference (traditionally called $self) as the first argument So the &quot;class&quot; subroutine Just Works[tm] and returns a &quot;Badger::Class&quot; object for the object's class.</p>

<pre>    package Your::Module;
    use Badger::Class 'class';
    sub introspect {
        my $self  = shift;          # object $self is first argument
        my $class = $self-&gt;class;   # same as class($self)
        # $class is an object, but gets auto-stringified to class name
        print &quot;I am a $class instance\n&quot;;
    }
</pre>
<p>One important thing to understand is that calling &quot;class&quot; as a method will always return the relevant class for the object. If $self is an instance of &quot;Your::Module&quot;, then you'll get a &quot;Badger::Class&quot; object for &quot;Your::Module&quot;.</p>

<pre>    my $ym = Your::Module-&gt;new;
    $ym-&gt;introspect;                # I am a Your::Module instance
</pre>
<p>However, if $self is an instance of a <i>subclass</i> of &quot;Your::Module&quot;, say, &quot;My::Module&quot;, then you'll get a &quot;Badger::Object&quot; back for &quot;My::Module&quot; instead.</p>

<pre>    package My::Module;
    use base 'Your::Module';
    package main;
    my $mm = My::Module-&gt;new;
    $mm-&gt;introspect;                # I am a My::Module instance
</pre>
<p>In this simple example it would have been just as easy to use &quot;ref&quot; to find out what kind of object we were dealing with, especially when all we're doing is printing the class name. However, things get more interesting when we combine that with the ability to inspect and define class variables.</p>
<p>Consider this base class module:</p>

<pre>    package Amplifier;
    use Badger::Class
        base        =&gt; 'Badger::Base',
        import      =&gt; 'class',
        get_methods =&gt; 'max_volume';
    our $MAX_VOLUME = 10;
    sub init {
        my ($self, $config) = @_;
        $self-&gt;{ volume     } = 0;   # start quietly
        $self-&gt;{ max_volume } = $config-&gt;{ max_volume }
            || $MAX_VOLUME;
        return $self;
    }
</pre>
<p>The init() method (see Badger::Base) looks for a &quot;max_volume&quot; setting in the configuration parameters, or defaults to the $MAX_VOLUME package variable.</p>

<pre>    my $amp = Amplifer-&gt;new;      # default max_volume: 10
</pre>
<p>So you're on ten here, all the way up, all the way up, all the way up, you're on ten on your guitar. Where can you go from there? Where? Nowhere. Exactly. What we do is, if we need that extra push over the cliff, you know what we do?</p>

<pre>    my $amp = Amplifier-&gt;new( max_volume =&gt; 11 );
</pre>
<p>Eleven. Exactly. One louder.</p>
<p>So far, so good. But what if we wanted to make this the default? Sure, we could make ten louder and make that be the top number, or we could remember to specify the &quot;max_volume&quot; parameter each time we use it. But let's assume we're working with temperamental artistes who will be too busy worrying about the quality of the backstage catering to think about checking their volume settings before they go on stage.</p>
<p>Thankfully we didn't hard-code the maximum volume but used the $MAX_VOLUME package variable instead. We can change it directly like this:</p>

<pre>    $Amplifier::MAX_VOLUME = 11;
</pre>
<p>Or using the class <b>var()</b> method (just to show you what the roundabout way looks like):</p>

<pre>    Amplifier-&gt;class-&gt;var( MAX_VOLUME =&gt; 11 );
</pre>
<p>Either way has the desired effect of changing the default maximum volume setting without having to go and edit the source code of the module.</p>
<p>The downside to this is that it is an all-encompassing change that will affect all future instances of &quot;Amplifier&quot; and any subclasses derived from it that don't define their own &quot;max_volume&quot; parameter explicitly.</p>
<p>But what if that's not what you want? What if you're playing a Jazz/Blues festival on the Isle of Lucy, for example, or performing a musical trilogy in D minor, the saddest of all keys? In that case you don't want to change <i>all</i> the amplifiers, just <i>some</i> of them.</p>
<p>This is the kind of problem that is easily solved by using inheritance. Your base class amplifier defines the default properties and behaviours for the <i>general case</i>, leaving subclasses to reimplement anything that needs changing for more <i>specific cases</i>. All the bits that don't get redefined by a subclass are automatically inherited from the base class.</p>
<p>The only problem is that Perl's limited OO model only applies inheritance to methods and not package variables. However, we can use the &quot;Badger::Class&quot; object to roll our own inheritance mechanism for package variables where needed.</p>
<p>Let's look again at the relevant line from the init() method where the &quot;max_volume&quot; is set:</p>

<pre>    $self-&gt;{ max_volume } = $config-&gt;{ max_volume }
        || $MAX_VOLUME;
</pre>
<p>Rather than accessing $MAX_VOLUME directly, we can instead use the class object to fetch the value of the $MAX_VOLUME class variable for us.</p>

<pre>    $self-&gt;{ max_volume } = $config-&gt;{ max_volume }
        || $self-&gt;class-&gt;var('MAX_VOLUME');
</pre>
<p>This will continue to work as before for all instances of &quot;Amplifer&quot;. It's a little more long-winded and involves an extra method call or two, but it has the benefit of working correctly with respect to inheritance. That means we can now subclass &quot;Amplifier&quot; and define a different default value for $MAX_VOLUME.</p>

<pre>    package Nigels::Amplifier;
    use base 'Amplifier';
    our $VOLUME = 11;
</pre>
<p>The init() method will now look for the $MAX_VOLUME variable in our subclass package (&quot;Nigels::Amplifier&quot;) instead of the base class package (&quot;Amplifier&quot;).</p>
<p>One further enhancement we can make is to use <b>any_var()</b> instead of <b>var()</b>.</p>

<pre>    $self-&gt;{ max_volume } = $config-&gt;{ max_volume }
        || $self-&gt;class-&gt;any_var('MAX_VOLUME');
</pre>
<p>If you don't define a new $MAX_VOLUME class variable in the subclass then any_var() will walk upwards through all the base classes until it finds one that does. The end result is that your class variables will appear to be inherited from super-class to sub-class.</p>
<p>It's worth stressing at this point that there isn't any <i>real</i> inheritance going on here with respect to package variables. Nothing is being copied or shuffled around to give your subclasses the package variables that they inherit from their base classes (except perhaps for the odd bit of internal caching for the sake of efficiency). Instead it's the &quot;Badger::Class&quot; object that is smart enough to go looking for package variables in all the right places, but only if you ask it to do so.</p>
<p>Accessing package variables via a method is obviously going to be slower than referencing them direct. The benefit comes from flexibility and ease of use (and it's generally better to optimise for programmer convenience unless you have good reason to do otherwise). In most real-world applications, performance is unlikely to be affected to any significant degree unless you're doing it often in a speed critical section of code. If this is an issue, then you can perform the more expensive variable lookup once when the object is initialised and cache the value(s) internally for other methods to use, as shown in the earlier examples with &quot;$self-&gt;{ max_volume }&quot;.</p> <h3>bclass($pkg)</h3>
<p>This is an alias for <b>class()</b> for those times where you've already got a method or subroutine called &quot;class&quot; defined in your module.</p> <h3>classes($pkg)</h3>
<p>This subroutine returns a list (in list context) or a reference to a list (in scalar context) of &quot;Badger::Class&quot; objects. As per <b>class()</b>, a package name or object reference should be passed as the first argument, either explicitly or implicitly by calling it as an object method.</p>
<p>The first Badger::Class object in the list returned represents the current class object, as would be returned by <b>class()</b>. Any further items in the list are Badger::Class objects representing all the base classes of the object. The order of base classes is determined by the <b>heritage()</b> method which implements a simplified variant of the C3 method resolution algorithm.</p> <h2>EXPORT HOOKS</h2>
<p>NOTE: The terms &quot;export hook&quot; and &quot;import hook&quot; refer to the same thing and can be used interchangeably. We typically use &quot;export hook&quot; from the perspective of the exporting module, and &quot;import hook&quot; from the perspective of the importing module.</p> <h3>base</h3>
<p>Allows you to define a base class or classes for the module. Multiple values can be specified by reference to an array or as a single whitespace delimited string.</p>

<pre>    # single base class
    use Badger::Class
        base =&gt; 'Your::Base';
    # multiple base classes as list reference
    use Badger::Class
        base =&gt; ['My::Base', 'Your::Base'];
    # multiple base classes as single string
    use Badger::Class
        base =&gt; 'My::Base Your::Base';
</pre>
<p>If you accidentally put commas between the names in the string then we'll silently ignore them instead of chastising you for it. We know what you mean.</p>

<pre>    # commas are allowed, with or without whitespace afterwards
    use Badger::Class
        base =&gt; 'My::Base,Your::Base, Another::Base';
</pre>
<p>See the <b>base()</b> method for further details.</p> <h3>mixin</h3>
<p>This can be used to mixin subroutines, methods and/or data from another module. It works in a similar way to the regular import/export mechanism.</p>

<pre>    package Your::Module;
    use Badger::Class
        mixin =&gt; 'Your::Mixin::Module';
</pre>
<p>You can specify multiple class using either a list reference or whitespace delimiter string, as per &quot;base&quot;.</p>

<pre>    package Your::Module;
    use Badger::Class
        mixin =&gt; 'My::Mixin::Module Your::Mixin::Module';
</pre>
<p>The modules that you're mixing in should declare the methods that they make available for mixing using the &quot;mixins&quot; hook or mixins() method.</p>
<p>See the <b>mixin()</b> method and Badger::Mixin for further details.</p> <h3>mixins</h3>
<p>This is used to declare the symbols that can be mixed into another module.</p>

<pre>    package Your::Mixin::Module;
    use Badger::Class
        mixins =&gt; '$NAME nuts berries';
    our $NAME = 'Badger';
    sub nuts    { return 'I like nuts' }
    sub berries { return 'I like berries' }
</pre>
<p>The $NAME package variable, and &quot;nuts&quot; and &quot;berries&quot; subroutines will be exported to any module that loads &quot;Your::Mixin::Module&quot; as a mixin.</p>

<pre>    package Your::Module;
    use Badger::Class
        mixin =&gt; 'Your::Mixin::Module';
    print $NAME;            # Badger
    print nuts();           # I like nuts
    print berries();        # I like berries
</pre>
<p>See the <b>mixins()</b> method and Badger::Mixin for further details.</p> <h3>version</h3>
<p>This can be used to declare a version number for your module. It defines the $VERSION package variable for you along with a &quot;VERSION&quot; constant subroutine that returns the same value.</p>

<pre>    package Your::Module;
    use Badger::Class
        version =&gt; 3.14;
    print $VERSION;                 # 3.14
    print  VERSION;                 # 3.14
    package main;
    print $Your::Module::VERSION;   # 3.14
    print  Your::Module-&gt;VERSION;   # 3.14
</pre>
<p>See the <b>version()</b> method for further details.</p> <h3>debug</h3>
<p>This can be used to define a $DEBUG package variable and debugging() subroutine that you can use to get or set its value. It is typically used in conjunction with the Badger::Base <b>debug()</b> method like so:</p>

<pre>    package Your::Module;
    use Badger::Class
        base  =&gt; 'Badger::Base',
        debug =&gt; 0;
    sub some_method {
        my $self = shift;
        $self-&gt;debug(&quot;Doing some_method()\n&quot;) if $DEBUG;
    }
</pre>
<p>See the <b>debug()</b> method and Badger::Debug for further details.</p> <h3>dumps</h3>
<p>This is a short-cut to the dumps export hook in Badger::Debug.</p> <h3>constant</h3>
<p>This can be used to define constants in your module.</p>

<pre>    package Your::Module;
    use Badger::Class
        constant =&gt; {
            name =&gt; 'Badger',
            food =&gt; 'Nuts and Berries',
        };
    print name;     # Badger
    print food;     # Nuts and Berries
</pre>
<p>In works just like the &quot;constant&quot; module in defining constant subroutines that return the specified value. Perl resolves these at compile time so they're very efficient.</p>
<p>Thanks to the wonders of Perl's loosely defined object system, you can call these subroutines as object methods. In this case they're not resolved at compile time so they're no more efficient than regular method calls. However they do provide a useful mechanism for defining constants that can be redefined by subclasses.</p>

<pre>    package Your::Amplifier;
    use Badger::Class
        constant =&gt; {
            max_volume =&gt; 10,
        };
    sub how_loud {
        my $self = shift;
        print &quot;This amp goes up to &quot;, $self-&gt;max_volume, &quot;\n&quot;;
    }
    package main;
    Your::Amplifier-&gt;how_loud;  # This amp goes up to 10
</pre>
<p>This module can now be subclassed with a new &quot;max_volume&quot; defined, like so:</p>

<pre>    package My::Amplifier;
    use Badger::Class
        base     =&gt; 'Your::Amplifier',
        constant =&gt; {
            max_volume =&gt; 11,
        };
    package main;
    My::Amplifier-&gt;how_loud;  # This amp goes up to 11
</pre>
<p>This provides an alternative to using package variables to define default configuration values for a module. The only limitation is that you can't change them once they're defined (although you can subclass the module and define a new constant). This limitation may be a Good Thing in some cases.</p>
<p>See the <b>constant()</b> method for further details.</p> <h3>constants</h3>
<p>This can be used to import one or more symbols from the Badger::Constants module (or a constants module of your choosing if you subclass &quot;Badger::Class&quot; as described above in &quot;SUBCLASSING Badger::Class&quot;).</p>

<pre>    use Badger::Class
        constants =&gt; 'ARRAY TRUE FALSE';
    sub is_this_an_array_ref {
        my $thingy = shift;
        return ref $thingy eq ARRAY ? TRUE : FALSE;
    }
</pre>
<p>See the <b>constants()</b> method and Badger::Constants for further details.</p> <h3>words</h3>
<p>This is a short-cut for defining a number of single-word constants.</p>

<pre>    use Badger::Class
        words =&gt; 'yes no';
    print yes;          # yes
    print no;           # no
</pre>
<p>Defining constants for frequently used words is a good thing because it eliminates the chance of misspelling. If you misspell the name of a constant then Perl will raise an error giving you immediate notification of the problem. On the other hand, if you misspell a word in a string, then the chances are you won't find out until you next run your extensive test suite. You do have an extensive test suite don't you?</p>

<pre>    use Badger::Class
        words =&gt; 'inclusive exclusive';
    sub do_something_goodly {
        my ($self, $params) = @_;
        # PASS: Perl throws an error about 'incluvise' bareword
        if ($params-&gt;{ mode } eq incluvise) {
            ...
        }
    }
    sub do_something_badly {
        my ($self, $params) = @_;
        # FAIL: Perl does what you tell it and has no way of
        # spotting your typo
        if ($params-&gt;{ mode } eq 'incluvise') {
            ...
        }
    }
</pre> <h3>vars</h3>
<p>This allows you to pre-define one or more package variables. It works rather like the vars module.</p>

<pre>    use Badger::Class
        vars =&gt; '$FOO @BAR %BAZ';
</pre>
<p>It also allows you to provide values for variables, like so:</p>

<pre>    use Badger::Class
        vars =&gt; {
            '$FOO' =&gt; 'Hello World',
            '@BAR' =&gt; [1.618,2.718,3.142],
            '%BAZ' =&gt; { x=&gt;10, y=&gt;20 },
        };
</pre>
<p>See the <b>vars()</b> method for further information.</p> <h3>exports</h3>
<p>This allows you to declare the symbols that your module can export.</p>

<pre>    use Badger::Class
        exports =&gt; {
            all =&gt; 'foo bar',
            any =&gt; 'baz bam',
        };
</pre>
<p>See the <b>exports()</b> method and Badger::Exporter for further details.</p> <h3>throws</h3>
<p>This can be used to set the $THROWS package variable, as used by the error handling mechanism in Badger::Base.</p>

<pre>    package Your::Module;
    use Badger::Class
        base   =&gt; 'Badger::Base',
        throws =&gt; 'oh.noes';
    package main;
    eval {
        Your::Module-&gt;error('something has gone wrong');
    };
    print $@;       # oh.noes error - something has gone wrong
</pre>
<p>See the <b>throws()</b> method and Badger::Base for further information.</p> <h3>messages</h3>
<p>This can be used to define a $MESSAGES package variable which references a hash array of message formats for use with the <b>message()</b> and related methods in Badger::Base</p>

<pre>    package Your::Module;
    use Badger::Class
        base     =&gt; 'Badger::Base',
        messages =&gt; {
            request =&gt; 'can i haz %s?',
            denied  =&gt; 'FAIL: NO %s 4U!!!',
        };
    package main;
    print Your::Module-&gt;message( request =&gt; 'cheezburger' );
                    # can i haz cheezburger?
    Your::Module-&gt;warn_msg( denied =&gt; 'cheezburger' );
                    # FAIL: NO cheezburger 4U!!!
</pre>
<p>See the <b>messages()</b> method and Badger::Base for further details.</p> <h3>utils</h3>
<p>This can be used to import symbols from the Badger::Utils module. This defines a number of its own utility functions, as well as providing access to a number of functions from Scalar::Util. (NOTE: only a limited number of functions from Scalar::Util at present but I plan to make Badger::Utils delegate to any symbols in any of the *::Util modules).</p>

<pre>    use Badger::Class
        utils =&gt; 'blessed xprintf';
    sub welcome {
        my ($self, $name) = @_;
        $name = $name-&gt;get_name
            if blessed $name &amp;&amp; $name-&gt;can('get_name');
        xprintf('Hello %s!', $name);
    }
</pre>
<p>See the <b>utils()</b> method and Badger::Utils for further details.</p> <h3>config</h3>
<p>This can be used to define configuration options for your module. It delegates to the Badger::Class::Config module.</p>

<pre>    package Your::Module;
    use Badger::Class
        base      =&gt; 'Badger::Base',
        accessors =&gt; 'foo bar baz wig woot toot zoot zang',
        config    =&gt; [
            'foo',                      # optional item
            'bar!',                     # mandatory item
            'baz=42',                   # item with default
            'wig|wam|bam',              # item with aliases
            'woot|pkg:WOOT',            # fallback to $WOOT pkg var
            'toot|class:WOOT',          # fallback to $WOOT class var
            'zoot|method:ZOOT',         # fallback to ZOOT() method/constant
            'zing|zang|pkg:ZING=99',    # combination of above
        ];
    sub init {
        my ($self, $config) = @_;
        # call the configure() method provided by the above
        $self-&gt;configure($config);
        return $self;
    }
</pre>
<p>The <b>configure()</b> method is exported into your module as a configuration method for initialising object instances. A $CONFIG package variable is also exported containing a reduced (i.e. optimised for performance) version of the configuration scheme which the <b>configure()</b> method uses.</p> <h3>codec</h3>
<p>This can be used to import a single codec from Badger::Codecs.</p>

<pre>    use Badger::Class
        codec =&gt; 'base64';
    my $encoded = encode('Some text');
    my $decoded = decode($encoded);
</pre>
<p>See the <b>codec()</b> method and Badger::Codecs for further details.</p> <h3>codecs</h3>
<p>This can be used to import multiple codecs from Badger::Codecs.</p>

<pre>    use Badger::Class
        codecs =&gt; 'base64 storable';
    my $encoded = encode_base64( encode_storable( $some_data ) );
    my $decoded = decode_storable( decode_base64( $encoded ) );
</pre>
<p>Codecs can be composed as a pipeline of other codecs. In the following example, we define a &quot;session&quot; codec which encodes data by first passing it through the &quot;storable&quot; codec (which uses the Storable freeze() subroutine) and then onto the &quot;base64&quot; codec (which uses the MIME::Base64 &quot;encode_base64&quot; subroutine).</p>

<pre>    use Badger::Class
        codecs =&gt; {
            session =&gt; 'base64+storable',
        };
    my $encoded = encode_session( $some_data );
    my $decoded = decode_session( $encoded );
</pre>
<p>In case you were wondering about the significance of this particular codec combination, the &quot;Storable&quot; module can generate NULL characters in the output stream which will make some databases (e.g. Postgres) choke. Adding a second level of Base 64 encoding solves the problem.</p>
<p>See the <b>codecs()</b> method and Badger::Codecs for further details.</p> <h3>methods</h3>
<p>This can be used to define methods for a class on-the-fly or patch existing subroutines or methods into a class.</p>

<pre>    use Badger::Class
        methods =&gt; {
            foo =&gt; sub { print &quot;This is the foo method&quot; },
            bar =&gt; \&amp;Some::Other::Method,
        };
</pre> <h3>alias</h3>
<p>This can be used to define aliases to existing methods.</p>

<pre>    use Badger::Class
        alias =&gt; {
            foo =&gt; \&amp;bar,
            baz =&gt; 'bam',
        };
</pre>
<p>See the <b>alias()</b> method for further details.</p> <h3>slots</h3>
<p>This can be used to define methods for list-based objects.</p>

<pre>    use Badger::Class
        slots =&gt; 'size colour object';
</pre>
<p>See the <b>slots()</b> method for further details.</p> <h3>accessors / get_methods</h3>
<p>This can be used to define simple read-only accessor methods for a class.</p>

<pre>    use Badger::Class
        accessors =&gt; 'foo bar';
</pre>
<p>You can use &quot;get_methods&quot; as an alias for &quot;accessors&quot; if you prefer.</p>

<pre>    use Badger::Class
        get_methods =&gt; 'foo bar';
</pre>
<p>See the <b>accessors()</b> method for further details.</p> <h3>mutators / set_methods</h3>
<p>This can be used to define simple read/write mutator methods for a class.</p>

<pre>    use Badger::Class
        mutators =&gt; 'foo bar';
</pre>
<p>You can use &quot;set_methods&quot; as an alias for &quot;mutators&quot; if you prefer.</p>

<pre>    use Badger::Class
        set_methods =&gt; 'foo bar';
</pre>
<p>See the <b>mutators()</b> method for further details.</p> <h3>hash_methods</h3>
<p>This can be used to define methods for accessing hash arrays inside an object</p>

<pre>    use Badger::Class
        hash_methods =&gt; 'users addresses';
</pre>
<p>See the <b>hash_methods()</b> method and the <b>hash()</b> method in Badger::Class::Methods for further information.</p> <h3>init_method</h3>
<p>This can be used to define an init() method for initialising an object. The constructed init() method stores the configuration data internally and calls each of the methods named.</p>

<pre>    use Badger::Class
        base        =&gt; 'Badger::Base',
        init_method =&gt; 'init_foo init_bar';
    sub init_foo {
        my ($self, $config) = @_;
        ...
    }
    sub init_bar {
        my ($self, $config) = @_;
        ...
    }
</pre>
<p>It is typically used in conjunction with the config hook which defines a configure() method.</p>

<pre>    use Badger::Class
        base        =&gt; 'Badger::Base',
        config      =&gt; 'x y',
        init_method =&gt; 'configure';
</pre>
<p>It can also be used to call initialisation methods inherited from base classes or imported from mixins.</p>

<pre>    use Badger::Class
        base        =&gt; 'My::Base1 My::Base2',
        init_method =&gt; 'init_base1 init_base2';
</pre>
<p>See the <b>init_method()</b> method and the <b>initialiser()</b> method in Badger::Class::Methods for further information.</p> <h3>auto_can</h3>
<p>This can be used to define a method that automatically generates other methods on demand.</p>

<pre>    use Badger::Class
        auto_can =&gt; 'auto_can';
    sub auto_can {
        my ($self, $name) = @_;
        return sub {
            my $self = shift;
            print &quot;This is the auto-generated $name method&quot;;
        }
    }
</pre>
<p>Now when you call an undefined method it will be generated on demand:</p>

<pre>    $object-&gt;foo;       # This is the auto-generated foo method
</pre>
<p>Your method doesn't have to be called auto_can(). You can call it anything you like.</p>

<pre>    use Badger::Class
        auto_can =&gt; 'method_maker';
    sub method_maker {
        my ($self, $name) = @_;
        #...etc...
    }
</pre>
<p>See the <b>auto_can()</b> method in Badger::Class::Methods for further information.</p> <h3>overload</h3>
<p>This can be used as a shortcut to the &quot;overload&quot; module to overload operators for your class.</p>

<pre>    use Badger::Class
        overload =&gt; {
            '&quot;&quot;'     =&gt; \&amp;text,
            bool     =&gt; sub { 1 },
            fallback =&gt; 1,
        };
</pre> <h3>as_text</h3>
<p>This is a shortcut to the &quot;overload&quot; module. It can be used to define an auto-stringification method that generates a text representation of your object. The method can be specified by name or as a code reference.</p>

<pre>    use Badger::Class
        as_text =&gt; 'your_text_method';
    sub your_text_method {
        my $self = shift;
        # your code
    }
</pre> <h3>is_true</h3>
<p>This is a shortcut to the &quot;overload&quot; module. It can be used to define an method that is used for boolean truth comparisons. This can be useful in conjunction with the as_text hook to ensure that an object reference always evaluates true, even if the auto-stringification method returns a string that Perl considers false (e.g. an empty string or 0).</p>

<pre>    use Badger::Class
        as_text =&gt; 'your_text_method',
        is_true =&gt; sub { 1 };           # always true
</pre>
<p>The method can be specified as a method name or code reference. For simple false/true values you can also specify 0 or 1 and leave it up to &quot;Badger::Class&quot; to alias it to an appropriate subroutine.</p>

<pre>    use Badger::Class
        as_text =&gt; 'your_text_method',
        is_true =&gt; 1;                   # always true
</pre> <h3>filesystem</h3>
<p>This can be used to load and import symbols from the Badger::Filesystem module.</p>

<pre>    use Badger::Class
        filesystem =&gt; 'Dir File';
    my $dir = Dir('/path/to/dir');
</pre>
<p>See the <b>filesystem()</b> method for further details.</p> <h3>uber</h3>
<p>This is a special case of the base hook which should be used when subclassing a &quot;Badger::Class&quot; class.</p>

<pre>    package Your::Class;
    use Badger::Class
        uber =&gt; 'Badger::Class';
</pre>
<p>See the <b>uber()</b> method for further details.</p> <h3>hooks</h3>
<p>This can be used by &quot;Badger::Class&quot; subclasses to define their own import hooks.</p>

<pre>    package Your::Class;
    use Badger::Class
        uber  =&gt; 'Badger::Class',
        hooks =&gt; 'foo bar';
</pre>
<p>See the <b>hooks()</b> method for further details.</p> <h2>METHODS</h2> <h3>new($package)</h3>
<p>Constructor method for a &quot;Badger::Class&quot; object. You shouldn't ever need to call this method directly. Use the <b>class()</b> subroutine instead.</p> <h3><b>name()</b> / <b>pkg()</b></h3>
<p>Returns the class (i.e. package) name.</p>

<pre>    print class-&gt;name;          # Your::Module
</pre>
<p>This method is called automatically whenever a &quot;Badger::Class&quot; object is stringified.</p>

<pre>    print class;                # Your::Module
</pre>
<p>The pkg() method is an alias for name() for those occasions when it reads better (for an entirely subjective definition of &quot;better&quot;).</p>

<pre>    print class-&gt;pkg;           # Your::Module
    class-&gt;pkg-&gt;new;            # Your::Module-&gt;new
</pre> <h3><b>parents()</b></h3>
<p>Returns the package names of the immediate parents (base classes) of an object class.</p> <h3><b>heritage()</b></h3>
<p>The <b>heritage()</b> method returns a list of &quot;Badger::Class&quot; objects representing each class in the inheritance chain, starting with the current class and continuing up through its superclasses.</p>
<p>It uses a simplified version of the C3 method resolution algorithm. See &quot;IMPLEMENTATION NOTES&quot; for further details if you're interested in that kind of thing.</p> <h3><b>id()</b></h3>
<p>This method returns a short string used to identify the object class. This is typically used for error reporting purposes if the object doesn't explicitly define an error type (see the throws configuration option and $THROWS package variable in Badger::Base).</p>
<p>It generates a lower case dotted representation of the class name, with the common base part removed (&quot;Badger::&quot; by default). For example a &quot;Badger::Example&quot; module would return &quot;example&quot; as an identifier, and &quot;Badger::Foo::Bar&quot; would return &quot;foo.bar&quot;.</p> <h3><b>base_id()</b></h3>
<p>This method returns &quot;Badger&quot; by default. It is used by the <b>id()</b> method to determine the common base part of a module name to remove when generating an identifier for error reporting.</p> <h3><b>instance()</b></h3>
<p>Method to create an instance of an object class. Delegates to the new() method for the class.</p> <h3><b>loaded()</b></h3>
<p>Returns true or false to indicate if the module class is loaded or not.</p> <h3><b>load()</b></h3>
<p>Loads the module class if not already loaded.</p> <h3><b>maybe_load()</b></h3>
<p>A wrapper around <b>load()</b> which catches any errors raised by the module not being found. It returns the module name if it was loaded correctly, a false value (0) if not. If the module was found but contained syntax errors then these will be throw as errors as usual.</p> <h2>CLASS VARIABLE METHODS</h2>
<p>These methods can be used to access and manipulate the symbol table for a class, to get and set regular package variables, and to work with inherited package variables (or <i>class variables</i> as we refer to them when used this way).</p> <h3><b>symbols()</b></h3>
<p>Returns a reference to the package symbol table for the class.</p>

<pre>    my $symbols = class-&gt;symbols;
</pre> <h3>symbol($name)</h3>
<p>Returns a symbol table entry for a particular name.</p>

<pre>    my $symbol = class-&gt;symbol('FOO');
</pre> <h3>import_symbol($name,$ref)</h3>
<p>Adds a new value to the symbol table.</p>

<pre>    # important a subroutine/method
    class-&gt;import_symbol(
        foo =&gt; sub { ... }
    );
    # importing a class variable
    class-&gt;import_symbol(
        BAR =&gt; \$bar,
    )
</pre> <h3>scalar_ref($name)</h3>
<p>Returns a reference to the SCALAR value for a name in the symbol table.</p>

<pre>    my $xref = class-&gt;scalar_ref('X');  # like: $xref = \$X;
</pre> <h3><b>array_ref()</b></h3>
<p>Returns a reference to the ARRAY value for a name in the symbol table.</p>

<pre>    my $xref = class-&gt;array_ref('X');   # like: $xref = \@X;
</pre> <h3><b>hash_ref()</b></h3>
<p>Returns a reference to the HASH value for a name in the symbol table.</p>

<pre>    my $xref = class-&gt;hash_ref('X');    # like: $xref = \%X;
</pre> <h3><b>code_ref()</b></h3>
<p>Returns a reference to the CODE value for a name in the symbol table.</p>

<pre>    my $xref = class-&gt;code_ref('X');    # like: $xref = \&amp;X;
</pre> <h3><b>glob_ref()</b></h3>
<p>Returns a reference to the GLOB value for a name in the symbol table.</p>

<pre>    my $xref = class-&gt;glob_ref('X');    # like: $xref = \*X;
</pre> <h3><b>scalar()</b></h3>
<p>Returns the SCALAR value for a name in the symbol table.</p>

<pre>    my $xvar = class-&gt;scalar('X');      # like: $xvar = $X;
</pre> <h3><b>array()</b></h3>
<p>Returns the ARRAY values for a name in the symbol table.</p>

<pre>    my @xvar = class-&gt;array('X');       # like: @xvar = @X;
</pre> <h3><b>hash()</b></h3>
<p>Returns the HASH values for a name in the symbol table.</p>

<pre>    my %xvar = class-&gt;hash('X');        # like: %xvar = %X;
</pre> <h3>var($name,$value)</h3>
<p>Method to get or set a scalar package variable. The leading &quot;$&quot; sigil is not required.</p>

<pre>    class-&gt;var( X =&gt; 10 );              # like: $X = 10
    class-&gt;var('X');                    # like: $X
</pre> <h3>var_default($name,$default)</h3>
<p>Method to get a scalar package variable. An optional default value can be provided in case the package variable is undefined.</p>

<pre>    class-&gt;var_default( X =&gt; 10 );      # like: $X || 10
</pre> <h3>any_var($name)</h3>
<p>Get the value of a scalar package variable in the current class or those of any of the base classes.</p>

<pre>    class-&gt;any_var('X');
</pre> <h3>any_var_in($names)</h3>
<p>Looks in the current package and those of the base classes for any of the scalar variables listed in $names. The first defined value is returned, or undef if none are defined.</p>
<p>Multiple arguments can be specified as a list, a reference to a list or a single string of whitespace delimiter variable names (without the leading &quot;$&quot; sigil).</p>

<pre>    class-&gt;any_var_in('X Y Z');
    class-&gt;any_var_in('X', 'Y', 'Z');
    class-&gt;any_var_in(['X', 'Y', 'Z']);
</pre> <h3>all_vars($name)</h3>
<p>Get all defined values of a package variable in the current package or any of the base classes. Returns a list of values in list context, or a reference to a list of values in scalar context.</p>

<pre>    @values = class-&gt;all_vars('X');     # list context returns list
    $values = class-&gt;all_vars('X');     # scalar context returns list ref
</pre> <h3>list_vars($name)</h3>
<p>This method return a reference to a list containing all the values defined in a particular class variable for the current class and all base classes. Package variables that reference a list will have their contents merged in.</p>

<pre>    package A;
    our $THINGS = ['Foo', 'Bar'];
    package B;
    our $THINGS = ['Baz', 'Bam'];
    package C;
    our $THINGS = 'Wibble';
    package main;
    C-&gt;list_vars('THINGS');     # ['Wibble', 'Baz', 'Bam', 'Foo', 'Bar']
</pre>
<p>Additional arguments may be passed which are merged into the start of the list.</p>

<pre>    B-&gt;list_vars('THINGS', 10, 20);
                                # [10, 20, 'Baz', 'Bam', 'Foo', 'Bar']
    B-&gt;list_vars('THINGS', [30, 40]);
                                # [30, 40, 'Baz', 'Bam', 'Foo', 'Bar']
</pre>
<p>This is typically used in object initialisation methods to merge any values specified as configuration parameters with those defined in package variables. These &quot;local&quot; configuration value are assumed to take precedence over package variables. Hence they appear at the start of the list rather than the end.</p>

<pre>    sub init {
        my ($self, $config) = @_;
        $self-&gt;{ things } = $self-&gt;class-&gt;list_vars(
            THINGS =&gt; $config-&gt;{ things }
        );
    }
</pre>
<p>An additional list reference of &quot;things&quot; can now be passed to the constructor method.</p>

<pre>    my $b = B-&gt;new( things =&gt; [10,20] );
</pre> <h3>hash_vars($name)</h3>
<p>Works like <b>list_vars()</b> but merges references to hash arrays into a single hash array. A warning will be raised if any values are defined in the relevant package variables that don't reference hash arrays.</p>

<pre>    package A;
    our $THINGS = {
        foo =&gt; 'Foo'
        bar =&gt; 'Bar',
    };
    package B;
    our $THINGS = {
        bar =&gt; 'New Bar',
        baz =&gt; 'Baz',
    };
    package main;
    B-&gt;hash_vars('THINGS');
</pre>
<p>The call to hash_vars('THINGS') in the example above will return a reference to a hash array containing the following items:</p>

<pre>    {
        foo =&gt; 'Foo',
        bar =&gt; 'New Bar',
        baz =&gt; 'Baz',
    }
</pre>
<p>Note how the value for &quot;bar&quot; is taken from the &quot;B&quot; package rather than the &quot;A&quot; package because &quot;B&quot; is the more specialised class (i.e. closer in terms of the inheritance tree).</p>
<p>Additional arguments may be passed which are merged into the hash array. A common idiom is to use this in an object constructor or initialisation method to merge the values in package variables with any specified as configuration parameters. Values passed as argument will have precedence over those defined in package variables.</p>

<pre>    sub init {
        my ($self, $config) = @_;
        $self-&gt;{ things } = $self-&gt;class-&gt;hash_vars(
            THINGS =&gt; $config-&gt;{ things }
        );
    }
</pre>
<p>An additional hash reference of &quot;things&quot; can now be passed to the constructor method.</p>

<pre>    my $b = B-&gt;new( things =&gt; {
        foo =&gt; 'New Foo',
        bam =&gt; 'Bam',
    } );
</pre>
<p>The composite hash returned by &quot;hash_vars&quot; will contain:</p>

<pre>    {
        foo =&gt; 'New Foo',
        bar =&gt; 'New Bar',
        baz =&gt; 'Baz',
        bam =&gt; 'Bam',
    }
</pre> <h3>hash_value($name,$key,$default)</h3>
<p>Looks for a specific $key in a hash array referenced by the $name package variable in the current class or any base classes. Returns the first value found or the $default value (which can be undefined) if no relevant entries are found.</p>

<pre>    package A;
    our $THINGS = {
        foo =&gt; 'Foo'
        bar =&gt; 'Bar',
    };
    package B;
    our $THINGS = {
        bar =&gt; 'New Bar',
        baz =&gt; 'Baz',
    };
    package main;
    print B-&gt;hash_value( THINGS =&gt; 'foo' );     # Foo
    print B-&gt;hash_value( THINGS =&gt; 'bar' );     # New Bar
    print B-&gt;hash_value( THINGS =&gt; 'baz' );     # Baz
</pre> <h2>CLASS CONFIGURATION METHODS</h2>
<p>These methods can be used to perform various class metaprogramming tasks. They all return a $self reference allowing them to be chained together, e.g.</p>

<pre>    $object-&gt;base($b)-&gt;version($v)-&gt;debug($d);
</pre> <h3>base(\@classes)</h3>
<p>Method to define one or more base classes for a module. It effectively does the same thing as &quot;base.pm&quot; in adding the specified classes to the @ISA package variable;</p>

<pre>    class-&gt;base('Your::Base::Module');
</pre>
<p>This method can be called via the base import hook.</p>

<pre>    use Badger::Class
        base =&gt; 'Your::Base::Module';
</pre> <h3>version($n)</h3>
<p>Method to define the version number for a class. This has the effect of setting $VERSION in the target class. It also defines a &quot;VERSION&quot; method which returns the version number.</p>

<pre>    package Badger::Example;
    use Badger::Class 'class';
    class-&gt;version(3.14);
    package main;
    print $Badger::Example::VERSION;        # 3.14
    print  Badger::Example-&gt;VERSION;        # 3.14
</pre>
<p>This method can be called via the version import hook.</p>

<pre>    use Badger::Class
        version =&gt; 3.14;
</pre> <h3>debug($flag)</h3>
<p>This method can be used to enable debugging controls for a class. It defines a $DEBUG package variable set to the value of $flag and a debugging() method which can be used to enable or disable debugging.</p>
<p>The debugging() method generated simply calls back to the &quot;Badger::Class&quot; <b>debugging()</b> method.</p>
<p>The debug() method can be called via the debug import hook.</p>

<pre>    use Badger::Class
        debug =&gt; 0;
</pre>
<p>The immediate benefit of using an import hook is that the definition of $DEBUG happens at compile time. That means you can safely reference $DEBUG from that point forwards without Perl warning that you're using an undefined variable.</p>

<pre>    use Badger::Class
        debug =&gt; 0;
    sub do_something {
        my $self = shift;
        $self-&gt;debug(&quot;Doing something\n&quot;) if $DEBUG;
    }
</pre> <h3>debugging($flag)</h3>
<p>The method can be used to get or set the value of the $DEBUG package variable for the class. Here's how you would typically use it.</p>

<pre>    package Your::Module;
    use Badger::Class
        debug =&gt; 0;         # debugging off by default
    sub do_something {
        my $self = shift;
        $self-&gt;debug(&quot;Doing something\n&quot;) if $DEBUG;
    }
    package main;
    my $obj = Your::Module-&gt;new;
    $obj-&gt;debugging(1);     # sets $DEBUG to 1
    $obj-&gt;do_something;     # generates debugging message
</pre> <h3>constants($names)</h3>
<p>This method can be used to import one or more symbols from the Badger::Constants module (or a constants module of your choosing if you subclass &quot;Badger::Class&quot; as described above in &quot;SUBCLASSING Badger::Class&quot;).</p>

<pre>    class-&gt;constants('ARRAY TRUE');
</pre>
<p>Although you <i>can</i> call it manually as a method from inside your code, you'll probably want to access it via the constants import hook so that the symbols are imported at compile time.</p>

<pre>    use Badger::Class
        constants =&gt; 'ARRAY TRUE FALSE';
    sub is_this_an_array_ref {
        my $thingy = shift;
        return ref $thingy eq ARRAY ? TRUE : FALSE;
    }
</pre>
<p>See Badger::Constants for further details.</p> <h3>constant(\%constants)</h3>
<p>A method to define constants, just like the &quot;constant.pm&quot; module. As with <b>constants()</b>, you probably want to call this via the constant import hook so that the constants are defined at compile time.</p>

<pre>    package Your::Module;
    use Badger::Class
        constant =&gt; {
            name =&gt; 'Badger',
            food =&gt; 'Nuts and Berries',
        };
</pre> <h3>words($words)</h3>
<p>This method is used to define a set of constant words. As with <b>constants()</b> and <b>constant()</b>, it generally only make sense to do this via the words import hook.</p>

<pre>    use Badger::Class
        words =&gt; 'yes no';
    print yes;          # yes
    print no;           # no
</pre> <h3>vars($vars)</h3>
<p>This allows you to pre-declare one or more package variables. This is usually called via the corresponding vars import hook.</p>

<pre>    use Badger::Class
        vars =&gt; '$FOO @BAR %BAZ';
</pre>
<p>The method delegates to the Badger::Class::Vars module.</p> <h3>config($schema)</h3>
<p>This method implements the functionality for the config export hook by delegating to the Badger::Class::Config module.</p> <h3>exports($symbols)</h3>
<p>This method is used to declare what symbols the module can export. It delegates to the <b>exports()</b> method in Badger::Exporter.</p>
<p>You can provide a reference to a hash array or a list of named parameters. Each name should be one of &quot;any&quot;, &quot;all&quot;, &quot;tags&quot;, &quot;hooks&quot; or &quot;fail&quot;.</p>

<pre>    # list of named parameters
    class-&gt;exports( any =&gt; '$FOO $BAR $BAZ' );
    # reference to hash of named parameters
    class-&gt;exports({
        any  =&gt; '$FOO $BAR $BAZ',
        all  =&gt; 'wiz bang',
        tags =&gt; {
            wam =&gt; '$ONE @TWO',
            bam =&gt; '$THREE %FOUR',
        },
        hooks =&gt; {
            ding =&gt; sub { ... },
            dong =&gt; sub { ... },
        },
    });
</pre> <h3>throws($type)</h3>
<p>This methods sets the $THROWS package variable in the target class to the value passed as an argument. This is used by the Badger::Base error handling mechanism. See the <b>throws()</b> method for further details</p> <h3>messages(\%messages)</h3>
<p>This method can be used to update the $MESSAGES package variable in the target class to include the messages passed as arguments, either as a list or reference to a hash array of named parameters.</p>

<pre>    # define new class message
    class-&gt;messages( careful =&gt; 'Careful with that %s %s!' );
    # method which warns; Careful with that axe Eugene!
    sub some_method {
        my $self = shift;
        $self-&gt;warning_msg( careful =&gt; axe =&gt; 'Eugene' );
    }
</pre>
<p>The new messages will be merged into any existing $MESSAGES hash reference or a new one will be created.</p> <h3>utils($imports)</h3>
<p>This method can be use to load symbols from Badger::Utils. As with other methods that load compile-time constants, it should generally be called via the utils import hook.</p> <h3>codecs($names)</h3>
<p>This method can be use to load codecs from Badger::Codecs. As with other methods that load compile-time constants, it should generally be called via the codecs import hook.</p>
<p>See Badger::Codecs for further information.</p> <h3>codec($name)</h3>
<p>A method to load a single codec from Badger::Codecs. As with <b>codecs()</b>, it should be called via the code import hook.</p>
<p>See Badger::Codecs for further information.</p> <h3>method($name,$code)</h3>
<p>This method can be used to get or set a method in the target class. If a single argument is specified then it behaves just like the inbuilt can() method (which it calls). It returns a CODE reference for the method either from the class itself or one of its subclasses, or undef if the method is not implemented by the target class.</p>

<pre>    my $method = class-&gt;method('foo');
</pre>
<p>The method can be called with two arguments to define a new method in the target class.</p>

<pre>    class-&gt;method(
        foo =&gt; sub { ... },
    )
</pre> <h3>methods(\%methods)</h3>
<p>This method can be used to define new methods in the target class.</p>

<pre>    class-&gt;methods(
        foo =&gt; sub { ... },
        bar =&gt; sub { ... },
    )
</pre> <h3>alias(\%methods)</h3>
<p>This method can be used to define aliases for existing methods in the target class. The alias can be defined as an anonymous subroutine in which case it behaves in exactly the same way as <b>methods()</b>.</p>

<pre>    class-&gt;alias(
        foo =&gt; sub { ... }
    );
</pre>
<p>However, it's more common to want to alias one method to another existing method:</p>

<pre>    class-&gt;alias(
        foo =&gt; \&amp;bar,
    );
    sub bar {
        ...
    }
</pre>
<p>You can also create aliases by name. In this case, the method will be resolved (using the <b>method()</b> method) to find the method in the current class or any of the base classes.</p>

<pre>    class-&gt;alias(
        foo =&gt; 'bar',
    );
</pre> <h3>accessors($names) / get_methods($names)</h3>
<p>This method can be used to generate accessor (read-only) methods for a class. It delegates to the <b>accessors()</b> method in Badger::Class::Methods.</p>
<p>You can pass a list, reference to a list, or a whitespace delimited string of method names as arguments.</p>

<pre>    # these all do the same thing
    class-&gt;accessors('foo bar');
    class-&gt;accessors('foo', 'bar');
    class-&gt;accessors(['foo', 'bar']);
</pre>
<p>A method will be generated in the target class for each that returns the object member data of the same name. The code generated for each method is equivalent to this:</p>

<pre>    sub foo {
        $_[0]-&gt;{ foo };
    }
</pre> <h3>mutators($names) / set_methods($names)</h3>
<p>This method can be used to generate mutator (read/write) methods for a class. It delegates to the <b>mutators()</b> method in Badger::Class::Methods.</p>
<p>You can pass a list, reference to a list, or a whitespace delimited string of method names as arguments.</p>

<pre>    # these all do the same thing
    class-&gt;mutators('foo bar');
    class-&gt;mutators('foo', 'bar');
    class-&gt;mutators(['foo', 'bar']);
</pre>
<p>A method will be generated in the target class for each that returns the object member data of the same name. If an argument is passed then the member data is updated and the new value returned.</p>
<p>The code generated is equivalent to this:</p>

<pre>    sub foo {
        @_ == 2
            ? ($_[0]-&gt;{ foo } = $_[1])
            :  $_[0]-&gt;{ foo };
    }
</pre>
<p>See Badger::Class::Methods for further discussion.</p> <h3>hash_methods($names)</h3>
<p>This method can be used to generate methods for a class that manipulate internal hash arrays. It accepts the same arguments as <b>mutators()</b> and delegates to the <b>hash()</b> method in Badger::Class::Methods.</p> <h3>init_method($names)</h3>
<p>This method can be used to generate a custom init() method for a class. It delegates to the <b>initialiser()</b> method in Badger::Class::Methods.</p> <h3>slots($names)</h3>
<p>This method can be used to define methods for list-based object classes. It delegates to the <b>mutators()</b> method in Badger::Class::Methods.</p>
<p>A list, reference to a list, or string of whitespace delimited method names should be passed an argument(s). A method will be generated for each item specified. The first method will reference the first (0th) item in the list, the second method will reference the second (1st), and so on.</p>

<pre>    package Badger::Example;
    use Badger::Class
        slots =&gt; 'size colour object';
    sub new {
        my ($class, @stuff) = @_;
        bless \@stuff, $class;
    }
</pre>
<p>The above example defines a simple list-based object class with three slots: &quot;size&quot;, &quot;colour&quot; and &quot;object&quot;. You can use it like this:</p>

<pre>    my $bus = Badger::Test::Slots-&gt;new(qw( big red bus ));
    print $bus-&gt;size;       # big
    print $bus-&gt;colour;     # red
    print $bus-&gt;object;     # bus
</pre>
<p>The methods generated are mutators. That is, you can pass an argument to update the slot value.</p>

<pre>    $bus-&gt;size('large');
</pre> <h3>overload(\%operators)</h3>
<p>This method provides a simple shortcut to the &quot;overload&quot; core module to implement the overload import hook.</p> <h3>as_text($method)</h3>
<p>This method provides a simple wrapper around the <b>overload()</b> method to implement the as_text import hook.</p> <h3>is_true($method)</h3>
<p>This method provides a simple wrapper around the <b>overload()</b> method to implement the is_true import hook.</p> <h3>filesystem(@symbols)</h3>
<p>This method can be used to load symbols from Badger::Filesystem. It should generally be used via the filesystem hook.</p> <h3>uber($class)</h3>
<p>This method is used when creating a subclass of the &quot;Badger::Class&quot; module (or another subclass of it). It does the same thing as the <b>base()</b> module in adding the $class to the @ISA package variable. It then calls the internal <b>UBER()</b> method to generate the <b>class()</b> and <b>classes()</b> subroutines in the subclass.</p> <h3>hooks($names)</h3>
<p>This can be used by &quot;Badger::Class&quot; subclasses to define their own import hooks. For example, an import hook to set a $FOO package variable could be implemented like this.</p>

<pre>    package Your::Class;
    use Badger::Class
        uber  =&gt; 'Badger::Class',
        hooks =&gt; 'foo';
    sub foo {
        my ($self, $value) = @_;
        $self-&gt;var( FOO =&gt; $value );
    }
</pre> <h2>INTERNAL METHODS</h2> <h3>UBER</h3>
<p>This method generates the <b>class()</b> and <b>classes()</b> subroutines that return &quot;Badger::Class&quot; objects when called. You shouldn't ever need to call this method directly. It is automatically called once when the &quot;Badger::Class&quot; module is first loaded. It is also called by the <b>uber()</b> method to generate the <b>class()</b> and <b>classes()</b> methods in modules subclassed from &quot;Badger::Class&quot; (e.g. &quot;Your::Class&quot;). In this case, the generated subroutines will return object instances of the subclass (i.e. &quot;Your::Class&quot;) instead of &quot;Badger::Class&quot;.</p> <h2>INTERNAL CONSTANTS</h2>
<p>The following constants are defined for internal use. You can redefine them in subclasses to hook in different delegate modules, as shown in &quot;SUBCLASSING Badger::Class&quot;.</p> <h3>CODECS</h3>
<p>The name of the codecs module, as used by the <b>codecs()</b> method: &quot;Badger::Codecs&quot;</p> <h3>CONFIG</h3>
<p>The name of the configuration module, as used by the <b>config()</b> method: &quot;Badger::Class::Config&quot;</p> <h3>CONSTANTS</h3>
<p>The name of the constants method, as used by the <b>constants()</b> method: &quot;Badger::Constants&quot;</p> <h3>DEBUG</h3>
<p>A compile time constant defined from the value of the $DEBUG package variable. To enable debugging in &quot;Badger::Class&quot; set the $DEBUG package variable <i>before</i> you load &quot;Badger::Class&quot;. Also be aware that most other &quot;Badger&quot; modules use &quot;Badger::Class&quot; so you should set it before you load any of them.</p>

<pre>    BEGIN { Badger::Class::DEBUG = 1 };
    use Badger::Debug;
</pre> <h3>DEBUGGER</h3>
<p>The name of the debug module, as used by the debug export hook: &quot;Badger::Debug&quot;</p> <h3>EXPORTER</h3>
<p>The name of the exporter module, as used by the <b>exports()</b> method: &quot;Badger::Exporter&quot;</p> <h3>FILESYSTEM</h3>
<p>The name of the filesystem module, as used by the <b>filesystem()</b> method: &quot;Badger::Filesystem&quot;</p> <h3>METHODS</h3>
<p>The name of the methods class mixin module, as used by the <b>methods()</b> method: &quot;Badger::Class::Methods&quot;</p> <h3>MIXIN</h3>
<p>The name of the base class mixin module, as used by the <b>mixin()</b> method: &quot;Badger::Mixin&quot;</p> <h3>UTILS</h3>
<p>The name of the utilities module, as used by the <b>utils()</b> method: &quot;Badger::Utils&quot;</p> <h3>VARS</h3>
<p>The name of the variables module, as used by the <b>vars()</b> method: &quot;Badger::Class::Vars&quot;</p> <h2>REALLY INTERNAL CONSTANTS</h2>
<p>These constants are <i>really</i> internal. You really don't need to know about them. In fact, even <i>I</i> don't need to know about them. I'm only documenting then to keep Pod::Coverage quiet.</p> <h3>VERSION</h3>
<p>This constant defines the name of the variable that the <b>version()</b> method updates. Guess what? It's set to &quot;VERSION&quot;.</p> <h3>LOADED</h3>
<p>This is the name of a variable that the &quot;Badger::Class&quot; method uses to assist in autoloading modules. The default value is &quot;BADGER_LOADED&quot;. Thus, &quot;Badger::Class&quot; will define a $BADGER_LOADED package variable in your module to indicate that it was loaded by Badger.</p> <h2>IMPLEMENTATION NOTES</h2> <h3>C3 Method Resolution and the <b>heritage()</b> Method</h3>
<p>To determine the correct resolution order for superclasses, the <b>heritage()</b> method implements a simplified version of the C3 method resolution algorithm. See:</p>
<ul> <li>&lt;http://www.python.org/2.3/mro.html&gt; for a good introduction to the subject.</li> <li>Algorithm::C3 on CPAN for an implementation in Perl</li> <li>&lt;http://www.webcom.com/haahr/dylan/linearization-oopsla96.html&gt; for the original Dylan paper.</li>
</ul>
<p>This implementation differs from the original C3 algorithm by relaxing the constraint on maintaining local precedence order in the face of a more specialised precedence order that contradicts it. What that means in simple terms can be demonstrated by the following example.</p>
<p>Assume A and B are base classes, while AB is a subclass of (A, B), and BA is a subclass of (B, A). If we now create a subclass ABBA of (AB, BA) then the local precedence order of AB says that A should resolve before B, while the LPO of BA says that B should come before A. The C3 algorithm will intentionally fail at this point and throw an error warning about an inconsistent heterarchy. In contrast, this implementation will resolve A before B because the more specialised ABBA subclass defines AB before BA. AB is the winner that takes it all and BA is the loser standing small.</p>
<p>This implementation was originally written for the &quot;Template Toolkit&quot; where this variation in the algorithm has no relevance because none of the TT modules use multiple inheritance in an ambiguous way. The same thing applies for all the core modules in the &quot;Badger&quot; bundle which generally restrict themselves to single inheritance. Furthermore, this <i>only</i> affects the resolution of class variables and has no bearing on the way in which Perl resolves methods (depth-first, left-to-right in Perl 5, C3 in Perl6).</p>
<p>Unless you're using MI in weird and wonderful ways, then the chances are that it won't affect you. But if you do use this method in your own code then be warned of the fact that it's not a strict implementation of the C3 algorithm. However it is better than Perl 5's default implementation (in the face of conflict resolution) and has the benefit of being a smaller, simpler and faster implementation than regular C3. It's also fully deterministic (i.e. it never fails) which removes the need for any error handling (which can be tricky if you're trying to call an error method on an object which can't resolve its own methods).</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
