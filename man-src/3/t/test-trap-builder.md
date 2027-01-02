---
title: "Test::Trap::Builder(3)"
name: "test-trap-builder"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-trap-builder/"
description: "Test::Trap::Builder – Backend for building test traps"
---

<p>Test::Trap::Builder – Backend for building test traps</p> <h2>VERSION</h2>
<p>Version 0.3.5</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Test::Trap;
  use Test::Trap::Builder;
  my $B = Test::Trap::Builder-&gt;new;
  $B-&gt;layer( $layer_name =&gt; \&amp;layer_implementation );
  $B-&gt;accessor( simple =&gt; [ $layer_name ] );
  $B-&gt;multi_layer( $multi_name =&gt; @names );
  $B-&gt;test( $test_name =&gt; 'trap, predicate, name', \&amp;test_function );</code></pre><h2>DESCRIPTION</h2>
<p>Test::Trap neither traps nor tests everything you may want to trap or test. So, Test::Trap::Builder provides methods to write your own trap layers, accessors, and test callbacks -- preferably for use with your own modules (trappers).</p>
<p>Note that layers are methods with mangled names (names are prefixed with &quot;layer:&quot;), and so inherited like any other method, while accessors are ordinary methods. Meanwhile, test callbacks are not referenced in the symbol table by themselves, but only in combinations with accessors, all methods of the form <i>ACCESSOR</i>_<i>TEST</i>.</p> <h2>EXPORTS</h2>
<p>Trappers should not inherit from Test::Trap::Builder, but may import a few convenience methods for use in building the trap. Do not use them as methods of Test::Trap::Builder -- they are intended to be methods of trap objects. (If you inherit from another trapper, you need not, and probably should not, import these yourself -- you should inherit these methods like any other.)</p>
<p>Trappers may import any number of these methods, or all of them by way of the &quot;:methods&quot; tag.</p>
<p>Layers should be implemented as methods, and while they need not call any of these convenience methods in turn, that likely makes for more readable code than any alternative. Likewise, test callbacks may use convenience methods for more readable code.</p>
<p>Of course, certain convenience methods may also be useful in more generic methods messing with trap or builder objects.</p> <h3>Prop [PACKAGE]</h3>
<p>A method returning a reference to a hash, holding the <i>PACKAGE</i>'s (by default the caller's) tag-on properties for the (current) trap object. Currently, Test::Trap::Builder defines the following properties:</p>
<dl> 
<dt>layers</dt> 
<dd>While the trap is springing, the queue of layers remaining. Usually set by the &quot;trap&quot; method and consumed by the &quot;Next&quot; method.</dd> 
<dt>teardown</dt> 
<dd>While the trap is springing, the queue of teardown actions remaining. Usually accumulated through the &quot;Teardown&quot; method and invoked by the &quot;trap&quot; method.</dd> 
<dt>code</dt> 
<dd>The user code trapped. Usually set by the &quot;trap&quot; method and invoked by the &quot;Run&quot; method.</dd> 
<dt>exception</dt> 
<dd>An internal exception. Usually set through the &quot;Exception&quot; method and examined by the &quot;trap&quot; method.</dd> 
<dt>on_test_failure</dt> 
<dd>A callback invoked by the &quot;TestFailure&quot; method. Layers in particular may want to set this.</dd> 
<dt>test_accessor</dt> 
<dd>The name and (optionally) the index of the accessor, the contents of which we're currently testing. Best accessed through the &quot;TestAccessor&quot; method, and usually set by the &quot;test&quot; and &quot;accessor&quot; methods, but if you are writing your own tests or accessors directly, you just might need to set it. Perhaps.</dd>
</dl>
<p>Be nice: Treat another module's tag-on properties as you would treat another module's global variables. Don't use them except as documented.</p>
<p>Example:</p>

