---
title: "Badger::Exception(3)"
name: "badger-exception"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-exception/"
description: "Badger::Exception – structured exception for error handling"
---

<p>Badger::Exception – structured exception for error handling</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Exception;
    # create exception object
    my $exception = Badger::Exception-&gt;new({
        type =&gt; $type,
        info =&gt; $info,
    });
    # query exception type and info fields
    $type = $exception-&gt;type();
    $info = $exception-&gt;info();
    ($type, $info) = $exception-&gt;type_info();
    # print string summarising exception
    print $exception-&gt;text();
    # use automagic stringification
    print $exception;
    # throw exception
    $exception-&gt;throw;</code></pre><h2>DESCRIPTION</h2>
<p>This module defines an object class for representing exceptions. These are simple objects that store various bits of information about an error condition.</p>
<p>The &quot;type&quot; denotes what kind of error occurred (e.g. '&quot;file&quot;', '&quot;parser&quot;', '&quot;database&quot;', etc.). The &quot;info&quot; field provides further information about the error (e.g. '&quot;foo/bar.html not found&quot;', '&quot;parser error at line 42&quot;', '&quot;server is on fire&quot;', etc). Other optional fields include &quot;file&quot; and &quot;line&quot; for specifying the location of the error.</p>
<p>In most cases you wouldn't generate and/or throw an exception object directly from your code. A better approach is to define a throw() method in a base class which does this for you.</p>
<p>The Badger::Base module is an example of just such a module. You can use this as a base class for your modules to inherit the <b>throw()</b> method.</p>
<p>Here's an example of a module that implements a method which expects an argument. If if doesn't get the argument it's looking for then it throws an exception via the inherited <b>throw()</b> method. The exception type is &quot;example&quot; and the additional information is &quot;No argument specified&quot;.</p>

<pre>    package Your::Module;
    use base 'Badger::Base';
    sub example_method {
        my $self = shift;
        my $arg  = shift
            || self-&gt;throw( example =&gt; 'No argument specified' );
        # ...do something with ...
    }
</pre>
<p>The <b>error()</b> provides a higher level of abstraction. You provide the error message (which becomes the exception &quot;info&quot;) and it will generate an exception type based on the package name of your module.</p>

<pre>    package Your::Module;
    use base 'Badger::Base';
    sub example_method {
        my $self = shift;
        my $arg  = shift
            || self-&gt;error('No argument specified' );
        # ...do something with ...
    }
</pre>
<p>In the example above, an exception will be thrown with a &quot;type&quot; defined as &quot;your.module&quot;. The module name is converted to lower case and the package delimiters are replaced with dots. There are configuration options that allow you to define other exceptions types. Consult the Badger::Base documentation for further information.</p>
<p>You can choose any values you like for &quot;type&quot; and &quot;info&quot;. The &quot;type&quot; is used to identify what kind of error occurred and should be a short word like &quot;&quot;example&quot;&quot;, or a dot-separated sequence of words like &quot;&quot;example.file.missing&quot;&quot;. In the latter case, dotted exception types are assumed to represent a hierarchy where &quot;example.file.missing&quot; error is a more specialised kind of &quot;example.file&quot; error, which in turn is a more specialised kind of &quot;example&quot; error. The <b>match_type()</b> method takes this into account when matching exception types.</p>

<pre>    eval {
        # some code that throws an exception
    };
    if ($@) {
        if ($@-&gt;match_type('example')) {
            # caught 'example' or 'example.*' error
            # ...now do something
        }
        else {
            # re-throw any other exception types
            $@-&gt;throw;
        }
    }
</pre>
<p>The &quot;info&quot; field should provide a more detailed error message in a format suitable for human consumption.</p> <h3>STACK TRACING</h3>
<p>The &quot;Badger::Exception&quot; module also has a tracing mode which will automatically save the caller stack at the point at which the error is thrown. This allows you to inspect the full code path which led to the error from the comfort of you exception catching code, rather than having to deal with it at the point where the error is throw.</p>

<pre>    # deep in your code somewhere.... in a class derived from Badger::Base
    $self-&gt;throw(
        database =&gt; 'The database is made of cheese',
        trace    =&gt; 1,
    );
</pre>
<p>The text() method (which is called whenever the object is stringified) will then append a stack track to the end of the generated message.</p>

<pre>    # high up in your calling code:
    eval { $object-&gt;do_something_gnarly };
    if ($err = $@) {
        print $err;
        exit;
    }
</pre>
<p>You can also call the <b>stack()</b> method to return the stored call stack information, or the <b>stack_trace()</b> method to see a textual summary.</p>
<p>You can enable the tracing behaviour for all exception objects by setting the $TRACE package variable.</p>

<pre>    use Badger::Exception;
    $Badger::Exception::TRACE = 1;
</pre>
<p>The trace import hook is provided as a short-cut for this.</p>

<pre>    use Badger::Exception trace =&gt; 1;
</pre> <h2>IMPORT HOOKS</h2> <h3>trace</h3>
<p>This import hook can be used to set the $TRACE package variable to enable stack tracing for the Badger::Exception module.</p>

<pre>    use Badger::Exception trace =&gt; 1
</pre>
<p>When stack tracing is enabled, the exception will store information about the calling stack at the point at which it is thrown. This information will be displayed by the <b>text()</b> method. It is also available in raw form via the <b>stack()</b> method.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Constructor method for creating a new exception.</p>

<pre>    my $exception = Badger::Exception-&gt;new(
        type =&gt; 'database',
        info =&gt; 'could not connect',
        file =&gt; '/path/to/file.pm',
        line =&gt; 420,
    );
</pre> <h3><b>type()</b></h3>
<p>When called without arguments, this method returns the exception type, as defined by the first argument passed to the new() constructor method.</p>

