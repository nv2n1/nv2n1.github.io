---
title: "Aspect::Point(3)"
name: "aspect-point"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-point/"
description: "Aspect::Point – The Join Point context"
---

<p>Aspect::Point – The Join Point context</p> <h2>SYNOPSIS</h2>
<pre><code>  # An anonymous function suitable for use as advice code
  # across all advice types (as it uses no limited access methods)
  my $advice_code = sub {
      print $_-&gt;type;           # The advice type ('before')
      print $_-&gt;pointcut;       # The matching pointcut ($pointcut)
      print $_-&gt;enclosing;      # Access cflow pointcut advice context
      print $_-&gt;sub_name;       # The full package_name::sub_name
      print $_-&gt;package_name;   # The package name ('Person')
      print $_-&gt;short_name;     # The sub name (a get or set method)
      print $_-&gt;self;           # 1st parameter to the matching sub
      print ($_-&gt;args)[1];      # 2nd parameter to the matching sub
      $_-&gt;original-&gt;( x =&gt; 3 ); # Call matched sub independently
      $_-&gt;return_value(4)       # Set the return value
  };</code></pre><h2>DESCRIPTION</h2>
<p>Advice code is called when the advice pointcut is matched. In this code, there is often a need to access information about the join point context of the advice. Information like:</p>
<p>What is the actual sub name matched?</p>
<p>What are the parameters in this call that we matched?</p>
<p>Sometimes you want to change the context for the matched sub, such as appending a parameter or even stopping the matched sub from being called at all.</p>
<p>You do all these things through the &quot;Join Point&quot;, which is an object that isa Aspect::Point. It is the only parameter provided to the advice code. It provides all the information required about the match context, and allows you to change the behavior of the matched sub.</p>
<p>Note: Modifying parameters through the context in the code of an <i>after</i> advice, will have no effect, since the matched sub has already been called.</p>
<p>In a future release this will be fixed so that the context for each advice type only responds to the methods relevant to that context, with the rest throwing an exception.</p> <h3>Cflows</h3>
<p>If the pointcut of an advice is composed of at least one &quot;cflow&quot; the advice code may require not only the context of the advice, but the join point context of the cflows as well.</p>
<p>This is required if you want to find out, for example, what the name of the sub that matched a cflow. In the synopsis example above, which method from &quot;Company&quot; started the chain of calls that eventually reached the get/set on &quot;Person&quot;?</p>
<p>You can access cflow context in the synopsis above, by calling:</p>

<pre>  $point-&gt;enclosing
</pre>
<p>You get it from the main advice join point by calling a method named after the context key used in the cflow spec (which is &quot;enclosing&quot; if a custom name was not provided, in line with AspectJ terminology). In the synopsis pointcut definition, the cflow part was equivalent to:</p>

<pre>  cflow enclosing =&gt; qr/^Company::/
        ^^^^^^^^^
</pre>
<p>An Aspect::Point::Static will be created for the cflow, and you can access it using the &quot;enclosing&quot; method.</p> <h2>EXAMPLES</h2>
<p>Print parameters to matched sub:</p>

<pre>  before {
      print join ',', $_-&gt;args;
  } $pointcut;
</pre>
<p>Append a parameter:</p>

<pre>  before {
      $_-&gt;args( $_-&gt;args, 'extra parameter' );
  } $pointcut;
</pre>
<p>Don't proceed to matched sub, return 4 instead:</p>

<pre>  before {
      shift-&gt;return_value(4);
  } $pointcut;
</pre>
<p>Call matched sub again and again until it returns something defined:</p>

<pre>  after {
      my $point  = shift;
      my $return = $point-&gt;return_value;
      while ( not defined $return ) {
          $return = $point-&gt;original($point-&gt;params);
      }
      $point-&gt;return_value($return);
  } $pointcut;
</pre>
<p>Print the name of the &quot;Company&quot; object that started the chain of calls that eventually reached the get/set on &quot;Person&quot;:</p>

