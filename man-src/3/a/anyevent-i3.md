---
title: "AnyEvent::I3(3)"
name: "anyevent-i3"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-i3/"
description: "AnyEvent::I3 – communicate with the i3 window manager"
---

<p>AnyEvent::I3 – communicate with the i3 window manager</p> <h2>VERSION</h2>
<p>Version 0.19</p> <h2>SYNOPSIS</h2>
<p>This module connects to the i3 window manager using the UNIX socket based IPC interface it provides (if enabled in the configuration file). You can then subscribe to events or send messages and receive their replies.</p><pre><code>    use AnyEvent::I3 qw(:all);
    my $i3 = i3();
    $i3-&gt;connect-&gt;recv or die "Error connecting";
    say "Connected to i3";
    my $workspaces = $i3-&gt;message(TYPE_GET_WORKSPACES)-&gt;recv;
    say "Currently, you use " . @{$workspaces} . " workspaces";</code></pre><p>...or, using the sugar methods:</p><pre><code>    use AnyEvent::I3;
    my $workspaces = i3-&gt;get_workspaces-&gt;recv;
    say "Currently, you use " . @{$workspaces} . " workspaces";</code></pre><p>A somewhat more involved example which dumps the i3 layout tree whenever there is a workspace event:</p><pre><code>    use Data::Dumper;
    use AnyEvent;
    use AnyEvent::I3;
    my $i3 = i3();
    $i3-&gt;connect-&gt;recv or die "Error connecting to i3";
    $i3-&gt;subscribe({
        workspace =&gt; sub {
            $i3-&gt;get_tree-&gt;cb(sub {
                my ($tree) = @_;
                say "tree: " . Dumper($tree);
            });
        }
    })-&gt;recv-&gt;{success} or die "Error subscribing to events";
    AE::cv-&gt;recv</code></pre><h2>EXPORT</h2> <h3>$i3 = i3([ $path ]);</h3>
<p>Creates a new &quot;AnyEvent::I3&quot; object and returns it.</p>
<p>&quot;path&quot; is an optional path of the UNIX socket to connect to. It is strongly advised to NOT specify this unless you're absolutely sure you need it. &quot;AnyEvent::I3&quot; will automatically figure it out by querying the running i3 instance on the current DISPLAY which is almost always what you want.</p> <h2>SUBROUTINES/METHODS</h2> <h3>$i3 = AnyEvent::I3-&gt;new([ $path ])</h3>
<p>Creates a new &quot;AnyEvent::I3&quot; object and returns it.</p>
<p>&quot;path&quot; is an optional path of the UNIX socket to connect to. It is strongly advised to NOT specify this unless you're absolutely sure you need it. &quot;AnyEvent::I3&quot; will automatically figure it out by querying the running i3 instance on the current DISPLAY which is almost always what you want.</p> <h3>$i3-&gt;connect</h3>
<p>Establishes the connection to i3. Returns an &quot;AnyEvent::CondVar&quot; which will be triggered with a boolean (true if the connection was established) as soon as the connection has been established.</p>

<pre>    if ($i3-&gt;connect-&gt;recv) {
        say &quot;Connected to i3&quot;;
    }
</pre> <h3>$i3-&gt;subscribe(\%callbacks)</h3>
<p>Subscribes to the given event types. This function awaits a hashref with the key being the name of the event and the value being a callback.</p>

<pre>    my %callbacks = (
        workspace =&gt; sub { say &quot;Workspaces changed&quot; }
    );
    if ($i3-&gt;subscribe(\%callbacks)-&gt;recv-&gt;{success}) {
        say &quot;Successfully subscribed&quot;;
    }
</pre>
<p>The special callback with name &quot;_error&quot; is called when the connection to i3 is killed (because of a crash, exit or restart of i3 most likely). You can use it to print an appropriate message and exit cleanly or to try to reconnect.</p>

<pre>    my %callbacks = (
        _error =&gt; sub {
            my ($msg) = @_;
            say &quot;I am sorry. I am so sorry: $msg&quot;;
            exit 1;
        }
    );
    $i3-&gt;subscribe(\%callbacks)-&gt;recv;
</pre> <h3>$i3-&gt;message($type, $content)</h3>
<p>Sends a message of the specified &quot;type&quot; to i3, possibly containing the data structure &quot;content&quot; (or &quot;content&quot;, encoded as utf8, if &quot;content&quot; is a scalar), if specified.</p>

<pre>    my $reply = $i3-&gt;message(TYPE_RUN_COMMAND, &quot;reload&quot;)-&gt;recv;
    if ($reply-&gt;{success}) {
        say &quot;Configuration successfully reloaded&quot;;
    }
</pre> <h2>SUGAR METHODS</h2>
<p>These methods intend to make your scripts as beautiful as possible. All of them automatically establish a connection to i3 blockingly (if it does not already exist).</p> <h3>get_workspaces</h3>
<p>Gets the current workspaces from i3.</p>

<pre>    my $ws = i3-&gt;get_workspaces-&gt;recv;
    say Dumper($ws);
</pre> <h3>get_outputs</h3>
<p>Gets the current outputs from i3.</p>

<pre>    my $outs = i3-&gt;get_outputs-&gt;recv;
    say Dumper($outs);
</pre> <h3>get_tree</h3>
<p>Gets the layout tree from i3 (&gt;= v4.0).</p>

<pre>    my $tree = i3-&gt;get_tree-&gt;recv;
    say Dumper($tree);
</pre> <h3>get_marks</h3>
<p>Gets all the window identifier marks from i3 (&gt;= v4.1).</p>

<pre>    my $marks = i3-&gt;get_marks-&gt;recv;
    say Dumper($marks);
</pre> <h3>get_bar_config</h3>
<p>Gets the bar configuration for the specific bar id from i3 (&gt;= v4.1).</p>

<pre>    my $config = i3-&gt;get_bar_config($id)-&gt;recv;
    say Dumper($config);
</pre> <h3>get_version</h3>
<p>Gets the i3 version via IPC, with a fall-back that parses the output of i3 --version (for i3 &lt; v4.3).</p>

<pre>    my $version = i3-&gt;get_version()-&gt;recv;
    say &quot;major: &quot; . $version-&gt;{major} . &quot;, minor = &quot; . $version-&gt;{minor};
</pre> <h3>get_config</h3>
<p>Gets the raw last read config from i3. Requires i3 &gt;= 4.14</p> <h3>send_tick</h3>
<p>Sends a tick event. Requires i3 &gt;= 4.15</p> <h3>sync</h3>
<p>Sends an i3 sync event. Requires i3 &gt;= 4.16</p> <h3>command($content)</h3>
<p>Makes i3 execute the given command</p>

<pre>    my $reply = i3-&gt;command(&quot;reload&quot;)-&gt;recv;
    die &quot;command failed&quot; unless $reply-&gt;{success};
</pre> <h2>AUTHOR</h2>
<p>Michael Stapelberg, &quot;&lt;michael at i3wm.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-anyevent-i3 at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/NoAuth/ReportBug.html?Queue=AnyEvent-I3&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc AnyEvent::I3
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;https://rt.cpan.org/NoAuth/Bugs.html?Dist=AnyEvent-I3&gt;</p> </li> <li>The i3 window manager website <p>&lt;https://i3wm.org&gt;</p> </li>
</ul>  <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2010-2012 Michael Stapelberg.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See https://dev.perl.org/licenses/ for more information.</p>
