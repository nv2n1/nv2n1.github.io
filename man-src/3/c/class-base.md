---
title: "Class::Base(3)"
name: "class-base"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-base/"
description: "Class::Base – useful base class for deriving other modules"
---

<p>Class::Base – useful base class for deriving other modules</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Funky::Module;
    use base qw( Class::Base );
    # custom initialiser method
    sub init {
        my ($self, $config) = @_;
        # copy various params into $self
        $self-&gt;params($config, qw( FOO BAR BAZ ))
            || return undef;
        # to indicate a failure
        return $self-&gt;error('bad constructor!') 
            if $something_bad;
        # or to indicate general happiness and well-being
        return $self;
    }
    package main;
    # new() constructor folds args into hash and calls init()
    my $object = My::Funky::Module-&gt;new( foo =&gt; 'bar', ... )
          || die My::Funky::Module-&gt;error();
    # error() class/object method to get/set errors
    $object-&gt;error('something has gone wrong');
    print $object-&gt;error();
    # debugging() method (de-)activates the debug() method
    $object-&gt;debugging(1);
    # debug() prints to STDERR if debugging enabled
    $object-&gt;debug('The ', $animal, ' sat on the ', $place);</code></pre><h2>DESCRIPTION</h2>
<p>Please consider using Badger::Base instead which is the successor of this module.</p>
<p>This module implements a simple base class from which other modules can be derived, thereby inheriting a number of useful methods such as &quot;new()&quot;, &quot;init()&quot;, &quot;params()&quot;, &quot;clone()&quot;, &quot;error()&quot; and &quot;debug()&quot;.</p>
<p>For a number of years, I found myself re-writing this module for practically every Perl project of any significant size. Or rather, I would copy the module from the last project and perform a global search and replace to change the names. Each time it got a little more polished and eventually, I decided to Do The Right Thing and release it as a module in it's own right.</p>
<p>It doesn't pretend to be an all-encompassing solution for every kind of object creation problem you might encounter. In fact, it only supports blessed hash references that are created using the popular, but by no means universal convention of calling &quot;new()&quot; with a list or reference to a hash array of named parameters. Constructor failure is indicated by returning undef and setting the $ERROR package variable in the module's class to contain a relevant message (which you can also fetch by calling &quot;error()&quot; as a class method).</p>
<p>e.g.</p>

<pre>    my $object = My::Module-&gt;new( 
        file =&gt; 'myfile.html',
        msg  =&gt; 'Hello World'
    ) || die $My::Module::ERROR;
</pre>
<p>or:</p>

<pre>    my $object = My::Module-&gt;new({
        file =&gt; 'myfile.html',
        msg  =&gt; 'Hello World',
    }) || die My::Module-&gt;error();
</pre>
<p>The &quot;new()&quot; method handles the conversion of a list of arguments into a hash array and calls the &quot;init()&quot; method to perform any initialisation. In many cases, it is therefore sufficient to define a module like so:</p>

<pre>    package My::Module;
    use Class::Base;
    use base qw( Class::Base );
    sub init {
        my ($self, $config) = @_;
        # copy some config items into $self
        $self-&gt;params($config, qw( FOO BAR )) || return undef;
        return $self;
    }
    # ...plus other application-specific methods
    1;
</pre>
<p>Then you can go right ahead and use it like this:</p>

<pre>    use My::Module;
    my $object = My::Module-&gt;new( FOO =&gt; 'the foo value',
                                  BAR =&gt; 'the bar value' )
        || die $My::Module::ERROR;
</pre>
<p>Despite its limitations, Class::Base can be a surprisingly useful module to have lying around for those times where you just want to create a regular object based on a blessed hash reference and don't want to worry too much about duplicating the same old code to bless a hash, define configuration values, provide an error reporting mechanism, and so on. Simply derive your module from &quot;Class::Base&quot; and leave it to worry about most of the detail. And don't forget, you can always redefine your own &quot;new()&quot;, &quot;error()&quot;, or other method, if you don't like the way the Class::Base version works.</p> <h3>Subclassing Class::Base</h3>
<p>This module is what object-oriented afficionados would describe as an &quot;abstract base class&quot;. That means that it's not designed to be used as a stand-alone module, rather as something from which you derive your own modules. Like this:</p>

<pre>    package My::Funky::Module
    use base qw( Class::Base );
