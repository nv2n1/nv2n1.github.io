---
title: "Class::Contract::Production(3)"
name: "class-contract-production"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-contract-production/"
description: "Class::Contract – Design-by-Contract OO in Perl."
---

<p>Class::Contract – Design-by-Contract OO in Perl.</p> <h2>VERSION</h2>
<p>This document describes version 1.10 of Class::Contract, released February 9, 2001.</p> <h2>SYNOPSIS</h2>
<pre><code>    package ClassName
    use Class::Contract;
    contract {
      inherits 'BaseClass';
      invar { ... };
      attr 'data1';
      attr 'data2' =&gt; HASH;
      class attr 'shared' =&gt; SCALAR;
      ctor 'new';
      method 'methodname';
        pre  { ... };
          failmsg 'Error message';
        post  { ... };
          failmsg 'Error message';
        impl { ... };
      method 'nextmethod';
        impl { ... };
      class method 'sharedmeth';
        impl { ... };
      # etc.
    };</code></pre><h2>DESCRIPTION</h2> <h3>Background</h3>
<p>Design-by-contract is a software engineering technique in which each module of a software system specifies explicitly what input (or data or arguments) it requires, and what output (or information or results) it guarantees to produce in response.</p>
<p>These specifications form the &quot;clauses&quot; of a contract between a module and the client software that uses it. If the client software abides by the input requirements, the module guarantees to produce the correct output. Hence by verifying these clauses at each interaction with a module, the overall behaviour of the system can be confidently predicted.</p>
<p>Design-by-contract reinforces the benefits of modular design techniques by inserting explicit compile-time or run-time checks on a contract. These checks are most often found in object-oriented languages and are typically implemented as pre-conditions and post-conditions on methods, and invariants on classes.</p>
<p>Note that these features differ from simple verification statements such as the C &quot;assert&quot; statement. Conditions and invariants are properties of a class, and are inherited by derived classes.</p>
<p>An additional capacity that is often provided in design-by-contract systems is the ability to selectively disable checking in production code. This allows the contractual testing to be carried out during implementation, without impinging on the performance of the final system.</p> <h3>Adding design-by-contract to Perl</h3>
<p>The Class::Contract module provides a framework for specifying methods and attributes for a class (much like the existing class definition modules Class::Struct, Class::MethodMaker, and Class::Generate). Class::Contract allows both per-object and per-class methods and attributes to be defined. Attributes may be scalar-, array-, hash-, or object-based.</p>
<p>Class::Contract differs from other class-specification modules (except Class::Generate) in that it also provides the ability to specify invariant conditions on classes, and pre- and post-conditions on methods and attributes. All of these clauses are fully inheritable, and may be selectively disabled. It differs from all other modules in that it has a cleaner, simpler specification syntax, and -- more importantly -- it enforces encapsulation of object attributes, thereby ensuring that the class contract cannot be subverted.</p> <h3>Defining classes</h3>
<p>Class::Contract provides an explicit syntax for defining the attributes, methods, and constructors of a class. The class itself is defined using the &quot;contract&quot; subroutine. &quot;contract&quot; takes a single argument -- a subroutine reference or a block. That block is executed once and the results used to construct and install the various components of the class in the current package:</p>

<pre>        package Queue;
        contract {
          # specification of class Queue attributes and methods here
        };
</pre> <h3>Defining attributes</h3>
<p>Attributes are defined within the &quot;contract&quot; block via the &quot;attr&quot; subroutine. Attributes must be given a name, and may also be given a type: &quot;SCALAR&quot;, &quot;ARRAY&quot;, &quot;HASH&quot;, or a class name:</p>

<pre>        contract {
                attr 'last';                   # Scalar attribute (by default)
                attr 'lest' =&gt; SCALAR;         # Scalar attribute
                attr 'list' =&gt; ARRAY;          # Array attribute
                attr 'lost' =&gt; HASH;           # Hash attribute
                attr 'lust' =&gt; MyClass;        # Object attribute
        };
</pre>
<p>For each attribute so declared, Class::Contract creates an <i>accessor</i> -- a method that returns a reference to the attribute in question. Code using these accessors might look like this:</p>

