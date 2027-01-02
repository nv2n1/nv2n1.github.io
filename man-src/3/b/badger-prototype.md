---
title: "Badger::Prototype(3)"
name: "badger-prototype"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-prototype/"
description: "Badger::Prototype – base class for creating prototype classes"
---

<p>Badger::Prototype – base class for creating prototype classes</p> <h2>SYNOPSIS</h2>
<pre><code>    package Badger::Example;
    use base 'Badger::Prototype';
    
    sub greeting {
        my $self = shift;
        
        # get prototype object if called as a class method
        $self = $self-&gt;prototype() unless ref $self;
        
        # continue as normal, now $self is an object
        if (@_) {
            # set greeting if called with args
            return ($self-&gt;{ greeting } = shift);
        }
        else {
            # otherwise get greeting
            return $self-&gt;{ greeting };
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module is a subclass of Badger::Base that additionally provides the <b>prototype()</b> method. It is used as a base class for modules that have methods that can be called as either class or object methods.</p>

<pre>    # object method
    my $object = Badger::Example-&gt;new();
    $object-&gt;greeting('Hello World');
    # class method
    Badger::Example-&gt;greeting('Hello World');
</pre>
<p>The <b>prototype()</b> method returns a singleton object instance which can be used as a default object by methods that have been called as class methods.</p>
<p>Here's an example of a greeting() method that can be called with an argument to set a greeting message:</p>

<pre>    $object-&gt;greeting('Hello World');
</pre>
<p>Or without any arguments to get the current message:</p>

<pre>    print $object-&gt;greeting;            # Hello World
</pre>
<p>As well as being called as an object method, we want to be able to call it as a class method:</p>

<pre>    Badger::Example-&gt;greeting('Hello World');
    print Badger::Example-&gt;greeting();  # Hello World
</pre>
<p>Here's what the greeting() method looks like.</p>

<pre>    package Badger::Example;
    use base 'Badger::Prototype';
    
    sub greeting {
        my $self = shift;
        
        # get prototype object if called as a class method
        $self = $self-&gt;prototype() unless ref $self;
        
        # continue as normal, now $self is an object
        if (@_) {
            # set greeting if called with args
            return ($self-&gt;{ greeting } = shift);
        }
        else {
            # otherwise get greeting 
            return $self-&gt;{ greeting };
        }
    }
</pre>
<p>We use &quot;ref $self&quot; to determine if greeting() has been called as an object method ($self contains an object reference) or as a class method ($self contains the class name, in this case &quot;Badger::Example&quot;). In the latter case, we call <b>prototype()</b> as a class method (remember, $self contains the &quot;Badger::Example&quot; class name at this point) to return a prototype object instance which we then store back into $self.</p>

<pre>        # get prototype object if called as a class method
        $self = $self-&gt;prototype() unless ref $self;
</pre>
<p>For the rest of the method we can continue as if called as an object method because $self now contains a &quot;Badger::Example&quot; object either way.</p>
<p>Note that the prototype object reference is stored in the $PROTOTYPE variable in the package of the calling object's class. So if you call prototype on a &quot;Badger::Example::One&quot; object that is subclassed from &quot;Badger::Prototype&quot; then the prototype object will be stored in the $Badger::Example::One::PROTOTYPE package variable.</p> <h2>METHODS</h2> <h3>prototype(@args)</h3>
<p>Constructor method to create a prototype object and cache it in the $PROTOTYPE package variable for subsequent use. This is usually called from inside methods that can operate as class or object methods, as shown in the earlier example.</p>

<pre>    sub example {
        my $self = shift;
        
        # upgrade $self to an object when called as a class method
        $self = $self-&gt;prototype() unless ref $self;
        
        # ...code follows...
    }
</pre>
<p>If you prefer a more succinct idiom and aren't too worried about calling the prototype method unnecessarily, then you can write it like this:</p>

<pre>    sub greeting {
        my $self = shift-&gt;prototype;
        # ...code follows...
    }
</pre>
<p>If any arguments are passed to the prototype() method then it forces a new prototype object to be created, replacing any existing one cached in the $PROTOTYPE package variable. The arguments are forwarded to the new() constructor method called to create the object.</p>
<p>If a single undefined value is passed as an argument then any existing prototype is released by setting the $PROTOTYPE package variable to &quot;undef&quot;. The existing prototype is then returned, or undef if there was no prototype defined.</p> <h3><b>has_prototype()</b></h3>
<p>Returns true or false to indicate if a prototype is defined for a class. It can be called as a class or object method.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
