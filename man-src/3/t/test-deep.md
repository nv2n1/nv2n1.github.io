---
title: "Test::Deep(3)"
name: "test-deep"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-deep/"
description: "Test::Deep – Extremely flexible deep comparison"
---

<p>Test::Deep – Extremely flexible deep comparison</p> <h2>VERSION</h2>
<p>version 1.205</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More tests =&gt; $Num_Tests;
  use Test::Deep;
  cmp_deeply(
    $actual_horrible_nested_data_structure,
    $expected_horrible_nested_data_structure,
    "got the right horrible nested data structure"
  );
  cmp_deeply(
    $object,
    methods(name =&gt; "John", phone =&gt; "55378008"),
    "object methods ok"
  );
  cmp_deeply(
    \@array,
    [$hash1, $hash2, ignore()],
    "first 2 elements are as expected, ignoring 3"
  );
  cmp_deeply(
    $object,
    noclass({value =&gt; 5}),
    "object looks ok, not checking its class"
  );
  cmp_deeply(
    \@result,
    bag('a', 'b', {key =&gt; [1, 2]}),
    "array has the 3 things we wanted in some order"
  );</code></pre><h2>DESCRIPTION</h2>
<p>If you don't know anything about automated testing in Perl then you should probably read about Test::Simple and Test::More before preceding. Test::Deep uses the Test::Builder framework.</p>
<p>Test::Deep gives you very flexible ways to check that the result you got is the result you were expecting. At its simplest it compares two structures by going through each level, ensuring that the values match, that arrays and hashes have the same elements and that references are blessed into the correct class. It also handles circular data structures without getting caught in an infinite loop.</p>
<p>Where it becomes more interesting is in allowing you to do something besides simple exact comparisons. With strings, the &quot;eq&quot; operator checks that 2 strings are exactly equal but sometimes that's not what you want. When you don't know exactly what the string should be but you do know some things about how it should look, &quot;eq&quot; is no good and you must use pattern matching instead. Test::Deep provides pattern matching for complex data structures</p>
<p>Test::Deep has <b><i>a lot</i></b><b></b> of exports. See &quot;EXPORTS&quot; below.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>EXAMPLES</h2>
<p>How Test::Deep works is much easier to understand by seeing some examples.</p> <h3>Without Test::Deep</h3>
<p>Say you want to test a function which returns a string. You know that your string should be a 7 digit number beginning with 0, &quot;eq&quot; is no good in this situation, you need a regular expression. So you could use Test::More's like() function:</p>

<pre>  like($string, qr/^0[0-9]{6}$/, &quot;number looks good&quot;);
</pre>
<p>Similarly, to check that a string looks like a name, you could do:</p>

<pre>  like($string, qr/^(Mr|Mrs|Miss) \w+ \w+$/,
    &quot;got title, first and last name&quot;);
</pre>
<p>Now imagine your function produces a hash with some personal details in it. You want to make sure that there are 2 keys, Name and Phone and that the name looks like a name and the phone number looks like a phone number. You could do:</p>

<pre>  $hash = make_person();
  like($hash-&gt;{Name}, qr/^(Mr|Mrs|Miss) \w+ \w+$/, &quot;name ok&quot;);
  like($hash-&gt;{Phone}, qr/^0[0-9]{6}$/, &quot;phone ok&quot;);
  is(scalar keys %$hash, 2, &quot;correct number of keys&quot;);
</pre>
<p>But that's not quite right, what if make_person has a serious problem and didn't even return a hash? We really need to write</p>

<pre>  if (ref($hash) eq &quot;HASH&quot;)
  {
    like($hash-&gt;{Name}, qr/^(Mr|Mrs|Miss) \w+ \w+$/, &quot;name ok&quot;);
    like($hash-&gt;{Phone}, qr/^0[0-9]{6}$/, &quot;phone ok&quot;);
    is(scalar keys %$hash, 2, &quot;correct number of keys&quot;);
  }
  else
  {
    fail(&quot;person not a hash&quot;);
    fail(&quot;person not a hash&quot;);
    fail(&quot;person not a hash&quot;); # need 3 to keep the plan correct
  }
</pre>
<p>Already this is getting messy, now imagine another entry in the hash, an array of children's names. This would require</p>

<pre>  if (ref($hash) eq &quot;HASH&quot;)
  {
    like($hash-&gt;{Name}, $name_pat, &quot;name ok&quot;);
    like($hash-&gt;{Phone}, '/^0d{6}$/', &quot;phone ok&quot;);
    my $cn = $hash-&gt;{ChildNames};
    if (ref($cn) eq &quot;ARRAY&quot;)
    {
      foreach my $child (@$cn)
      {
        like($child, $name_pat);
      }
    }
    else
    {
        fail(&quot;child names not an array&quot;)
    }
  }
  else
  {
    fail(&quot;person not a hash&quot;);
  }
</pre>
<p>This is a horrible mess and because we don't know in advance how many children's names there will be, we can't make a plan for our test anymore (actually, we could but it would make things even more complicated).</p>
<p>Test::Deep to the rescue.</p> <h3>With Test::Deep</h3>
<pre>  my $name_re = re('^(Mr|Mrs|Miss) \w+ \w+$');
  cmp_deeply(
    $person,
    {
      Name =&gt; $name_re,
      Phone =&gt; re('^0d{6}$'),
      ChildNames =&gt; array_each($name_re)
    },
    &quot;person ok&quot;
  );
