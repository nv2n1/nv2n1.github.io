---
title: "Test::MockRandom(3)"
name: "test-mockrandom"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-mockrandom/"
description: "Test::MockRandom – Replaces random number generation with non-random number generation"
---

<p>Test::MockRandom – Replaces random number generation with non-random number generation</p> <h2>VERSION</h2>
<p>version 1.01</p> <h2>SYNOPSIS</h2>
<pre><code>   # intercept rand in another package
   use Test::MockRandom 'Some::Other::Package';
   use Some::Other::Package; # exports sub foo { return rand }
   srand(0.13);
   foo(); # returns 0.13
 
   # using a seed list and "oneish"
   srand(0.23, 0.34, oneish() );
   foo(); # returns 0.23
   foo(); # returns 0.34
   foo(); # returns a number just barely less than one
   foo(); # returns 0, as the seed array is empty
 
   # object-oriented, for use in the current package
   use Test::MockRandom ();
   my $nrng = Test::MockRandom-&gt;new(0.42, 0.23);
   $nrng-&gt;rand(); # returns 0.42</code></pre><h2>DESCRIPTION</h2>
<p>This perhaps ridiculous-seeming module was created to test routines that manipulate random numbers by providing a known output from &quot;rand&quot;. Given a list of seeds with &quot;srand&quot;, it will return each in turn. After seeded random numbers are exhausted, it will always return 0. Seed numbers must be of a form that meets the expected output from &quot;rand&quot; as called with no arguments -- i.e. they must be between 0 (inclusive) and 1 (exclusive). In order to facilitate generating and testing a nearly-one number, this module exports the function &quot;oneish&quot;, which returns a number just fractionally less than one.</p>
<p>Depending on how this module is called with &quot;use&quot;, it will export &quot;rand&quot; to a specified package (e.g. a class being tested) effectively overriding and intercepting calls in that package to the built-in &quot;rand&quot;. It can also override &quot;rand&quot; in the current package or even globally. In all of these cases, it also exports &quot;srand&quot; and &quot;oneish&quot; to the current package in order to control the output of &quot;rand&quot;. See &quot;USAGE&quot; for details.</p>
<p>Alternatively, this module can be used to generate objects, with each object maintaining its own distinct seed array.</p> <h2>USAGE</h2>
<p>By default, Test::MockRandom does not export any functions. This still allows object-oriented use by calling &quot;Test::MockRandom-&gt;new(@seeds)&quot;. In order for Test::MockRandom to be more useful, arguments must be provided during the call to &quot;use&quot;.</p> <h3>use Test::MockRandom 'Target::Package'</h3>
<p>The simplest way to intercept &quot;rand&quot; in another package is to provide the name(s) of the package(s) for interception as arguments in the &quot;use&quot; statement. This will export &quot;rand&quot; to the listed packages and will export &quot;srand&quot; and &quot;oneish&quot; to the current package to control the behavior of &quot;rand&quot;. You <b>must</b> &quot;use&quot; Test::MockRandom before you &quot;use&quot; the target package. This is a typical case for testing a module that uses random numbers:</p>

<pre>  use Test::More 'no_plan';
  use Test::MockRandom 'Some::Package';
  BEGIN { use_ok( Some::Package ) }
 
  # assume sub foo { return rand } was imported from Some::Package
 
  srand(0.5)
  is( foo(), 0.5, &quot;is foo() 0.5?&quot;) # test gives &quot;ok&quot;
</pre>
<p>If multiple package names are specified, &quot;rand&quot; will be exported to all of them.</p>
<p>If you wish to export &quot;rand&quot; to the current package, simply provide &quot;__PACKAGE__&quot; as the parameter for &quot;use&quot;, or &quot;main&quot; if importing to a script without a specified package. This can be part of a list provided to &quot;use&quot;. All of the following idioms work:</p>

<pre>  use Test::MockRandom qw( main Some::Package ); # Assumes a script
  use Test::MockRandom __PACKAGE__, 'Some::Package';
 
  # The following doesn't interpolate __PACKAGE__ as above, but 
  # Test::MockRandom will still DWIM and handle it correctly
 
  use Test::MockRandom qw( __PACKAGE__ Some::Package );
</pre> <h3>use Test::MockRandom %customized</h3>
<p>As an alternative to a package name as an argument to &quot;use&quot;, Test::MockRandom will also accept a hash reference with a custom set of instructions for how to export functions:</p>

<pre>  use Test::MockRandom {
     rand   =&gt; [ Some::Package, {Another::Package =&gt; 'random'} ],
     srand  =&gt; { Another::Package =&gt; 'seed' }, 
     oneish =&gt; __PACKAGE__
  };
