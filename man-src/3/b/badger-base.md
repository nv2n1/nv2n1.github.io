---
title: "Badger::Base(3)"
name: "badger-base"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-base/"
description: "Badger::Base – base class module"
---

<p>Badger::Base – base class module</p> <h2>SYNOPSIS</h2>
<pre><code>    # define a new object class derived from Badger::Base
    package Your::Badger::Module;
    use base 'Badger::Base';
    sub init {
        my ($self, $config) = @_;
        # $config is a hash of named parameters
        # - let's assume 'name' is mandatory
        $self-&gt;{ name } = $config-&gt;{ name }
            || return $self-&gt;error('no name specified');
        # save the rest of the config for later
        $self-&gt;{ config } = $config;
        # return $self to indicate success
        return $self;
    }
    # ...any other methods follow....
    # now use it
    use Your::Badger::Module
    my $object = Your::Badger::Module-&gt;new( name =&gt; 'Brian' );</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a base class object from which most of the other &quot;Badger&quot; modules are derived. It implements a number of methods to aid in object creation, configuration, error handling and debugging.</p>
<p>You can use it as a base class for your own modules to inherit the methods that it provides.</p>

<pre>    package Your::Badger::Module;
    use base 'Badger::Base';
</pre>
<p>You can inherit the default <b>new()</b> constructor method and define your own <b>init()</b> method to initialise objects.</p>

<pre>    sub init {
        my ($self, $config)
        # $config is a hash of named parameters
        # - let's assume 'name' is mandatory
        $self-&gt;{ name } = $config-&gt;{ name }
            || return $self-&gt;error('no name specified');
        # save the rest of the config in case any other
        # methods want to use it later
        $self-&gt;{ config } = $config;
        # return $self to indicate success
        return $self;
    }
</pre>
<p>You can then use your module and instantiate objects. The <b>new()</b> method accepts a list or reference to a hash array of named parameters.</p>

<pre>    use Your::Badger::Module;
    # list of named parameters
    my $object = Your::Badger::Module-&gt;new( name =&gt; 'Brian' );
    # hash ref of name parameters
    my $object = Your::Badger::Module-&gt;new({ name =&gt; 'Brian' });
</pre>
<p>&quot;Badger::Base&quot; provides a number of other methods that are generally suitable for all (or most) objects to inherit. These include methods for error reporting, debugging and raising warnings.</p> <h2>METHODS</h2> <h3>new(\%config)</h3>
<p>This is a general purpose constructor method. It accepts either a reference to a hash array of named parameters or a list of named parameters which are then folded into a hash reference.</p>

<pre>    # hash reference of named params
    my $object = Your::Badger::Module-&gt;new({
        arg1 =&gt; 'value1',
        arg2 =&gt; 'value2',
        ...etc...
    });
    # list of named params
    my $object = Your::Badger::Module-&gt;new(
        arg1 =&gt; 'value1',
        arg2 =&gt; 'value2',
        ...etc...
    );
</pre>
<p>The constructor creates a new object by blessing a hash reference and then calling the init() method. A reference to the hash array of named parameters is passed as a single argument. In most cases you should be able to re-use the existing <b>new()</b> method and define your own <b>init()</b> method to initialise the object.</p>
<p>The new() method returns whatever the <b>init()</b> method returns. This will normally be the $self object reference, but your own <b>init()</b> methods are free to return whatever they like. However, it must be a true value of some kind or the <b>new()</b> method will throw an error indicating that the <b>init()</b> method failed.</p> <h3>init(\%config)</h3>
<p>This initialisation method is called by the new() constructor method. This is the method that you'll normally want to redefine when you create a subclass of &quot;Badger::Base&quot;.</p>
<p>The init() method is passed a reference to a hash array of named configuration parameters. The method may perform any configuration or initialisation processes and should generally return the $self reference to indicate success.</p>

<pre>    sub init {
        my ($self, $config) = @_;
        # set the 'answer' parameter or default to 42
        $self-&gt;{ answer } = $config-&gt;{ answer } || 42;
        return $self;
    }
</pre>
<p>The init() method can return any true value which will then be sent back as the return value from <b>new()</b>. In most cases you'll want to return the $self object reference, but the possibility exists of returning other values instead (e.g. to implement singletons, prototypes, or some other clever object trickery).</p>
<p>If something goes wrong in the init() method then you should call the <b>error()</b> method (or <b>error_msg()</b>) to throw an error.</p>

<pre>    sub init {
        my ($self, $config) = @_;
        # set the 'answer' parameter or report error
        $self-&gt;{ answer } = $config-&gt;{ answer }
            || return $self-&gt;error('no answer supplied');
        return $self;
    }
</pre>
<p>The only function of the default <b>init()</b> method in &quot;Badger::Base&quot; is to save a reference to the $config hash array in &quot;$self-&gt;{ config }&quot;. If you use the default <b>init()</b> method, or add an equivalent line to your own <b>init()</b> method, then you can defer inspection of the configuration parameters until later. For example, you might have a method which does something like this:</p>