</pre>
<p>This will do everything that the messy code above does and it will give a sensible message telling you exactly what went wrong if it finds a part of $person that doesn't match the pattern. re() and array_each() are special function imported from Test::Deep. They create a marker that tells Test::Deep that something different is happening here. Instead of just doing a simple comparison and checking are two things exactly equal, it should do something else.</p>
<p>If a person was asked to check that 2 structures are equal, they could print them both out and compare them line by line. The markers above are similar to writing a note in red pen on one of the printouts telling the person that for this piece of the structure, they should stop doing simple line by line comparison and do something else.</p>
<p>re($regex) means that Test::Deep should check that the current piece of data matches the regex in $regex. array_each($struct) means that Test::Deep should expect the current piece of data to be an array and it should check that every element of that array matches $struct. In this case, every element of &quot;$person-&gt;{ChildNames}&quot; should look like a name. If say the 3rd one didn't you would get an error message something like</p>

<pre>  Using Regexp on $data-&gt;{ChildNames}[3]
     got    : 'Queen John Paul Sartre'
     expect : /^(Mr|Mrs|Miss) \w+ \w+$/
</pre>
<p>There are lots of other special comparisons available, see &quot;SPECIAL COMPARISONS PROVIDED&quot; below for the full list.</p> <h3>Reusing structures</h3>
<p>Test::Deep is good for reusing test structures so you can do this</p>

<pre>  my $name_re = re('^(Mr|Mrs|Miss) \w+ \w+$');
  my $person_cmp = {
    Name =&gt; $name_re,
    Phone =&gt; re('^0d{6}$'),
    ChildNames =&gt; array_each($name_re)
  };
  cmp_deeply($person1, $person_cmp, &quot;person ok&quot;);
  cmp_deeply($person2, $person_cmp, &quot;person ok&quot;);
  cmp_deeply($person3, $person_cmp, &quot;person ok&quot;);
</pre>
<p>You can even put $person_cmp in a module and let other people use it when they are writing test scripts for modules that use your modules.</p>
<p>To make things a little more difficult, lets change the person data structure so that instead of a list of ChildNames, it contains a list of hashes, one for each child. So in fact our person structure will contain other person structures which may contain other person structures and so on. This is easy to handle with Test::Deep because Test::Deep structures can include themselves. Simply do</p>

<pre>  my $name_re = re('^(Mr|Mrs|Miss) \w+ \w+$');
  my $person_cmp = {
    Name =&gt; $name_re,
    Phone =&gt; re('^0d{6}$'),
    # note no mention of Children here
  };
  $person_cmp-&gt;{Children} = array_each($person_cmp);
  cmp_deeply($person, $person_cmp, &quot;person ok&quot;);
</pre>
<p>This will now check that $person-&gt;{Children} is an array and that every element of that array also matches $person_cmp, this includes checking that its children also match the same pattern and so on.</p> <h3>Circular data structures</h3>
<p>A circular data structure is one which loops back on itself, you can make one easily by doing</p>

<pre>  my @b;
  my @a = (1, 2, 3, \@b);
  push(@b, \@a);
</pre>
<p>now @a contains a reference to be @b and @b contains a reference to @a. This causes problems if you have a program that wants to look inside @a and keep looking deeper and deeper at every level, it could get caught in an infinite loop looking into @a then @b then @a then @b and so on.</p>
<p>Test::Deep avoids this problem so we can extend our example further by saying that a person should also list their parents.</p>

<pre>  my $name_re = re('^(Mr|Mrs|Miss) \w+ \w+$');
  my $person_cmp = {
    Name =&gt; $name_re,
    Phone =&gt; re('^0d{6}$'),
    # note no mention of Children here
  };
  $person_cmp-&gt;{Children} = each_array($person_cmp);
  $person_cmp-&gt;{Parents} = each_array($person_cmp);
  cmp_deeply($person, $person_cmp, &quot;person ok&quot;);
</pre>
<p>So this will check that for each child $child in &quot;$person-&gt;{Children}&quot; that the &quot;$child-&gt;{Parents}&quot; matches $person_cmp however it is smart enough not to get caught in an infinite loop where it keeps bouncing between the same Parent and Child.</p> <h2>TERMINOLOGY</h2>
<p>&quot;cmp_deeply($got, $expected, $name)&quot; takes 3 arguments. $got is the structure that you are checking, you must not include any special comparisons in this structure or you will get a fatal error. $expected describes what Test::Deep will be looking for in $got. You can put special comparisons in $expected if you want to.</p>
<p>As Test::Deep descends through the 2 structures, it compares them one piece at a time, so at any point in the process, Test::Deep is thinking about 2 things - the current value from $got and the current value from $expected. In the documentation, I call them $got_v and &quot;exp_v&quot; respectively.</p> <h2>COMPARISON FUNCTIONS</h2>
<p><i>cmp_deeply</i></p>

<pre>  my $ok = cmp_deeply($got, $expected, $name)
</pre>
<p>$got is the result to be checked. $expected is the structure against which $got will be check. $name is the test name.</p>
<p>This is the main comparison function, the others are just wrappers around this. $got and $expected are compared recursively. Each value in $expected defines what's expected at the corresponding location in $got. Simple scalars are compared with &quot;eq&quot;. References to structures like hashes and arrays are compared recursively.</p>
<p>Items in $expected, though, can also represent complex tests that check for numbers in a given range, hashes with at least a certain set of keys, a string matching a regex, or many other things.</p>
<p>See &quot;WHAT ARE SPECIAL COMPARISONS&quot; for details.</p>
<p><i>cmp_bag</i></p>

<pre>  my $ok = cmp_bag(\@got, \@bag, $name)
</pre>
<p>Is shorthand for cmp_deeply(\@got, bag(@bag), $name)</p>
<p><i>n.b.</i>: Both arguments must be array refs. If they aren't an exception will be thrown.</p>
<p><i>cmp_set</i></p>

<pre>  my $ok = cmp_set(\@got, \@set, $name)
</pre>
<p>Is shorthand for cmp_deeply(\@got, set(@set), $name)</p>
<p><i>cmp_methods</i></p>