</pre>
<p>You can then use it like this:</p>

<pre>    use My::Funky::Module;
    my $module = My::Funky::Module-&gt;new();
</pre> <h3>Construction and Initialisation Methods</h3>
<p>If you want to apply any per-object initialisation, then simply write an &quot;init()&quot; method. This gets called by the &quot;new()&quot; method which passes a reference to a hash reference of configuration options.</p>

<pre>    sub init {
        my ($self, $config) = @_;
        ...
        return $self;
    }
</pre>
<p>When you create new objects using the &quot;new()&quot; method you can either pass a hash reference or list of named arguments. The &quot;new()&quot; method does the right thing to fold named arguments into a hash reference for passing to the &quot;init()&quot; method. Thus, the following are equivalent:</p>

<pre>    # hash reference
    my $module = My::Funky::Module-&gt;new({ 
        foo =&gt; 'bar', 
        wiz =&gt; 'waz',
    });
    # list of named arguments (no enclosing '{' ... '}')
    my $module = My::Funky::Module-&gt;new(
        foo =&gt; 'bar', 
        wiz =&gt; 'waz'
    );
</pre>
<p>Within the &quot;init()&quot; method, you can either handle the configuration yourself:</p>

<pre>    sub init {
        my ($self, $config) = @_;
        $self-&gt;{ file } = $config-&gt;{ file }
            || return $self-&gt;error('no file specified');
        return $self;
    }
</pre>
<p>or you can call the &quot;params()&quot; method to do it for you:</p>

<pre>    sub init {
        my ($self, $config) = @_;
        $self-&gt;params($config, 'file')
            || return $self-&gt;error('no file specified');
        return $self;
    }
</pre> <h3>Error Handling</h3>
<p>The &quot;init()&quot; method should return $self to indicate success or undef to indicate a failure. You can use the &quot;error()&quot; method to report an error within the &quot;init()&quot; method. The &quot;error()&quot; method returns undef, so you can use it like this:</p>

<pre>    sub init {
        my ($self, $config) = @_;
        # let's make 'foobar' a mandatory argument
        $self-&gt;{ foobar } = $config-&gt;{ foobar }
            || return $self-&gt;error(&quot;no foobar argument&quot;);
        return $self;
    }
</pre>
<p>When you create objects of this class via &quot;new()&quot;, you should now check the return value. If undef is returned then the error message can be retrieved by calling &quot;error()&quot; as a class method.</p>

<pre>    my $module = My::Funky::Module-&gt;new()
          || die My::Funky::Module-&gt;error();
</pre>
<p>Alternately, you can inspect the $ERROR package variable which will contain the same error message.</p>

<pre>    my $module = My::Funky::Module-&gt;new()
         || die $My::Funky::Module::ERROR;
</pre>
<p>Of course, being a conscientious Perl programmer, you will want to be sure that the $ERROR package variable is correctly defined.</p>

<pre>    package My::Funky::Module
    use base qw( Class::Base );
    our $ERROR;
</pre>
<p>You can also call &quot;error()&quot; as an object method. If you pass an argument then it will be used to set the internal error message for the object and return undef. Typically this is used within the module methods to report errors.</p>

<pre>    sub another_method {
        my $self = shift;
        ...
        # set the object error
        return $self-&gt;error('something bad happened');
    }
</pre>
<p>If you don't pass an argument then the &quot;error()&quot; method returns the current error value. Typically this is called from outside the object to determine its status. For example:</p>

<pre>    my $object = My::Funky::Module-&gt;new()
        || die My::Funky::Module-&gt;error();
    $object-&gt;another_method()
        || die $object-&gt;error();
</pre> <h3>Debugging Methods</h3>
<p>The module implements two methods to assist in writing debugging code: <b>debug()</b> and <b>debugging()</b>. Debugging can be enabled on a per-object or per-class basis, or as a combination of the two.</p>
<p>When creating an object, you can set the &quot;DEBUG&quot; flag (or lower case &quot;debug&quot; if you prefer) to enable or disable debugging for that one object.</p>

<pre>    my $object = My::Funky::Module-&gt;new( debug =&gt; 1 )
          || die My::Funky::Module-&gt;error();
    my $object = My::Funky::Module-&gt;new( DEBUG =&gt; 1 )
          || die My::Funky::Module-&gt;error();
