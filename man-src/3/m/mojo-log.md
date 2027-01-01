---
title: "Mojo::Log(3)"
name: "mojo-log"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-log/"
description: "Mojo::Log – Simple logger"
---

<p>Mojo::Log – Simple logger</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Log;
  # Log to STDERR
  my $log = Mojo::Log-&gt;new;
  # Customize log file location and minimum log level
  my $log = Mojo::Log-&gt;new(path =&gt; '/var/log/mojo.log', level =&gt; 'warn');
  # Log messages
  $log-&gt;trace('Doing stuff');
  $log-&gt;debug('Not sure what is happening here');
  $log-&gt;info('FYI: it happened again');
  $log-&gt;warn('This might be a problem');
  $log-&gt;error('Garden variety error');
  $log-&gt;fatal('Boom');</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Log is a simple logger for Mojo projects.</p> <h2>EVENTS</h2>
<p>Mojo::Log inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>message</h3>
<pre>  $log-&gt;on(message =&gt; sub ($log, $level, @lines) {...});
</pre>
<p>Emitted when a new message gets logged.</p>

<pre>  $log-&gt;on(message =&gt; sub ($log, $level, @lines) { say &quot;$level: &quot;, @lines });
</pre> <h2>ATTRIBUTES</h2>
<p>Mojo::Log implements the following attributes.</p> <h3>color</h3>
<pre>  my $bool = $log-&gt;color;
  $log     = $log-&gt;color($bool);
</pre>
<p>Colorize log messages with the levels &quot;warn&quot;, &quot;error&quot; and &quot;fatal&quot; using Term::ANSIColor, defaults to the value of the &quot;MOJO_LOG_COLOR&quot; environment variables.</p> <h3>format</h3>
<pre>  my $cb = $log-&gt;format;
  $log   = $log-&gt;format(sub {...});
</pre>
<p>A callback for formatting log messages.</p>

<pre>  $log-&gt;format(sub ($time, $level, @lines) { &quot;[2018-11-08 14:20:13.77168] [28320] [info] I ♥ Mojolicious\n&quot; });
</pre> <h3>handle</h3>
<pre>  my $handle = $log-&gt;handle;
  $log       = $log-&gt;handle(IO::Handle-&gt;new);
</pre>
<p>Log filehandle used by default &quot;message&quot; event, defaults to opening &quot;path&quot; or &quot;STDERR&quot;.</p> <h3>history</h3>
<pre>  my $history = $log-&gt;history;
  $log        = $log-&gt;history([[time, 'debug', 'That went wrong']]);
</pre>
<p>The last few logged messages.</p> <h3>level</h3>
<pre>  my $level = $log-&gt;level;
  $log      = $log-&gt;level('debug');
</pre>
<p>Active log level, defaults to &quot;trace&quot;. Available log levels are &quot;trace&quot;, &quot;debug&quot;, &quot;info&quot;, &quot;warn&quot;, &quot;error&quot; and &quot;fatal&quot;, in that order.</p> <h3>max_history_size</h3>
<pre>  my $size = $log-&gt;max_history_size;
  $log     = $log-&gt;max_history_size(5);
</pre>
<p>Maximum number of logged messages to store in &quot;history&quot;, defaults to 10.</p> <h3>path</h3>
<pre>  my $path = $log-&gt;path
  $log     = $log-&gt;path('/var/log/mojo.log');
</pre>
<p>Log file path used by &quot;handle&quot;.</p> <h3>short</h3>
<pre>  my $bool = $log-&gt;short;
  $log     = $log-&gt;short($bool);
</pre>
<p>Generate short log messages without a timestamp but with journald log level prefix, suitable for systemd environments, defaults to the value of the &quot;MOJO_LOG_SHORT&quot; environment variables.</p> <h2>METHODS</h2>
<p>Mojo::Log inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>append</h3>
<pre>  $log-&gt;append(&quot;[2018-11-08 14:20:13.77168] [28320] [info] I ♥ Mojolicious\n&quot;);
</pre>
<p>Append message to &quot;handle&quot;.</p> <h3>capture</h3>
<pre>  my $messages = $log-&gt;capture;
  my $messages = $log-&gt;capture('debug');
</pre>
<p>Capture log messages for as long as the returned object exists, useful for testing log messages.</p>

<pre>  # Test your log messages
  my $messages = $log-&gt;capture('trace');
  $log-&gt;fatal('Something very bad happened');
  $log-&gt;trace('Just some debug information');
  like $messages, qr/Something very bad happened/, 'logs contain fatal message';
  like $messages-&gt;[-1], qr/Just some debug information/, 'trace message was last';
  undef $messages;
</pre> <h3>context</h3>
<pre>  my $new = $log-&gt;context('[extra]', '[information]');
</pre>
<p>Construct a new child Mojo::Log object that will include context information with every log message.</p>

<pre>  # Log with context
  my $log = Mojo::Log-&gt;new;
  my $context = $log-&gt;context('[17a60115]');
  $context-&gt;debug('This is a log message with context information');
  $context-&gt;info('And another');
</pre> <h3>debug</h3>
<pre>  $log = $log-&gt;debug('You screwed up, but that is ok');
  $log = $log-&gt;debug('All', 'cool');
  $log = $log-&gt;debug(sub {...});
</pre>
<p>Emit &quot;message&quot; event and log &quot;debug&quot; message.</p> <h3>error</h3>
<pre>  $log = $log-&gt;error('You really screwed up this time');
  $log = $log-&gt;error('Wow', 'seriously');
  $log = $log-&gt;error(sub {...});
</pre>
<p>Emit &quot;message&quot; event and log &quot;error&quot; message.</p> <h3>fatal</h3>
<pre>  $log = $log-&gt;fatal('Its over...');
  $log = $log-&gt;fatal('Bye', 'bye');
  $log = $log-&gt;fatal(sub {...});
</pre>
<p>Emit &quot;message&quot; event and log &quot;fatal&quot; message.</p> <h3>info</h3>
<pre>  $log = $log-&gt;info('You are bad, but you prolly know already');
  $log = $log-&gt;info('Ok', 'then');
  $log = $log-&gt;info(sub {...});
</pre>
<p>Emit &quot;message&quot; event and log &quot;info&quot; message.</p> <h3>is_level</h3>
<pre>  my $bool = $log-&gt;is_level('debug');
</pre>
<p>Check active log &quot;level&quot;.</p>

<pre>  # True
  $log-&gt;level('debug')-&gt;is_level('debug');
  $log-&gt;level('debug')-&gt;is_level('info');
  # False
  $log-&gt;level('info')-&gt;is_level('debug');
  $log-&gt;level('fatal')-&gt;is_level('warn');
</pre> <h3>new</h3>
<pre>  my $log = Mojo::Log-&gt;new;
  my $log = Mojo::Log-&gt;new(level =&gt; 'warn');
  my $log = Mojo::Log-&gt;new({level =&gt; 'warn'});
</pre>
<p>Construct a new Mojo::Log object and subscribe to &quot;message&quot; event with default logger.</p> <h3>trace</h3>
<pre>  $log = $log-&gt;trace('Whatever');
  $log = $log-&gt;trace('Who', 'cares');
  $log = $log-&gt;trace(sub {...});
</pre>
<p>Emit &quot;message&quot; event and log &quot;trace&quot; message.</p> <h3>warn</h3>
<pre>  $log = $log-&gt;warn('Dont do that Dave...');
  $log = $log-&gt;warn('No', 'really');
  $log = $log-&gt;warn(sub {...});
</pre>
<p>Emit &quot;message&quot; event and log &quot;warn&quot; message.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