<pre>    our $DATE_FORMAT = '%Y-%d-%b';
    sub date_format {
        my $self = shift;
        return @_
            ? ($self-&gt;{ date_format } = shift)      # set from argument
            :  $self-&gt;{ date_format }               # get from self...
           ||= $self-&gt;{ config }-&gt;{ date_format }   #  ...or config...
           ||  $DATE_FORMAT;                        #  ...or pkg var
    }
</pre>
<p>This allows you to use &quot;$self-&gt;{date_format}&quot; as a working copy of the value while keeping the original configuration value (if any) intact in &quot;$self-&gt;{config}-&gt;{date_format}&quot;. The above method will set the value if you pass an argument and return the current value if you don't. If no current value is defined then it defaults to the value in the config hash or the $DATE_FORMAT package variable. Now any other methods that require access to a date format need only call to the date_format() method to have it Do The Right Thing.</p>
<p>The benefit here is that you don't have to waste time (and memory) in the <b>init()</b> method copying the &quot;date_format&quot; parameter from $config into $self. That doesn't mean that it's always the right thing to do, but it can be useful for configuration options that are infrequently used.</p>
<p>The <b>on_error()</b> and <b>on_warn()</b> methods follow this protocol. They look for an &quot;ON_ERROR&quot; or &quot;ON_WARN&quot; item in $self or an &quot;on_error&quot; or &quot;on_warn&quot; parameter in &quot;$self-&gt;{config}&quot;. If you want to define &quot;on_error&quot; and/or &quot;on_warn&quot; handlers as configuration parameters then you'll need to either copy the $config reference into &quot;$self-&gt;{config}&quot; or copy the individual items into &quot;$self-&gt;{ON_ERROR}&quot; and/or &quot;$self-&gt;{ON_WARN}&quot;, respectively.</p>

<pre>    # either copy the config...
    sub init {
        my ($self, $config) = @_;
        $self-&gt;{ config } = $config;
        # ...more code...
        return $self;
    }
    # ...or the individual items
    sub init {
        my ($self, $config) = @_;
        # no need to check if either of these are defined because the
        # on_warn() and on_error() methods will Do The Right Thing.
        $self-&gt;{ ON_WARN  } = $config-&gt;{ on_warn  };
        $self-&gt;{ ON_ERROR } = $config-&gt;{ on_error };
        # ...more code...
        return $self;
    }
</pre>
<p>With either of the above in place, you can then define &quot;on_warn&quot; and &quot;on_error&quot; handlers and expect them to work when the <b>error()</b> and <b>warn()</b> methods are called.</p>

<pre>    my $object = Your::Badger::Module-&gt;new(
        on_warn  =&gt; \&amp;my_warn,
        on_error =&gt; \&amp;my_error,
    );
    $object-&gt;warn(&quot;Rebel Alliance engaging&quot;);    # calls my_warn()
    $object-&gt;error(&quot;Exhaust port unshielded!&quot;);  # calls my_error()
</pre> <h3>warn($message)</h3>
<p>A method to raise a warning. The default behaviour is to forward all arguments to Perl's &quot;warn&quot; function. However, you can install your own warning handlers on a per-class or per-object basis using the <b>on_warn()</b> method or by setting a $ON_WARN package variable in your module. See <b>on_warn()</b> for further details.</p>

<pre>    $object-&gt;warn(&quot;Careful with that axe, Eugene!&quot;);
</pre> <h3>on_warn($handler, $another_handler, ...)</h3>
<p>This method allows you to install one or more callback handlers which are called whenever a warning is raised via the <b>warn()</b> method. Multiple handlers can be installed and will be called in turn whenever an error occurs. The warning message is passed as an argument to the handlers.</p>
<p>For example, if you wanted to forward warning messages to your favourite logging tool, you might do something like this:</p>

<pre>    my $log = My::Fave::Log::Tool-&gt;new(%log_config);
    $object-&gt;on_warn(
        sub {
            my $message = shift;
            $log-&gt;warning(&quot;$message);
            return $message;
        }
    );
</pre>
<p>The value returned from the callback is forwarded to the next handler (if there is one). If a callback returns a false value or an empty list then the remaining handlers will not be called.</p>
<p>The default behaviour of the on_warn() method is to replace any existing warning handlers with the new one(s) specified. You can prefix the handler(s) with 'before' or 'after' to add them to the existing list of handlers. e.g.</p>

<pre>    $object-&gt;on_warn( before =&gt; \&amp;one, \&amp;two );
    $object-&gt;on_warn( after  =&gt; \&amp;one, \&amp;two );
</pre>
<p>The <b>on_warn()</b> method returns a reference to the list, so you can also monkey about with it directly if you want the handler(s) to go somewhere else.</p>

<pre>    my $handlers = $object-&gt;on_warn;
    shift(@$handlers, \&amp;one);       # add before existing handlers
    push(@$handlers, \&amp;two);        # add after existing handlers
</pre>
<p>You can also specify a method name as a warning handler. For example, if you want to automatically upgrade all warnings to errors for a particular object, you can write this:</p>

<pre>    $object-&gt;on_warn('error');      # calls $object-&gt;error() on warnings
</pre>
<p>You can also specify 'warn' as a handler which will call Perl's warn() function. This is the default value. To explicitly disable any handlers, you can use a value of 0.</p>