</pre>
<p>If you don't explicitly specify a debugging flag then it assumes the value of the $DEBUG package variable in your derived class or 0 if that isn't defined.</p>
<p>You can also switch debugging on or off via the &quot;debugging()&quot; method.</p>

<pre>    $object-&gt;debugging(0);      # debug off
    $object-&gt;debugging(1);      # debug on
</pre>
<p>The &quot;debug()&quot; method examines the internal debugging flag (the &quot;_DEBUG&quot; member within the $self hash) and if it finds it set to any true value then it prints to STDERR all the arguments passed to it. The output is prefixed by a tag containing the class name of the object in square brackets (but see the &quot;id()&quot; method below for details on how to change that value).</p>
<p>For example, calling the method as:</p>

<pre>    $object-&gt;debug('foo', 'bar');
</pre>
<p>prints the following output to STDERR:</p>

<pre>    [My::Funky::Module] foobar
</pre>
<p>When called as class methods, &quot;debug()&quot; and &quot;debugging()&quot; instead use the $DEBUG package variable in the derived class as a flag to control debugging. This variable also defines the default &quot;DEBUG&quot; flag for any objects subsequently created via the <b>new()</b> method.</p>

<pre>    package My::Funky::Module
    use base qw( Class::Base );
    our $ERROR;
    our $DEBUG = 0 unless defined $DEBUG;
    # some time later, in a module far, far away
    package main;
    # debugging off (by default)
    my $object1 = My::Funky::Module-&gt;new();
    # turn debugging on for My::Funky::Module objects
    $My::Funky::Module::DEBUG = 1;
    # alternate syntax
    My::Funky::Module-&gt;debugging(1);
    # debugging on (implicitly from $DEBUG package var)
    my $object2 = My::Funky::Module-&gt;new();
    # debugging off (explicit override)
    my $object3 = My::Funky::Module-&gt;new(debug =&gt; 0);
</pre>
<p>If you call &quot;debugging()&quot; without any arguments then it returns the value of the internal object flag or the package variable accordingly.</p>