<pre>        ${$obj-&gt;last}++;
        push @{$obj-&gt;list}, $newitem;
        print $obj-&gt;lost-&gt;{'marbles'};
        $obj-&gt;lust-&gt;after('technology stocks');
</pre>
<p>Attributes are normally object-specific, but it is also possible to define attributes that are shared by all objects of a class. Class objects are specified by prefixing the call to &quot;attr&quot; with a call to the &quot;class&quot; subroutine:</p>

<pre>        class Queue;
        contract {
                class attr 'obj_count';
        };
</pre>
<p>The accessor for this shared attribute can now be called either as an object method:</p>

<pre>        print ${$obj-&gt;obj_count};
</pre>
<p>or as a class method:</p>

<pre>        print ${Queue-&gt;obj_count};
</pre>
<p>In order to ensure that the clauses of a class' contract (see below) are honoured, both class and object attributes are only accessible via their accessors, and those accessors may only be called within methods belonging to the same class hierarchy. Objects are implemented as &quot;flyweight scalars&quot; in order to ensure this strict encapsulation is preserved.</p> <h3>Defining methods</h3>
<p>Methods are defined in much the same way as attributes. The &quot;method&quot; subroutine is used to specify the name of a method, then the &quot;impl&quot; subroutine is used to provide an implementation for it:</p>

<pre>        contract {
                attr list =&gt; ARRAY;
                method 'next';
                    impl { shift @{self-&gt;list} };
                method 'enqueue';
                    impl { push @{self-&gt;list}, $_[1] };
        };
</pre>
<p>&quot;impl&quot; takes a block (or a reference to a subroutine), which is used as the implementation of the method named by the preceding &quot;method&quot; call. Within that block, the subroutine &quot;self&quot; may be used to return a reference to the object on which the method was called. Unlike, regular OO Perl, the object reference is not passed as the method's first argument. (Note: this change occurred in version 1.10)</p>
<p>Like attributes, methods normally belong to -- and are accessed via -- a specific object. To define methods that belong to the entire class, the &quot;class&quot; qualifier is once again used:</p>

<pre>        contract {
                class attr 'obj_count';
                class method 'inc_count';
                        impl { ${self-&gt;obj_count}++ };
        };
</pre>
<p>Note that the &quot;self&quot; subroutine can still be used -- within a class method it returns the appropriate class name, rather than an object reference.</p> <h3>Defining constructors</h3>
<p>Class::Contract requires constructors to be explicitly defined using the &quot;ctor&quot; subroutine:</p>

<pre>        contract {
                ctor 'new';
                    impl { @{self-&gt;list} = ( $_[0] ) }
        };
</pre>
<p>Note that the implementation section of a constructor <i>doesn't</i> specify code to build or bless the new object. That is taken care of automatically (in order to ensure the correct &quot;flyweight&quot; implementation of the object).</p>
<p>Instead, the constructor implementation is invoked <i>after</i> the object has been created and blessed into the class. Hence the implementation only needs to initialize the various attributes of the &quot;self&quot; object. In addition, the return value of the implementation is ignored: constructor calls always return a reference to the newly created object.</p>
<p>Any attribute that is not initialized by a constructor is automatically &quot;default initialized&quot;. By default, scalar attributes remain &quot;undef&quot;, array and hash attributes are initialized to an empty array or hash, and object attributes are initialized by having their &quot;new&quot; constructor called (with no arguments). This is the only reasonable default for object attributes, but it is usually advisable to initialize them explicitly in the constructor.</p>
<p>It is also possible to define a &quot;class constructor&quot;, which may be used to initialize class attributes:</p>

<pre>        contract {
                class attr 'obj_count';
                class ctor;
                        impl { ${self-&gt;obj_count} = 0 };
        };
</pre>
<p>The class constructor is invoked at the very end of the call to &quot;contract&quot; in which the class is defined.</p>
<p>Note too that the class constructor does not require a name. It may, however, be given one, so that it can be explicitly called again (as a class method) later in the program:</p>

