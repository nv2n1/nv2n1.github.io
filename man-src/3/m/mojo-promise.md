---
title: "Mojo::Promise(3)"
name: "mojo-promise"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-promise/"
description: "Mojo::Promise – Promises/A+"
---

<p>Mojo::Promise – Promises/A+</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Promise;
  use Mojo::UserAgent;
  # Wrap continuation-passing style APIs with promises
  my $ua = Mojo::UserAgent-&gt;new;
  sub get_p {
    my $promise = Mojo::Promise-&gt;new;
    $ua-&gt;get(@_ =&gt; sub ($ua, $tx) {
      my $err = $tx-&gt;error;
      if   (!$err || $err-&gt;{code}) { $promise-&gt;resolve($tx) }
      else                         { $promise-&gt;reject($err-&gt;{message}) }
    });
    return $promise;
  }
  # Perform non-blocking operations sequentially
  get_p('https://mojolicious.org')-&gt;then(sub ($mojo) {
    say $mojo-&gt;res-&gt;code;
    return get_p('https://metacpan.org');
  })-&gt;then(sub ($cpan) {
    say $cpan-&gt;res-&gt;code;
  })-&gt;catch(sub ($err) {
    warn "Something went wrong: $err";
  })-&gt;wait;
  # Synchronize non-blocking operations (all)
  my $mojo = get_p('https://mojolicious.org');
  my $cpan = get_p('https://metacpan.org');
  Mojo::Promise-&gt;all($mojo, $cpan)-&gt;then(sub ($mojo, $cpan) {
    say $mojo-&gt;[0]-&gt;res-&gt;code;
    say $cpan-&gt;[0]-&gt;res-&gt;code;
  })-&gt;catch(sub ($err) {
    warn "Something went wrong: $err";
  })-&gt;wait;
  # Synchronize non-blocking operations (race)
  my $mojo = get_p('https://mojolicious.org');
  my $cpan = get_p('https://metacpan.org');
  Mojo::Promise-&gt;race($mojo, $cpan)-&gt;then(sub ($tx) {
    say $tx-&gt;req-&gt;url, ' won!';
  })-&gt;catch(sub ($err) {
    warn "Something went wrong: $err";
  })-&gt;wait;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Promise is a Perl-ish implementation of Promises/A+ &lt;https://promisesaplus.com&gt; and a superset of ES6 Promises &lt;https://duckduckgo.com/?q=n%20Promise&gt;.</p> <h2>STATES</h2>
<p>A promise is an object representing the eventual completion or failure of a non-blocking operation. It allows non-blocking functions to return values, like blocking functions. But instead of immediately returning the final value, the non-blocking function returns a promise to supply the value at some point in the future.</p>
<p>A promise can be in one of three states:</p>
<dl> 
<dt>pending</dt> 
<dd>Initial state, neither fulfilled nor rejected.</dd> 
<dt>fulfilled</dt> 
<dd>Meaning that the operation completed successfully.</dd> 
<dt>rejected</dt> 
<dd>Meaning that the operation failed.</dd>
</dl>
<p>A pending promise can either be fulfilled with a value or rejected with a reason. When either happens, the associated handlers queued up by a promise's &quot;then&quot; method are called.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Promise implements the following attributes.</p> <h3>ioloop</h3>
<pre>  my $loop = $promise-&gt;ioloop;
  $promise = $promise-&gt;ioloop(Mojo::IOLoop-&gt;new);
</pre>
<p>Event loop object to control, defaults to the global Mojo::IOLoop singleton. Note that this attribute is weakened.</p> <h2>METHODS</h2>
<p>Mojo::Promise inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>all</h3>
<pre>  my $new = Mojo::Promise-&gt;all(@promises);
</pre>
<p>Returns a new Mojo::Promise object that either fulfills when all of the passed Mojo::Promise objects have fulfilled or rejects as soon as one of them rejects. If the returned promise fulfills, it is fulfilled with the values from the fulfilled promises in the same order as the passed promises.</p> <h3>all_settled</h3>
<pre>  my $new = Mojo::Promise-&gt;all_settled(@promises);
</pre>
<p>Returns a new Mojo::Promise object that fulfills when all of the passed Mojo::Promise objects have fulfilled or rejected, with hash references that describe the outcome of each promise.</p> <h3>any</h3>
<pre>  my $new = Mojo::Promise-&gt;any(@promises);
</pre>
<p>Returns a new Mojo::Promise object that fulfills as soon as one of the passed Mojo::Promise objects fulfills, with the value from that promise.</p> <h3>catch</h3>
<pre>  my $new = $promise-&gt;catch(sub {...});
</pre>
<p>Appends a rejection handler callback to the promise, and returns a new Mojo::Promise object resolving to the return value of the callback if it is called, or to its original fulfillment value if the promise is instead fulfilled.</p>

<pre>  # Longer version
  my $new = $promise-&gt;then(undef, sub {...});
  # Pass along the rejection reason
  $promise-&gt;catch(sub (@reason) {
    warn &quot;Something went wrong: $reason[0]&quot;;
    return @reason;
  });
  # Change the rejection reason
  $promise-&gt;catch(sub (@reason) { &quot;This is bad: $reason[0]&quot; });
