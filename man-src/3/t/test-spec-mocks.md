---
title: "Test::Spec::Mocks(3)"
name: "test-spec-mocks"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-spec-mocks/"
description: "Test::Spec::Mocks – Object Simulation Plugin for Test::Spec"
---

<p>Test::Spec::Mocks – Object Simulation Plugin for Test::Spec</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::Spec;
  use base qw(Test::Spec);
  use My::RSS::Tool;    # this is what we're testing
  use LWP::UserAgent;
  describe "RSS tool" =&gt; sub {
    it "should fetch and parse an RSS feed" =&gt; sub {
      my $xml = load_rss_fixture();
      LWP::Simple-&gt;expects('get')-&gt;returns($xml);
      # calls LWP::Simple::get, but returns our $xml instead
      my @stories = My::RSS::Tool-&gt;run;
      is_deeply(\@stories, load_stories_fixture());
    };
  };</code></pre><h2>DESCRIPTION</h2>
<p>Test::Spec::Mocks is a plugin for Test::Spec that provides mocking and stubbing of objects, individual methods and plain subroutines on both object instances and classes. This module is inspired by and heavily borrows from Mocha, a library for the Ruby programming language. Mocha itself is inspired by JMock.</p>
<p>Mock objects provide a way to simulate the behavior of real objects, while providing consistent, repeatable results. This is very useful when you need to test a function whose results are dependent upon an external factor that is normally uncontrollable (like the time of day). Mocks also allow you to test your code in isolation, a tenet of unit testing.</p>
<p>There are many other reasons why mock objects might come in handy. See the Mock objects &lt;http://en.wikipedia.org/wiki/Mock_object&gt; article at Wikipedia for lots more examples and more in-depth coverage of the philosophy behind object mocking.</p> <h3>Ecosystem</h3>
<p>Test::Spec::Mocks is currently only usable from within tests built with the Test::Spec BDD framework.</p> <h3>Terminology</h3>
<p>Familiarize yourself with these terms:</p>
<ul> <li>Stub object <p>A stub object is an object created specifically to return canned responses for a specific set of methods. These are created with the stub function.</p> </li> <li>Mock object <p>Mock objects are similar to stub objects, but are programmed with both prepared responses and expectations for how they will be called. If the expectations are not met, they raise an exception to indicate that the test failed. Mock objects are created with the mock function.</p> </li> <li>Stubbed method <p>Stubbed methods temporarily replace existing methods on a class or object instance. This is useful when you only want to override a subset of an object or class's behavior. For example, you might want to override the &quot;do&quot; method of a DBI handle so it doesn't make changes to your database, but still need the handle to respond as usual to the &quot;quote&quot; method. You'll stub methods using the stubs method.</p> </li> <li>Mocked method <p>If you've been reading up to this point, this will be no surprise. Mocked methods are just like stubbed methods, but they come with expectations that will raise an exception if not met. For example, you can mock a &quot;save&quot; method on an object to ensure it is called by the code you are testing, while preventing the data from actually being committed to disk in your test. Use the expects method to create mock methods.</p> </li> <li>&quot;stub&quot;, &quot;mock&quot; <p>Depending on context, these can refer to stubbed objects and methods, or mocked objects and methods, respectively.</p> </li>
</ul> <h3>Using stub objects (anonymous stubs)</h3>
<p>Sometimes the code you're testing requires that you pass it an object that conforms to a specific interface. For example, you are testing a console prompting library, but you don't want to require a real person to stand by, waiting to type answers into the console. The library requires an object that returns a string when the &quot;read_line&quot; method is called.</p>
<p>You could create a class specifically for returning test console input. But why do that? You can create a stub object in one line:</p>

<pre>  describe &quot;An Asker&quot; =&gt; sub {
    my $asker = Asker-&gt;new;
    it &quot;returns true when a yes_or_no question is answered 'yes'&quot; =&gt; sub {
      my $console_stub = stub(read_line =&gt; &quot;yes&quot;);
      # $console_stub-&gt;read_line returns &quot;yes&quot;
      ok( $asker-&gt;yes_or_no($console_stub, &quot;Am I awesome?&quot;) );
    };
    it &quot;returns false when a yes_or_no question is answered 'no'&quot; =&gt; sub {
      my $console_stub = stub(read_line =&gt; &quot;no&quot;);
      ok( ! $asker-&gt;yes_or_no($console_stub, &quot;Am I second best?&quot;) );
    };
  };