<pre>        class MyClass;
        contract {
                class attr 'obj_count';
                class ctor 'reset';
                        impl { ${self-&gt;obj_count} = 0 };
        };
        # and later...
        MyClass-&gt;reset;
</pre> <h3>Defining destructors</h3>
<p>Destructors are also explicitly defined under Class::Contract, using the &quot;dtor&quot; subroutine:</p>

<pre>        contract {
                dtor;
                    impl { print STDLOG &quot;Another object died\n&quot; }
        };
</pre>
<p>As with the constructor, the implementation section of a destructor doesn't specify code to clean up the &quot;flyweight&quot; implementation of the object. Class::Contract takes care of that automatically.</p>
<p>Instead, the implementation is invoked <i>before</i> the object is deallocated, and may be used to clean up any of the internal structure of the object (for example to break reference cycles).</p>
<p>It is also possible to define a &quot;class destructor&quot;, which may be used to clean up class attributes:</p>

<pre>        contract {
                class attr 'obj_count';
                class dtor;
                    impl { print STDLOG &quot;Total was ${self-&gt;obj_count}\n&quot; };
        };
</pre>
<p>The class destructor is invoked from an &quot;END&quot; block within Class::Contract (although the implementation itself is a closure, so it executes in the namespace of the original class).</p> <h3>Constraining class elements</h3>
<p>As described so far, Class::Contract doesn't provide any features that differ greatly from those of any other class definition module. But Class::Contract does have one significant difference: it allows the class designer to specify &quot;clauses&quot; that implement and enforce a contract on the class's interface.</p>
<p>Contract clauses are specified as labelled blocks of code, associated with a particular class, method, or attribute definition.</p> <h3>Class invariants</h3>
<p>Classes may be given <i>invariants</i>: clauses than must be satisfied at the end of any method call that is invoked from outside the class itself. For example, to specify that a class's object count attribute must never fall below zero:</p>

<pre>        contract {
                invar { ${self-&gt;obj_count} &gt;= 0 };
        };
</pre>
<p>The block following &quot;invar&quot; is treated as if it were a class method that is automatically invoked after every other method invocation. If the method returns false, &quot;croak&quot; is invoked with the error message: 'Class invariant at %s failed' (where the '%s' is replaced by the file and line number at which the invariant was defined).</p>
<p>This error message can be customized, using the &quot;failmsg&quot; subroutine:</p>

<pre>        contract {
                invar { ${self-&gt;obj_count} &gt;= 0 };
                    failmsg 'Anti-objects detected by invariant at %s';
        };
</pre>
<p>Once again, the '%s' is replaced by the appropriate file name and line number. A &quot;failmsg&quot; can be specified after other types of clause too (see below).</p>
<p>A class may have as many invariants as it requires, and they may be specified anywhere throughout the the body of the &quot;contract&quot;.</p> <h3>Attribute and method pre- and post-conditions</h3>
<p>Pre- and post-conditions on methods and attributes are specified using the &quot;pre&quot; and &quot;post&quot; subroutines respectively.</p>
<p>For attributes, pre-conditions are called before the attribute's accessor is invoked, and post-conditions are called after the reference returned by the accessor is no longer accessible. This is achieved by having the accessor return a tied scalar whose &quot;DESTROY&quot; method invokes the post-condition.</p>
<p>Method pre-conditions are tested before their method's implementation is invoked; post-conditions are tested after the implementation finishes (but before the method's result is returned). Constructors are (by definition) class methods and may have pre- and post-conditions, just like any other method.</p>
<p>Both types of condition clause receive the same argument list as the accessor or method implementation that they constrain. Both are expected to return a false value if they fail:</p>

<pre>        contract {
                class attr 'obj_count';
                    post { ${&amp;value} &gt; 0 };
                      failmsg 'Anti-objects detected by %s';
                method 'inc_count';
                    post { ${self-&gt;obj_count} &lt; 1000000 };
                      failmsg 'Too many objects!';
                    impl { ${self-&gt;obj_count}++ };
        };