</pre> <h3>clone</h3>
<pre>  my $new = $promise-&gt;clone;
</pre>
<p>Return a new Mojo::Promise object cloned from this promise that is still pending.</p> <h3>finally</h3>
<pre>  my $new = $promise-&gt;finally(sub {...});
</pre>
<p>Appends a fulfillment and rejection handler to the promise, and returns a new Mojo::Promise object resolving to the original fulfillment value or rejection reason.</p>

<pre>  # Do something on fulfillment and rejection
  $promise-&gt;finally(sub { say &quot;We are done!&quot; });
</pre> <h3>map</h3>
<pre>  my $new = Mojo::Promise-&gt;map(sub {...}, @items);
  my $new = Mojo::Promise-&gt;map({concurrency =&gt; 3}, sub {...}, @items);
</pre>
<p>Apply a function that returns a Mojo::Promise to each item in a list of items while optionally limiting concurrency. Returns a Mojo::Promise that collects the results in the same manner as &quot;all&quot;. If any item's promise is rejected, any remaining items which have not yet been mapped will not be.</p>

<pre>  # Perform 3 requests at a time concurrently
  Mojo::Promise-&gt;map({concurrency =&gt; 3}, sub { $ua-&gt;get_p($_) }, @urls)
    -&gt;then(sub{ say $_-&gt;[0]-&gt;res-&gt;dom-&gt;at('title')-&gt;text for @_ });
</pre>
<p>These options are currently available:</p>
<dl> 
<dt>concurrency</dt> 
<dd> <pre>  concurrency =&gt; 3
    </pre> <p>The maximum number of items that are in progress at the same time.</p> </dd>
</dl> <h3>new</h3>
<pre>  my $promise = Mojo::Promise-&gt;new;
  my $promise = Mojo::Promise-&gt;new(sub {...});
</pre>
<p>Construct a new Mojo::Promise object.</p>

<pre>  # Wrap a continuation-passing style API
  my $promise = Mojo::Promise-&gt;new(sub ($resolve, $reject) {
    Mojo::IOLoop-&gt;timer(5 =&gt; sub {
      if (int rand 2) { $resolve-&gt;('Lucky!') }
      else            { $reject-&gt;('Unlucky!') }
    });
  });
</pre> <h3>race</h3>
<pre>  my $new = Mojo::Promise-&gt;race(@promises);
</pre>
<p>Returns a new Mojo::Promise object that fulfills or rejects as soon as one of the passed Mojo::Promise objects fulfills or rejects, with the value or reason from that promise.</p> <h3>reject</h3>
<pre>  my $new  = Mojo::Promise-&gt;reject(@reason);
  $promise = $promise-&gt;reject(@reason);
</pre>
<p>Build rejected Mojo::Promise object or reject the promise with one or more rejection reasons.</p>

<pre>  # Longer version
  my $promise = Mojo::Promise-&gt;new-&gt;reject(@reason);
</pre> <h3>resolve</h3>
<pre>  my $new  = Mojo::Promise-&gt;resolve(@value);
  $promise = $promise-&gt;resolve(@value);
</pre>
<p>Build resolved Mojo::Promise object or resolve the promise with one or more fulfillment values.</p>

<pre>  # Longer version
  my $promise = Mojo::Promise-&gt;new-&gt;resolve(@value);
</pre> <h3>then</h3>
<pre>  my $new = $promise-&gt;then(sub {...});
  my $new = $promise-&gt;then(sub {...}, sub {...});
  my $new = $promise-&gt;then(undef, sub {...});
</pre>
<p>Appends fulfillment and rejection handlers to the promise, and returns a new Mojo::Promise object resolving to the return value of the called handler.</p>

<pre>  # Pass along the fulfillment value or rejection reason
  $promise-&gt;then(
    sub (@value) {
      say &quot;The result is $value[0]&quot;;
      return @value;
    },
    sub (@reason) {
      warn &quot;Something went wrong: $reason[0]&quot;;
      return @reason;
    }
  );
  # Change the fulfillment value or rejection reason
  $promise-&gt;then(
    sub (@value)  { return &quot;This is good: $value[0]&quot; },
    sub (@reason) { return &quot;This is bad: $reason[0]&quot; }
  );
</pre> <h3>timer</h3>
<pre>  my $new  = Mojo::Promise-&gt;timer(5 =&gt; 'Success!');
  $promise = $promise-&gt;timer(5 =&gt; 'Success!');
  $promise = $promise-&gt;timer(5);
</pre>
<p>Create a new Mojo::Promise object with a timer or attach a timer to an existing promise. The promise will be resolved after the given amount of time in seconds with or without a value.</p> <h3>timeout</h3>
<pre>  my $new  = Mojo::Promise-&gt;timeout(5 =&gt; 'Timeout!');
  $promise = $promise-&gt;timeout(5 =&gt; 'Timeout!');
  $promise = $promise-&gt;timeout(5);
</pre>
<p>Create a new Mojo::Promise object with a timeout or attach a timeout to an existing promise. The promise will be rejected after the given amount of time in seconds with a reason, which defaults to &quot;Promise timeout&quot;.</p> <h3>wait</h3>
<pre>  $promise-&gt;wait;
</pre>
<p>Start &quot;ioloop&quot; and stop it again once the promise has been fulfilled or rejected, does nothing when &quot;ioloop&quot; is already running.</p> <h2>DEBUGGING</h2>
<p>You can set the &quot;MOJO_PROMISE_DEBUG&quot; environment variable to get some advanced diagnostics information printed to &quot;STDERR&quot;.</p>

<pre>  MOJO_PROMISE_DEBUG=1
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