</pre>
<p>Stubs can also take subroutine references. This is useful when the behavior you need to mimic is a little more complex.</p>

<pre>  it &quot;keeps asking until it gets an answer&quot; =&gt; sub {
    my @answers = (undef, &quot;yes&quot;);
    my $console_stub = stub(read_line =&gt; sub { shift @answers });
    # when console_stub is called the first time, it returns undef
    # the second time returns &quot;yes&quot;
    ok( $asker-&gt;yes_or_no($console_stub, &quot;Do I smell nice?&quot;) );
  };
</pre> <h3>Using mock objects</h3>
<p>If you want to take your tests one step further, you can use mock objects instead of stub objects. Mocks ensure the methods you expect to be called actually are called. If they aren't, the mock will raise an exception which causes your test to fail.</p>
<p>In this example, we are testing that &quot;read_line&quot; is called once and only once (the default for mocks).</p>

<pre>  it &quot;returns true when a yes_or_no question is answered 'yes'&quot; =&gt; sub {
    my $console_mock = mock();
    $console_mock-&gt;expects('read_line')
                 -&gt;returns(&quot;yes&quot;);
    # $console_mock-&gt;read_line returns &quot;yes&quot;
    ok( $asker-&gt;yes_or_no($console_mock, &quot;Am I awesome?&quot;) );
  };
</pre>
<p>If Asker's &quot;yes_or_no&quot; method doesn't call &quot;read_line&quot; on our mock exactly one time, the test would fail with a message like:</p>

<pre>  expected read_line to be called exactly 1 time, but it was called 0 times
</pre>
<p>You can specify how many times your mock should be called with &quot;exactly&quot;:</p>

<pre>  it &quot;keeps asking until it gets an answer&quot; =&gt; sub {
    my @answers = (undef, &quot;yes&quot;);
    my $console_mock = mock();
    $console_mock-&gt;expects('read_line')
                 -&gt;returns(sub { shift @answers })
                 -&gt;exactly(2);
    # when console_mock is called the first time, it returns undef
    # the second time returns &quot;yes&quot;
    ok( $asker-&gt;yes_or_no($console_mock, &quot;Do I smell nice?&quot;) );
  };
</pre>
<p>If you want something more flexible than &quot;exactly&quot;, you can choose from &quot;at_least&quot;, &quot;at_most&quot;, &quot;any_number&quot; and others. See &quot;EXPECTATION ADJUSTMENT METHODS&quot;.</p> <h3>Stubbing methods</h3>
<p>Sometimes you want to override just a small subset of an object's behavior.</p>

<pre>  describe &quot;The old audit system&quot; =&gt; sub {
    my $dbh;
    before sub { $dbh = SomeExternalClass-&gt;get_dbh };
    it &quot;executes the expected sql&quot; =&gt; sub {
      my $sql;
      $dbh-&gt;stubs(do =&gt; sub { $sql = shift; return 1 });
      # $dbh-&gt;do(&quot;foo&quot;) now sets $sql to &quot;foo&quot;
      # $dbh-&gt;quote still does what it normally would
      audit_event($dbh, &quot;server crash, oh noes!!&quot;);
      like( $sql, qr/insert into audit_event.*'server crash, oh noes!!!'/ );
    };
  };
</pre>
<p>You can also stub class methods:</p>

<pre>  # 1977-05-26T14:11:55
  my $event_datetime = DateTime-&gt;new(from_epoch =&gt; 0xdeafcab);
  it &quot;should tag each audit event with the current time&quot; =&gt; sub {
    DateTime-&gt;stubs('now' =&gt; sub { $event_datetime });
    is( audit_timestamp(), '19770526.141155' );
  };
</pre> <h3>Mocking methods</h3>
<p>Mocked methods are to stubbed methods as mock objects are to stub objects.</p>