</pre>
<p>Note that within the pre- and post-conditions of an attribute, the special &quot;value&quot; subroutine returns a reference to the attribute itself, so that conditions can check properties of the attribute they guard.</p>
<p>Methods and attributes may have as many distinct pre- and post-conditions as they require, specified in any convenient order.</p> <h3>Checking state changes.</h3>
<p>Post-conditions and invariants can access the previous state of an object or the class, via the &quot;old&quot; subroutine. Within any post-condition or invariant, this subroutine returns a reference to a copy of the object or class state, as it was just before the current method or accessor was called.</p>
<p>For example, an &quot;append&quot; method might use &quot;old&quot; to verify the appropriate change in size of an object:</p>

<pre>        contract {
            method 'append';
                post { @{self-&gt;queue} == @{old-&gt;queue} + @_ }
                impl { push @{self-&gt;queue}, @_ };
        };
</pre>
<p>Note that the implementation's return value is also available in the method's post-condition(s) and the class's invariants, through the subroutine &quot;value&quot;. In the above example, the implementation of &quot;append&quot; returns the new size of the queue (i.e. what &quot;push&quot; returns), so the post-condition could also be written:</p>

<pre>        contract {
            method 'append';
                post { ${&amp;value} == @{old-&gt;queue} + @_ }
                impl { push @{self-&gt;queue}, @_ };
        };
</pre>
<p>Note that &quot;value&quot; will return a reference to a scalar or to an array, depending on the context in which the method was originally called.</p> <h3>Clause control</h3>
<p>Any type of clause may be declared optional:</p>

<pre>        contract {
                optional invar { @{self-&gt;list} &gt; 0 };
                failmsg 'Empty queue detected at %s after call';
        };
</pre>
<p>By default, optional clauses are still checked every time a method or accessor is invoked, but they may also be switched off (and back on) at run-time, using the &quot;check&quot; method:</p>

<pre>        local $_ = 'Queue';         # Specify in $_ which class to disable
        check my %contract =&gt; 0;    # Disable optional checks for class Queue
</pre>
<p>This (de)activation is restricted to the scope of the hash that is passed as the first argument to &quot;check&quot;. In addition, the change only affects the class whose name is held in the variable $_ at the time &quot;check&quot; is called. This makes it easy to (de)activate checks for a series of classes:</p>

<pre>        check %contract =&gt; 0 for qw(Queue PriorityQueue DEQueue);  # Turn off
        check %contract =&gt; 1 for qw(Stack PriorityStack Heap);     # Turn on
</pre>
<p>The special value '__ALL__' may also be used as a (pseudo-)class name:</p>

<pre>        check %contract =&gt; 0 for __ALL__;
</pre>
<p>This enables or disables checking on every class defined using Class::Contract. But note that only clauses that were originally declared &quot;optional&quot; are affected by calls to &quot;check&quot;. Non-optional clauses are <i>always</i> checked.</p>
<p>Optional clauses are typically universally disabled in production code, so Class::Contract provides a short-cut for this. If the module is imported with the single argument 'production', optional clauses are universally and irrevocably deactivated. In fact, the &quot;optional&quot; subroutine is replaced by:</p>

<pre>        sub Class::Contract::optional {}
</pre>
<p>so that optional clauses impose no run-time overhead at all.</p>
<p>In production code, contract checking ought to be disabled completely, and the requisite code optimized away. To do that, simply change:</p>

<pre>  use Class::Contract;
</pre>
<p>to</p>

<pre>  use Class::Contract::Production;
</pre> <h3>Inheritance</h3>
<p>The semantics of class inheritance for Class::Contract classes differ in several respects from those of normal object-oriented Perl.</p>
<p>To begin with, classes defined using Class::Contract have a <i>static</i> <i>inheritance hierarchy</i>. The inheritance relationships of contracted classes are defined using the &quot;inherits&quot; subroutine within the class's &quot;contract&quot; block:</p>

<pre>        package PriorityQueue;
        contract {
                inherits qw( Queue OrderedContainer );
        };