<pre>  my $ok = cmp_methods(\@got, \@methods, $name)
</pre>
<p>Is shorthand for cmp_deeply(\@got, methods(@methods), $name)</p>
<p><i>eq_deeply</i></p>

<pre>  my $ok = eq_deeply($got, $expected)
</pre>
<p>This is the same as <b>cmp_deeply()</b> except it just returns true or false. It does not create diagnostics or talk to Test::Builder, but if you want to use it in a non-testing environment then you should import it through Test::Deep::NoTest. For example</p>

<pre>  use Test::Deep::NoTest;
  print &quot;a equals b&quot; unless eq_deeply($a, $b);
</pre>
<p>otherwise the Test::Builder framework will be loaded and testing messages will be output when your program ends.</p>
<p><i>cmp_details</i></p>

<pre>  ($ok, $stack) = cmp_details($got, $expected)
</pre>
<p>This behaves much like eq_deeply, but it additionally allows you to produce diagnostics in case of failure by passing the value in $stack to &quot;deep_diag&quot;.</p>
<p>Do not make assumptions about the structure or content of $stack and do not use it if $ok contains a true value.</p>
<p>See &quot;USING TEST::DEEP WITH TEST::BUILDER&quot; for example uses.</p> <h2>SPECIAL COMPARISONS PROVIDED</h2>
<p>In the documentation below, $got_v is used to indicate any given value within the $got structure.</p>
<p><i>ignore</i></p>

<pre>  cmp_deeply( $got, ignore() );
</pre>
<p>This makes Test::Deep skip tests on $got_v. No matter what value $got_v has, Test::Deep will think it's correct. This is useful if some part of the structure you are testing is very complicated and already tested elsewhere, or if it is unpredictable.</p>

<pre>  cmp_deeply(
    $got,
    {
      name    =&gt; 'John',
      random  =&gt; ignore(),
      address =&gt; [ '5 A street', 'a town', 'a country' ],
    }
  );
</pre>
<p>is the equivalent of checking</p>

<pre>  $got-&gt;{name} eq 'John';
  exists $got-&gt;{random};
  cmp_deeply($got-&gt;{address}, ['5 A street', 'a town', 'a country']);
</pre>
<p><i>methods</i></p>

<pre>  cmp_deeply( $got, methods(%hash) );
</pre>
<p>%hash is a hash of method call =&gt; expected value pairs.</p>
<p>This lets you call methods on an object and check the result of each call. The methods will be called in the order supplied. If you want to pass arguments to the method you should wrap the method name and arguments in an array reference.</p>

<pre>  cmp_deeply(
    $obj,
    methods(name =&gt; &quot;John&quot;, [&quot;favourite&quot;, &quot;food&quot;] =&gt; &quot;taco&quot;)
  );
</pre>
<p>is roughly the equivalent of checking that</p>

<pre>  $obj-&gt;name eq &quot;John&quot;
  $obj-&gt;favourite(&quot;food&quot;) eq &quot;taco&quot;
</pre>
<p>The methods will be called in the order you supply them and will be called in scalar context. If you need to test methods called in list context then you should use listmethods().</p>
<p><b>NOTE</b> Just as in a normal test script, you need to be careful if the methods you call have side effects like changing the object or other objects in the structure. Although the order of the methods is fixed, the order of some other tests is not so if $expected is</p>

<pre>  {
    manager =&gt; methods(@manager_methods),
    coder =&gt; methods(@coder_methods)
  }
</pre>
<p>there is no way to know which if manager and coder will be tested first. If the methods you are testing depend on and alter global variables or if manager and coder are the same object then you may run into problems.</p>
<p><i>listmethods</i></p>

<pre>  cmp_deeply( $got, listmethods(%hash) );
</pre>
<p>%hash is a hash of pairs mapping method names to expected return values.</p>
<p>This is almost identical to <b>methods()</b> except the methods are called in list context instead of scalar context. This means that the expected return values supplied must be in array references.</p>

<pre>  cmp_deeply(
    $obj,
    listmethods(
      name =&gt; [ &quot;John&quot; ],
      [&quot;favourites&quot;, &quot;food&quot;] =&gt; [&quot;Mapo tofu&quot;, &quot;Gongbao chicken&quot;]
    )
  );
</pre>
<p>is the equivalent of checking that</p>

<pre>  cmp_deeply([$obj-&gt;name], [&quot;John&quot;]);
  cmp_deeply([$obj-&gt;favourites(&quot;food&quot;)], [&quot;Mapo tofu&quot;, &quot;Gongbao chicken&quot;]);
</pre>
<p>The methods will be called in the order you supply them.</p>
<p><b>NOTE</b> The same caveats apply as for <b>methods()</b>.</p>
<p><i>shallow</i></p>

<pre>  cmp_deeply( $got, shallow($thing) );
</pre>
<p>$thing is a ref.</p>
<p>This prevents Test::Deep from looking inside $thing. It allows you to check that $got_v and $thing are references to the same variable. So</p>

<pre>  my @a = @b = (1, 2, 3);
  cmp_deeply(\@a, \@b);
</pre>
<p>will pass because @a and @b have the same elements however</p>

<pre>  cmp_deeply(\@a, shallow(\@b))
</pre>
<p>will fail because although &quot;\@a&quot; and &quot;\@b&quot; both contain &quot;1, 2, 3&quot; they are references to different arrays.</p>
<p><i>noclass</i></p>

<pre>  cmp_deeply( $got, noclass($thing) );
</pre>
<p>$thing is a structure to be compared against.</p>
<p>This makes Test::Deep ignore the class of objects, so it just looks at the data they contain. Class checking will be turned off until Test::Deep is finished comparing $got_v against $thing. Once Test::Deep comes out of $thing it will go back to its previous setting for checking class.</p>
<p>This can be useful when you want to check that objects have been constructed correctly but you don't want to write lots of &quot;bless&quot;es. If @people is an array of Person objects then</p>

