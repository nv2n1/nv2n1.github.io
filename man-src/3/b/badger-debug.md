---
title: "Badger::Debug(3)"
name: "badger-debug"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-debug/"
description: "Badger::Debug – base class mixin module implement debugging methods"
---

<p>Badger::Debug – base class mixin module implement debugging methods</p> <h2>SYNOPSIS</h2>
<pre><code>    package Your::Module;
    use Badger::Debug
        default =&gt; 0;   # default value for $DEBUG and DEBUG
    sub some_method {
        my $self = shift;
        # DEBUG is a compile-time constant, so very efficient
        $self-&gt;debug("First Message") if DEBUG;
        # $DEBUG is a runtime variable, so more flexible
        $self-&gt;debug("Second Message") if $DEBUG;
    }
    package main;
    use Your::Module;
    Your::Module-&gt;some_method;      # no output, debugging off by default
    Your::Module-&gt;debugging(1);     # turns runtime debugging on
    Your::Module-&gt;some_method;      # [Your::Module line 13] Second Message</code></pre><h2>DESCRIPTION</h2>
<p>This mixin module implements a number of methods for debugging. Read &quot;The Whole Caboodle&quot; if you just want to get started quickly. Read &quot;Picky Picky Picky&quot; if you want to get all picky about what you want to use or want more information on the individual features.</p>
<p>Note that all of the debugging methods described below work equally well as both object and class methods even if we don't explicitly show them being used both ways.</p>

<pre>    # class method
    Your::Module-&gt;debug('called as a class method');
    # object method
    my $object = Your::Module-&gt;new;
    $object-&gt;debug('called as an object method');
</pre> <h3>The Whole Caboodle</h3>
<p>The default import option is the all-in-one option that enables all debugging features. The value you specify with it will be used as the default debugging status. Use 0 if you want debugging off by default, or any true value if you want it on.</p>

<pre>    package Your::Module;
    use Badger::Debug
        default =&gt; 0;