</pre>
<p>That means that ancestor classes are fixed at compile-time (rather than being determined at run-time by the @ISA array). Note that multiple inheritance is supported.</p>
<p>Method implementations are only inherited if they are not explicitly provided. As with normal OO Perl, a method's implementation is inherited from the left-most ancestral class that provides a method of the same name (though with Class::Contract, this is determined at compile-time).</p>
<p>Constructors are a special case, however. Their &quot;constructive&quot; behaviour is always specific to the current class, and hence involves no inheritance under any circumstances. However, the &quot;initialising&quot; behaviour specified by a constructor's &quot;impl&quot; block <i>is</i> inherited. In fact, the implementations of <i>all</i> base class constructors are called automatically by the derived class constructor (in left-most, depth-first order), and passed the same argument list as the invoked constructor. This behaviour is much more like that of other OO programming languages (for example, Eiffel or C++).</p>
<p>Methods in a base class can also be declared as being <i>abstract</i>:</p>

<pre>        contract {
            abstract method 'remove';
                post { ${self-&gt;count} == ${old-&gt;count}-1 };
        };
</pre>
<p>Abstract methods act like placeholders in an inheritance hierarchy. Specifically, they have no implementation, existing only to reserve the name of a method and to associate pre- and post-conditions with it.</p>
<p>An abstract method cannot be directly called (although its associated conditions may be). If such a method is ever invoked, it immediately calls &quot;croak&quot;. Therefore, the presence of an abstract method in a base class requires the derived class to redefine that method, if the derived class is to be usable. To ensure this, any constructor built by Class::Contract will refuse to create objects belonging to classes with abstract methods.</p>
<p>Methods in a base class can also be declared as being <i>private</i>:</p>

<pre>        contract {
            private method 'remove';
                impl { pop @{self-&gt;queue} };
        };
</pre>
<p>Private methods may only be invoked by the class or one of its descendants.</p> <h3>Inheritance and condition checking</h3>
<p>Attribute accessors and object methods inherit <i>all</i> post-conditions of every ancestral accessor or method of the same name. Objects and classes also inherit all invariants from any ancestor classes. That is, methods accumulate all the post- and invariant checks that their ancestors performed, as well as any new ones they define for themselves, and must satisfy <i>all</i> of them in order to execute successfully.</p>
<p>Pre-conditions are handled slightly differently. The principles of design-by-contract programming state that pre-conditions in derived classes can be no stronger than those in base classes (and may well be weaker). In other words, a derived class must handle every case that its base class handled, but may choose to handle other cases as well, by being less demanding regarding its pre-conditions.</p>
<p>Meyers suggests an efficient way to achieve this relaxation of constraints without the need for detailed logical analysis of pre-conditions. His solution is to allow a derived class method or accessor to run if <i>either</i> the pre-conditions it inherits are satisfied <i>or</i> its own pre-conditions are satisfied. This is precisely the semantics that Class::Contract uses when checking pre-conditions in derived classes.</p> <h3>A complete example</h3>
<p>The following code implements a PriorityStack class, in which elements pushed onto the stack &quot;sink&quot; until they encounter an element with lower priority. Note the use of &quot;old&quot; to check that object state has changed correctly, and the use of explicit dispatch (e.g. &quot;self-&gt;Stack::pop&quot;) to invoke inherited methods from the derived-class methods that redefine them.</p>