<pre>  it &quot;executes the expected sql&quot; =&gt; sub {
    $dbh-&gt;expects('do')-&gt;returns(sub { $sql = shift; return 1 });
    # $dbh-&gt;do(&quot;foo&quot;) now sets $sql to &quot;foo&quot;
    # $dbh-&gt;quote still does what it normally would
    audit_event($dbh, &quot;server crash, oh noes!!&quot;);
    like( $sql, qr/insert into audit_event.*'server crash, oh noes!!!'/ );
    # if audit_event doesn't call $dbh-&gt;do exactly once, KABOOM!
  };
</pre> <h2>CONSTRUCTORS</h2>
<dl> 
<dt><b>stub()</b></dt> 
 
<dt>stub($method_name =&gt; $result, ...)</dt> 
 
<dt>stub($method_name =&gt; sub { $result }, ...)</dt> 
 
<dt>stub({ $method_name =&gt; $result, ... })</dt> 
<dd>Returns a new anonymous stub object. Takes a list of $method_name/$result pairs or a reference to a hash containing the same. Each $method_name listed is stubbed to return the associated value ($result); or if the value is a subroutine reference, it is stubbed in-place (the subroutine becomes the method). <p>Examples:</p>  <pre>  # A blank object with no methods.
  # Gives a true response to ref() and blessed().
  my $blank = stub();
  # Static responses to width() and height():
  my $rect = stub(width =&gt; 5, height =&gt; 5);
  # Dynamic response to area():
  my $radius = 1.0;
  my $circle_stub = stub(area =&gt; sub { PI * $radius * $radius });
    </pre> <p>You can also stub more methods, just like with any other object:</p>  <pre>  my $rect = stub(width =&gt; 5, height =&gt; 5);
  $rect-&gt;stubs(area =&gt; sub { my $self = shift; $self-&gt;width * $self-&gt;height });
    </pre> </dd> 
<dt>$thing-&gt;stubs($method_name)</dt> 
 
<dt>$thing-&gt;stubs($method_name =&gt; $result)</dt> 
 
<dt>$thing-&gt;stubs($method_name =&gt; sub { $result })</dt> 
 
<dt>$thing-&gt;stubs({ $method_name =&gt; $result })</dt> 
<dd>Stubs one or more methods on an existing class or instance, $thing. <p>If passed only one (non-hash) argument, it is interpreted as a method name. The return value of the stubbed method will be &quot;undef&quot;.</p> <p>Otherwise, the arguments are a list of $method_name and $result pairs, either as a flat list or as a hash reference. Each method is installed onto $thing, and returns the specified result. If the result is a subroutine reference, it will be called for every invocation of the method.</p> </dd> 
<dt><b>mock()</b></dt> 
<dd>Returns a new blank, anonymous mock object, suitable for mocking methods with <b>expects()</b>.  <pre>  my $rect = mock();
  $rect-&gt;expects('area')-&gt;returns(100);
    </pre> </dd> 
<dt>$thing-&gt;expects($method)</dt> 
<dd>Installs a mock method named $method onto the class or object $thing and returns an Test::Spec::Mocks::Expectation object, which you can use to set the return value with &quot;returns()&quot; and other expectations. By default, the method is expected to be called at_least_once. <p>If the expectation is not met before the enclosing example completes, the mocked method will raise an exception that looks something like:</p>  <pre>  expected foo to be called exactly 1 time, but it was called 0 times
    </pre> </dd>
</dl> <h2>EXPECTATION ADJUSTMENT METHODS</h2>
<p>These are methods of the Test::Spec::Mocks::Expectation class, which you'll receive by calling &quot;expects()&quot; on a class or object instance.</p>
<dl> 
<dt>returns( $result )</dt> 
 
<dt>returns( @result )</dt> 
 
<dt>returns( \&amp;callback )</dt> 
<dd>Configures the mocked method to return the specified result when called. If passed a subroutine reference, the subroutine will be executed when the method is called, and the result is the return value.  <pre>  $rect-&gt;expects('height')-&gt;returns(5);
  # $rect-&gt;height ==&gt; 5
  @points = ( [0,0], [1,0], [1,1], [1,0] );
  $rect-&gt;expects('points')-&gt;returns(@points);
  # (@p = $rect-&gt;points) ==&gt; ( [0,0], [1,0], [1,1], [1,0] )
  # ($p = $rect-&gt;points) ==&gt; 4
  @points = ( [0,0], [1,0], [1,1], [1,0] );
  $rect-&gt;expects('next_point')-&gt;returns(sub { shift @points });
  # $rect-&gt;next_point ==&gt; [0,0]
  # $rect-&gt;next_point ==&gt; [1,0]
  # ...
    </pre> </dd> 