</pre>
<p>The default option imports the <b>debug()</b> and <b>debugging()</b> methods, the $DEBUG package variable (set to the default value you specified unless it's already defined to be something else), and the DEBUG constant subroutine (defined to have the same value as the $DEBUG variable).</p>
<p>In your module's methods you can call the <b>debug()</b> method to generate debugging messages. You can use the DEBUG constant or the $DEBUG variable as a condition so that messages only get displayed when debugging is enbled.</p>

<pre>    sub some_method {
        my $self = shift;
        # DEBUG is a compile-time constant, so very efficient
        $self-&gt;debug(&quot;First Message&quot;) if DEBUG;
        # $DEBUG is a runtime variable, so more flexible
        $self-&gt;debug(&quot;Second Message&quot;) if $DEBUG;
    }
</pre>
<p>The DEBUG constant is resolved at compile time so it results in more efficient code. When debugging is off, Perl will completely eliminate the first call to the <b>debug()</b> method in the above example. The end result is that there's no performance overhead incurred by including debugging statements like these.</p>
<p>The $DEBUG package variable is a little more flexible because you can change the value at any point during the execution of your program. You might want to do this from inside the module (say to enable debugging in one particular method that's causing problems), or outside the module from a calling program or another module. The <b>debugging()</b> method is provided as a convenient way to change the $DEBUG package variable for a module.</p>

<pre>    Your::Module-&gt;debugging(0);     # turn runtime debugging off
    Your::Module-&gt;debugging(1);     # turn runtime debugging on
</pre>
<p>The downside is that checking the $DEBUG variable at runtime is less efficient than using the DEBUG compile time constant. Unless you're working on performance critical code, it's probably not something that you should worry about.</p>
<p>However, if you are the worrying type then you can use &quot;Badger::Debug&quot; to get some of the best bits of both worlds. When your module is loaded, both DEBUG and $DEBUG will be set to the default value you specified <i>unless </i><i>$DEBUG</i><i> is already defined</i>. If it is defined then the DEBUG constant will be set to whatever value it has. So if you define the $DEBUG package variable <i>before</i> loading the module then you'll be able to enable both run time and compile time debugging messages without having to go and edit the source code of your module.</p>

<pre>    $Your::Module::DEBUG = 1;
    require Your::Module;
</pre>
<p>Alternately, you can let &quot;Badger::Debug&quot; do it for you. The modules import option allows you to specify one or more modules that you want debugging enabled for.</p>

<pre>    use Badger::Debug
        modules =&gt; 'My::Module::One My::Module::Two';
    use My::Module::One;        # both runtime and compile time
    use My::Module::Two;        # debugging enabled in both modules
</pre>
<p>The benefit of this approach is that it happens at compile time. If you do it <i>before</i> you &quot;use&quot; your modules, then you'll get both compile time and run time debugging enabled. If you do it after then you'll get just runtime debugging enabled. Best of all - you don't need to change any of your existing code to load modules via &quot;require&quot; instead of &quot;use&quot;</p> <h3>Picky Picky Picky</h3>
<p>The &quot;Badger::Debug&quot; module allow you to be more selective about what you want to use. This section described the individual debugging methods and the DEBUG and $DEBUG flags that can be used to control debugging.</p>
<p>In the simplest case, you can import the <b>debug()</b> method into your own module for generating debugging messages.</p>

<pre>    package Your::Module;
    use Badger::Debug 'debug';
    sub some_method {
        my $self = shift;
        $self-&gt;debug(&quot;Hello from some_method()&quot;);
    }
</pre>
<p>In most cases you'll want to be able to turn debugging messages on and off. You could do something like this:</p>

<pre>    # initialise $DEBUG if it's not already set
    our $DEBUG = 0 unless defined $DEBUG;
    sub some_method {
        my $self = shift;
        $self-&gt;debug(&quot;Hello from some_method()&quot;) if $DEBUG;
    }
</pre>
<p>If you use the &quot;unless defined $DEBUG&quot; idiom shown in the example shown above then it will also allow you to set the $DEBUG flag <i>before</i> your module is loaded. This is particularly useful if the module is auto-loaded on demand by another module or your own code.</p>

<pre>    # set $DEBUG flag for your module
    $Your::Module::DEBUG = 1;
    # later...
    require Your::Module;       # debugging is enabled
</pre>
<p>You can also achieve the same effect at compile time using the &quot;Badger::Debug&quot; modules export option.</p>

<pre>    use Badger::Debug
        modules =&gt; 'Your::Module';  # sets $Your::Module::DEBUG = 1
    use Your::Module;               # debugging is enabled
</pre>
<p>The advantage of using the $DEBUG package variable is that you can change the value at any point to turn debugging on or off. For example, if you've got a section of code that requires debugging enabled to track down a particular bug then you can write something like this:</p>

<pre>    sub gnarly_method {
        my $self = shift;
        local $DEBUG = 1;
        $self-&gt;debug(&quot;Trying to track down the cause bug 666&quot;);
        # the rest of your code...
        $self-&gt;some_method;
    }
</pre>
<p>Making the change to $DEBUG &quot;local&quot; means that it'll only stay set to 1 until the end of the gnarly_method(). It's a good idea to add a debugging message any time you make temporary changes like this. The message generated will contain the file and line number so that you can easily find it later when the bug has been squashed and either comment it out (for next time) or remove it.</p>
<p>The &quot;Badger::Debug&quot; module has a $DEBUG export hook which will define the the $DEBUG variable for you. The value you provide will be used as the default for $DEBUG if it isn't already defined.</p>

<pre>    package Your::Module;
    use Badger::Debug
        'debug',
        '$DEBUG' =&gt; 0;
    sub some_method {
        my $self = shift;
        $self-&gt;debug(&quot;Hello from some_method()&quot;) if $DEBUG;
    }
</pre>
<p>The <b>debugging()</b> method can also be imported from &quot;Badger::Debug&quot;. This provides a simple way to set the $DEBUG variable.</p>

<pre>    Your::Module-&gt;debugging(1);     # debugging on
    Your::Module-&gt;debugging(0);     # debugging off
</pre>
<p>The downside to using a package variable is that it slows your code down every time you check the $DEBUG flag. In all but the most extreme cases, this should be of no concern to you whatsoever. Write your code in the way that is most convenient for you, not the machine.</p>
<p><b>WARNING:</b> Do not even begin to consider entertaining the merest thought of optimising your code to make it run faster until your company is on the verge of financial ruin due to your poorly performing application and your boss has told you (with confirmation in writing, countersigned by at least 3 members of the board of directors) that you will be fired first thing tomorrow morning unless you make the code run faster <i>RIGHT NOW</i>.</p>
<p>Another approach is to define a constant DEBUG value.</p>

<pre>    package Your::Module;
    use Badger::Debug 'debug';
    use constant DEBUG =&gt; 0;
    sub some_method {
        my $self = shift;
        $self-&gt;debug(&quot;Hello from some_method()&quot;) if DEBUG;
    }
</pre>
<p>This is an all-or-nothing approach. Debugging is on or off and there's nothing you can do about it except for changing the constant definition in the source code and running the program again. The benefit of this approach is that DEBUG is defined as a compile time constant. When DEBUG is set to 0, Perl will effectively remove the entire debugging line at compile time because it's based on a premise (&quot;if DEBUG&quot;) that is known to be false. The end result is that there's no runtime performance penalty whatsoever.</p>
<p>&quot;Badger::Debug&quot; also provides the DEBUG hook if this is the kind of thing you want.</p>

<pre>    package Your::Module;
    use Badger::Debug
        'debug',
        'DEBUG' =&gt; 0;
    sub some_method {
        my $self = shift;
        $self-&gt;debug(&quot;Hello from some_method()&quot;) if DEBUG;
    }
</pre>
<p>What makes this extra-special is that you're only specifying the <i>default</i> value for the &quot;DEBUG&quot; constant. If the $DEBUG package variable is defined when the module is loaded then that value will be used instead. So although it's not possible to enable or disable debugging for different parts of a module, you can still enable debugging for the whole module by setting the $DEBUG package variable before loading it.</p>

<pre>    # set $DEBUG flag for your module
    $Your::Module::DEBUG = 1;
    # later...
    require Your::Module;       # debugging is enabled
</pre>
<p>Here's a reminder of the other way to achieve the same thing at compile time using the &quot;Badger::Debug&quot; modules export option.</p>

<pre>    use Badger::Debug
        modules =&gt; 'Your::Module';  # sets $Your::Module::DEBUG = 1
    use Your::Module;               # debugging is enabled
</pre>
<p>You can combine the use of both $DEBUG and DEBUG in your code, for a two-level approach to debugging. The DEBUG tests will always be resolved at compile time so they're suitable for low-level debugging that either has a performance impact or is rarely required. The $DEBUG tests will be resolved at run time, so they can be enabled or disabled at any time or place.</p>

<pre>    sub some_method {
        my $self = shift;
        $self-&gt;debug(&quot;Hello from some_method()&quot;) if DEBUG;
        $self-&gt;debug(&quot;Goodbye from some_method()&quot;) if $DEBUG;
    }
</pre> <h2>IMPORT OPTIONS</h2>
<p>All of the debugging methods can be imported selectively into your module. For example:</p>

<pre>    use Badger::Debug 'debug debugging debug_caller';
</pre>
<p>The following import options are also provided.</p> <h3>default</h3>
<p>Used to set the default debugging value and import various debugging methods and flags.</p>

<pre>    use Badger::Debug
        default =&gt; 0;           # debugging off by default
</pre>
<p>It imports the <b>debug()</b> and <b>debugging()</b> methods along with the $DEBUG package variable and DEBUG constant.</p>
<p>See &quot;The Whole Caboodle&quot; for further discussion on using it.</p> <h3>$DEBUG</h3>
<p>Used to define a $DEBUG variable in your module. A default value should be specified which will be used to set the $DEBUG value if it isn't already defined.</p>

<pre>    use Badger::Debug
        '$DEBUG' =&gt; 0;           # debugging off by default
    print $DEBUG;                # 0
</pre> <h3>DEBUG</h3>
<p>Used to define a &quot;DEBUG&quot; constant in your module. If the $DEBUG package variable is defined then the &quot;DEBUG&quot; constant will be set to whatever value it contains. Otherwise it will be set to the default value you provide.</p>

<pre>    use Badger::Debug
        'DEBUG' =&gt; 0;            # debugging off by default
    print DEBUG;                 # 0
</pre> <h3>modules</h3>
<p>This option can be used to set the $DEBUG value true in one or more packages. This ensures that any debugging will be enabled in those modules.</p>

<pre>    use Badger::Debug
        modules =&gt; 'My::Module::One My::Module::Two';
    use My::Module::One;        # debugging enabled in both modules
    use My::Module::Two;
</pre>
<p>Modules that haven't yet been loaded will have both compile time (DEBUG) and run time ($DEBUG) debugging enabled. Modules that have already been loaded will only have run time debugging enabled.</p> <h3>dumps</h3>
<p>This option can be used to construct a specialised <b>dump()</b> method for your module. The method is used to display nested data in serialised text form for debugging purposes. The default <b>dump()</b> method for an object will display all items stored within the object. The &quot;dumps&quot; import option can be used to limit the dump to only display the fields specified.</p>

<pre>    package Your::Module;
    use Badger::Debug dumps =&gt; 'foo bar baz';
    # ...more code...
    package main;
    my $object = Your::Module-&gt;new;
    print $object-&gt;dump;            # dumps foo, bar and baz
</pre> <h3>colour / color</h3>
<p>Either of these (depending on your spelling preference) can be used to enable colourful (or colorful) debugging.</p>

<pre>    use Badger::Debug 'colour';
</pre>
<p>Debugging messages will then appear in colour (on a terminal supporting ANSI escape sequences). See the Badger::Test module for an example of this in use.</p> <h3>:debug</h3>
<p>Imports all of the <b>debug()</b>, <b>debugging()</b>, <b>debug_up()</b>, <b>debug_caller()</b>, debug_callers and <b>debug_args()</b> methods.</p> <h3>:dump</h3>
<p>Imports all of the <b>dump()</b>, <b>dump_ref()</b>, <b>dump_hash()</b>, <b>dump_list()</b>, <b>dump_text()</b>, <b>dump_data()</b> and <b>dump_data_inline()</b> methods.</p> <h2>DEBUGGING METHODS</h2> <h3>debug($msg1, $msg2, ...)</h3>
<p>This method can be used to generate debugging messages.</p>

<pre>    $object-&gt;debug(&quot;Hello &quot;, &quot;World\n&quot;);
</pre>
<p>It prints all argument to STDERR with a prefix indicating the class name, file name and line number from where the debug() method was called.</p>

<pre>    [Badger::Example line 42] Hello World
</pre>
<p>At some point in the future this will be extended to allow you to tie in debug hooks, e.g. to forward to a logging module.</p> <h3>debugf($format, $arg1, $arg2, ...)</h3>
<p>This method provides a printf()-like wrapper around <b>debug()</b>.</p>

<pre>    $object-&gt;debugf('%s is %s', e =&gt; 2.718);    # e is 2.718
</pre> <h3>debug_up($n, $msg1, $msg2, ...)</h3>
<p>The <b>debug()</b> method generates a message showing the file and line number from where the method was called. The debug_up() method can be used to report the error from somewhere higher up the call stack. This is typically used when you create your own debugging methods, as shown in the following example.</p>

<pre>    sub parse {
        my $self = shift;
        while (my ($foo, $bar) = $self-&gt;get_foo_bar) {
            $self-&gt;trace($foo, $bar);               # report line here
            # do something
        }
    }
    sub trace {
        my ($self, $foo, $bar) = @_;
        $self-&gt;debug_up(2, &quot;foo: $foo  bar: $bar&quot;); # not here
    }
</pre>
<p>The trace() method calls the <b>debug_up()</b> method telling it to look <i>two</i> levels up in the caller stack instead of the usual <i>one</i> (thus &quot;debug_up(1,...)&quot; has the same effect as debug(...)). So instead of reporting the line number in the trace() subroutine (which would be the case if we called debug(...) or &quot;debug_up(1,...)&quot;), it will correctly reporting the line number of the call to trace() in the parse() method.</p> <h3>debug_at($info, $message)</h3>
<p>This method is a wrapper around <b>debug()</b> that allows you to specify a different location to be added to the message generated.</p>

<pre>    $at-&gt;debug_at(
        {
            where =&gt; 'At the edge of time',
            line  =&gt; 420
        },
        'Flying sideways'
    );
</pre>
<p>This generates the following debug message:</p>

<pre>    [At the edge of time line 420] Flying sideways
</pre>
<p>Far out, man!</p>
<p>You can change the $FORMAT package variable to define a different message structure. As well as the pre-defined placeholders (see the $FORMAT documentation) you can also define your own custom placeholders like &quot;&lt;server&gt;&quot; in the following example.</p>

<pre>    $Badger::Debug::FORMAT = '&lt;server&gt;: &lt;msg&gt; at line &lt;line&gt; of &lt;file&gt;';
</pre>
<p>You must then provide values for the additional placeholder in the $info hash array when you call the <b>debug_at()</b> method.</p>

<pre>    $at-&gt;debug_at(
        { server =&gt; 'Alpha' },
        'Normality is resumed'
    );
</pre>
<p>You can also specify a custom format in the $info hash array.</p>

<pre>    $at-&gt;debug_at(
        { format =&gt; '&lt;msg&gt; at line &lt;line&gt; of &lt;file&gt;' },
        'Normality is resumed'
    );
</pre> <h3><b>debug_caller()</b></h3>
<p>Prints debugging information about the current caller.</p>

<pre>    sub wibble {
        my $self = shift;
        $self-&gt;debug_caller;
    }
</pre> <h3><b>debug_callers()</b></h3>
<p>Prints debugging information about the complete call stack.</p>

<pre>    sub wibble {
        my $self = shift;
        $self-&gt;debug_callers;
    }
</pre> <h3><b>debug_args()</b></h3>
<p>Prints debugging information about the arguments passed.</p>

<pre>    sub wibble {
        my $self = shift;
        $self-&gt;debug_args(@_);
    }
</pre> <h3>debugging($flag)</h3>
<p>This method of convenience can be used to set the $DEBUG variable for a module. It can be called as a class or object method.</p>

<pre>    Your::Module-&gt;debugging(1);     # turn debugging on
    Your::Module-&gt;debugging(0);     # turn debugging off
</pre> <h3>debug_modules(@modules)</h3>
<p>This method can be used to set the $DEBUG true in one or more modules. Modules can be specified as a list of package names, a reference to a list, or a whitespace delimited string.</p>

<pre>    Badger::Debug-&gt;debug_modules('Your::Module::One Your::Module::Two');
</pre>
<p>The method is also accessible via the modules import option.</p> <h2>DATA INSPECTION METHODS</h2>
<p>These methods of convenience can be used to inspect data structures. The emphasis is on brevity for the sake of debugging rather than full blown inspection. Use Data::Dumper or on of the other fine modules available from CPAN if you want something more thorough.</p>
<p>The methods below are recursive, so <b>dump_list()</b>, on finding a hash reference in the list will call <b>dump_hash()</b> and so on. However, this recursion is deliberately limited to no more than $MAX_DEPTH levels deep (3 by default). Remember, the emphasis here is on being able to see enough of the data you're dealing with, neatly formatted for debugging purposes, rather than being overwhelmed with the big picture.</p>
<p>If any of the methods encounter an object then they will call its <b>dump()</b> method if it has one. Otherwise they fall back on <b>dump_ref()</b> to expose the internals of the underlying data type. You can create your own custom <b>dump()</b> method for you objects or use the dumps import option to have a custom <b>dump()</b> method defined for you.</p> <h3><b>dump()</b></h3>
<p>Debugging method which returns a text representation of the object internals.</p>

<pre>    print STDERR $object-&gt;dump();
</pre>
<p>You can define your own dump() for an object and this will be called whenever your object is dumped. The dumps import option can be used to generate a custom dump() method.</p> <h3>dump_ref($ref)</h3>
<p>Does The Right Thing to call the appropriate dump method for a reference of some kind.</p> <h3>dump_hash(\%hash)</h3>
<p>Debugging method which returns a text representation of the hash array passed by reference as the first argument.</p>

<pre>    print STDERR $object-&gt;dump_hash(\%hash);
</pre> <h3>dump_list(\@list)</h3>
<p>Debugging method which returns a text representation of the array passed by reference as the first argument.</p>

<pre>    print STDERR $object-&gt;dump_list(\@list);
</pre> <h3>dump_text($text)</h3>
<p>Debugging method which returns a truncated and sanitised representation of the text string passed (directly or by reference) as the first argument.</p>

<pre>    print STDERR $object-&gt;dump_text($text);
</pre>
<p>The string will be truncated to $MAX_TEXT characters and any newlines will be converted to &quot;\n&quot; representations.</p> <h3>dump_data($item)</h3>
<p>Debugging method which calls the appropriate dump method for the item passed as the first argument. If it is an object with a <b>dump()</b> method then that will be called, otherwise it will fall back on <b>dump_ref()</b>, as it will for any other non-object references. Non-references are passed to the <b>dump_text()</b> method.</p>

<pre>    print STDERR $object-&gt;dump_data($item);
</pre> <h3>dump_data_inline($item)</h3>
<p>Wrapper around <b>dump_data()</b> which strips any newlines from the generated output, suitable for a more compact debugging output.</p>

<pre>    print STDERR $object-&gt;dump_data_inline($item);
</pre> <h2>MISCELLANEOUS METHODS</h2> <h3><b>enable_colour()</b></h3>
<p>Enables colourful debugging and error messages.</p>

<pre>    Badger::Debug-&gt;enable_colour;
</pre> <h2>PACKAGE VARIABLES</h2> <h3>$FORMAT</h3>
<p>The <b>debug()</b> method uses the message format in the $FORMAT package variable to generate debugging messages. The default value is:</p>

<pre>    [&lt;where&gt; line &lt;line&gt;] &lt;msg&gt;
</pre>
<p>The &quot;&lt;where&lt;gt&quot;&gt;, &quot;&lt;line&gt;&quot; and &quot;&lt;msg&gt;&quot; markers denote the positions where the class name, line number and debugging message are inserted. You can embed any of the following placeholders into the message format:</p>

<pre>    msg     The debugging message
    file    The name of the file where the debug() method was called from
    line    The line number that it was called from
    pkg     The package that it was called from
    class   The class name of the object that the method was called against
    where   A summary of the package and class
    date    The current date
    time    The current time
</pre>
<p>If the &quot;class&quot; is the same as the &quot;pkg&quot; then &quot;where&quot; will contain the same value. If they are different then &quot;where&quot; will be set equivalent to &quot;&lt;pkg&gt; (&lt;class&gt;)&quot;. This is the case when the <b>debug()</b> method is called from a base class method (&quot;pkg&quot; will be the base class name from where the call was made) against a subclass object (&quot;class&quot; will be the subclass name).</p>
<p>See also the <b>debug_at()</b> method which allows you to specify a custom format and/or additional placeholder values.</p> <h3>$MAX_DEPTH</h3>
<p>The maximum depth that the data inspection methods will recurse to.</p> <h3>$MAX_TEXT</h3>
<p>The maximum length of text that will be returned by <b>dump_text()</b>.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