<pre>    print &quot;debugging is turned &quot;, $object-&gt;debugging() ? 'on' : 'off';
</pre> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Class constructor method which expects a reference to a hash array of parameters or a list of &quot;name =&gt; value&quot; pairs which are automagically folded into a hash reference. The method blesses a hash reference and then calls the &quot;init()&quot; method, passing the reference to the hash array of configuration parameters.</p>
<p>Returns a reference to an object on success or undef on error. In the latter case, the &quot;error()&quot; method can be called as a class method, or the $ERROR package variable (in the derived class' package) can be inspected to return an appropriate error message.</p>

<pre>    my $object = My::Class-&gt;new( foo =&gt; 'bar' )   # params list
         || die $My::Class::$ERROR;               # package var
</pre>
<p>or</p>

<pre>    my $object = My::Class-&gt;new({ foo =&gt; 'bar' }) # params hashref
          || die My::Class-&gt;error;                # class method
</pre> <h3>init(\%config)</h3>
<p>Object initialiser method which is called by the &quot;new()&quot; method, passing a reference to a hash array of configuration parameters. The method may be derived in a subclass to perform any initialisation required. It should return $self on success, or &quot;undef&quot; on error, via a call to the &quot;error()&quot; method.</p>

<pre>    package My::Module;
    use base qw( Class::Base );
    sub init {
        my ($self, $config) = @_;
        # let's make 'foobar' a mandatory argument
        $self-&gt;{ foobar } = $config-&gt;{ foobar }
            || return $self-&gt;error(&quot;no foobar argument&quot;);
        return $self;
    }
</pre> <h3>params($config, @keys)</h3>
<p>The &quot;params()&quot; method accept a reference to a hash array as the first argument containing configuration values such as those passed to the &quot;init()&quot; method. The second argument can be a reference to a list of parameter names or a reference to a hash array mapping parameter names to default values. If the second argument is not a reference then all the remaining arguments are taken as parameter names. Thus the method can be called as follows:</p>

<pre>    sub init {
        my ($self, $config) = @_;
        # either...
        $self-&gt;params($config, qw( foo bar ));
        # or...
        $self-&gt;params($config, [ qw( foo bar ) ]);
        # or...
        $self-&gt;params($config, { foo =&gt; 'default foo value',
                                 bar =&gt; 'default bar value' } );
        return $self;
    }
</pre>
<p>The method looks for values in $config corresponding to the keys specified and copies them, if defined, into $self.</p>
<p>Keys can be specified in UPPER CASE and the method will look for either upper or lower case equivalents in the $config hash. Thus you can call &quot;params()&quot; from &quot;init()&quot; like so:</p>

<pre>    sub init {
        my ($self, $config) = @_;
        $self-&gt;params($config, qw( FOO BAR ))
        return $self;
    }
</pre>
<p>but use either case for parameters passed to &quot;new()&quot;:</p>

<pre>    my $object = My::Module-&gt;new( FOO =&gt; 'the foo value',
                                  BAR =&gt; 'the bar value' )
        || die My::Module-&gt;error();
    my $object = My::Module-&gt;new( foo =&gt; 'the foo value',
                                  bar =&gt; 'the bar value' )
        || die My::Module-&gt;error();
</pre>
<p>Note however that the internal key within $self used to store the value will be in the case provided in the call to &quot;params()&quot; (upper case in this example). The method doesn't look for upper case equivalents when they are specified in lower case.</p>
<p>When called in list context, the method returns a list of all the values corresponding to the list of keys, some of which may be undefined (allowing you to determine which values were successfully set if you need to). When called in scalar context it returns a reference to the same list.</p> <h3><b>clone()</b></h3>
<p>The &quot;clone()&quot; method performs a simple shallow copy of the object hash and creates a new object blessed into the same class. You may want to provide your own &quot;clone()&quot; method to perform a more complex cloning operation.</p>

<pre>    my $clone = $object-&gt;clone();
</pre> <h3>error($msg, ...)</h3>
<p>General purpose method for getting and setting error messages. When called as a class method, it returns the value of the $ERROR package variable (in the derived class' package) if called without any arguments, or sets the same variable when called with one or more arguments. Multiple arguments are concatenated together.</p>

<pre>    # set error
    My::Module-&gt;error('set the error string');
    My::Module-&gt;error('set ', 'the ', 'error string');
    # get error
    print My::Module-&gt;error();
    print $My::Module::ERROR;
</pre>
<p>When called as an object method, it operates on the &quot;_ERROR&quot; member of the object, returning it when called without any arguments, or setting it when called with arguments.</p>

<pre>    # set error
    $object-&gt;error('set the error string');
    # get error
    print $object-&gt;error();
</pre>
<p>The method returns &quot;undef&quot; when called with arguments. This allows it to be used within object methods as shown:</p>

<pre>    sub my_method {
        my $self = shift;
        # set error and return undef in one
        return $self-&gt;error('bad, bad, error')
            if $something_bad;
    }
</pre> <h3>debug($msg, $msg, ...)</h3>
<p>Prints all arguments to STDERR if the internal &quot;_DEBUG&quot; flag (when called as an object method) or $DEBUG package variable (when called as a class method) is set to a true value. Otherwise does nothing. The output is prefixed by a string of the form &quot;[Class::Name]&quot; where the name of the class is that returned by the &quot;id()&quot; method.</p> <h3>debugging($flag)</h3>
<p>Used to get (no arguments) or set ($flag defined) the value of the internal &quot;_DEBUG&quot; flag (when called as an object method) or $DEBUG package variable (when called as a class method).</p> <h3>id($newid)</h3>
<p>The &quot;debug()&quot; method calls this method to return an identifier for the object for printing in the debugging message. By default it returns the class name of the object (i.e. &quot;ref $self&quot;), but you can of course subclass the method to return some other value. When called with an argument it uses that value to set its internal &quot;_ID&quot; field which will be returned by subsequent calls to &quot;id()&quot;.</p> <h2>HISTORY</h2>
<p>This module began life as the Template::Base module distributed as part of the Template Toolkit.</p>
<p>Thanks to Brian Moseley and Matt Sergeant for suggesting various enhancements, some of which went into version 0.02.</p>
<p>Version 0.04 was uploaded by Gabor Szabo.</p> <h2>AUTHORS</h2>
<ul> <li>Andy Wardley &lt;abw@kfs.org&gt;</li> <li>Gabor Szabo &lt;gabor@szabgab.com&gt;</li> <li>Yanick Champoux &lt;yanick@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018, 2016, 2014, 2012 by Andy Wardley.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