<dt>exactly($N)</dt> 
<dd>Configures the mocked method so that it must be called exactly $N times.</dd> 
<dt>never</dt> 
<dd>Configures the mocked method so that it must never be called.</dd> 
<dt>once</dt> 
<dd>Configures the mocked method so that it must be called exactly one time.</dd> 
<dt>at_least($N)</dt> 
<dd>Configures the mocked method so that it must be called at least $N times.</dd> 
<dt>at_least_once</dt> 
<dd>Configures the mocked method so that it must be called at least 1 time. This is just syntactic sugar for at_least(1).</dd> 
<dt>at_most($N)</dt> 
<dd>Configures the mocked method so that it must be called no more than $N times.</dd> 
<dt>at_most_once</dt> 
<dd>Configures the mocked method so that it must be called either zero or 1 times.</dd> 
<dt>maybe</dt> 
<dd>An alias for &quot;at_most_once&quot;.</dd> 
<dt>any_number</dt> 
<dd>Configures the mocked method so that it can be called zero or more times.</dd> 
<dt>times</dt> 
<dd>A syntactic sugar no-op:  <pre>  $io-&gt;expects('print')-&gt;exactly(3)-&gt;times;
    </pre> <p><i>This method is alpha and will probably change in a future release.</i></p> </dd> 
<dt>with(@arguments) / with_eq(@arguments)</dt> 
<dd>Configures the mocked method so that it must be called with arguments as specified. The arguments will be compared using the &quot;eq&quot; operator, so it works for most scalar values with no problem. If you want to check objects here, they must be the exact same instance or you must overload the &quot;eq&quot; operator to provide the behavior you desire.</dd> 
<dt>with_deep(@arguments)</dt> 
<dd>Similar to &quot;with_eq&quot; except the arguments are compared using Test::Deep: scalars are compared by value, arrays and hashes must have the same elements and references must be blessed into the same class.  <pre>    $cache-&gt;expects('set')
          -&gt;with_deep($customer_id, { name =&gt; $customer_name });
    </pre> <p>Use Test::Deep's comparison functions for more flexibility:</p>  <pre>    use Test::Deep::NoTest ();
    $s3-&gt;expects('put')
       -&gt;with_deep('test-bucket', 'my-doc', Test::Deep::ignore());
    </pre> </dd> 
<dt>raises($exception)</dt> 
<dd>Configures the mocked method so that it raises $exception when called.</dd>
</dl> <h2>OTHER EXPECTATION METHODS</h2>
<dl> 
<dt>verify</dt> 
<dd>Allows you to verify manually that the expectation was met. If the expectation has not been met, the method dies with an error message containing specifics of the failure. Returns true otherwise.</dd> 
<dt>problems</dt> 
<dd>If the expectation has not been met, returns a list of problem description strings. Otherwise, returns an empty list.</dd>
</dl> <h2>KNOWN ISSUES</h2>
<dl> 
<dt>Memory leaks</dt> 
<dd>Because of the way the mock objects (&quot;stubs&quot;, &quot;stub&quot;, &quot;expects&quot;, and &quot;mock&quot;) are integrated into the Test::Spec runtime they will leak memory. It is not recommended to use the Test::Spec mocks in any long-running program. <p>Patches welcome.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>There are other less sugary mocking systems for Perl, including Test::MockObject and Test::MockObject::Extends.</p>
<p>This module is a plugin for Test::Spec. It is inspired by Mocha &lt;http://mocha.rubyforge.org/&gt;.</p>
<p>The Wikipedia article Mock object &lt;http://en.wikipedia.org/wiki/Mock_object&gt; is very informative.</p> <h2>AUTHOR</h2>
<p>Philip Garrett, &lt;philip.garrett@icainformatics.com&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2011 by Informatics Corporation of America.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
