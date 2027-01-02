---
title: "Aspect(3)"
name: "aspect"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect/"
description: "Aspect – Aspect-Oriented Programming (AOP) for Perl"
---

<p>Aspect – Aspect-Oriented Programming (AOP) for Perl</p> <h2>SYNOPSIS</h2>
<pre><code>  use Aspect;
  
  # Run some code "Advice" before a particular function
  before {
      print "About to call create\n";
  } call 'Person::create';
  
  # Run Advice after several methods and hijack their return values
  after {
      print "Called getter/setter " . $_-&gt;sub_name . "\n";
      $_-&gt;return_value(undef);
  } call qr/^Person::[gs]et_/;
  
  # Run Advice conditionally based on multiple factors
  before {
      print "Calling a get method in void context within Tester::run_tests";
  } wantvoid
  &amp; ( call qr/^Person::get_/ &amp; ! call 'Person::get_not_trapped' )
  &amp; cflow 'Tester::run_tests';
  
  # Context-aware runtime hijacking of a method if certain condition is true
  around {
      if ( $_-&gt;self-&gt;customer_name eq 'Adam Kennedy' ) {
          # Ensure I always have cash
          $_-&gt;return_value('One meeeelion dollars');
      } else {
          # Take a dollar off everyone else
          $_-&gt;proceed;
          $_-&gt;return_value( $_-&gt;return_value - 1 );
      }
  } call 'Bank::Account::balance';
  
  # Catch and handle unexpected exceptions in a function into a formal object
  after {
      $_-&gt;exception(
          Exception::Unexpected-&gt;new($_-&gt;exception)
      );
  } throwing()
  &amp; ! throwing('Exception::Expected')
  &amp; ! throwing('Exception::Unexpected');
  
  # Run Advice only on the outmost of a recursive series of calls
  around {
    print "Starting recursive child search\n";
    $_-&gt;proceed;
    print "Finished recursive child search\n";
  } call 'Person::find_child' &amp; highest;
  
  # Run Advice only during the current lexical scope
  SCOPE: {
      my $hook = before {
          print "About to call create\n";
      } call 'Person::create';
      Person-&gt;create('Bob'); # Advice will run
  }
  Person-&gt;create('Tom'); # Advice won't run
  
  # Use a pre-packaged collection "Aspect" of Advice rules to change a class
  aspect Singleton =&gt; 'Foo::new';
  
  # Define debugger breakpoints with high precision and conditionality
  aspect Breakpoint =&gt; call qr/^Foo::.+::Bar::when_/ &amp; wantscalar &amp; highest;</code></pre><h2>DESCRIPTION</h2> <h3>What is Aspect-Oriented Programming?</h3>