<pre>    $object-&gt;on_warn('warn');       # raise warning - the default action
    $object-&gt;on_warn(0);            # no warnings
</pre>
<p>These values can be imported from Badger::Constants as the &quot;WARN&quot; and &quot;NONE&quot; constants.</p>

<pre>    use Badger::Constants 'WARN NONE';
    $object-&gt;on_warn(WARN);         # raise warning - the default action
    $object-&gt;on_warn(NONE);         # no warnings
</pre>
<p>The <b>on_warn()</b> method works equally well as a class method. In this case it sets the $ON_WARN package variable for the class. This acts as the default handler list for any objects of that class that don't explicitly define their own warning handlers.</p>

<pre>    Your::Badger::Module-&gt;on_warn(\&amp;handler_sub);
</pre>
<p>If you prefer you can define this using the $ON_WARN package variable. This will then be used as the default for all objects of this class.</p>

<pre>    package Your::Badger::Module;
    use base 'Badger::Base';
    our $ON_WARN = \&amp;handler_sub;
</pre>
<p>Multiple values should be defined using a list reference. Method names and the special &quot;warn&quot; flag can also be included.</p>

<pre>    our $ON_WARN = [ \&amp;this_code_first, 'this_method_next', 'warn' ]
</pre> <h3>error($message)</h3>
<p>The error() method is used for error reporting. When an object method fails for some reason, it calls the error() method passing an argument denoting the problem that occurred. This causes an exception object to be created (see Badger::Exception) and thrown via throw(). In this case the error() method will never return.</p>

<pre>    sub engage {
        my $self = shift;
        return $self-&gt;error('warp drive offline');
    }
</pre>
<p>Multiple arguments can be passed to the error() method. They are concatenated into a single string.</p>

<pre>    sub engage {
        my $self = shift;
        return $self-&gt;error(
            'warp drive ',
             $self-&gt;{ engine_no },
            ' is offline'
        );
    }
</pre>
<p>The error method can also be called without arguments to return the error message previously thrown by a call to error(). In this case it performs exactly the same function as the <b>reason()</b> method.</p>

<pre>    eval { $enterprise-&gt;engage }
        || warn &quot;Could not engage: &quot;, $enterprise-&gt;error;
</pre>
<p>The fact that the error() method can be called without arguments allows you to write things like this:</p>

<pre>    # doesn't throw anything if list is empty
    $self-&gt;error(@list_of_errors);
</pre>
<p>An existing exception object can also be passed as a single argument to the error method. In this case, the exception object is re-thrown unmodified.</p>

<pre>    sub save_the_world {
        eval { $self-&gt;world_peace };
        if ($@) {
            $self-&gt;call_international_rescue($@);   # call Thunderbirds
            return $self-&gt;error($@);                # re-throw error
        };
    }
</pre>
<p>ASIDE: You may have noticed in these examples that I'm using the &quot;return&quot; keyword when raising an error. For example:</p>