<pre>  # in a layer, setting the callback for TestFailure:
  $self-&gt;Prop('Test::Trap::Builder')-&gt;{on_test_failure} = \&amp;mydiag;
</pre> <h3>DESTROY</h3>
<p>This cleans up the tag-on properties when the trap object is destroyed. Don't try to make a trapper that doesn't call this; it will get confused.</p>
<p>If your trapper needs its own &quot;DESTROY&quot;, make sure it calls this one as well:</p>

<pre>  sub DESTROY {
    my $self = shift;
    # do your thing
    $self-&gt;Test::Trap::Builder::DESTROY;
    # and more things
  }
</pre> <h3>Run</h3>
<p>A terminating layer should call this method to run the user code. Should only be called in a dynamic context in which layers are being applied.</p> <h3>Next</h3>
<p>Every non-terminating layer should call this method (or an equivalent) to progress to the next layer. Should only be called in a dynamic context in which layers are being applied. Note that this method need not return, so any tear-down actions should probably be registered with the Teardown method (see below).</p> <h3>Teardown SUBS</h3>
<p>If your layer wants to clean up its setup, it may use this method to register any number of tear-down actions, to be performed (in reverse registration order) once the user code has been executed. Should only be called in a dynamic context in which layers are being applied.</p> <h3>TestAccessor</h3>
<p>Returns a string of the form &quot;<i>NAME</i>(<i>INDEX</i>)&quot;, where <i>NAME</i> and <i>INDEX</i> are the name of the accessor and the index (if any) being tested. Should only be called in the dynamic context of test callbacks.</p>
<p>This is intended for diagnostics:</p>

<pre>  diag( sprintf 'Expected %s in %s; got %s',
        $expected, $self-&gt;TestAccessor, dump($got),
      );
</pre> <h3>TestFailure</h3>
<p>Runs the &quot;on_test_failure&quot; tag-on property (if any) on the trap object. If you are writing unregistered tests, you might want to include (some variation of) this call:</p>

<pre>  $ok or $self-&gt;TestFailure;
</pre> <h3>Exception STRINGS</h3>
<p>Layer implementations may run into exceptional situations, in which they want the entire trap to fail. Unfortunately, another layer may be trapping ordinary exceptions, so you need some kind of magic in order to throw an untrappable exception. This is one convenient way.</p>
<p>Should only be called in a dynamic context in which layers are being applied.</p>
<p>Note: The Exception method won't work if called from outside of the regular control flow, like inside a DESTROY method or signal handler. If anything like this happens, CORE::exit will be called with an exit code of 8.</p>
<p>Note: Direct calls to the Exception method within closures may cause circular references and so leakage. To avoid this, fetch an &quot;ExceptionFunction&quot; and call it from the closure instead.</p> <h3>ExceptionFunction</h3>
<p>This method returns a function that may be called with the same effect as calling the &quot;Exception&quot; method, allowing closures to throw exceptions without causing circular references by closing over the trap object itself.</p>
<p>To illustrate:</p>