<pre>    my $type = $exception-&gt;type();
</pre>
<p>It can also be called with an argument to set a new type for the exception.</p>

<pre>    $exception-&gt;type('database');
</pre> <h3><b>info()</b></h3>
<p>When called without arguments, this method returns the information field for the exception.</p>

<pre>    my $info = $exception-&gt;info();
</pre>
<p>It can also be called with an argument to define new information for the exception.</p>

<pre>    $exception-&gt;info('could not connect');
</pre> <h3><b>file()</b></h3>
<p>Method to get or set the name of the file in which the exception was raised.</p>

<pre>    $exception-&gt;file('path/to/file.pm');
    print $exception-&gt;file;                 # /path/to/file.pm
</pre> <h3><b>line()</b></h3>
<p>Method to get or set the line number at which the exception was raised.</p>

<pre>    $exception-&gt;line(420);
    print $exception-&gt;line;                 # 420
</pre> <h3><b>text()</b></h3>
<p>This method returns a text representation of the exception object. The string returned is formatted as &quot;$type error - $info&quot;.</p>

<pre>    print $exception-&gt;text();   # database error - could not connect
</pre>
<p>This method is also bound to the stringification operator, allowing you to simple &quot;print&quot; the exception object to get the same result as calling text() explicitly.</p>

<pre>    print $exception;   # database error - could not connect
</pre> <h3><b>trace()</b></h3>
<p>Method to get or set the flag which determines if the exception captures a stack backtrace at the point at which it is thrown. It can be called as an object method to affect an individual exception object, or as a class method to get or set the $TRACE package variable which provides the default value for any exceptions created from then on.</p>

<pre>    $exception-&gt;trace(1);               # object method
    print $exception-&gt;trace;            # 1
    Badger::Exception-&gt;trace(1);        # class method - sets $TRACE
    print Badger::Exception-&gt;trace;     # 1
</pre> <h3><b>match_type()</b></h3>
<p>This method selects and returns a type string from the arguments passed that is the nearest correct match for the current exception type. This is used to select the most appropriate handler for the exception.</p>

<pre>    my $match = $exception-&gt;match_type('file', 'parser', 'database')
        || die &quot;no match for exception\n&quot;;
</pre>
<p>In this example, the exception will return one of the values &quot;file&quot;, &quot;parser&quot; or &quot;database&quot;, if and only if its type is one of those values. Otherwise it will return undef;</p>
<p>Exception types can be organised into a hierarchical structure by delimiting each part of the type with a period. For example, the &quot;database&quot; exception type might be further divided into the more specific &quot;database.connection&quot;, &quot;database.query&quot; and &quot;database.server_on_fire&quot; exception types.</p>
<p>An exception of type &quot;database.connection&quot; will match a handler type of &quot;database.connection&quot; or more generally, &quot;database&quot;. The longer (more specific) handler name will always match in preference to a shorter (more general) handler as shown in the next example:</p>

<pre>    $exception-&gt;type('database.connection');
    my $match = $exception-&gt;match_type('database', 'database.connection')
        || die &quot;no match for exception\n&quot;;
    print $match;    # database.connection
</pre>
<p>When there is no exact match, the match_type() method will return something more general that matches. In the following example, there is no specific handler type for &quot;database.exploded&quot;, but the more general &quot;database&quot; type still matches.</p>

<pre>    $exception-&gt;type('database.exploded');
    my $match = $exception-&gt;match_type('database', 'database.connection')
        || die &quot;no match for exception\n&quot;;
    print $match;    # database
</pre>
<p>You can also specify multiple exception types using a reference to a list.</p>

<pre>    if ($exception-&gt;match_type(['warp.drive', 'shields'])) {
        ...
    }
</pre>
<p>Or using a single string of whitespace delimited exception types.</p>

<pre>    if ($exception-&gt;match_type('warp.drive shields')) {
        ...
    }
</pre>
<p>You can also pass a reference to a hash array in which the keys are exception types. The corresponding value for a matching type will be returned.</p>

<pre>    my $type_map = {
        'warp.drive'    =&gt; 'propulsion',
        'impulse.drive' =&gt; 'propulsion',
        'shields'       =&gt; 'defence',
        'phasers'       =&gt; 'defence'
    };
    if ($exception-&gt;match_type($type_map)) {
        ...
    }
</pre> <h3><b>throw()</b></h3>
<p>This method throws the exception by calling die() with the exception object as an argument. If the $TRACE flag is set to a true value then the method will first save the pertinent details from a stack backtrace into the exception object before throwing it.</p> <h3><b>stack()</b></h3>
<p>If stack tracing is enabled then this method will return a reference to a list of information from the caller stack at the point at which the exception was thrown. Each item in the list is a reference to a list containing the information returned by the inbuilt caller() method. See &quot;perldoc -f caller&quot; for further information.</p>

<pre>    use Badger::Exception trace =&gt; 1;
    eval {
        # some code that throws an exception object
        $exception-&gt;throw();
    };
    my $catch = $@;                 # exception object
    my $stack = $catch-&gt;stack;
    foreach my $caller (@$stack) {
        my ($pkg, $file, $line, @other_stuff) = @$caller;
        # do something
    }
</pre>
<p>The first set of information relates to the immediate caller of the <b>throw()</b> method. The next item is the caller of that method, and so on.</p> <h3><b>stack_trace()</b></h3>
<p>If stack tracing is enabled then this method returns a text string summarising the caller stack at the point at which the exception was thrown.</p>

<pre>    use Badger::Exception trace =&gt; 1;
    eval {
        # some code that throws an exception object
        $exception-&gt;throw();
    };
    if ($@) {
        print $@-&gt;stack_trace;
    }
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Badger::Base</p>