</pre>
<p>The keys of the hash may be any of &quot;rand&quot;, &quot;srand&quot;, and &quot;oneish&quot;. The values of the hash give instructions for where to export the symbol corresponding to the key. These are interpreted as follows, depending on their type:</p>
<ul> <li>String: a package to which Test::MockRandom will export the symbol</li> <li>Hash Reference: the key is the package to which Test::MockRandom will export the symbol and the value is the name under which it will be exported</li> <li>Array Reference: a list of strings or hash references which will be handled as above</li>
</ul> <h3>Test::MockRandom-&gt;<b>export_rand_to()</b></h3>
<p>In order to intercept the built-in &quot;rand&quot; in another package, Test::MockRandom must export its own &quot;rand&quot; function to the target package <b>before</b> the target package is compiled, thus overriding calls to the built-in. The simple approach (described above) of providing the target package name in the &quot;use Test::MockRandom&quot; statement accomplishes this because &quot;use&quot; is equivalent to a &quot;require&quot; and &quot;import&quot; within a &quot;BEGIN&quot; block. To explicitly intercept &quot;rand&quot; in another package, you can also call &quot;export_rand_to&quot;, but it must be enclosed in a &quot;BEGIN&quot; block of its own. The explicit form also support function aliasing just as with the custom approach with &quot;use&quot;, described above:</p>

<pre>  use Test::MockRandom;
  BEGIN {Test::MockRandom-&gt;export_rand_to('AnotherPackage'=&gt;'random')}
  use AnotherPackage;
</pre>
<p>This &quot;BEGIN&quot; block must not include a &quot;use&quot; statement for the package to be intercepted, or perl will compile the package to be intercepted before the &quot;export_rand_to&quot; function has a chance to execute and intercept calls to the built-in &quot;rand&quot;. This is very important in testing. The &quot;export_rand_to&quot; call must be in a separate &quot;BEGIN&quot; block from a &quot;use&quot; or &quot;use_ok&quot; test, which should be enclosed in a &quot;BEGIN&quot; block of its own:</p>

<pre>  use Test::More tests =&gt; 1;
  use Test::MockRandom;
  BEGIN { Test::MockRandom-&gt;export_rand_to( 'AnotherPackage' ); }
  BEGIN { use_ok( 'AnotherPackage' ); }
</pre>
<p>Given these cautions, it's probably best to use either the simple or custom approach with &quot;use&quot;, which does the right thing in most circumstances. Should additional explicit customization be necessary, Test::MockRandom also provides &quot;export_srand_to&quot; and &quot;export_oneish_to&quot;.</p> <h3>Overriding &quot;rand&quot; globally: use Test::MockRandom 'CORE::GLOBAL'</h3>
<p>This is just like intercepting &quot;rand&quot; in a package, except that you do it globally by overriding the built-in function in &quot;CORE::GLOBAL&quot;.</p>

<pre>  use Test::MockRandom 'CORE::GLOBAL';
 
  # or
 
  BEGIN { Test::MockRandom-&gt;export_rand_to('CORE::GLOBAL') }
</pre>
<p>You can always access the real, built-in &quot;rand&quot; by calling it explicitly as &quot;CORE::rand&quot;.</p> <h3>Intercepting &quot;rand&quot; in a package that also contains a &quot;rand&quot; function</h3>
<p>This is tricky as the order in which the symbol table is manipulated will lead to very different results. This can be done safely (maybe) if the module uses the same rand syntax/prototype as the system call but offers them up as method calls which resolve at run-time instead of compile time. In this case, you will need to do an explicit intercept (as above) but do it <b>after</b> importing the package. I.e.:</p>

