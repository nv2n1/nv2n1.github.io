---
title: "APR::Error(3)"
name: "apr-error"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-error/"
description: "APR::Error – Perl API for APR/Apache/mod_perl exceptions"
---

<p>APR::Error – Perl API for APR/Apache/mod_perl exceptions</p> <h2>Synopsis</h2>
<pre><code>  eval { $obj-&gt;mp_method() };
  if ($@ &amp;&amp; $ref $@ eq 'APR::Error' &amp;&amp; $@ == $some_code) {
      # handle the exception
  }
  else {
      die $@; # rethrow it
  }</code></pre><h2>Description</h2>
<p>&quot;APR::Error&quot; handles APR/Apache/mod_perl exceptions for you, while leaving you in control.</p>
<p>Apache and APR API return a status code for almost all methods, so if you didn't check the return code and handled any possible problems, you may have silent failures which may cause all kind of obscure problems. On the other hand checking the status code after each call is just too much of a kludge and makes quick prototyping/development almost impossible, not talking about the code readability. Having methods return status codes, also complicates the API if you need to return other values.</p>
<p>Therefore to keep things nice and make the API readable we decided to not return status codes, but instead throw exceptions with &quot;APR::Error&quot; objects for each method that fails. If you don't catch those exceptions, everything works transparently - perl will intercept the exception object and die() with a proper error message. So you get all the errors logged without doing any work.</p>
<p>Now, in certain cases you don't want to just die, but instead the error needs to be trapped and handled. For example if some IO operation times out, may be it is OK to trap that and try again. If we were to die with an error message, you would have had to match the error message, which is ugly, inefficient and may not work at all if locale error strings are involved. Therefore you need to be able to get the original status code that Apache or APR has generated. And the exception objects give you that if you want to. Moreover the objects contain additional information, such as the function name (in case you were eval'ing several commands in one block), file and line number where that function was invoked from. More attributes could be added in the future.</p>
<p>&quot;APR::Error&quot; uses Perl operator overloading, such that in boolean and numerical contexts, the object returns the status code; in the string context the full error message is returned.</p>
<p>When intercepting exceptions you need to check whether $@ is an object (reference). If your application uses other exception objects you additionally need to check whether this is a an &quot;APR::Error&quot; object. Therefore most of the time this is enough:</p>

<pre>  eval { $obj-&gt;mp_method() };
  if ($@ &amp;&amp; $ref $@ &amp;&amp; $@ == $some_code)
      warn &quot;handled exception: $@&quot;;
  }
</pre>
<p>But with other, non-mod_perl, exception objects you need to do:</p>

<pre>  eval { $obj-&gt;mp_method() };
  if ($@ &amp;&amp; $ref $@ eq 'APR::Error' &amp;&amp; $@ == $some_code)
      warn &quot;handled exception: $@&quot;;
  }
</pre>
<p>In theory you could even do:</p>

<pre>  eval { $obj-&gt;mp_method() };
  if ($@ &amp;&amp; $@ == $some_code)
      warn &quot;handled exception: $@&quot;;
  }
</pre>
<p>but it's possible that the method will die with a plain string and not an object, in which case &quot;$@ == $some_code&quot; won't quite work. Remember that mod_perl throws exception objects only when Apache and APR fail, and in a few other special cases of its own (like &quot;exit&quot;).</p>

<pre>  warn &quot;handled exception: $@&quot; if $@ &amp;&amp; $ref $@;
</pre>
<p>There are two ways to figure out whether an error fits your case. In most cases you just compare $@ with an the error constant. For example if a socket has a timeout set and the data wasn't read within the timeout limit a &quot;APR::Const::TIMEUP&quot;)</p>

<pre>  use APR::Const -compile =&gt; qw(TIMEUP);
  $sock-&gt;timeout_set(1_000_000); # 1 sec
  my $buff;
  eval { $sock-&gt;recv($buff, BUFF_LEN) };
  if ($@ &amp;&amp; ref $@ &amp;&amp; $@ == APR::Const::TIMEUP) {
  }
</pre>
<p>However there are situations, where on different Operating Systems a different error code will be returned. In which case to simplify the code you should use the special subroutines provided by the &quot;APR::Status&quot; class. One such condition is socket recv() timeout, which on Unix throws the &quot;EAGAIN&quot; error, but on other system it throws a different error. In this case &quot;APR::Status::is_EAGAIN&quot; should be used.</p>
<p>Let's look at a complete example. Here is a code that performs a socket read:</p>

<pre>  my $rlen = $sock-&gt;recv(my $buff, 1024);
  warn &quot;read $rlen bytes\n&quot;;
</pre>
<p>and in certain cases it times out. The code will die and log the reason for the failure, which is fine, but later on you may decide that you want to have another attempt to read before dying and add some fine grained sleep time between attempts, which can be achieved with &quot;select&quot;. Which gives us:</p>

<pre>  use APR::Status ();
  # ....
  my $tries = 0;
  my $buffer;
  RETRY: my $rlen = eval { $sock-&gt;recv($buffer, SIZE) };
  if ($@)
      die $@ unless ref $@ &amp;&amp; APR::Status::is_EAGAIN($@);
      if ($tries++ &lt; 3) {
          # sleep 250msec
          select undef, undef, undef, 0.25;
          goto RETRY;
      }
      else {
          # do something else
      }
  }
  warn &quot;read $rlen bytes\n&quot;
</pre>
<p>Notice that we handle non-object and non-&quot;APR::Error&quot; exceptions as well, by simply re-throwing them.</p>
<p>Finally, the class is called &quot;APR::Error&quot; because it needs to be used outside mod_perl as well, when called from &quot;APR&quot; applications written in Perl.</p> <h2>API</h2> <h3>&quot;cluck&quot;</h3>
<p>&quot;cluck&quot; is an equivalent of &quot;Carp::cluck&quot; that works with &quot;APR::Error&quot; exception objects.</p> <h3>&quot;confess&quot;</h3>
<p>&quot;confess&quot; is an equivalent of &quot;Carp::confess&quot; that works with &quot;APR::Error&quot; exception objects.</p> <h3>&quot;strerror&quot;</h3>
<p>Convert APR error code to its string representation.</p>

<pre>  $error_str = APR::Error::strerror($rc);
</pre>
<dl> 
<dt>ret: $rc ( &quot;APR::Const status constant&quot; )</dt> 
<dd>The numerical value for the return (error) code</dd> 
<dt>ret: $error_str ( string )</dt> 
<dd>The string error message corresponding to the numerical value inside $rc. (Similar to the C function <a href="/docs/linux/man/3-strerror/">strerror</a>(3))</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Example:</p>
<p>Try to retrieve the bucket brigade, and if the return value doesn't indicate success or end of file (usually in protocol handlers) die, but give the user the human-readable version of the error and not just the code.</p>

<pre>  my $rc = $c-&gt;input_filters-&gt;get_brigade($bb_in,
                                          Apache2::Const::MODE_GETLINE);
  if ($rc != APR::Const::SUCCESS &amp;&amp; $rc != APR::Const::EOF) {
      my $error = APR::Error::strerror($rc);
      die &quot;get_brigade error: $rc: $error\n&quot;;
  }
</pre>
<p>It's probably a good idea not to omit the numerical value in the error message, in case the error string is generated with non-English locale.</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
