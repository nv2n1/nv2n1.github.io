---
title: "Mojo::IOLoop::Subprocess(3)"
name: "mojo-ioloop-subprocess"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-ioloop-subprocess/"
description: "Mojo::IOLoop::Subprocess – Subprocesses"
---

<p>Mojo::IOLoop::Subprocess – Subprocesses</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::IOLoop::Subprocess;
  # Operation that would block the event loop for 5 seconds
  my $subprocess = Mojo::IOLoop::Subprocess-&gt;new;
  $subprocess-&gt;run(
    sub ($subprocess) {
      sleep 5;
      return '♥', 'Mojolicious';
    },
    sub ($subprocess, $err, @results) {
      say "Subprocess error: $err" and return if $err;
      say "I $results[0] $results[1]!";
    }
  );
  # Operation that would block the event loop for 5 seconds (with promise)
  $subprocess-&gt;run_p(sub {
    sleep 5;
    return '♥', 'Mojolicious';
  })-&gt;then(sub (@results) {
    say "I $results[0] $results[1]!";
  })-&gt;catch(sub  {
    my $err = shift;
    say "Subprocess error: $err";
  });
  # Start event loop if necessary
  $subprocess-&gt;ioloop-&gt;start unless $subprocess-&gt;ioloop-&gt;is_running;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::IOLoop::Subprocess allows Mojo::IOLoop to perform computationally expensive operations in subprocesses, without blocking the event loop.</p> <h2>EVENTS</h2>
<p>Mojo::IOLoop::Subprocess inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>cleanup</h3>
<pre>  $subprocess-&gt;on(cleanup =&gt; sub ($subprocess) {...});
</pre>
<p>Emitted in the subprocess right before the process will exit.</p>

<pre>  $subprocess-&gt;on(cleanup =&gt; sub ($subprocess) { say &quot;Process $$ is about to exit&quot; });
</pre> <h3>progress</h3>
<pre>  $subprocess-&gt;on(progress =&gt; sub ($subprocess, @data) {...});
</pre>
<p>Emitted in the parent process when the subprocess calls the progress method.</p> <h3>spawn</h3>
<pre>  $subprocess-&gt;on(spawn =&gt; sub ($subprocess) {...});
</pre>
<p>Emitted in the parent process when the subprocess has been spawned.</p>

<pre>  $subprocess-&gt;on(spawn =&gt; sub ($subprocess) {
    my $pid = $subprocess-&gt;pid;
    say &quot;Performing work in process $pid&quot;;
  });
</pre> <h2>ATTRIBUTES</h2>
<p>Mojo::IOLoop::Subprocess implements the following attributes.</p> <h3>deserialize</h3>
<pre>  my $cb      = $subprocess-&gt;deserialize;
  $subprocess = $subprocess-&gt;deserialize(sub {...});
</pre>
<p>A callback used to deserialize subprocess return values, defaults to using Mojo::JSON.</p>

<pre>  $subprocess-&gt;deserialize(sub ($bytes) { return [] });
</pre> <h3>ioloop</h3>
<pre>  my $loop    = $subprocess-&gt;ioloop;
  $subprocess = $subprocess-&gt;ioloop(Mojo::IOLoop-&gt;new);
</pre>
<p>Event loop object to control, defaults to the global Mojo::IOLoop singleton. Note that this attribute is weakened.</p> <h3>serialize</h3>
<pre>  my $cb      = $subprocess-&gt;serialize;
  $subprocess = $subprocess-&gt;serialize(sub {...});
</pre>
<p>A callback used to serialize subprocess return values, defaults to using Mojo::JSON.</p>

<pre>  $subprocess-&gt;serialize(sub ($array) { return '' });
</pre> <h2>METHODS</h2>
<p>Mojo::IOLoop::Subprocess inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>exit_code</h3>
<pre>  my $code = $subprocess-&gt;exit_code;
</pre>
<p>Returns the subprocess exit code, or &quot;undef&quot; if the subprocess is still running.</p> <h3>pid</h3>
<pre>  my $pid = $subprocess-&gt;pid;
</pre>
<p>Process id of the spawned subprocess if available.</p> <h3>progress</h3>
<pre>  $subprocess-&gt;progress(@data);
</pre>
<p>Send data serialized with Mojo::JSON to the parent process at any time during the subprocess's execution. Must be called by the subprocess and emits the &quot;progress&quot; event in the parent process with the data.</p>

<pre>  # Send progress information to the parent process
  $subprocess-&gt;run(
    sub ($subprocess) {
      $subprocess-&gt;progress('0%');
      sleep 5;
      $subprocess-&gt;progress('50%');
      sleep 5;
      return 'Hello Mojo!';
    },
    sub ($subprocess, $err, @results) {
      say 'Progress is 100%';
      say $results[0];
    }
  );
  $subprocess-&gt;on(progress =&gt; sub ($subprocess, @data) { say &quot;Progress is $data[0]&quot; });
</pre> <h3>run</h3>
<pre>  $subprocess = $subprocess-&gt;run(sub {...}, sub {...});
</pre>
<p>Execute the first callback in a child process and wait for it to return one or more values, without blocking &quot;ioloop&quot; in the parent process. Then execute the second callback in the parent process with the results. The return values of the first callback and exceptions thrown by it, will be serialized with Mojo::JSON, so they can be shared between processes.</p> <h3>run_p</h3>
<pre>  my $promise = $subprocess-&gt;run_p(sub {...});
</pre>
<p>Same as &quot;run&quot;, but returns a Mojo::Promise object instead of accepting a second callback.</p>

<pre>  $subprocess-&gt;run_p(sub {
    sleep 5;
    return '♥', 'Mojolicious';
  })-&gt;then(sub (@results) {
    say &quot;I $results[0] $results[1]!&quot;;
  })-&gt;catch(sub ($err) {
    say &quot;Subprocess error: $err&quot;;
  })-&gt;wait;
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