<pre>  before {
      print shift-&gt;enclosing-&gt;self-&gt;name;
  } $pointcut;
</pre> <h2>METHODS</h2> <h3>type</h3>
<p>The &quot;type&quot; method is a convenience provided in the situation something has a Aspect::Point method and wants to know the advice declarator it is made for.</p>
<p>Returns &quot;before&quot; in Aspect::Advice::Before advice, &quot;after&quot; in Aspect::Advice::After advice, or &quot;around&quot; in Aspect::Advice::Around advice.</p> <h3>pointcut</h3>
<pre>  my $pointcut = $_-&gt;pointcut;
</pre>
<p>The &quot;pointcut&quot; method provides access to the original join point specification (as a tree of Aspect::Pointcut objects) that the current join point matched against.</p>
<p>Please note that the pointcut returned is the full and complete pointcut tree, due to the heavy optimisation used on the actual pointcut code when it is run there is no way at the time of advice execution to indicate which specific conditions in the pointcut tree matched and which did not.</p>
<p>Returns an object which is a sub-class of Aspect::Pointcut.</p> <h3>original</h3>
<pre>  $_-&gt;original-&gt;( 1, 2, 3 );
</pre>
<p>In a pointcut, the &quot;original&quot; method returns a &quot;CODE&quot; reference to the original function before it was hooked by the Aspect weaving process.</p>
<p>Calls made to the function are unprotected, parameters and calling context will not be replicated into the function, return params and exception will not be caught.</p> <h3>sub_name</h3>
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
<pre>  # Add a parameter to the function call
  $_-&gt;args( $_-&gt;args, 'more' );
</pre>
<p>The &quot;args&quot; method allows you to get or set the list of parameters to a function. It is the method equivalent of manipulating the @_ array.</p>
<p>It uses a slightly unusual calling convention based on list context, but does so in a way that allows your advice code to read very naturally.</p>
<p>To summarise the situation, the three uses of the &quot;args&quot; method are listed below, along with their @_ equivalents.</p>

<pre>  # Get the parameters as a list
  my @list = $_-&gt;args;     # my $list = @_;
  
  # Get the number of parameters
  my $count = $_-&gt;args;    # my $count = @_;
  
  # Set the parameters
  $_-&gt;args( 1, 2, 3 );     # @_ = ( 1, 2, 3 );
</pre>
<p>As you can see from the above example, when &quot;args&quot; is called in list context it returns the list of parameters. When it is called in scalar context, it returns the number of parameters. And when it is called in void context, it sets the parameters to the passed values.</p>
<p>Although this is somewhat unconventional, it does allow the most common existing uses of the older &quot;params&quot; method to be changed directly to the new &quot;args&quot; method (such as the first example above).</p>
<p>And unlike the original, you can legally call &quot;args&quot; in such a way as to set the function parameters to be an empty list (which you could not do with the older &quot;params&quot; method).</p>

<pre>  # Set the function parameters to a null list
  $_-&gt;args();
</pre> <h3>self</h3>
<pre>  after {
      $_-&gt;self-&gt;save;
  } My::Foo::set;
</pre>
<p>The &quot;self&quot; method is a convenience provided for when you are writing advice that will be working with object-oriented Perl code. It returns the first parameter to the method (which should be object), which you can then call methods on.</p>
<p>The result is advice code that is much more natural to read, as you can see in the above example where we implement an auto-save feature on the class &quot;My::Foo&quot;, writing the contents to disk every time a value is set without error.</p>
<p>At present the &quot;self&quot; method is implemented fairly naively, if used outside of object-oriented code it will still return something (including &quot;undef&quot; in the case where there were no parameters to the join point function).</p> <h3>wantarray</h3>
<pre>  # Return differently depending on the calling context
  if ( $_-&gt;wantarray ) {
      $_-&gt;return_value(5);
  } else {
      $_-&gt;return_value(1, 2, 3, 4, 5);
  }