<pre>    return $self-&gt;error('warp drive offline');
</pre>
<p>The error() method doesn't return when you call it with arguments so the &quot;return&quot; keyword has no effect whatsoever. However, I like to put it there to give a clear indication of what my intentions are at that point. It also means that the code will continue to return even if a subclass should &quot;accidentally&quot; define a different <b>error()</b> method that doesn't throw an error (don't laugh - it happens). It's also useful when used in conjunction with syntax highlighting to see at a glance where the potential exit points from a method are (assuming you make &quot;return&quot; bright red or something obvious like I do).</p>
<p>The error() method can also be called as a class method. In this case, it updates and retrieves the $ERROR package variable in the package of the subclass module. This can be used to raise and examine errors thrown by class methods.</p>

<pre>    # calling package error() method
    my $object = eval { Your::Badger::Module-&gt;new() }
        || warn &quot;Could not create badger module: &quot;,
                Your::Badger::Module-&gt;error();
    # accessing $ERROR package variable
    my $object = eval { Your::Badger::Module-&gt;new() }
        || warn 'Could not create badger module: &quot;,
                $Your::Badger::Module::ERROR;
</pre> <h3>on_error($handler, $another_handler, ...)</h3>
<p>This method is similar to <b>on_warn()</b> in allowing you to install a callback handler which is called whenever an error is raised via the <b>error()</b> method (or the <b>error_msg()</b> wrapper).</p>

<pre>    $world-&gt;on_error(
        sub {
            my $message = shift;
            Thunderbirds-&gt;call({
                priority =&gt; IR_PRIORITY_HIGH,
                message  =&gt; $message,
            });
            return $message;    # forward message to next handler
        }
    );
</pre>
<p>The value returned from the callback is forwarded to the next handler. If a callback returns a false value or an empty list then the remaining handlers will not be called. However, the error will still be raised regardless of what any of the handlers do or return.</p> <h3>decline($reason, $more_reasons, ...)</h3>
<p>The decline() method is used to indicate that a method failed but without raising an error. It is typically used for methods that are asked to fetch a resource (e.g. a record in a database, file in a filesystem, etc.) that may not exist. In the case where it <i>isn't</i> considered an error if the requested resource is missing then the method can call the <b>decline()</b> method. It works like <b>error()</b> in that it stores the message internally for later inspection via <b>reason()</b>. But instead of throwing the message as an exception, it simply returns &quot;undef&quot;</p>

<pre>    sub forage {
        my ($self, $name) = @_;
        # hard error if database isn't connected
        my $db = $self-&gt;{ database }
            || return $self-&gt;error('no database')
        if ($thing = $db-&gt;fetch_thing($name)) {
            # return true value on success
            return $thing;
        }
        else {
            # soft decline if not found
            return $self-&gt;decline(&quot;not found: $name&quot;)
        }
    }
</pre>
<p>Like <b>error()</b>, the <b>decline()</b> method can be called without arguments to return the most recent decline message, although it's probably better to use <b>reason()</b> which is designed specifically for that purpose. The <b>decline()</b> method can also be called as a class method as well as an object method, as per <b>error()</b>.</p> <h3><b>declined()</b></h3>
<p>Returns the values of the internal flag which indicates if an object declined by calling the <b>decline()</b> method. This is set to 1 whenever the <b>decline()</b> method is called and cleared back to 0 whenever the <b>error()</b> method is called.</p>

<pre>    my $result = eval { $forager-&gt;fetch('nuts') };
    if ($result) {
        print &quot;result: $result\n&quot;;
    }
    elsif ($forager-&gt;declined) {
        print &quot;declined: &quot;, $forager-&gt;reason, &quot;\n&quot;;
    }
    else {
        print &quot;error: &quot;, $forager-&gt;reason, &quot;\n&quot;;
    }
</pre> <h3><b>reason()</b></h3>
<p>Returns the message generated by the most recent call to <b>error()</b> or <b>decline()</b> (or any of the wrapper methods like <b>error_msg()</b> and <b>decline_msg()</b>).</p>

<pre>    $forager-&gt;forage('nuts and berries')
        || die $forager-&gt;reason;
</pre> <h3>message($type, @args)</h3>
<p>This method generates a message using a pre-defined format. Message formats should be defined in a $MESSAGES package variable in the object's package or one of its base classes.</p>

<pre>    # base class
    package Badger::Example::One
    use base 'Badger::Base';
    our $MESSAGES = {
        hai =&gt; 'Hello %s',
    };
    # subclass
    package Badger::Example::Two;
    use base 'Badger::Example::One';
    our $MESSAGES = {
        bye =&gt; 'Goodbye %s',
    };
    # using the classes
    package main;
    my $two = Badger::Example::Two-&gt;new();
    $two-&gt;message( hai =&gt; 'World' );    # Hello World
    $two-&gt;message( bye =&gt; 'World' );    # Goodbye World
</pre>
<p>The $two object can use message formats defined in its own package (&quot;Badger::Example::Two&quot;) and also those of its base class (&quot;Badger::Example::One&quot;).</p>
<p>The messages are formatted using the <b>xprintf()</b> function in Badger::Utils. This is a thin wrapper around the built-in sprintf() function with some additional formatting controls to simplify the process of using positional arguments.</p>
<p>Messages are used internally by the <b>error_msg()</b> and <b>decline_msg()</b> methods for generating error messages, but you can use them for any kind of simple message generation.</p>
<p>There are a number of benefits to defining messages in a central repository like this.</p>
<p>First, it makes it easy to reuse the same message format in different places. Also known as the &quot;DRY&quot; principle - <i>Don't Repeat Yourself</i>.</p>
<p>Second, it allows you to put all your messages in one place instead of dotting them all over your code. The benefit here is a clearer <i>separation of</i> <i>concerns</i> between the underlying logic of your application and the presentational aspects.</p>
<p>The third benefit comes as a result of this clear separation - it becomes trivially easy to change the messages generated by your application because they're all defined in one place (possibly in several different modules if that's how you choose to break it down, but at least they're in <i>one</i> place in each of those modules). Possible applications of this include: localising an application to different spoken languages; generating messages in colour (as the Badger::Debug and Badger::Test modules do); or formatting messages as HTML.</p> <h3>warn_msg($message, @args)</h3>
<p>This is a wrapper around the <b>warn()</b> and <b>message()</b> methods. The first argument defines a message format. The remaining arguments are then applied to that format via the <b>message()</b> method. The resulting output is then forwarded to the <b>warn()</b> method.</p>

<pre>    our $NAME     = 'Badger';
    our $MESSAGES = {
        using_default =&gt; &quot;Using default value for %s: %s&quot;,
    };
    sub init {
        my ($self, $config) = @_;
        if ($config-&gt;{ name }) {
            $self-&gt;{ name } = $config-&gt;{ name };
        }
        else {
            $self-&gt;warn_msg( using_default =&gt; name =&gt; $NAME );
            $self-&gt;{ name } = $NAME;
        }
        return $self;
    }
</pre>
<p>If a &quot;name&quot; isn't provided as a configuration parameter then the default $NAME will be used and the following warning will be generated:</p>

<pre>    Using default value for name: Badger
</pre> <h3>error_msg($message, @args)</h3>
<p>This is a wrapper around the <b>error()</b> and <b>message()</b> methods, similar to <b>warn_msg()</b>.</p>

<pre>    package Your::Zoo;
    use base 'Badger::Base';
    our $MESSAGES = {
        not_found =&gt; &quot;I can't find the %s you asked for: %s&quot;,
    }
    sub animal {
        my ($self, $name) = @_;
        return $self-&gt;fetch_an_animal($name)
            || $self-&gt;error_msg( missing =&gt; animal =&gt; $name );
    }
</pre>
<p>Calling the animal() method on this object with an animal that can't be found, like this:</p>

<pre>    $zoo-&gt;animal('Badgerpotamus');
</pre>
<p>Will generate an error message like this:</p>

<pre>    your.zoo error - I can't find the animal you asked for: Badgerpotamus
</pre> <h3>decline_msg($message, @args)</h3>
<p>This is a wrapper around the <b>decline()</b> and <b>message()</b> methods, similar to <b>warn_msg()</b> and <b>error_msg()</b>.</p>

<pre>    our $MESSAGES = {
        not_found =&gt; 'No %s found in the forest',
    };
    sub forage {
        my ($self, $name) = @_;
        return $self-&gt;database-&gt;fetch_item($name)
            || $self-&gt;decline_msg( not_found =&gt; $name );
    }
</pre>
<p>The <b>reason()</b> method can be used to return the message generated.</p>

<pre>    my $food = $forager-&gt;forage('nuts')
        || warn $forager-&gt;reason;       # No nuts found in the forest
</pre> <h3>fatal_msg($message, @args)</h3>
<p>This is a wrapper around the <b>fatal()</b> and <b>message()</b> methods, similar to <b>error_msg()</b> and co.</p> <h3>throw($type, $info, %more_info)</h3>
<p>This method throws an exception by calling die(). It can be called with one argument, which can either be a Badger::Exception object (or subclass), or an error message which is upgraded to an exception object (which makes it behave exactly the same as <b>error()</b>).</p>

<pre>    # error message - same thing as error()
    $object-&gt;throw('an error has occurred');
    # exception object
    $e = Badger::Exception-&gt;new(
        type =&gt; 'engine',
        info =&gt; 'warp drive offline'
    );
    $object-&gt;throw($e);
</pre>
<p>In the first case, the <b>exception()</b> and <b>throws()</b> methods will be called to determine the exception class (Badger::Exception by default) and type for the exception, respectively.</p>
<p>The method can also be called with two arguments. The first defines the exception &quot;type&quot;, the second the error message.</p>

<pre>    $object-&gt;throw( engine =&gt; 'warp drive offline' );
</pre>
<p>The second argument can also be another exception object. If the exception has the same type as the first argument then it is re-thrown unchanged.</p>

<pre>    $e = Badger::Exception-&gt;new(
        type =&gt; 'engine',
        info =&gt; 'warp drive offline'
    );
    $object-&gt;throw( engine =&gt; $e ) };