<pre>        package PriorityStack;
        use Class::Contract;
        contract {
            # Reuse existing implementation...
            inherits 'Stack';
            # Name the constructor (nothing special to do, so no implementation)
            ctor 'new';
            method 'push';
                # Check that data to be added is okay...
                pre  { defined $_[0] };
                    failmsg 'Cannot push an undefined value';
                pre  { $_[1] &gt; 0 };
                    failmsg 'Priority must be greater than zero';
                # Check that push increases stack depth appropriately...
                post { self-&gt;count == old-&gt;count+1 };
                # Check that the right thing was left on top...
                post { old-&gt;top-&gt;{'priority'} &lt;= self-&gt;top-&gt;{'priority'} };
                # Implementation reuses inherited methods: pop any higher
                # priority entries, push the new entry, then re-bury it...
                impl {
                    my ($newval, $priority) = @_[0,1];
                    my @betters;
                    unshift @betters, self-&gt;Stack::pop 
                        while self-&gt;count
                           &amp;&amp; self-&gt;Stack::top-&gt;{'priority'} &gt; $priority;
                    self-&gt;Stack::push( {'val'=&gt;$newval, priority=&gt;$priority} );
                    self-&gt;Stack::push( $_ )  foreach @betters;
                };
            method 'pop';
                # Check that pop decreases stack depth appropriately...
                post { self-&gt;count == old-&gt;count-1 };
                # Reuse inherited method...
                impl {
                    return  unless self-&gt;count;
                    return self-&gt;Stack::pop-&gt;{'val'};
                };
            method 'top';
                post { old-&gt;count == self-&gt;count }
                impl {
                    return  unless self-&gt;count;
                    return self-&gt;Stack::top-&gt;{'val'};
                };
        };
</pre> <h2>FUTURE WORK</h2>
<p>Future work on Class::Contract will concentrate on three areas:</p>
<dl> 
<dt>1. Improving the attribute accessor mechanism</dt> 
<dd>Lvalue subroutines will be introduced in perl version 5.6. They will allow a return value to be treated as an alias for the (scalar) argument of a &quot;return&quot; statement. This will make it possible to write subroutines whose return value may be assigned to (like the built-in &quot;pos&quot; and &quot;substr&quot; functions). <p>In the absence of this feature, Class::Contract accessors of all types return a reference to their attribute, which then requires an explicit dereference:</p>  <pre>        ${self-&gt;value} = $newval;
        ${self-&gt;access_count}++;
    </pre> <p>When this feature is available, accessors for scalar attributes will be able to return the actual attribute itself as an lvalue. The above code would then become cleaner:</p>  <pre>        self-&gt;value = $newval;
        self-&gt;access_count++;
    </pre> </dd> 
<dt>2. Providing better software engineering tools.</dt> 
<dd>Contracts make the consequences of inheritance harder to predict, since they significantly increase the amount of ancestral behaviour (i.e. contract clauses) that a class inherits. <p>Languages such as Eiffel provide useful tools to help the software engineer make sense of this extra information. In particular, Eiffel provides two alternate ways of inspecting a particular class -- flat form and short form.</p> <p>&quot;Flattening&quot; a class produces an equivalent class definition without any inheritance. That is, the class is modified by making explicit all the attributes, methods, conditions, and invariants it inherits from other classes. This allows the designer to see every feature a class possesses in one location.</p> <p>&quot;Shortening&quot; a class, takes the existing class definition and removes all implementation aspects of it -- that is, those that have no bearing on its public interface. A shortened representation of a class therefore has all attribute specifications and method implementations removed. Note that the two processes can be concatenated: shortening a flattened class produces an explicit listing of its complete public interface. Such a representation can be profitably used as a basis for documenting the class.</p> <p>It is envisaged that Class::Contract will eventually provide a mechanism to produce equivalent class representations in Perl.</p> </dd> 
<dt>3. Offering better facilities for retrofitting contracts.</dt> 
<dd>At present, adding contractual clauses to an existing class requires a major restructuring of the original code. Clearly, if design-by-contract is to gain popularity with Perl programmers, this transition cost must be minimized. <p>It is as yet unclear how this might be accomplished, but one possibility would be to allow the implementation of certain parts of a Class::Contract class (perhaps even the underlying object implementation itself) to be user-defined.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Damian Conway (damian@conway.org)</p> <h2>MAINTAINER</h2>
<p>C. Garrett Goebel (ggoebel@cpan.org)</p> <h2>BUGS</h2>
<p>There are undoubtedly serious bugs lurking somewhere in code this funky :-) Bug reports and other feedback are most welcome.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2000, Damian Conway. All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the terms of the Perl Artistic License <br/> (see http://www.perl.com/perl/misc/Artistic.html)</p>
<p>Copyright (c) 2000-2001, C. Garrett Goebel. All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the terms of the Perl Artistic License <br/> (see http://www.perl.com/perl/misc/Artistic.html)</p>