</pre>
<p>The &quot;wantarray&quot; method returns the &quot;wantarray&quot; in perlfunc context of the call to the function for the current join point.</p>
<p>As with the core Perl &quot;wantarray&quot; function, returns true if the function is being called in list context, false if the function is being called in scalar context, or &quot;undef&quot; if the function is being called in void context.</p>
<p><b>Backcompatibility Note:</b></p>
<p>Prior to Aspect 0.98 the wantarray context of the call to the join point was available not only via the &quot;wantarray&quot; method, but the advice code itself was called in matching wantarray context to the function call, allowing you to use plain &quot;wantarray&quot; in the advice code as well.</p>
<p>As all the other information about the join point was available through methods, having this one piece of metadata available different was becoming an oddity.</p>
<p>The &quot;wantarray&quot; context of the join point is now <b>only</b> available by the &quot;wantarray&quot; method.</p> <h3>exception</h3>
<pre>  unless ( $_-&gt;exception ) {
      $_-&gt;exception('Kaboom');
  }
</pre>
<p>The &quot;exception&quot; method is used to get the current die message or exception object, or to set the die message or exception object.</p> <h3>return_value</h3>
<pre>  # Add an extra value to the returned list
  $_-&gt;return_value( $_-&gt;return_value, 'thing' );
</pre>
<p>The &quot;return_value&quot; method is used to get or set the return value for the join point function, in a similar way to the normal Perl &quot;return&quot; keyword.</p>
<p>As with the &quot;args&quot; method, the &quot;return_value&quot; method is sensitive to the context in which it is called.</p>
<p>When called in list context, the &quot;return_value&quot; method returns the join point return value as a list. If the join point is called in scalar context, this will be a single-element list containing the scalar return value. If the join point is called in void context, this will be a null list.</p>
<p>When called in scalar context, the &quot;return_value&quot; method returns the join point return value as a scalar. If the join point is called in list context, this will be the number of vales in the return list. If the join point is called in void context, this will be &quot;undef&quot;</p>
<p>When called in void context, the &quot;return_value&quot; method sets the return value for the join point using semantics identical to the &quot;return&quot; keyword.</p>
<p>Because of this change in behavior based on the context in which &quot;return_value&quot; is called, you should generally always set &quot;return_value&quot; in it's own statement to prevent accidentally calling it in non-void context.</p>

<pre>  # Return null (equivalent to &quot;return;&quot;)
  $_-&gt;return_value;
</pre>
<p>In advice types that can be triggered by an exception, or need to determine whether to continue to the join point function, setting a return value via &quot;return_value&quot; is seen as implicitly indicating that any exception should be suppressed, or that we do <b>not</b> want to continue to the join point function.</p>
<p>When you call the &quot;return_value&quot; method this does NOT trigger an immediate &quot;return&quot; equivalent in the advice code, the lines after &quot;return_value&quot; will continue to be executed as normal (to provide an opportunity for cleanup operations to be done and so on).</p>
<p>If you use &quot;return_value&quot; inside an if/else structure you will still need to do an explicit &quot;return&quot; if you wish to break out of the advice code.</p>
<p>Thus, if you wish to break out of the advice code as well as return with an alternative value, you should do the following.</p>

<pre>  return $_-&gt;return_value('value');
</pre>
<p>This usage of &quot;return_value&quot; appears to be contrary to the above instruction that setting the return value should always be done on a standalone line to guarentee void context.</p>
<p>However, in Perl the context of the current function is inherited by a function called with return in the manner shown above. Thus the usage of &quot;return_value&quot; in this way alone is guarenteed to also set the return value rather than fetch it.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Marcel Grünauer &lt;marcel@cpan.org&gt;</p>
<p>Ran Eilam &lt;eilara@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 by Marcel Grünauer</p>
<p>Some parts copyright 2009 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