</pre>
<p>In the example above, the $e exception already has a type of &quot;engine&quot; and so is thrown without change. If the exception types don't match, or if the exception isn't the right kind of exception object that we're expecting (as reported by <b>exception()</b>) then a new exception is thrown with the old one attached via the &quot;info&quot; field.</p>

<pre>     $object-&gt;throw( propulsion =&gt; $e );
</pre>
<p>Here a new &quot;propulsion&quot; exception is thrown, with the previous &quot;engine&quot; exception linked in via the &quot;info&quot; field. The exception object has <b>type()</b> and <b>info()</b> methods that allow you to inspect its value, iteratively if necessary. Or you can just print an exception and rely on its overloaded stringification operator to call the <b>text()</b> method. For the error thrown in the previous example, that would be:</p>

<pre>    propulsion error - engine error - warp drive offline
</pre> <h3>throw_msg($type, $message, @args)</h3>
<p>This is a wrapper around the <b>throw()</b> and <b>message()</b> methods for throwing custom exceptions using message formats to generate the error information string. The first argument defines the exception type. The second is the name of the message format. The remaining arguments are uses to populate the placeholders in the message format.</p>

<pre>    our $MESSAGES = {
        offline =&gt; '%s is offline',
    };
    sub engage {
        my $self = shift;
        $self-&gt;throw_msg( warp =&gt; offline =&gt; 'warp drive' )
            unless $self-&gt;warp_drive_ready;
        # make it so
    }
    # throws the following exception:
    warp error - warp drive is offline
</pre> <h3>try($method, @args)</h3>
<p>This method wraps another method call in an &quot;eval&quot; block to catch any exceptions thrown.</p>

<pre>    my $result = $object-&gt;try( fetch =&gt; 'answer' ) || 42;
</pre>
<p>This example is equivalent to:</p>

<pre>    my $result = eval { $object-&gt;fetch('answer') } || 42;
</pre>
<p>The error thrown can be retrieved using the reason() method.</p>

<pre>    my $result = $object-&gt;try( fetch =&gt; 'answer' )|| do {
        warn &quot;Could not fetch answer: &quot;, $object-&gt;reason;
        42;     # a sensible default
    };
</pre>
<p>If you call the try() method without any arguments then it will return a &quot;Badger::Base::Trial&quot; object as a wafer thin wrapper around the original object. Any methods called on this delegate object will be forwarded to the original object, wrapped up in an &quot;eval&quot; block to catch any errors thrown.</p>