<pre>  # this will create a circular reference chain:
  # trap object has property collection has teardown closure has trap object
  $self-&gt;Teardown($_) for sub {
    do_stuff() or $self-&gt;Exception(&quot;Stuff didn't work.&quot;);
  };
  # this will break the circular reference chain:
  # teardown closure no longer has trap object
  $Exception = $self-&gt;ExceptionFunction;
  $self-&gt;Teardown($_) for sub {
    do_things() or $Exception-&gt;(&quot;Things didn't work.&quot;);
  };
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Returns a singleton object. Don't expect this module to work with a different instance object of this class.</p> <h3>trap TRAPPER, GLOBREF, LAYERARRAYREF, CODE</h3>
<p>Implements a trap for the <i>TRAPPER</i> module, applying the layers of <i>LAYERARRAYREF</i>, trapping various outcomes of the user <i>CODE</i>, and storing the trap object into the scalar slot of <i>GLOBREF</i>.</p>
<p>In most cases, the trapper should conveniently export a function calling this method.</p> <h3>layer NAME, CODE</h3>
<p>Registers a layer by <i>NAME</i> to the calling trapper. When the layer is applied, the <i>CODE</i> will be invoked on the trap object being built, with no arguments, and should call either the <b>Next()</b> or <b>Run()</b> method or equivalent.</p> <h3>output_layer NAME, GLOBREF</h3>
<p>Registers (by <i>NAME</i> and to the calling trapper) a layer for trapping output on the file handle of the <i>GLOBREF</i>, using <i>NAME</i> also as the attribute name.</p> <h3>capture_strategy NAME, [CODE]</h3>
<p>When called with two arguments, registers (by <i>NAME</i> and globally) a strategy for output trap layers. When called with a single argument, looks up and returns the strategy registered by <i>NAME</i> (or undef).</p>
<p>When a layer using this strategy is applied, the <i>CODE</i> will be called on the trap object, with the layer name and the output handle's fileno and globref as arguments.</p> <h3>output_layer_backend SPEC</h3>
<p>Back-compat alias of the above.</p> <h3>first_capture_strategy SPEC</h3>
<p>Where <i>SPEC</i> is empty, just returns.</p>
<p>Where <i>SPEC</i> is a string of comma-or-semicolon separated names, runs through the names, returning the first strategy it finds. Dies if no strategy is found by any of these names.</p> <h3>first_output_layer_backend SPEC</h3>
<p>Back-compat alias of the above.</p> <h3>multi_layer NAME, LAYERS</h3>
<p>Registers (by <i>NAME</i>) a layer that just pushes a number of other <i>LAYERS</i> on the stack of layers. If any of the <i>LAYERS</i> is neither an anonymous method nor the name of a layer registered to the caller or a trapper it inherits from, an exception is raised.</p> <h3>layer_implementation TRAPPER, LAYERS</h3>
<p>Returns the subroutines that implement the requested <i>LAYERS</i>. If any of the <i>LAYERS</i> is neither an anonymous method nor the name of a layer registered to or inherited by the <i>TRAPPER</i>, an exception is raised.</p> <h3>accessor NAMED_ARGS</h3>
<p>Generates and registers any number of accessors according to the <i>NAMED_ARGS</i>, and also generates the proper test methods for these accessors (see below).</p>
<p>The following named arguments are recognized:</p>
<dl> 
<dt>is_leaveby</dt> 
<dd>If true, the tests methods will generate better diagnostics if the trap was not left as specified. Also, a special did_<i>ACCESSOR</i> test method will be generated (unless already present), simply passing as long as the trap was left as specified.</dd> 
<dt>is_array</dt> 
<dd>If true, the simple accessor(s) will be smart about context and arguments, returning an arrayref on no argument (in any context), an array slice in list context (on any number of arguments), and the element indexed by the first argument otherwise.</dd> 
<dt>simple</dt> 
<dd>Should be a reference to an array of accessor names. For each name, an accessor (assuming hash based trap object with accessor names as keys), will be generated and registered.</dd> 
<dt>flexible</dt> 
<dd>Should be a reference to a hash. For each pair, a name and an implementation, an accessor is generated and registered.</dd>
</dl> <h3>test NAME, ARGSPEC, CODE</h3>
<p>Registers a test callback by <i>NAME</i> and to the calling trapper.</p>
<p>Trappers inherit test callbacks like methods (though they are not implemented as such; don't expect to find them in the symbol table).</p>
<p>Test methods of the form <i>ACCESSOR</i>_<i>TEST</i> will be made available (directly or by inheritance) to every trapper that registers or inherits both the accessor named <i>ACCESSOR</i> and the test named <i>TEST</i>.</p>
<p>(In more detail, the method will be generated in every trapper that either (1) registers both the test and the accessor, or (2) registers either and inherits the other.)</p>
<p>When the test method is called, any implicit leaveby condition will be tested first, and if it passes (or there were none), the <i>CODE</i> is called with arguments according to the words found in the <i>ARGSPEC</i> string:</p>
<dl> 
<dt>trap</dt> 
<dd>The trap object.</dd> 
<dt>entirety</dt> 
<dd>The <i>ACCESSOR</i>'s return value when called without arguments.</dd> 
<dt>element</dt> 
<dd>The <i>ACCESSOR</i>'s return value when called with index, if applicable (i.e. for array accessors). Index is not applicable to scalar accessors, so such are still called without index. <p>The index, when applicable, will be taken from the test method's arguments.</p> </dd> 
<dt>predicate</dt> 
<dd>What the <i>ACCESSOR</i>'s return value should be tested against (taken from the test method's arguments). (There may be any fixed number of predicates.)</dd> 
<dt>name</dt> 
<dd>The test name (taken from the test method's arguments).</dd>
</dl> <h2>EXAMPLE</h2>
<p>A complete example, implementing a <i>timeout</i> layer (depending on Time::HiRes::ualarm being present), a <i>simpletee</i> layer (printing the trapped stdout/stderr to the original file handles after the trap has sprung), and a <i>cmp_ok</i> test method template:</p>

<pre>  package My::Test::Trap;
  use base 'Test::Trap'; # for example
  use Test::Trap::Builder;
  my $B = Test::Trap::Builder-&gt;new;
  # example (layer:timeout):
  use Time::HiRes qw/ualarm/;
  $B-&gt;layer( timeout =&gt; $_ ) for sub {
    my $self = shift;
    eval {
      local $SIG{ALRM} = sub {
        $self-&gt;{timeout} = 1; # simple truth
        $SIG{ALRM} = sub {die};
        die;
      };
      ualarm 1000, 1; # one second max, then die repeatedly!
      $self-&gt;Next;
    };
    alarm 0;
    if ($self-&gt;{timeout}) {
      $self-&gt;{leaveby} = 'timeout';
      delete $self-&gt;{$_} for qw/ die exit return /;
    }
  };
  $B-&gt;accessor( is_leaveby =&gt; 1,
                simple =&gt; ['timeout'],
              );
  # example (layer:simpletee):
  $B-&gt;layer( simpletee =&gt; $_ ) for sub {
    my $self = shift;
    for (qw/ stdout stderr /) {
      exists $self-&gt;{$_} or $self-&gt;Exception(&quot;Too late to tee $_&quot;);
    }
    $self-&gt;Teardown($_) for sub {
      print STDOUT $self-&gt;{stdout} if exists $self-&gt;{stdout};
      print STDERR $self-&gt;{stderr} if exists $self-&gt;{stderr};
    };
    $self-&gt;Next;
  };
  # no accessor for this layer
  $B-&gt;multi_layer( flow =&gt; qw/ raw die exit timeout / );
  $B-&gt;multi_layer( default =&gt; qw/ flow stdout stderr warn simpletee / );
  $B-&gt;test_method( cmp_ok =&gt; 1, 2, \&amp;Test::More::cmp_ok );
</pre> <h2>CAVEATS</h2>
<p>The interface of this module is likely to remain somewhat in flux for a while yet.</p>
<p>The different strategies for output trap layers have their own caveats; see Test::Trap::Builder::Tempfile, Test::Trap::Builder::PerlIO, Test::Trap::Builder::SystemSafe.</p>
<p>Multiple inheritance is not (yet?) fully supported. If one parent has registered a test callback &quot;X&quot; and another has registered an accessor &quot;Y&quot;, the test method &quot;Y_X&quot; will not be generated.</p>
<p>Threads? No idea. It might even work correctly.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests directly to the author.</p> <h2>AUTHOR</h2>
<p>Eirik Berg Hanssen, &quot;&lt;ebhanssen@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006-2014 Eirik Berg Hanssen, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