<pre>  use Test::MockRandom 'SomeRandPackage';
  use SomeRandPackage;
  BEGIN { Test::MockRandom-&gt;export_rand_to('SomeRandPackage');
</pre>
<p>The first line is necessary to get &quot;srand&quot; and &quot;oneish&quot; exported to the current package. The second line will define a &quot;sub rand&quot; in &quot;SomeRandPackage&quot;, overriding the results of the first line. The third line then re-overrides the &quot;rand&quot;. You may see warnings about &quot;rand&quot; being redefined.</p>
<p>Depending on how your &quot;rand&quot; is written and used, there is a good likelihood that this isn't going to do what you're expecting, no matter what. If your package that defines &quot;rand&quot; relies internally upon the system &quot;CORE::GLOBAL::rand&quot; function, then you may be best off overriding that instead.</p> <h2>FUNCTIONS</h2> <h3>&quot;new&quot;</h3>
<pre>  $obj = new( LIST OF SEEDS );
</pre>
<p>Returns a new Test::MockRandom object with the specified list of seeds.</p> <h3>&quot;srand&quot;</h3>
<pre>  srand( LIST OF SEEDS );
  $obj-&gt;srand( LIST OF SEEDS);
</pre>
<p>If called as a bare function call or package method, sets the seed list for bare/package calls to &quot;rand&quot;. If called as an object method, sets the seed list for that object only.</p> <h3>&quot;rand&quot;</h3>
<pre>  $rv = rand();
  $rv = $obj-&gt;rand();
  $rv = rand(3);
</pre>
<p>If called as a bare or package function, returns the next value from the package seed list. If called as an object method, returns the next value from the object seed list.</p>
<p>If &quot;rand&quot; is called with a numeric argument, it follows the same behavior as the built-in function -- it multiplies the argument with the next value from the seed array (resulting in a random fractional value between 0 and the argument, just like the built-in). If the argument is 0, undef, or non-numeric, it is treated as if the argument is 1.</p>
<p>Using this with an argument in testing may be complicated, as limits in floating point precision mean that direct numeric comparisons are not reliable. E.g.</p>

<pre>  srand(1/3);
  rand(3);       # does this return 1.0 or .999999999 etc.
</pre> <h3>&quot;oneish&quot;</h3>
<pre>  srand( oneish() );
  if ( rand() == oneish() ) { print &quot;It's almost one.&quot; };
</pre>
<p>A utility function to return a nearly-one value. Equal to ( 2^32 - 1 ) / 2^32. Useful in &quot;srand&quot; and test functions.</p> <h3>&quot;export_rand_to&quot;</h3>
<pre>  Test::MockRandom-&gt;export_rand_to( 'Some::Class' );
  Test::MockRandom-&gt;export_rand_to( 'Some::Class' =&gt; 'random' );
</pre>
<p>This function exports &quot;rand&quot; into the specified package namespace. It must be called as a class function. If a second argument is provided, it is taken as the symbol name used in the other package as the alias to &quot;rand&quot;:</p>

<pre>  use Test::MockRandom;
  BEGIN { Test::MockRandom-&gt;export_rand_to( 'Some::Class' =&gt; 'random' ); }
  use Some::Class;
  srand (0.5);
  print Some::Class::random(); # prints 0.5
</pre>
<p>It can also be used to explicitly intercept &quot;rand&quot; after Test::MockRandom has been loaded. The effect of this function is highly dependent on when it is called in the compile cycle and should usually called from within a BEGIN block. See &quot;USAGE&quot; for details.</p>
<p>Most users will not need this function.</p> <h3>&quot;export_srand_to&quot;</h3>
<pre>  Test::MockRandom-&gt;export_srand_to( 'Some::Class' );
  Test::MockRandom-&gt;export_srand_to( 'Some::Class' =&gt; 'seed' );
</pre>
<p>This function exports &quot;srand&quot; into the specified package namespace. It must be called as a class function. If a second argument is provided, it is taken as the symbol name to use in the other package as the alias for &quot;srand&quot;. This function may be useful if another package wraps &quot;srand&quot;:</p>

<pre>  # In Some/Class.pm
  package Some::Class;
  sub seed { srand(shift) }
  sub foo  { rand }
 
  # In a script
  use Test::MockRandom 'Some::Class';
  BEGIN { Test::MockRandom-&gt;export_srand_to( 'Some::Class' ); }
  use Some::Class;
  seed(0.5);
  print foo();   # prints &quot;0.5&quot;
</pre>
<p>The effect of this function is highly dependent on when it is called in the compile cycle and should usually be called from within a BEGIN block. See &quot;USAGE&quot; for details.</p>
<p>Most users will not need this function.</p> <h3>&quot;export_oneish_to&quot;</h3>
<pre>  Test::MockRandom-&gt;export_oneish_to( 'Some::Class' );
  Test::MockRandom-&gt;export_oneish_to( 'Some::Class' =&gt; 'nearly_one' );
</pre>
<p>This function exports &quot;oneish&quot; into the specified package namespace. It must be called as a class function. If a second argument is provided, it is taken as the symbol name to use in the other package as the alias for &quot;oneish&quot;. Since &quot;oneish&quot; is usually only used in a test script, this function is likely only necessary to alias &quot;oneish&quot; to some other name in the current package:</p>

<pre>  use Test::MockRandom 'Some::Class';
  BEGIN { Test::MockRandom-&gt;export_oneish_to( __PACKAGE__, &quot;one&quot; ); }
  use Some::Class;
  seed( one() );
  print foo();   # prints a value very close to one
</pre>
<p>The effect of this function is highly dependent on when it is called in the compile cycle and should usually be called from within a BEGIN block. See &quot;USAGE&quot; for details.</p>
<p>Most users will not need this function.</p> <h2>SEE ALSO</h2>
<ul> <li>Test::MockObject</li> <li>Test::MockModule</li>
</ul> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/Test-MockRandom/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/Test-MockRandom&gt;</p>

<pre>  git clone https://github.com/dagolden/Test-MockRandom.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