<p>Aspect-Oriented Programming (AOP) is a programming paradigm which aims to increase modularity by allowing the separation of &quot;cross-cutting &quot;concerns.</p>
<p>It includes programming methods and tools that support the modularization of concerns at the level of the source code, while &quot;aspect-oriented software development&quot; refers to a whole engineering discipline.</p>
<p>Aspect-Oriented Programming (AOP) allows you to modularise code for issues that would otherwise be spread across many parts of a program and be problematic to both implement and maintain.</p>
<p>Logging exemplifies a crosscutting concern because a logging strategy necessarily affects every logged part of the system. Logging thereby &quot;crosscuts&quot; all logged classes and methods.</p>
<p>Typically, an aspect is scattered or tangled as code, making it harder to understand and maintain. It is scattered by virtue of the function (such as logging) being spread over a number of unrelated functions that might use its function, possibly in entirely unrelated systems</p>
<p>That means to change logging can require modifying all affected modules. Aspects become tangled not only with the mainline function of the systems in which they are expressed but also with each other. That means changing one concern entails understanding all the tangled concerns or having some means by which the effect of changes can be inferred.</p>
<p>Because Aspect-Oritented Programming moves this scattered code into a single module which is loaded as a single unit, another major benefit of this method is conditional compilation.</p>
<p>Features implemented via Aspects can be compiled and added to you program only in certain situations, and because of this Aspects are useful when debugging or testing large or complex programs.</p>
<p>Aspects can implement features necessary for correctness of programs such as reactivity or synchronisation, and can be used to add checking assertions to your or other people's modules.</p>
<p>They can cause code to emit useful side effects not considered by the original author of a module, without changing the original function of the module.</p>
<p>And, if necessary (although not recommended), they can do various types of &quot;Monkey Patching&quot;, hijacking the functionality of some other module in an unexpected (by the original author) way so that the module acts differently when used in your program, when those changes might otherwise be dangerous or if encountered by other programs.</p>
<p>Aspects can be used to implement space or time optimisations. One popular use case of AOP is to add caching to a module or function that does not natively implement caching itself.</p>
<p>For more details on Aspect-Oriented Programming in general, &lt;http://en.wikipedia.org/wiki/Aspect-oriented_programming&gt; and &lt;http://www.aosd.net&gt;.</p> <h3>About This Implementation</h3>
<p>The Perl <b>Aspect</b> module tries to closely follow the terminology of the basic Java AspectJ project wherever possible and reasonable (&lt;http://eclipse.org/aspectj&gt;).</p>
<p>However due to the dynamic nature of the Perl language, several &quot;AspectJ&quot; features are useless for us: exception softening, mixin support, out-of-class method declarations, annotations, and others.</p>
<p>Currently the Perl <b>Aspect</b> module is focused exclusively on subroutine matching and wrapping.</p>
<p>It allows you to select collections of subroutines and conditions using a flexible pointcut language, and modify their behavior in any way you want.</p>
<p>In this regard it provides a similar set of functionality to the venerable Hook::LexWrap, but with much more precision and with much more control and maintainability as the complexity of the problems you are solving increases.</p>
<p>In addition, where the Java implementation of Aspect-Oriented Programming is limited to concepts expressable at compile time, the more fluid nature of Perl means that the <b>Aspect</b> module can weave in aspect code at run-time. Pointcuts in Perl can also take advantage of run-time information and Perl-specific features like closures to implement more sophisticated pointcuts than are possible in Java.</p>
<p>This allows the Perl implementation of Aspect-Oriented Programming to be stateful and adaptive in a way that Java cannot (although the added power can come with a significant speed cost if not used carefully).</p> <h3>Terminology</h3>
<p>One of the more opaque aspects (no pun intended) of Aspect-Oriented programming is that it has an entire unique set of terms that can be confusing for people learning to use the <b>Aspect</b> module.</p>
<p>In this section, we will attempt to define all the major terms in a way that will hopefully make sense to Perl programmers.</p>
<p><i>What is an Aspect?</i></p>
<p>An <i>Aspect</i> is a modular unit of cross-cutting implementation, consisting of &quot;Advice&quot; on &quot;Pointcuts&quot; (we'll define those two shortly, don't worry if they don't make sense for now).</p>
<p>In Perl, this would typically mean a package or module containing declarations of where to inject code, the code to run at these points, and any variables or support functions needed by the injected functionality.</p>
<p>The most critical point here is that the Aspect represents a collection of many different injection points which collectively implement a single function or feature and which should be enabled on an all or nothing basis.</p>
<p>For example, you might implement the Aspect <b>My::SecurityMonitor</b> as a module which will inject hooks into a dozen different strategic places in your program to watch for valid-but-suspicious values and report these values to an external network server.</p>
<p>Aspects can often written to be highly reusable, and be released via the CPAN. When these generic aspects are written in the special namespace Aspect::Library they can be called using the following special shorthand.</p>

<pre>  use Aspect;
  
  # Load and enable the Aspect::Library::NYTProf aspect to constrain profiling
  # to only the object constructors for each class in your program.
  aspect NYTProf =&gt; call qr/^MyProgram\b.*::new$/;
</pre>
<p><i>What is a Pointcut?</i></p>
<p>A <i>Join Point</i> is a well-defined location at a point in the execution of a program at which Perl can inject functionality, in effect joining two different bits of code together.</p>
<p>In the Perl <b>Aspect</b> implementation, this consists only of the execution of named subroutines on the symbol table such as &quot;Foo::Bar::function_name&quot;.</p>
<p>In other languages, additional join points can exist such as the instantiation or destruction of an object or the static initialisation of a class.</p>
<p>A <i>Pointcut</i> is a well-defined set of join points, and any conditions that must be true when at these join points.</p>
<p>Example include &quot;All public methods in class &quot;Foo::Bar&quot;&quot; or &quot;Any non-recursive call to the function &quot;Some::recursive_search&quot;&quot;.</p>
<p>We will discuss each of the available pointcut types later in this document.</p>
<p>In addition to the default pointcut types it is possible to write your own specialised pointcut types, although this is challenging due to the complex API they follow to allow aggressive multi-pass optimisation.</p>
<p>See Aspect::Pointcut for more information.</p>
<p><i>What is Advice?</i></p>
<p><i>Advice</i> is code designed to run automatically at all of the join points in a particular pointcut. Advice comes in several types, instructing that the code be run &quot;before&quot;, &quot;after&quot; or &quot;around&quot; (in place of) the different join points in the pointcut.</p>
<p>Advice code is introduced lexically to the target join points. That is, the new functionality is injected in place to the existing program rather the class being extended into some new version.</p>
<p>For example, function &quot;Foo::expensive_calculation&quot; may not support caching because it is unsafe to do so in the general case. But you know that in the case of your program, the reasons it is unsafe in the general case don't apply.</p>
<p>So for your program you might use the Aspect::Library::Memoise aspect to &quot;Weave&quot; Advice code into the &quot;Foo&quot; class which adds caching to the function by integrating it with Memoise.</p>
<p>Each of the different advice types needs to be used slightly differently, and are best employed for different types of jobs. We will discuss the use of each of the different advice types later in this document.</p>
<p>But in general, the more specific advice type you use, the more optimisation can be applied to your advice declaration, and the less impact the advice will have on the speed of your program.</p>
<p>In addition to the default pointcut types, it is (theoretically) possible to write your own specialised Advice types, although this would be extremely difficult and probably involve some form of XS programming.</p>
<p>For the brave, see Aspect::Advice and the source for the different advice classes for more information.</p>
<p><i>What is Weaving?</i></p>
<p><i>Weaving</i> is the installation of advice code to the subs that match a pointcut, or might potentially match depending on certain run-time conditions.</p>
<p>In the Perl <b>Aspect</b> module, weaving happens on the declaration of each advice block. Unweaving happens when a lexically-created advice variable goes out of scope.</p>
<p>Unfortunately, due to the nature of the mechanism <b>Aspect</b> uses to hook into function calls, unweaving can never be guarenteed to be round-trip clean.</p>
<p>While the pointcut matching logic and advice code will never be run for unwoven advice, it may be necessary to leave the underlying hooking artifact in place on the join point indefinitely (imposing a small performance penalty and preventing clean up of the relevant advice closure from memory).</p>
<p>Programs that repeatedly weave and unweave during execution will thus gradually slow down and leak memory, and so is discouraged despite being permitted.</p>
<p>If advice needs to be repeatedly enabled and disabled you should instead consider using the &quot;true&quot; pointcut and a variable in the aspect package or a closure to introduce a remote &quot;on/off&quot; switch for the aspect.</p>
<p>into the advice code.</p>

<pre>  package My::Aspect;
  
  my $switch = 1;
  
  before {
      print &quot;Calling Foo::bar\n&quot;;
  } call 'Foo::bar' &amp; true { $switch };
  
  sub enable {
      $switch = 1;
  }
  
  sub disable {
      $switch = 0;
  }
  
  1;
</pre>
<p>Under the covers weaving is done using a mechanism that is very similar to the venerable Hook::LexWrap, although in some areas <b>Aspect</b> will try to make use of faster mechanisms if it knows these are safe.</p> <h3>Feature Summary</h3>
<ul> <li>Create permanent pointcuts, advice, and aspects at compile time or run-time.</li> <li>Flexible pointcut language: select subs to match using string equality, regexp, or &quot;CODE&quot; ref. Match currently running sub, a sub in the call flow, calls in particular void, scalar, or array contexts, or only the highest call in a set of recursive calls.</li> <li>Build pointcuts composed of a logical expression of other pointcuts, using conjunction, disjunction, and negation.</li> <li>In advice code, you can modify parameter list for matched sub, modify return value, throw or supress exceptions, decide whether or not to proceed to matched sub, access a &quot;CODE&quot; ref for matched sub, and access the context of any call flow pointcuts that were matched, if they exist.</li> <li>Add/remove advice and entire aspects lexically during run-time. The scope of advice and aspect objects, is the scope of their effect (This does, however, come with some caveats).</li> <li>A basic library of reusable aspects. A base class makes it easy to create your own reusable aspects. The Aspect::Library::Memoize aspect is an example of how to interface with AOP-like modules from CPAN.</li>
</ul> <h3>Using Aspect.pm</h3>
<p>The <b>Aspect</b> package allows you to create pointcuts, advice, and aspects in a simple declarative fashion. This declarative form is a simple facade on top of the Perl AOP framework, which you can also use directly if you need the increased level of control or you feel the declarative form is not clear enough.</p>
<p>For example, the following two examples are equivalent.</p>

<pre>  use Aspect;
  
  # Declarative advice creation
  before {
      print &quot;Calling &quot; . $_-&gt;sub_name . &quot;\n&quot;;
  } call 'Function::one'
  | call 'Function::two';
  
  # Longhand advice creation
  Aspect::Advice::Before-&gt;new(
      Aspect::Pointcut::Or-&gt;new(
          Aspect::Pointcut::Call-&gt;new('Function::one'),
          Aspect::Pointcut::Call-&gt;new('Function::two'),
      ),
      sub {
          print &quot;Calling &quot; . $_-&gt;sub_name . &quot;\n&quot;;
      },
  );
</pre>
<p>You will be mostly working with this package (<b>Aspect</b>) and the Aspect::Point package, which provides the methods for getting information about the call to the join point within advice code.</p>
<p>When you &quot;use Aspect;&quot; you will import a family of around fifteen functions. These are all factories that allow you to create pointcuts, advice, and aspects.</p> <h3>Back Compatibility</h3>
<p>The various APIs in <b>Aspect</b> have changed a few times between older versions and the current implementation.</p>
<p>By default, none of these changes are available in the current version of the <b>Aspect</b> module. They can, however, be accessed by providing one of two flags when loading <b>Aspect</b>.</p>

<pre>  # Support for pre-1.00 Aspect usage
  use Aspect ':deprecated';
</pre>
<p>The &quot;:deprecated&quot; flag loads in all alternative and deprecated function and method names, and exports the deprecated &quot;after_returning&quot;, &quot;after_throwing&quot; advice constructors, and the deprecated &quot;if_true&quot; alias for the &quot;true&quot; pointcut.</p>

<pre>  # Support for pre-2010 Aspect usage (both usages are equivalent)
  use Aspect ':legacy';
  use Aspect::Legacy;
</pre>
<p>The &quot;:legacy&quot; flag loads in all alternative and deprecated functions as per the &quot;:deprecated&quot; flag.</p>
<p>Instead of exporting all available functions and pointcut declarators it exports &quot;only&quot; the set of functions that were available in <b>Aspect</b> 0.12.</p>
<p>Finally, it changes the behaviour of the exported version of &quot;after&quot; to add an implicit &quot;&amp; returning&quot; to all pointcuts, as the original implementation did not trap exceptions.</p> <h2>FUNCTIONS</h2>
<p>The following functions are exported by default (and are documented as such) but are also available directly in Aspect:: namespace as well if needed.</p>
<p>They are documented in order from the simplest and and most common pointcut declarator to the highest level declarator for enabling complete aspect classes.</p> <h3>call</h3>
<pre>  my $single   = call 'Person::get_address';
  my $multiple = call qr/^Person::get_/;
  my $complex  = call sub { lc($_[0]) eq 'person::get_address' };
  my $object   = Aspect::Pointcut::Call-&gt;new('Person::get_address');
</pre>
<p>The most common pointcut is &quot;call&quot;. All three of the examples will match the calling of &quot;Person::get_address()&quot; as defined in the symbol table at the time an advice is declared.</p>
<p>The &quot;call&quot; declarator takes a single parameter which is the pointcut spec, and can be provided in three different forms.</p>
<p><b>string</b></p>
<p>Select only the specific full resolved subroutine whose name is equal to the specification string.</p>
<p>For example &quot;call 'Person::get'&quot; will only match the plain &quot;get&quot; method and will not match the longer &quot;get_address&quot; method.</p>
<p><b>regexp</b></p>
<p>Select all subroutines whose name matches the regular expression.</p>
<p>The following will match all the subs defined on the &quot;Person&quot; class, but not on the &quot;Person::Address&quot; or any other child classes.</p>

<pre>  $p = call qr/^Person::\w+$/;
</pre>
<p><b>CODE</b></p>
<p>Select all subroutines where the supplied code returns true when passed a full resolved subroutine name as the only parameter.</p>
<p>The following will match all calls to subroutines whose names are a key in the hash %subs_to_match:</p>

<pre>  $p = call sub {
      exists $subs_to_match{$_[0]};
  }
</pre>
<p>For more information on the &quot;call&quot; pointcut see Aspect::Pointcut::Call.</p> <h3>cflow</h3>
<pre>  before {
     print &quot;Called My::foo somewhere within My::bar\n&quot;;
  } call 'My::foo'
  &amp; cflow 'My::bar';
</pre>
<p>The &quot;cflow&quot; declarator is used to specify that the join point must be somewhere within the control flow of the &quot;My::bar&quot; function. That is, at the time &quot;My::foo&quot; is being called somewhere up the call stack is &quot;My::bar&quot;.</p>
<p>The parameters to &quot;cflow&quot; are identical to the parameters to &quot;call&quot;.</p>
<p>Due to an idiosyncracy in the way &quot;cflow&quot; is implemented, they do not always parse properly well when joined with an operator. In general, you should use any &quot;cflow&quot; operator last in your pointcut specification, or use explicit braces for it.</p>

<pre>  # This works fine
  my $x = call 'My::foo' &amp; cflow 'My::bar';
  
  # This will error
  my $y = cflow 'My::bar' &amp; call 'My::foo';
  
  # Use explicit braces if you can't have the flow last
  my $z = cflow('My::bar') &amp; call 'My::foo';
</pre>
<p>For more information on the &quot;cflow&quot; pointcut, see Aspect::Pointcut::Cflow.</p> <h3>wantlist</h3>
<pre>  my $pointcut = call 'Foo::bar' &amp; wantlist;
</pre>
<p>The &quot;wantlist&quot; pointcut traps a condition based on Perl &quot;wantarray&quot; context, when a function is called in list context. When used with &quot;call&quot;, this pointcut can be used to trap list-context calls to one or more functions, while letting void or scalar context calls continue as normal.</p>
<p>For more information on the &quot;wantlist&quot; pointcut see Aspect::Pointcut::Wantarray.</p> <h3>wantscalar</h3>
<pre>  my $pointcut = call 'Foo::bar' &amp; wantscalar;
</pre>
<p>The &quot;wantscalar&quot; pointcut traps a condition based on Perl &quot;wantarray&quot; context, when a function is called in scalar context. When used with &quot;call&quot;, this pointcut can be used to trap scalar-context calls to one or more functions, while letting void or list context calls continue as normal.</p>
<p>For more information on the &quot;wantscalar&quot; pointcut see Aspect::Pointcut::Wantarray.</p> <h3>wantvoid</h3>
<pre>  my $bug = call 'Foo::get_value' &amp; wantvoid;
</pre>
<p>The &quot;wantvoid&quot; pointcut traps a condition based on Perl &quot;wantarray&quot; context, when a function is called in void context. When used with &quot;call&quot;, this pointcut can be used to trap void-context calls to one or more functions, while letting scalar or list context calls continue as normal.</p>
<p>This is particularly useful for methods which make no sense to call in void context, such as getters or other methods calculating and returning a useful result.</p>
<p>For more information on the &quot;wantvoid&quot; pointcut see Aspect::Pointcut::Wantarray.</p> <h3>highest</h3>
<pre>  my $entry = call 'Foo::recurse' &amp; highest;
</pre>
<p>The &quot;highest&quot; pointcut is used to trap the first time a particular function is encountered, while ignoring any subsequent recursive calls into the same pointcut.</p>
<p>It is unusual in that unlike all other types of pointcuts it is stateful, and so some detailed explaination is needed to understand how it will behave.</p>
<p>Pointcut declarators follow normal Perl precedence and shortcutting in the same way that a typical set of &quot;foo() and bar()&quot; might do for regular code.</p>
<p>When the &quot;highest&quot; is evaluated for the first time it returns true and a counter is to track the depth of the call stack. This counter is bound to the join point itself, and will decrement back again once we exit the advice code.</p>
<p>If we encounter another function that is potentially contained in the same pointcut, then &quot;highest&quot; will always return false.</p>
<p>In this manner, you can trigger functionality to run only at the outermost call into a recursive series of functions, or you can negate the pointcut with &quot;! highest&quot; and look for recursive calls into a function when there shouldn't be any recursion.</p>
<p>In the current implementation, the semantics and behaviour of pointcuts containing multiple highest declarators is not defined (and the current implementation is also not amenable to supporting it).</p>
<p>For these reasons, the usage of multiple highest declarators such as in the following example is not support, and so the following will throw an exception.</p>

<pre>  before {
      print &quot;This advice will not compile\n&quot;;
  } wantscalar &amp; (
      (call 'My::foo' &amp; highest)
      |
      (call 'My::bar' &amp; highest)
  );
</pre>
<p>This limitation may change in future releases. Feedback welcome.</p>
<p>For more information on the &quot;highest&quot; pointcut see Aspect::Pointcut::Highest.</p> <h3>throwing</h3>
<pre>  my $string = throwing qr/does not exist/;
  my $object = throwing 'Exception::Class';
</pre>
<p>The &quot;throwing&quot; pointcut is used with the &quot;after&quot; to restrict the pointcut so advice code is only fired for a specific die message or a particular exception class (or subclass).</p>
<p>The &quot;throwing&quot; declarator takes a single parameter which is the pointcut spec, and can be provided in two different forms.</p>
<p><b>regexp</b></p>
<p>If a regular expression is passed to &quot;throwing&quot; it will be matched against the exception if and only if the exception is a plain string.</p>
<p>Thus, the regexp form can be used to trap unstructured errors emitted by &quot;die&quot; or &quot;croak&quot; while <b>NOT</b> trapping any formal exception objects of any kind.</p>
<p><b>string</b></p>
<p>If a string is passed to &quot;throwing&quot; it will be treated as a class name and will be matched against the exception via an &quot;isa&quot; method call if and only if the exception is an object.</p>
<p>Thus, the string form can be used to trap and handle specific types of exceptions while allowing other types of exceptions or raw string errors to pass through.</p>
<p>For more information on the &quot;throwing&quot; pointcut see Aspect::Pointcut::Throwing.</p> <h3>returning</h3>
<pre>  after {
      print &quot;No exception\n&quot;;
  } call 'Foo::bar' &amp; returning;
</pre>
<p>The &quot;returning&quot; pointcut is used with &quot;after&quot; advice types to indicate the join point should only occur when a function is returning <b>without</b> throwing an exception.</p> <h3>true</h3>
<pre>  # Intercept an adjustable random percentage of calls to a function
  our $RATE = 0.01;
  
  before {
      print &quot;The few, the brave, the 1%\n&quot;;
  } call 'My::foo'
  &amp; true {
      rand() &lt; $RATE
  };
</pre>
<p>Because of the lengths that <b>Aspect</b> goes to internally to optimise the selection and interception of calls, writing your own custom pointcuts can be very difficult.</p>
<p>When a custom or unusual pattern of interception is needed, often all that is desired is to extend a relatively normal pointcut with an extra caveat.</p>
<p>To allow for this scenario, <b>Aspect</b> provides the &quot;true&quot; pointcut.</p>
<p>This pointcut allows you to specify any arbitrary code to match on. This code will be executed at run-time if the join point matches all previous conditions.</p>
<p>The join point matches if the function or closure returns true, and does not match if the code returns false or nothing at all.</p> <h3>before</h3>
<pre>  before {
      # Don't call the function, return instead
      $_-&gt;return_value(1);
  } call 'My::foo';
</pre>
<p>The <b>before</b> advice declaration is used to defined advice code that will be run instead of the code originally at the join points, but continuing on to the real function if no action is taken to say otherwise.</p>
<p>When called in void context, as shown above, &quot;before&quot; will install the advice permanently into your program.</p>
<p>When called in scalar context, as shown below, &quot;before&quot; will return a guard object and enable the advice for as long as that guard object continues to remain in scope or otherwise avoid being destroyed.</p>

<pre>  SCOPE: {
      my $guard = before {
          print &quot;Hello World!\n&quot;;
      } call 'My::foo';
  
      # This will print
      My::foo(); 
  }
  
  # This will NOT print
  My::foo();
</pre>
<p>Because the end result of the code at the join points is irrelevant to this type of advice and the Aspect system does not need to hang around and maintain control during the join point, the underlying implementation is done in a way that is by far the fastest and with the least impact (essentially none) on the execution of your program.</p>
<p>You are <b>strongly</b> encouraged to use &quot;before&quot; advice wherever possible for the current implementation, resorting to the other advice types when you truly need to be there are the end of the join point execution (or on both sides of it).</p>
<p>For more information, see Aspect::Advice::Before.</p> <h3>after</h3>
<pre>  # Confuse a program by bizarely swapping return values and exceptions
  after {
      if ( $_-&gt;exception ) {
          $_-&gt;return_value($_-&gt;exception);
      } else {
          $_-&gt;exception($_-&gt;return_value);
      }
  } call 'My::foo' &amp; wantscalar;
</pre>
<p>The &quot;after&quot; declarator is used to create advice in which the advice code will be run after the join point has run, regardless of whether the function return correctly or throws an exception.</p>
<p>For more information, see Aspect::Advice::After.</p> <h3>around</h3>
<pre>  # Trace execution time for a function
  around {
      my @start   = Time::HiRes::gettimeofday();
      $_-&gt;proceed;
      my @stop    = Time::HiRes::gettimeofday();
      my $elapsed = Time::HiRes::tv_interval( \@start, \@stop );
      print &quot;My::foo executed in $elapsed seconds\n&quot;;
  } call 'My::foo';
</pre>
<p>The &quot;around&quot; declarator is used to create the most general form of advice, and can be used to implement the most high level functionality.</p>
<p>It allows you to make changes to the calling parameters, to change the result of the function, to subvert or prevent the calling altogether, and to do so while storing extra lexical state of your own across the join point.</p>
<p>For example, the code shown above tracks the time at which a single function is called and returned, and then uses the two pieces of information to track the execution time of the call.</p>
<p>Similar functionality to the above is used to implement the CPAN modules Aspect::Library::Timer and the more complex Aspect::Library::ZoneTimer.</p>
<p>Within the &quot;around&quot; advice code, the &quot;$_-&gt;proceed&quot; method is used to call the original function with whatever the current parameter context is, storing the result (whether return values or an exception) in the context as well.</p>
<p>Alternatively, you can use the &quot;original&quot; method to get access to a reference to the original function and call it directly without using context parameters and without storing the function results.</p>

<pre>  around {
      $_-&gt;original-&gt;('alternative param');
      $_-&gt;return_value('fake result');
  } call 'My::foo';
</pre>
<p>The above example calls the original function directly with an alternative parameter in void context (regardless of the original &quot;wantarray&quot; context) ignoring any return values. It then sets an entirely made up return value of it's own.</p>
<p>Although it is the most powerful advice type, &quot;around&quot; is also the slowest advice type with the highest memory cost per join point. Where possible, you should try to use a more specific advice type.</p>
<p>For more information, see Aspect::Advice::Around.</p> <h3>aspect</h3>
<pre>  aspect Singleton =&gt; 'Foo::new';
</pre>
<p>The &quot;aspect&quot; declarator is used to enable complete reusable aspects.</p>
<p>The first parameter to &quot;aspect&quot; identifies the aspect library class. If the parameter is a fully resolved class name (i.e. it contains double colons like Foo::Bar) the value it will be used directly. If it is a simple &quot;Identifier&quot; without colons then it will be interpreted as &quot;Aspect::Library::Identifier&quot;.</p>
<p>If the aspect class is not loaded, it will be loaded for you and validated as being a subclass of &quot;Aspect::Library&quot;.</p>
<p>And further parameters will be passed on to the constructor for that class. See the documentation for each class for more information on the appropriate parameters for that class.</p>
<p>As with each individual advice type complete aspects can be defined globally by using &quot;aspect&quot; in void context, or lexically via a guard object by calling &quot;aspect&quot; in scalar context.</p>

<pre>  # Break on the topmost call to function for a limited time
  SCOPE: {
      my $break = aspect Breakpoint =&gt; call 'My::foo' &amp; highest;
      
      do_something();
  }
</pre>
<p>For more information on writing reusable aspects, see Aspect::Library.</p> <h2>OPERATORS</h2> <h3>&amp;</h3>
<p>Overloading of bitwise &quot;&amp;&quot; for pointcut declarations allows a natural looking boolean &quot;and&quot; logic for pointcuts. When using the &quot;&amp;&quot; operator the combined pointcut expression will match if all pointcut subexpressions match.</p>
<p>In the original Java AspectJ framework, the subexpressions are considered to be a union without an inherent order at all. In Perl you may treat them as ordered since they are ordered internally, but since all subexpressions run anyway you should probably not do anything that relies on this order. The optimiser may do interesting things with order in future, or we may move to an unordered implementation.</p>
<p>For more information, see Aspect::Pointcut::And.</p> <h3>|</h3>
<p>Overloading of bitwise &quot;|&quot; for pointcut declarations allows a natural looking boolean &quot;or&quot; logic for pointcuts. When using the &quot;|&quot; operator the combined pointcut expression will match if either pointcut subexpressions match.</p>
<p>The subexpressions are ostensibly considered without any inherent order, and you should treat them that way when you can. However, they are internally ordered and shortcutting will be applied as per normal Perl expressions. So for speed reasons, you may with to put cheap pointcut declarators before expensive ones where you can.</p>
<p>The optimiser may do interesting things with order in future, or we may move to an unordered implementation. So as a general rule, avoid things that require order while using order to optimise where you can.</p>
<p>For more information, see Aspect::Pointcut::Or.</p> <h3>!</h3>
<p>Overload of negation &quot;!&quot; for pointcut declarations allows a natural looking boolean &quot;not&quot; logic for pointcuts. When using the &quot;!&quot; operator the resulting pointcut expression will match if the single subexpression does <b>not</b> match.</p>
<p>For more information, see Aspect::Pointcut::Not.</p> <h2>METHODS</h2>
<p>A range of different methods are available within each type of advice code.</p>
<p>The are summarised below, and described in more detail in Aspect::Point.</p> <h3>type</h3>
<p>The &quot;type&quot; method is a convenience provided in the situation advice code is used in more than one type of advice, and wants to know the advice declarator is was made form.</p>
<p>Returns &quot;before&quot;, &quot;after&quot; or &quot;around&quot;.</p> <h3>pointcut</h3>
<pre>  my $pointcut = $_-&gt;pointcut;
</pre>
<p>The &quot;pointcut&quot; method provides access to the original join point specification (as a tree of Aspect::Pointcut objects) that the current join point matched against.</p> <h3>original</h3>
<pre>  $_-&gt;original-&gt;( 1, 2, 3 );
</pre>
<p>In a pointcut, the &quot;original&quot; method returns a &quot;CODE&quot; reference to the original function before it was hooked by the Aspect weaving process.</p>

<pre>  # Prints &quot;Full::Function::name&quot;
  before {
      print $_-&gt;sub_name . &quot;\n&quot;;
  } call 'Full::Function::name';
</pre>
<p>The &quot;sub_name&quot; method returns a string with the full resolved function name at the join point the advice code is running at.</p> <h3>package_name</h3>
<pre>  # Prints &quot;Just::Package&quot;
  before {
      print $_-&gt;package_name . &quot;\n&quot;;
  } call 'Just::Package::name';
</pre>
<p>The &quot;package_name&quot; parameter is a convenience wrapper around the &quot;sub_name&quot; method. Where &quot;sub_name&quot; will return the fully resolved function name, the &quot;package_name&quot; method will return just the namespace of the package of the join point.</p> <h3>short_name</h3>
<pre>  # Prints &quot;name&quot;
  before {
      print $_-&gt;short_name . &quot;\n&quot;;
  } call 'Just::Package::name';
</pre>
<p>The &quot;short_name&quot; parameter is a convenience wrapper around the &quot;sub_name&quot; method. Where &quot;sub_name&quot; will return the fully resolved function name, the &quot;short_name&quot; method will return just the name of the function.</p> <h3>args</h3>
<pre>  # Get the parameters as a list
  my @list = $_-&gt;args;
  
  # Set the parameters
  $_-&gt;args( 1, 2, 3 );
  
  # Append a parameter
  $_-&gt;args( $_-&gt;args, 'more' );
</pre>
<p>The &quot;args&quot; method allows you to get or set the list of parameters to a function. It is the method equivalent of manipulating the @_ array.</p> <h3>self</h3>
<pre>  after {
      $_-&gt;self-&gt;save;
  } My::Foo::set;
</pre>
<p>The &quot;self&quot; method is a convenience provided for when you are writing advice that will be working with object-oriented Perl code. It returns the first parameter to the method (which should be object), which you can then call methods on.</p> <h3>wantarray</h3>
<pre>  # Return differently depending on the calling context
  if ( $_-&gt;wantarray ) {
      $_-&gt;return_value(5);
  } else {
      $_-&gt;return_value(1, 2, 3, 4, 5);
  }
</pre>
<p>The &quot;wantarray&quot; method returns the &quot;wantarray&quot; in perlfunc context of the call to the function for the current join point.</p>
<p>As with the core Perl &quot;wantarray&quot; function, returns true if the function is being called in list context, false if the function is being called in scalar context, or &quot;undef&quot; if the function is being called in void context.</p> <h3>exception</h3>
<pre>  unless ( $_-&gt;exception ) {
      $_-&gt;exception('Kaboom');
  }
</pre>
<p>The &quot;exception&quot; method is used to get the current die message or exception object, or to set the die message or exception object.</p> <h3>return_value</h3>
<pre>  # Add an extra value to the returned list
  $_-&gt;return_value( $_-&gt;return_value, 'thing' );
  
  # Return null (equivalent to &quot;return;&quot;)
  $_-&gt;return_value;
</pre>
<p>The &quot;return_value&quot; method is used to get or set the return value for the join point function, in a similar way to the normal Perl &quot;return&quot; keyword.</p> <h3>proceed</h3>
<pre>  around {
      my $before = time;
      $_-&gt;proceed;
      my $elapsed = time - $before;
      print &quot;Call to &quot; . $_-&gt;sub_name . &quot; took $elapsed seconds\n&quot;;
  } call 'My::function';
</pre>
<p>Available only in &quot;around&quot; advice, the &quot;proceed&quot; method is used to run the join point function with the current join point context (parameters, scalar vs list call, etc) and store the result of the original call in the join point context (return values, exceptions etc).</p> <h2>LIBRARY</h2>
<p>The main Aspect distribution ships with the following set of libraries. These are not necesarily recommended or the best on offer. The are shipped with <b>Aspect</b> for convenience, because they have no additional CPAN dependencies.</p>
<p>Their purpose is summarised below, but see their own documentation for more information.</p> <h3>Aspect::Library::Singleton</h3>
<p>Aspect::Library::Singleton can be used to convert an existing class to function as a singleton and return the same object for every constructor call.</p> <h3>Aspect::Library::Breakpoint</h3>
<p>Aspect::Library::Breakpoint allows you to inject debugging breakpoints into a program using the full power and complexity of the &quot;Aspect&quot; pointcuts.</p> <h3>Aspect::Library::Wormhole</h3>
<p>Aspect::Library::Wormhole is a tool for passing objects down a call flow, without adding extra arguments to the frames between the source and the target, letting a function implicit context.</p> <h3>Aspect::Library::Listenable</h3>
<p>Aspect::Library::Listenable assysts in the implementation of the &quot;Listenable&quot; design pattern. It lets you define a function as emitting events that can be registed for by subscribers, and then add/remove subscribers for these events over time.</p>
<p>When the functions that are listenable are called, registered subscribers will be notified. This lets you build a general event subscription system for your program. This could be as part of a plugin API or just for your own convenience.</p> <h2>INTERNALS</h2>
<p>Due to the dynamic nature of Perl, there is no need for processing of source or byte code, as required in the Java and .NET worlds.</p>
<p>The implementation is conceptually very simple: when you create advice, its pointcut is matched to find every sub defined in the symbol table that might match against the pointcut (potentially subject to further runtime conditions).</p>
<p>Those that match, will get a special wrapper installed. The wrapper only executes if, during run-time, a compiled context test for the pointcut returns true.</p>
<p>The wrapper code creates an advice context, and gives it to the advice code.</p>
<p>Most of the complexity comes from the extensive optimisation that is used to reduce the impact of both weaving of the advice and the run-time costs of the wrappers added to your code.</p>
<p>Some pointcuts like &quot;call&quot; are static and their full effect is known at weave time, so the compiled run-time function can be optimised away entirely.</p>
<p>Some pointcuts like &quot;cflow&quot; are dynamic, so they are not used to select the functions to hook, but impose a run-time cost to determine whether or not they match.</p>
<p>To make this process faster, when the advice is installed, the pointcut will not use itself directly for the compiled run-time function but will additionally generate a &quot;curried&quot; (optimised) version of itself.</p>
<p>This curried version uses the fact that the run-time check will only be called if it matches the &quot;call&quot; pointcut pattern, and so no &quot;call&quot; pointcuts needed to be tested at run-time unless they are in deep and complex nested coolean logic. It also handles collapsing any boolean logic impacted by the safe removal of the &quot;call&quot; pointcuts.</p>
<p>Further, where possible the pointcuts will be expressed as Perl source (including logic operators) and compiled into a single Perl expression. This not only massively reduces the number of functions to be called, but allows further optimisation of the pointcut by the opcode optimiser in perl itself.</p>
<p>If you use only &quot;call&quot; pointcuts (alone or in boolean combinations) the currying results in a null test (the pointcut is optimised away entirely) and so the need to make a run-time point test will be removed altogether from the generated advice hooks, reducing call overheads significantly.</p>
<p>If your pointcut does not have any static conditions (i.e. &quot;call&quot;) then the wrapper code will need to be installed into every function on the symbol table. This is highly discouraged and liable to result in hooks on unusual functions and unwanted side effects, potentially breaking your program.</p> <h2>LIMITATIONS</h2> <h3>Inheritance Support</h3>
<p>Support for inheritance is lacking. Consider the following two classes:</p>

<pre>  package Automobile;
  
  sub compute_mileage {
      # ...
  }
  
  package Van;
  
  use base 'Automobile';
</pre>
<p>And the following two advice:</p>

<pre>  before {
      print &quot;Automobile!\n&quot;;
  } call 'Automobile::compute_mileage';
  
  before {
      print &quot;Van!\n&quot;;
  } call 'Van::compute_mileage';
</pre>
<p>Some join points one would expect to be matched by the call pointcuts above, do not:</p>

<pre>  $automobile = Automobile-&gt;new;
  $van = Van-&gt;new;
  $automobile-&gt;compute_mileage; # Automobile!
  $van-&gt;compute_mileage;        # Automobile!, should also print Van!
</pre>
<p>&quot;Van!&quot; will never be printed. This happens because <b>Aspect</b> installs advice code on symbol table entries. &quot;Van::compute_mileage&quot; does not have one, so nothing happens. Until this is solved, you have to do the thinking about inheritance yourself.</p> <h3>Performance</h3>
<p>You may find it very easy to shoot yourself in the foot with this module. Consider this advice:</p>

<pre>  # Do not do this!
  before {
      print $_-&gt;sub_name;
  } cflow 'MyApp::Company::make_report';
</pre>
<p>The advice code will be installed on <b>every</b> sub loaded. The advice code will only run when in the specified call flow, which is the correct behavior, but it will be <i>installed</i> on every sub in the system. This can be extremely slow because the run-time cost of checking &quot;cflow&quot; will occur on every single function called in your program.</p>
<p>It happens because the &quot;cflow&quot; pointcut matches <i>all</i> subs during weave-time. It matches the correct sub during run-time. The solution is to narrow the pointcut:</p>

<pre>  # Much better
  before {
      print $_-&gt;sub_name;
  } call qr/^MyApp::/
  &amp; cflow 'MyApp::Company::make_report';
</pre> <h2>TO DO</h2>
<p>There are a many things that could be added, if people have an interest in contributing to the project.</p> <h3>Documentation</h3>
<p>* cookbook</p>
<p>* tutorial</p>
<p>* example of refactoring a useful CPAN module using aspects</p> <h3>Pointcuts</h3>
<p>* New pointcuts: execution, cflowbelow, within, advice, calledby. Sure <br/> you can implement them today with Perl treachery, but it is too much <br/> work.</p>
<p>* We need a way to match subs with an attribute, <b>attributes::get()</b> <br/> will currently not work.</p>
<p>* <b>isa()</b> support for method pointcuts as Gaal Yahas suggested: match <br/> methods on class hierarchies without callbacks</p>
<p>* Perl join points: phasic- BEGIN/INIT/CHECK/END</p> <h3>Weaving</h3>
<p>* The current optimation has gone as far as it can, next we need to look into <br/> XS acceleration and byte code manipulation with B:: modules.</p>
<p>* A debug flag to print out subs that were matched during weaving</p>
<p>* Warnings when over 1000 methods wrapped</p>
<p>* Allow finer control of advice execution order</p>
<p>* Centralised hooking in wrappers so that each successive advice won't need <br/> to wrap around the previous one.</p>
<p>* Allow lexical aspects to be safely removed completely, rather than being left <br/> in place and disabled as in the current implementation.</p> <h2>SUPPORT</h2>
<p>Please report any bugs or feature requests through the web interface at &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=Aspect&gt;.</p> <h2>INSTALLATION</h2>
<p>See perlmodinstall for information and options on installing Perl modules.</p> <h2>AVAILABILITY</h2>
<p>The latest version of this module is available from the Comprehensive Perl Archive Network (CPAN). Visit &lt;http://www.perl.com/CPAN/&gt; to find a CPAN site near you. Or see &lt;http://search.cpan.org/perldoc?Aspect&gt;.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Marcel Grünauer &lt;marcel@cpan.org&gt;</p>
<p>Ran Eilam &lt;eilara@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>You can find AOP examples in the &quot;examples/&quot; directory of the distribution.</p>
<p>Aspect::Library::Memoize</p>
<p>Aspect::Library::Profiler</p>
<p>Aspect::Library::Trace</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 by Marcel Grünauer</p>
<p>Some parts copyright 2009 - 2013 Adam Kennedy.</p>
<p>Parts of the initial introduction courtesy Wikipedia.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