<pre>  cmp_deeply(\@people, [
    bless {name =&gt; 'John', phone =&gt; '555-5555'}, &quot;Person&quot;,
    bless {name =&gt; 'Anne', phone =&gt; '444-4444'}, &quot;Person&quot;,
  ]);
</pre>
<p>can be replaced with</p>

<pre>  cmp_deeply(\@people, noclass([
    {name =&gt; 'John', phone =&gt; '555-5555'},
    {name =&gt; 'Anne', phone =&gt; '444-4444'}
  ]));
</pre>
<p>However, this is testing so you should also check that the objects are blessed correctly. You could use a map to bless all those hashes or you could do a second test like</p>

<pre>  cmp_deeply(\@people, array_each(isa(&quot;Person&quot;));
</pre>
<p><i>useclass</i></p>

<pre>  cmp_deeply( $got, useclass($thing) );
</pre>
<p>This turns back on the class comparison while inside a noclass().</p>

<pre>  cmp_deeply(
    $got,
    noclass(
      [
        useclass( $object )
      ]
    )
  )
</pre>
<p>In this example the class of the array reference in $got is ignored but the class of $object is checked, as is the class of everything inside $object.</p>
<p><i>re</i></p>

<pre>  cmp_deeply( $got, re($regexp, $capture_data, $flags) );
</pre>
<p>$regexp is either a regular expression reference produced with &quot;qr/.../&quot; or a string which will be used to construct a regular expression.</p>
<p>$capture_data is optional and is used to check the strings captured by an regex. This should can be an array ref or a Test::Deep comparator that works on array refs.</p>
<p>$flags is an optional string which controls whether the regex runs as a global match. If $flags is &quot;g&quot; then the regex will run as &quot;m/$regexp/g&quot;.</p>
<p>Without $capture_data, this simply compares $got_v with the regular expression provided. So</p>

<pre>  cmp_deeply($got, [ re(&quot;ferg&quot;) ])
</pre>
<p>is the equivalent of</p>

<pre>  $got-&gt;[0] =~ /ferg/
</pre>
<p>With $capture_data,</p>

<pre>  cmp_deeply($got, [re($regex, $capture_data)])
</pre>
<p>is the equivalent of</p>

<pre>  my @data = $got-&gt;[0] =~ /$regex/;
  cmp_deeply(\@data, $capture_data);
</pre>
<p>So you can do something simple like</p>

<pre>  cmp_deeply($got, re(qr/(\d\d)(\w\w)/, [25, &quot;ab&quot; ]))
</pre>
<p>to check that &quot;(\d\d)&quot; was 25 and &quot;(\w\w)&quot; was &quot;ab&quot; but you can also use Test::Deep objects to do more complex testing of the captured values</p>

<pre>  cmp_deeply(
    &quot;cat=2,dog=67,sheep=3,goat=2,dog=5&quot;,
    re(
      qr/(\D+)=\d+,?/,
      set(qw( cat sheep dog )),
      &quot;g&quot;
    ),
  );
</pre>
<p>here, the regex will match the string and will capture the animal names and check that they match the specified set, in this case it will fail, complaining that &quot;goat&quot; is not in the set.</p>
<p><i>all</i></p>

<pre>  cmp_deeply( $got, all(@expecteds) );
</pre>
<p>@expecteds is an array of expected structures.</p>
<p>This allows you to compare data against multiple expected results and make sure each of them matches.</p>

<pre>  cmp_deeply($got, all(isa(&quot;Person&quot;), methods(name =&gt; 'John')))
</pre>
<p>is equivalent to</p>

<pre>  $got-&gt;isa(&quot;Person&quot;)
  $got-&gt;name eq 'John'
</pre>
<p>If either test fails then the whole thing is considered a fail. This is a short-circuit test, the testing is stopped after the first failure, although in the future it may complete all tests so that diagnostics can be output for all failures. When reporting failure, the parts are counted from 1.</p>
<p>Thanks to the magic of overloading, you can write</p>

<pre>  any( re(&quot;^wi&quot;), all(isa(&quot;Person&quot;), methods(name =&gt; 'John')) )
</pre>
<p>as</p>

<pre>   re(&quot;^wi&quot;) | isa(&quot;Person&quot;) &amp; methods(name =&gt; 'John')
</pre>
<p>Note <b>single</b> &quot;|&quot; not double, as &quot;||&quot; cannot be overloaded. This will only work when there is a special comparison involved. If you write</p>

<pre>  &quot;john&quot; | &quot;anne&quot; | &quot;robert&quot;
</pre>
<p>Perl will turn this into</p>

<pre>  &quot;{onort&quot;
</pre>
<p>which is presumably not what you wanted. This is because perl ors them together as strings before Test::Deep gets a chance to do any overload tricks.</p>
<p><i>any</i></p>

<pre>  cmp_deeply( $got, any(@expecteds) );
</pre>
<p>@expecteds is an array of expected structures.</p>
<p>This can be used to compare data against multiple expected results and make sure that at least one of them matches. This is a short-circuit test so if a test passes then none of the tests after that will be attempted.</p>
<p>You can also use overloading with &quot;|&quot; similarly to <b>all()</b>.</p>
<p><i>Isa</i></p>

<pre>  cmp_deeply( $got, Isa($class) );
</pre>
<p><i>isa</i></p>

<pre>  cmp_deeply( $got, isa($class) );
</pre>
<p>$class is a class name.</p>
<p>This uses UNIVERSAL::isa() to check that $got_v is blessed into the class $class.</p>
<p><b>NOTE:</b> Isa() does exactly as documented here, but isa() is slightly different. If isa() is called with 1 argument it falls through to Isa(). If isa() called with 2 arguments, it falls through to &quot;UNIVERSAL::isa&quot;. This is to prevent breakage when you import isa() into a package that is used as a class. Without this, anyone calling &quot;Class-&gt;isa($other_class)&quot; would get the wrong answer. This is a hack to patch over the fact that &quot;isa&quot; is exported by default.</p>
<p><i>obj_isa</i></p>

<pre>  cmp_deeply( $got, obj_isa($class) );
</pre>
<p>This test accepts only objects that are instances of $class or a subclass. Unlike the &quot;Isa&quot; test, this test will never accept class names.</p>
<p><i>array_each</i></p>

<pre>  cmp_deeply( \@got, array_each($thing) );
</pre>
<p>$thing is a structure to be compared against.</p>
<p>&lt;$got_v&gt; must be an array reference. Each element of it will be compared to $thing. This is useful when you have an array of similar things, for example objects of a known type and you don't want to have to repeat the same test for each one.</p>

<pre>  my $common_tests = all(
     isa(&quot;MyFile&quot;),
     methods(
       handle =&gt; isa(&quot;IO::Handle&quot;)
       filename =&gt; re(&quot;^/home/ted/tmp&quot;),
    )
  );
  cmp_deeply($got, array_each($common_tests));
</pre>
<p>is similar to</p>

<pre>  foreach my $got_v (@$got) {
    cmp_deeply($got_v, $common_tests)
  }
</pre>
<p>Except it will not explode if $got is not an array reference. It will check that each of the objects in @$got is a MyFile and that each one gives the correct results for its methods.</p>
<p>You could go further, if for example there were 3 files and you knew the size of each one you could do this</p>

<pre>  cmp_deeply(
    $got,
    all(
      array_each($common_tests),
      [
        methods(size =&gt; 1000),
        methods(size =&gt; 200),
        methods(size =&gt; 20)
      ]
    )
  )
  cmp_deeply($got, array_each($structure));
</pre>
<p><i>hash_each</i></p>

<pre>  cmp_deeply( \%got, hash_each($thing) );
</pre>
<p>This test behaves like &quot;array_each&quot; (see above) but tests that each hash value passes its tests.</p>
<p><i>str</i></p>

<pre>  cmp_deeply( $got, str($string) );
</pre>
<p>$string is a string.</p>
<p>This will stringify $got_v and compare it to $string using &quot;eq&quot;, even if $got_v is a ref. It is useful for checking the stringified value of an overloaded reference.</p>
<p><i>num</i></p>

<pre>  cmp_deeply( $got, num($number, $tolerance) );
</pre>
<p>$number is a number.</p>
<p>$tolerance is an optional number.</p>
<p>This will add 0 to $got_v and check if it's numerically equal to $number, even if $got_v is a ref. It is useful for checking the numerical value of an overloaded reference. If $tolerance is supplied then this will check that $got_v and $exp_v are less than $tolerance apart. This is useful when comparing floating point numbers as rounding errors can make it hard or impossible for $got_v to be exactly equal to $exp_v. When $tolerance is supplied, the test passes if &quot;abs($got_v - $exp_v) &lt;= $tolerance&quot;.</p>
<p><b>Note</b> in Perl, &quot;&quot;12blah&quot; == 12&quot; because Perl will be smart and convert &quot;12blah&quot; into 12. You may not want this. There was a strict mode but that is now gone. A &quot;looks like a number&quot; test will replace it soon. Until then you can usually just use the <b>string()</b> comparison to be more strict. This will work fine for almost all situations, however it will not work when &lt;$got_v&gt; is an overloaded value who's string and numerical values differ.</p>
<p><i>bool, true, false</i></p>

<pre>  cmp_deeply( $got, bool($value) );
  cmp_deeply( $got, true );
  cmp_deeply( $got, false );
</pre>
<p>$value is anything you like but it's probably best to use 0 or 1</p>
<p>This will check that $got_v and $value have the same truth value, that is they will give the same result when used in boolean context, like in an if() statement.</p>
<p><b>Note:</b> &quot;true&quot; and &quot;false&quot; are only imported by special request.</p>
<p><i>code</i></p>

<pre>  cmp_deeply( $got, code(\&amp;subref) );
</pre>
<p>&quot;\&amp;subref&quot; is a reference to a subroutine which will be passed a single argument, it then should return a true or false and possibly a string</p>
<p>This will pass $got_v to the subroutine which returns true or false to indicate a pass or fail. Fails can be accompanied by a diagnostic string which gives an explanation of why it's a fail.</p>

<pre>  sub check_name
  {
    my $name = shift;
    if ($boss-&gt;likes($name))
    {
      return 1;
    }
    else
    {
      return (0, &quot;the boss doesn't like your name&quot;);
    }
  }
  cmp_deeply(&quot;Brian&quot;, code(\&amp;check_name));
</pre> <h3>SET COMPARISONS</h3>
<p>Set comparisons give special semantics to array comparisons:</p>
<ul> <li>The order of items in a set is irrelevant</li> <li>The presence of duplicate items in a set is ignored.</li>
</ul>
<p>As such, in any set comparison, the following arrays are equal:</p>

<pre>  [ 1, 2 ]
  [ 1, 1, 2 ]
  [ 1, 2, 1 ]
  [ 2, 1, 1 ]
  [ 1, 1, 2 ]
</pre>
<p>All are interpreted by &quot;set&quot; semantics as if the set was only specified as:</p>

<pre>  [ 1, 2 ]
</pre>
<p>All &quot;set&quot; functions return an object which can have additional items added to it:</p>

<pre>  my $set = set( 1, 2 );
  $set-&gt;add(1, 3, 1 );  # Set is now ( 1, 2, 3 )
</pre>
<p>Special care must be taken when using special comparisons within sets. See &quot;SPECIAL CARE WITH SPECIAL COMPARISONS IN SETS AND BAGS&quot; for details.</p>
<p><i>set</i></p>

<pre>  cmp_deeply( \@got, set(@elements) );
</pre>
<p>This does a set comparison, that is, it compares two arrays but ignores the order of the elements and it ignores duplicate elements, but ensures that all items in @elements will be in $got and all items in $got will be in @elements.</p>
<p>So the following tests will be passes, and will be equivalent:</p>

<pre>  cmp_deeply([1, 2, 2, 3], set(3, 2, 1, 1));
  cmp_deeply([1, 2, 3],    set(3, 2, 1));
</pre>
<p><i>supersetof</i></p>

<pre>  cmp_deeply( \@got, supersetof(@elements) );
</pre>
<p>This function works much like &quot;set&quot;, and performs a set comparison of $got_v with the elements of @elements.</p>
<p>&quot;supersetof&quot; is however slightly relaxed, such that $got may contain things not in @elements, but must at least contain all @elements.</p>
<p>These two statements are equivalent, and will be passes:</p>

<pre>  cmp_deeply([1,2,3,3,4,5], supersetof(2,2,3));
  cmp_deeply([1,2,3,4,5],   supersetof(2,3));
</pre>
<p>But these will be failures:</p>

<pre>  cmp_deeply([1,2,3,4,5],   supersetof(2,3,6)); # 6 not in superset
  cmp_deeply([1],           supersetof(1,2));   # 2 not in superset
</pre>
<p><i>subsetof</i></p>

<pre>  cmp_deeply( \@got, subsetof(@elements) );
</pre>
<p>This function works much like &quot;set&quot;, and performs a set comparison of $got_v with the elements of @elements.</p>
<p>This is the inverse of &quot;supersetof&quot;, which expects all unique elements found in $got_v must be in @elements.</p>

<pre>  cmp_deeply([1,2,4,5], subsetof(2,3,3)    ) # Fail: 1,4 &amp; 5 extra
  cmp_deeply([2,3,3],   subsetof(1,2,4,5)  ) # Fail: 3 extra
  cmp_deeply([2,3,3],   subsetof(1,2,4,5,3)) # Pass
</pre>
<p><i>none</i></p>

<pre>  cmp_deeply( $got, none(@elements) );
</pre>
<p>@elements is an array of elements, wherein no elements in @elements may be equal to $got_v.</p>
<p><i>noneof</i></p>

<pre>  cmp_deeply( \@got, noneof(@elements) );
</pre>
<p>@elements is an array of elements, wherein no elements in @elements may be found in $got_v.</p>
<p>For example:</p>

<pre>  # Got has no 1, no 2, and no 3
  cmp_deeply( [1], noneof( 1, 2, 3 ) ); # fail
  cmp_deeply( [5], noneof( 1, 2, 3 ) ); # pass
</pre> <h3>BAG COMPARISONS</h3>
<p>Bag comparisons give special semantics to array comparisons, that are similar to set comparisons, but slightly different.</p>
<ul> <li>The order of items in a bag is irrelevant</li> <li>The presence of duplicate items in a bag is <b>PRESERVED</b></li>
</ul>
<p>As such, in any bag comparison, the following arrays are equal:</p>

<pre>  [ 1, 1, 2 ]
  [ 1, 2, 1 ]
  [ 2, 1, 1 ]
  [ 1, 1, 2 ]
</pre>
<p>However, they are <b>NOT</b> equal to any of the following:</p>

<pre>  [ 1, 2 ]
  [ 1, 2, 2 ]
  [ 1, 1, 1, 2 ]
</pre>
<p>All &quot;bag&quot; functions return an object which can have additional items added to it:</p>

<pre>  my $bag = bag( 1, 2 );
  $bag-&gt;add(1, 3, 1 );  # Bag is now ( 1, 1, 1, 2, 3 )
</pre>
<p>Special care must be taken when using special comparisons within bags. See &quot;SPECIAL CARE WITH SPECIAL COMPARISONS IN SETS AND BAGS&quot; for details.</p>
<p><i>bag</i></p>

<pre>  cmp_deeply( \@got, bag(@elements) );
</pre>
<p>This does an order-insensitive bag comparison between $got and @elements, ensuring that:</p>
<dl> 
<dt>each item in @elements is found in $got</dt> 
 
<dt>the number of times a $expected_v is found in @elements is reflected in $got</dt> 
 
<dt>no items are found in $got other than those in @elements.</dt> 

</dl>
<p>As such, the following are passes, and are equivalent to each other:</p>

<pre>  cmp_deeply([1, 2, 2], bag(2, 2, 1))
  cmp_deeply([2, 1, 2], bag(2, 2, 1))
  cmp_deeply([2, 2, 1], bag(2, 2, 1))
</pre>
<p>But the following are failures:</p>

<pre>  cmp_deeply([1, 2, 2],     bag(2, 2, 1, 1)) # Not enough 1's in Got
  cmp_deeply([1, 2, 2, 1],  bag(2, 2, 1)   ) # Too many   1's in Got
</pre>
<p><i>superbagof</i></p>

<pre>  cmp_deeply( \@got, superbagof( @elements ) );
</pre>
<p>This function works much like &quot;bag&quot;, and performs a bag comparison of $got_v with the elements of @elements.</p>
<p>&quot;superbagof&quot; is however slightly relaxed, such that $got may contain things not in @elements, but must at least contain all @elements.</p>
<p>So:</p>

<pre>  # pass
  cmp_deeply( [1, 1, 2], superbagof( 1 )      );
  # fail: not enough 1's in superbag
  cmp_deeply( [1, 1, 2], superbagof( 1, 1, 1 ));
</pre>
<p><i>subbagof</i></p>

<pre>  cmp_deeply( \@got, subbagof(@elements) );
</pre>
<p>This function works much like &quot;bag&quot;, and performs a bag comparison of $got_v with the elements of @elements.</p>
<p>This is the inverse of &quot;superbagof&quot;, and expects all elements in $got to be in @elements, while allowing items to exist in @elements that are not in $got</p>

<pre>  # pass
  cmp_deeply( [1],        subbagof( 1, 1, 2 ) );
  # fail: too many 1's in subbag
  cmp_deeply( [1, 1, 1],  subbagof( 1, 1, 2 ) );
</pre> <h3>HASH COMPARISONS</h3>
<p>Typically, if you're doing simple hash comparisons,</p>

<pre>  cmp_deeply( \%got, \%expected )
</pre>
<p>is sufficient. &quot;cmp_deeply&quot; will ensure %got and %hash have identical keys, and each key from either has the same corresponding value.</p>
<p><i>superhashof</i></p>

<pre>  cmp_deeply( \%got, superhashof(\%hash) );
</pre>
<p>This will check that the hash %$got is a &quot;super-hash&quot; of %hash. That is that all the key and value pairs in %hash appear in %$got but %$got can have extra ones also.</p>
<p>For example</p>

<pre>  cmp_deeply({a =&gt; 1, b =&gt; 2}, superhashof({a =&gt; 1}))
</pre>
<p>will pass but</p>

<pre>  cmp_deeply({a =&gt; 1, b =&gt; 2}, superhashof({a =&gt; 1, c =&gt; 3}))
</pre>
<p>will fail.</p>
<p><i>subhashof</i></p>

<pre>  cmp_deeply( \%got, subhashof(\%hash) );
</pre>
<p>This will check that the hash %$got is a &quot;sub-hash&quot; of %hash. That is that all the key and value pairs in %$got also appear in %hash.</p>
<p>For example</p>

<pre>  cmp_deeply({a =&gt; 1}, subhashof({a =&gt; 1, b =&gt; 2}))
</pre>
<p>will pass but</p>

<pre>  cmp_deeply({a =&gt; 1, c =&gt; 3}, subhashof({a =&gt; 1, b =&gt; 2}))
</pre>
<p>will fail.</p> <h2>DIAGNOSTIC FUNCTIONS</h2>
<p><i>deep_diag</i></p>

<pre>  my $reason = deep_diag($stack);
</pre>
<p>$stack is a value returned by cmp_details. Do not call this function if cmp_details returned a true value for $ok.</p>
<p>deep_diag() returns a human readable string describing how the comparison failed.</p> <h2>ANOTHER EXAMPLE</h2>
<p>You've written a module to handle people and their film interests. Say you have a function that returns an array of people from a query, each person is a hash with 2 keys: Name and Age and the array is sorted by Name. You can do</p>

<pre>  cmp_deeply(
    $result,
    [
      {Name =&gt; 'Anne', Age =&gt; 26},
      {Name =&gt; &quot;Bill&quot;, Age =&gt; 47}
      {Name =&gt; 'John', Age =&gt; 25},
    ]
  );
</pre>
<p>Soon after, your query function changes and all the results now have an ID field. Now your test is failing again because you left out ID from each of the hashes. The problem is that the IDs are generated by the database and you have no way of knowing what each person's ID is. With Test::Deep you can change your query to</p>

<pre>  cmp_deeply(
    $result,
    [
      {Name =&gt; 'John', Age =&gt; 25, ID =&gt; ignore()},
      {Name =&gt; 'Anne', Age =&gt; 26, ID =&gt; ignore()},
      {Name =&gt; &quot;Bill&quot;, Age =&gt; 47, ID =&gt; ignore()}
    ]
  );
</pre>
<p>But your test still fails. Now, because you're using a database, you no longer know what order the people will appear in. You could add a sort into the database query but that could slow down your application. Instead you can get Test::Deep to ignore the order of the array by doing a bag comparison instead.</p>

<pre>  cmp_deeply(
    $result,
    bag(
      {Name =&gt; 'John', Age =&gt; 25, ID =&gt; ignore()},
      {Name =&gt; 'Anne', Age =&gt; 26, ID =&gt; ignore()},
      {Name =&gt; &quot;Bill&quot;, Age =&gt; 47, ID =&gt; ignore()}
    )
  );
</pre>
<p>Finally person gets even more complicated and includes a new field called Movies, this is a list of movies that the person has seen recently, again these movies could also come back in any order so we need a bag inside our other bag comparison, giving us something like</p>

<pre>  cmp_deeply(
  $result,
    bag(
      {Name =&gt; 'John', Age =&gt; 25, ID =&gt; ignore(), Movies =&gt; bag(...)},
      {Name =&gt; 'Anne', Age =&gt; 26, ID =&gt; ignore(), Movies =&gt; bag(...)},
      {Name =&gt; &quot;Bill&quot;, Age =&gt; 47, ID =&gt; ignore(), Movies =&gt; bag(...)}
    )
  );
</pre> <h2>USING TEST::DEEP WITH TEST::BUILDER</h2>
<p>Combining &quot;cmp_details&quot; and &quot;deep_diag&quot; makes it possible to use Test::Deep in your own test classes.</p>
<p>In a Test::Builder subclass, create a test method in the following form:</p>

<pre>  sub behaves_ok {
    my $self = shift;
    my $expected = shift;
    my $test_name = shift;
    my $got = do_the_important_work_here();
    my ($ok, $stack) = cmp_details($got, $expected);
    unless ($Test-&gt;ok($ok, $test_name)) {
      my $diag = deep_diag($stack);
      $Test-&gt;diag($diag);
    }
  }
</pre>
<p>As the subclass defines a test class, not tests themselves, make sure it uses Test::Deep::NoTest, not &quot;Test::Deep&quot; itself.</p> <h2>LIMITATIONS</h2>
<p>Currently any CODE, GLOB or IO refs will be compared using <b>shallow()</b>, which means only their memory addresses are compared.</p> <h2>BUGS</h2>
<p>There is a bug in set and bag compare to do with competing SCs. It only occurs when you put certain special comparisons inside bag or set comparisons you don't need to worry about it. The full details are in the bag() docs. It will be fixed in an upcoming version.</p> <h2>CAVEATS</h2> <h3>SPECIAL CARE WITH SPECIAL COMPARISONS IN SETS AND BAGS</h3>
<p>If you use certain special comparisons within a bag or set comparison there is a danger that a test will fail when it should have passed. It can only happen if two or more special comparisons in the bag are competing to match elements. Consider this comparison</p>

<pre>  cmp_deeply(['furry', 'furball'], bag(re(&quot;^fur&quot;), re(&quot;furb&quot;)))
</pre>
<p>There are two things that could happen, hopefully re(&quot;^fur&quot;) is paired with &quot;furry&quot; and re(&quot;^furb&quot;) is paired with &quot;furb&quot; and everything is fine but it could happen that re(&quot;^fur&quot;) is paired with &quot;furball&quot; and then re(&quot;^furb&quot;) cannot find a match and so the test fails. Examples of other competing comparisons are &quot;bag(1, 2, 2)&quot; vs &quot;set(1, 2)&quot; and &quot;methods(m1 =&gt; &quot;v1&quot;, m2 =&gt; &quot;v2&quot;)&quot; vs &quot;methods(m1 =&gt; &quot;v1&quot;)&quot;</p>
<p>This problem is could be solved by using a slower and more complicated algorithm for set and bag matching. Something for the future...</p> <h2>WHAT ARE SPECIAL COMPARISONS?</h2>
<p>A special comparison (SC) is simply an object that inherits from Test::Deep::Cmp. Whenever $expected_v is an SC then instead of checking &quot;$got_v eq $expected_v&quot;, we pass control over to the SC and let it do its thing.</p>
<p>Test::Deep exports lots of SC constructors, to make it easy for you to use them in your test scripts. For example is re(&quot;hello&quot;) is just a handy way of creating a Test::Deep::Regexp object that will match any string containing &quot;hello&quot;. So</p>

<pre>  cmp_deeply([ 'a', 'b', 'hello world'], ['a', 'b', re(&quot;^hello&quot;)]);
</pre>
<p>will check 'a' eq 'a', 'b' eq 'b' but when it comes to comparing 'hello world' and re(&quot;^hello&quot;) it will see that $expected_v is an SC and so will pass control to the Test::Deep::Regexp class by do something like &quot;$expected_v-&gt;descend($got_v)&quot;. The descend() method should just return true or false.</p>
<p>This gives you enough to write your own SCs but I haven't documented how diagnostics works because it's about to get an overhaul (theoretically).</p> <h2>EXPORTS</h2>
<p>By default, Test::Deep will export everything in its &quot;v0&quot; tag, as if you had written:</p>

<pre>  use Test::Deep ':v0';
</pre>
<p>Those things are:</p>

<pre>  all any array array_each arrayelementsonly arraylength arraylengthonly bag
  blessed bool cmp_bag cmp_deeply cmp_methods cmp_set code eq_deeply hash
  hash_each hashkeys hashkeysonly ignore Isa isa listmethods methods noclass
  none noneof num obj_isa re reftype regexpmatches regexponly regexpref
  regexprefonly scalarrefonly scalref set shallow str subbagof subhashof
  subsetof superbagof superhashof supersetof useclass
</pre>
<p>A slightly better set of exports is the &quot;v1&quot; set. It's all the same things, with the exception of &quot;Isa&quot; and &quot;blessed&quot;. If you want to import &quot;everything&quot;, you probably want to &quot;use Test::Deep ':V1';&quot;.</p>
<p>There's another magic export group: &quot;:preload&quot;. If that is specified, all of the Test::Deep plugins will be loaded immediately instead of lazily.</p> <h2>SEE ALSO</h2>
<p>Test::More</p> <h2>THANKS</h2>
<p>Thanks to Michael G Schwern for Test::More's is_deeply function which inspired this library.</p> <h2>AUTHORS</h2>
<ul> <li>Fergal Daly</li> <li>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Alexander Karelas &lt;karjala@karjala.org&gt;</li> <li>Belden Lyman &lt;blyman@shutterstock.com&gt;</li> <li>Daniel Böhmer &lt;dboehmer@cpan.org&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Denis Ibaev &lt;dionys@gmail.com&gt;</li> <li>Ed Adjei &lt;edmund@cpan.org&gt;</li> <li>Fabrice Gabolde &lt;fabrice.gabolde@gmail.com&gt;</li> <li>Felipe Gasper &lt;felipe@felipegasper.com&gt;</li> <li>Fergal Daly &lt;fergal@esatclear.ie&gt;</li> <li>George Hartzell &lt;hartzell@alerce.com&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Ivan Bessarabov &lt;ivan@bessarabov.ru&gt;</li> <li>José Joaquín Atria &lt;jjatria@cpan.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Kent Fredric &lt;kentfredric@gmail.com&gt;</li> <li>Lance Wicks &lt;lancew@cpan.org&gt;</li> <li>Matthew Horsfall &lt;wolfsage@gmail.com&gt;</li> <li>Michael Hamlin &lt;myrrhlin@gmail.com&gt;</li> <li>Mohammad S Anwar &lt;mohammad.anwar@yahoo.com&gt;</li> <li>Peter Haworth &lt;peter.haworth@headforwards.com&gt;</li> <li>Peter Newman &lt;peternewman@users.noreply.github.com&gt;</li> <li>Philip J. Ludlam &lt;p.ludlam@cv-library.co.uk&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Zoffix Znet &lt;cpan@zoffix.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Fergal Daly.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