<pre>    my $result = $object-&gt;try-&gt;fetch('answer') ||= do {
        ...
    };
</pre> <h3>catch($type, $method, @args)</h3>
<p>TODO - this method depends on some code in Badger::Exception which I haven't written yet.</p> <h3>throws($type)</h3>
<p>You can set the default exception type for <b>throw()</b> by calling the <b>throws()</b> method with an argument, either as an object method (to affect that object only) or as a class method (to affect all objects that don't set their own value explicitly). Note that the <b>error()</b> and <b>error_msg()</b> methods call <b>throw()</b> internally, so changing the exception type will also affect the exceptions thrown by those methods.</p>

<pre>    # object method
    $object-&gt;throws('food');
    $object-&gt;throw('No nuts');              # food error - No nuts
    $object-&gt;error('No nuts');              # food error - No nuts
    # class method
    Badger::Example-&gt;throws('food');
    Badger::Example-&gt;throw('No berries');   # food error - No berries
    Badger::Example-&gt;error('No berries');   # food error - No berries
    # all objects of this class now throw food by default
    my $badger = Badger::Example-&gt;new;
    $badger-&gt;throw('No cheese');            # food error - No cheese
    $badger-&gt;error('No cheese');            # food error - No cheese
</pre>
<p>You can also set this value for an object by passing a &quot;throws&quot; configuration parameter to the <b>new()</b> constructor method.</p>

<pre>    my $badger = Badger::Example-&gt;new(
        throws =&gt; 'food',
    );
</pre>
<p>This relies on the default behaviour of the <b>init()</b> method which stores a reference to the original configuration parameters in &quot;$self-&gt;{config}&quot;. If you want to use this feature then you should ensure that any specialised <b>init()</b> method you define does the same thing, or copies the &quot;throws&quot; value from $config into &quot;$self-&gt;{THROWS}&quot;.</p>

<pre>    # example 1: store entire config for later
    sub init {
        my ($self, $config) = @_;
        $self-&gt;{ config } = $config;
        # do other stuff
        return $self;
    }
    # example 2: extract specific parameter up front
    sub init {
        my ($self, $config) = @_;
        $self-&gt;{ THROWS } = $config-&gt;{ throws };
        # do other stuff
        return $self;
    }
</pre>
<p>You can set the default exception type for your own modules that inherit from &quot;Badger::Base&quot; by adding a $THROWS package variable;</p>

<pre>    package Badger::Example;
    use base 'Badger::Base';
    our $THROWS = 'food';
</pre>
<p>If you don't specify an exception type then one will be generated from the module's class name using the <b>id()</b> method in Badger::Class.</p> <h3>exception($class)</h3>
<p>This method can be used to get or set the exception class for an object. The default value is Badger::Exception.</p>

<pre>    use Badger::Example;
    use Some::Other::Exception;
    Badger::Example-&gt;exception('Some::Other::Exception');
    # now Badger::Example objects throw Some::Other::Exception
</pre>
<p>You can set the default exception class for your own modules that inherit from &quot;Badger::Base&quot; by adding a $EXCEPTION package variable;</p>

<pre>    package Badger::Example;
    use base 'Badger::Base';
    use Some::Other::Exception;
    our $EXCEPTION = 'Some::Other::Exception';
</pre> <h3>fatal($info, $more_info, ...)</h3>
<p>This method is used internally to raise a fatal error. It bypasses the normal error reporting mechanism and dies with a stack backtrace by calling confess() (see Carp).</p>
<p>The most common reason for a fatal error being raised is calling the <b>message()</b> method (or either of the <b>error_msg()</b> or <b>decline_msg()</b> wrapper methods) with a message format that doesn't exist. The stack backtrace will tell you where in your code you're making the call so you can easily find and fix it.</p> <h3>not_implemented($what)</h3>
<p>A method of convenience which raises an error indicating that the method isn't implemented</p>

<pre>    sub example_method {
        shift-&gt;not_implemented;
    }
</pre>
<p>Calling the example_method() would result in an error message similar to this (shown here split across two lines):</p>

<pre>    your.badger.module error - example_method() is not implemented
    for Your::Badger::Module in /path/to/your/script.pl at line 42
</pre>
<p>Note that it tells you where the example_method() was called from, not where the method is defined.</p>
<p>The not_implemented() method is typically used in methods defined in a base classes that subclasses are expected to re-define (a.k.a. pure virtual methods or abstract methods).</p>
<p>You can pass an argument to be more specific about what it is that isn't implemented.</p>

<pre>    sub example_method {
        shift-&gt;not_implemented('in base class');
    }
</pre>
<p>The argument is added to the generated error message following the method name. A single space is also added to separate them.</p>

<pre>    your.badger.module error - example_method() is not implemented in
    base class for Your::Badger::Module in ...etc...
</pre> <h3>todo($what)</h3>
<p>A method of convenience useful during developing to indicate that a method isn't implemented yet. It raises an error stating that the method is still TODO.</p>

<pre>    sub not_yet_working {
        shift-&gt;todo;
    }
</pre>
<p>The error message generated looks something like this:</p>

<pre>    your.badger.module error - not_yet_working() is TODO in
    Your::Badger::Module at line 42
</pre>
<p>You can pass an argument to be more specific about what is still TODO.</p>

<pre>    sub not_yet_working {
        my ($self, $x) = @_;
        if (ref $x) {
            $self-&gt;todo('support for references');
        }
        else {
            # do something
        }
    }
</pre>
<p>The error message generated would then be:</p>

<pre>    your.badger.module error - not_yet_working() support for
    references is TODO in Your::Badger::Module at line 42
</pre> <h3>debug($msg1,$msg2,...)</h3>
<p>This method is mixed in from the Badger::Debug module. It provides a simple way of generating debugging messages which include the source module and line number where the message was generated.</p>

<pre>    sub example {
        my $self = shift;
        $self-&gt;debug('entered example()');
        # ... some code ...
        $self-&gt;debug('leaving example()');
    }
</pre> <h3>debug_msg($message, @args)</h3>
<p>This is a wrapper around the <b>debug()</b> and <b>message()</b> methods, similar to <b>warn_msg()</b>, <b>error_msg()</b> and friends.</p>

<pre>    our $MESSAGES = {
        here =&gt; 'You are in %s',
    };
    sub example {
        my $self = shift;
        $self-&gt;debug_msg(
            here =&gt; 'a maze of twisty little passages, all alike'
        ) if DEBUG;
        # ... some code ...
        $self-&gt;debug_msg(
            here =&gt; 'boat, floating on a sea of purest green'
        ) if DEBUG;
    }
</pre> <h3>debug_up($level,$msg1,$msg2,...)</h3>
<p>Another debugging method mixed in from Badger::Debug. This is a wrapper around <b>debug()</b> which reports the file and line number of a caller higher up the call stack. This is typically used when you create your own debugging methods, as shown in the following example.</p>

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
<p>See Badger::Debug for further details.</p> <h2>PACKAGE VARIABLES</h2>
<p>The &quot;Badger::Base&quot; module uses a number of package variables to control the default behaviour of the objects derived from it.</p> <h3>$DEBUG</h3>
<p>This flag can be set true to enable debugging in &quot;Badger::Base&quot;.</p>

<pre>    $Badger::Base::DEBUG = 1;
</pre>
<p>The &quot;Badger::Base&quot; module does not use or define any $DEBUG variable in the subclasses derived from it. However, you may want to do something similar in your own modules to assist in debugging.</p>

<pre>    package Your::Badger::Module;
    use base 'Badger::Base';
    # allow flag to be set before this module is loaded
    our $DEBUG = 0 unless defined $DEBUG;
    sub gnarly_method {
        my ($self, $item) = @_;
        $self-&gt;debug(&quot;gnarly_method($item)\n&quot;) if $DEBUG;
        # your gnarly code
    }
</pre>
<p>The &quot;Badger::Class&quot; module defines the &quot;debug&quot; method and import hook which will automatically define a $DEBUG variable for you.</p>

<pre>    package Your::Badger::Module;
    use Badger::Class
        base  =&gt; 'Badger::Base',
        debug =&gt; 0;
</pre> <h3>$DECLINED</h3>
<p>This package variable is defined in each subclass derived from &quot;Badger::Base&quot;. It is a boolean (0/1) flag used by the <b>error()</b>, <b>decline()</b> and <b>declined()</b> methods. The <b>decline()</b> method sets it to 1 to indicate that the object declined a request. The <b>error()</b> method clears it back to 0 to indicate that a hard error occurred. The <b>declined()</b> method simply returns the value.</p> <h3>$ERROR</h3>
<p>This package variable is defined in each subclass derived from &quot;Badger::Base&quot;. It stores the most recent error message raised by <b>decline()</b> or <b>error()</b>.</p> <h3>$EXCEPTION</h3>
<p>This package variable is used to define the name of the class that should be used to instantiate exception objects. The default value in &quot;Badger::Base&quot; is &quot;Badger::Exception&quot;.</p>
<p>Subclasses may define an $EXCEPTION package variable to change this value.</p>

<pre>    package Your::Badger::Module;
    use base 'Badger::Base';
    use Your::Exception;
    our $EXCEPTION = 'Your::Exception';
</pre>
<p>Those that don't explicitly define an $EXCEPTION will inherit the value from any of their base classes, possibly coming all the way back up to the default value in &quot;Badger::Base&quot;.</p>
<p>Calling the exception() class method with an argument will update the $EXCEPTION package variable in that class.</p>

<pre>    # sets $Your::Badger::Module::EXCEPTION
    Your::Badger::Module-&gt;exception('Your::Exception');
</pre> <h3>$MESSAGES</h3>
<p>This package variable is used to reference a hash array of messages that can be used with the <b>message()</b>, <b>warn_msg()</b>, <b>error_msg()</b> and <b>decline_msg()</b> methods. The &quot;Badger::Base&quot; module defines a number of messages that it uses internally.</p>

<pre>    our $MESSAGES = {
        not_found       =&gt; '%s not found: %s',
        not_found_in    =&gt; '%s not found in %s',
        not_implemented =&gt; '%s is not implemented %s',
        no_component    =&gt; 'No %s component defined',
        bad_method      =&gt; &quot;Invalid method '%s' called on %s at %s line %s&quot;,
        invalid         =&gt; 'Invalid %s specified: %s',
        unexpected      =&gt; 'Invalid %s specified: %s (expected a %s)',
        missing_to      =&gt; 'No %s specified to %s',
        missing         =&gt; 'No %s specified',
        todo            =&gt; '%s is TODO %s',
        at_line         =&gt; '%s at line %s',
        at_file_line    =&gt; '%s in %s at line %s',
    };
</pre>
<p>The <b>message()</b> method searches for $MESSAGES in the current class and those of any base classes. That means that any objects derived from &quot;Badger::Base&quot; can use these message formats.</p>

<pre>    package Your::Badger::Module;
    use base 'Badger::Base';
    sub init {
        my ($self, $config) = @_;
        $self-&gt;{ name } = $config-&gt;{ name }
            || $self-&gt;error_msg( missing =&gt; $name );
        return $self;
    }
</pre>
<p>You can define additional $MESSAGES for your own classes.</p>

<pre>    package Your::Badger::Module;
    use base 'Badger::Base';
    our $MESSAGES = {
        life_jim  =&gt; &quot;It's %s Jim, but not as we know it&quot;,
    }
    sub bones {
        my ($self, $thing)= @_;
        $self-&gt;warn_msg( life_jim =&gt; $thing );
        return $self;
    }
</pre>
<p>Calling the bones() method like this:</p>

<pre>    $object-&gt;bones('a badger');
</pre>
<p>will generate a warning like this:</p>

<pre>    It's a badger Jim, but not as we know it.
</pre> <h3>$ON_ERROR</h3>
<p>This package variable is used to define one or more error handlers that will be invoked whenever the <b>error()</b> method is called.</p>
<p>The &quot;Badger::Base&quot; module doesn't define any $ON_ERROR package variable by default. The <b>on_error()</b> method can be called as a class method to set the $ON_ERROR package variable.</p>

<pre>    Your::Badger::Module-&gt;on_error(\&amp;my_handler);
</pre>
<p>You can also define an $ON_ERROR handler or list of handlers in your module.</p>

<pre>    package Your::Badger::Module;
    use base 'Badger::Base';
    # one of the following...
    our $ON_ERROR = 'warn';         # call Perl's warn()
    our $ON_ERROR = 'method_name';
    our $ON_ERROR = \&amp;code_ref;
    our $ON_ERROR = [ 'warn', 'method_name', \&amp;code_ref ];
    # code refs get message as first argument
    sub code_ref {
        my $message = shift;
        # do something...
    }
    # methods get implicit $self, then message argument
    sub method_name {
        my ($self, $message) = @_;
        # do something...
    }
</pre> <h3>$ON_WARN</h3>
<p>This package variable is used to define one or more error handlers that will be invoked whenever the <b>warning()</b> method is called. It works in exactly the same way as $ON_ERROR.</p> <h3>$THROWS</h3>
<p>This package variable is used to define the default exception type thrown by the <b>throw()</b> method (and <b>error()</b> and <b>error_msg()</b> which call it indirectly). It can be set by calling the <b>throws()</b> class method.</p>

<pre>    Your::Badger::Module-&gt;throws('food');
</pre>
<p>You can define $THROWS in your own modules that are derived from &quot;Badger::Base&quot;.</p>

<pre>    package Your::Badger::Module;
    use base 'Badger::Base';
    our $THROWS = 'food';
</pre>
<p>If the $THROWS value is not defined in the current class or any of an object's base classes, then the <b>id()</b> method is used to construct an identifier for the module to use instead.</p> <h2>OBJECT INTERNALS</h2>
<p>The &quot;Badger::Base&quot; module uses the following internal object items to store information.</p> <h3>config</h3>
<p>The default <b>init()</b> method stores a reference to the hash array of configuration parameters in the &quot;$self-&gt;{config}&quot; slot. If you're using the default <b>init()</b> method then your other methods can use this to lookup configuration parameters lazily.</p>
<p>If you've defined your own <b>init()</b> method then this item won't exist unless your <b>init()</b> method adds it explicitly.</p> <h3>DECLINED</h3>
<p>The value of the declined flag, as per the $DECLINED package variable.</p> <h3>ERROR</h3>
<p>The last error raised, as per the $ERROR package variable.</p> <h3>EXCEPTION</h3>
<p>Used to store the class name that should used to instantiate exceptions. Equivalent to the $EXCEPTION package variable but operating on a per-object basis. Can be inspected or modified by calling the <b>exception()</b> object method.</p> <h3>ON_ERROR</h3>
<p>An internal list of handlers to call when an error is raised. Equivalent to the $ON_ERROR package variable but operating on a per-object basis. Can be inspected or modified by calling the <b>on_error()</b> object method.</p> <h3>ON_WARN</h3>
<p>An internal list of handlers to call when a warning is raised. Equivalent to the $ON_WARN package variable but operating on a per-object basis. Can be inspected or modified by calling the <b>on_warn()</b> object method.</p> <h3>THROWS</h3>
<p>Used to store the exception type that the object should throw. Equivalent to the $THROWS package variable but operating on a per-object basis. Can be inspected or modified by calling the <b>throws()</b> object method.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
