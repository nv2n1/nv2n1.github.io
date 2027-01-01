---
title: "IO::Pipely(3)"
name: "io-pipely"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-pipely/"
description: "IO::Pipely – Portably create pipe() or pipe-like handles, one way or another."
---

<p>IO::Pipely – Portably create pipe() or pipe-like handles, one way or another.</p> <h2>VERSION</h2>
<p>version 0.006</p> <h2>SYNOPSIS</h2>
<p>Please read DESCRIPTION for detailed semantics and caveats.</p><pre><code>  use IO::Pipely qw(pipely socketpairly);
  # Create a one-directional pipe() or pipe-like thing
  # the best conduit type available.
  my ($read, $write) = pipely();
  # Create a one-directional pipe-like thing using an
  # INET socket specifically.  Other types are available.
  my ($read, $write) = pipely(type =&gt; 'inet');
  # Create a bidirectional pipe-like thing using
  # the best conduit type available.
  my (
    $side_a_read, $side_a_write,
    $side_b_read, $side_b_write,
  ) = socketpairly();
  # Create a bidirectional pipe-like thing using an INET socket
  # specifically.
  my (
    $side_a_read, $side_a_write,
    $side_b_read, $side_b_write,
  ) = socketpairly(type =&gt; 'inet');</code></pre><h2>DESCRIPTION</h2>
<p>Pipes are troublesome beasts because there are a few different, incompatible ways to create them. Not all platforms support all ways, and some platforms may have hidden difficulties like incomplete or buggy support.</p>
<p>IO::Pipely provides a couple functions to portably create one- and two-way pipes and pipe-like socket pairs. It acknowledges and works around known platform issues so you don't have to.</p>
<p>On the other hand, it doesn't work around unknown issues, so please report any problems early and often.</p>
<p>IO::Pipely currently understands <b>pipe()</b>, UNIX-domain <b>socketpair()</b> and regular IPv4 localhost sockets. This covers every platform tested so far, but it's hardly complete. Please help support other mechanisms, such as INET-domain <b>socketpair()</b> and IPv6 localhost sockets.</p>
<p>IO::Pipely will use different kinds of pipes or sockets depending on the operating system's capabilities and the number of directions requested. The autodetection may be overridden by specifying a particular pipe type.</p> <h3>pipely</h3>
<p><b>pipely()</b> creates a one-directional <b>pipe()</b> or socket. It's modeled after Perl's built-in <b>pipe()</b> function, but it creates and returns handles rather than opening ones given to it.</p>
<p>On success, <b>pipely()</b> returns two file handles, the first to read from the pipe, and the second writes into the pipe. It returns nothing on failure.</p>

<pre>  use IO::Pipely qw(pipely);
  my ($a_read, $b_write) = pipely();
  die &quot;pipely() failed: $!&quot; unless $a_read;
</pre>
<p>When given a choice, it will prefer to use leaner <b>pipe()</b> calls instead of <b>socketpair()</b> and <b>socket()</b>.</p>
<p><b>pipely()</b>'s choice can be forced using an optional named &quot;type&quot; parameter. See &quot;PIPE TYPES&quot; for the types that can be used.</p>

<pre>  my ($a_read, $b_write) = pipely(
    type =&gt; 'pipe',
  );
</pre>
<p>On most systems, <b>pipely()</b> will prefer to open a <b>pipe()</b> first. It will fall back to a UNIX <b>socketpair()</b> or two localhost Internet sockets, in that order.</p>
<p>On Windows (ActiveState and Strawberry Perl), <b>pipely()</b> prefers two localhost Internet sockets. It will fall back to <b>socketpair()</b> and <b>pipe()</b>, both of which will probably fail.</p>
<p>Cygwin Perl prefers <b>pipe()</b> first, localhost Internet sockets, and then <b>socketpair()</b>. <b>socketpair()</b> has been known to have problems on Cygwin.</p>
<p>MacPerl (MacOS 9 and earlier) has similar capaibilities to Windows.</p> <h3>socketpairly</h3>
<p><b>socketpairly()</b> creates a two-directional socket pair. It's modeled after Perl's built-in <b>socketpair()</b>, but it creates and returns handles rather than opening ones given to it.</p>
<p>On success, <b>socketpairly()</b> returns four file handles, read and write for one end, and read and write for the other. On failure, it returns nothing.</p>

<pre>  use IO::Pipely qw(socketpairly);
  my ($a_read, $a_write, $b_read, $b_write) = socketpairly();
  die &quot;socketpairly() failed: $!&quot; unless $a_read;
</pre>
<p><b>socketpairly()</b> returns two extra &quot;writer&quot; handles. They exist for the fallback case where two <b>pipe()</b> calls are needed instead of one socket pair. The extra handles can be ignored whenever <b>pipe()</b> will never be used. For example:</p>

<pre>  use IO::Pipely qw(socketpairly);
  my ($side_a, undef, $side_b, undef) = socketpairly( type =&gt; 'socketpair' );
  die &quot;socketpairly() failed: $!&quot; unless $side_a;
</pre>
<p>When given a choice, it will prefer bidirectional sockets instead of <b>pipe()</b> calls.</p>
<p><b>socketpairly()</b>'s choice can be forced using an optional named &quot;type&quot; parameter. See &quot;PIPE TYPES&quot; for the types that can be used. In this example, two unidirectional pipes wil be used instead of a more efficient pair of sockets:</p>

<pre>  my ($a_read, $a_write, $b_read, $b_write) = socketpairly(
    type =&gt; 'pipe',
  );
</pre>
<p>On most systems, <b>socketpairly()</b> will try to open a UNIX <b>socketpair()</b> first. It will then fall back to a pair of localhost Internet sockets, and finally it will try a pair of <b>pipe()</b> calls.</p>
<p>On Windows (ActiveState and Strawberry Perl), <b>socketpairly()</b> prefers a pair of localhost Internet sockets first. It will then fall back to a UNIX <b>socketpair()</b>, and finally a couple of <b>pipe()</b> calls. The fallback options will probably fail, but the code remains hopeful.</p>
<p>Cygwin Perl prefers localhost Internet sockets first, followed by a pair of <b>pipe()</b> calls, and finally a UNIX <b>socketpair()</b>. Those who know may find this counter-intuitive, but it works around known issues in some versions of Cygwin <b>socketpair()</b>.</p>
<p>MacPerl (MacOS 9 and earlier) has similar capaibilities to Windows.</p> <h3>PIPE TYPES</h3>
<p>IO::Pipely currently supports three types of pipe and socket. Other types are possible, but these three cover all known uses so far. Please ask (or send patches) if additional types are needed.</p>
<p><i>pipe</i></p>
<p>Attempt to establish a one-way pipe using one <b>pipe()</b> filehandle pair (2 file descriptors), or a two-way pipe-like connection using two <b>pipe()</b> pairs (4 file descriptors).</p>
<p>IO::Pipely prefers to use <b>pipe()</b> for one-way pipes and some form of socket pair for two-way pipelike things.</p>
<p><i>socketpair</i></p>
<p>Attempt to establish a one- or two-way pipelike connection using a single <b>socketpair()</b> call. This uses two file descriptors regardless whether the connection is one- or two-way.</p>
<p>IO::Pipely prefers <b>socketpair()</b> for two-way connections, unless the current platform has known issues with the <b>socketpair()</b> call.</p>
<p>Socket pairs are UNIX domain only for now. INET domain may be added if it improves compatibility on some platform, or if someone contributes the code.</p>
<p><i>inet</i></p>
<p>Attempt to establish a one- or two-way pipelike connection using localhost <b>socket()</b> calls. This uses two file descriptors regardless whether the connection is one- or two-way.</p>
<p>Localhost INET domain sockets are a last resort for platforms that don't support something better. They are the least secure method of communication since tools like tcpdump and Wireshark can tap into them. On the other hand, this makes them easiest to debug.</p> <h2>KNOWN ISSUES</h2>
<p>These are issues known to the developers at the time of this writing. Things change, so check back now and then.</p> <h3>Cygwin</h3>
<p>CygWin seems to have a problem with <b>socketpair()</b> and <b>exec()</b>. When an exec'd process closes, any data on sockets created with <b>socketpair()</b> is not flushed. From irc.perl.org channel #poe:</p>

<pre>  &lt;dngnand&gt;   Sounds like a lapse in cygwin's exec implementation.
              It works ok under Unix-ish systems?
  &lt;jdeluise2&gt; yes, it works perfectly
  &lt;jdeluise2&gt; but, if we just use POE::Pipe::TwoWay-&gt;new(&quot;pipe&quot;)
              it always works fine on cygwin
  &lt;jdeluise2&gt; by the way, it looks like the reason is that
              POE::Pipe::OneWay works because it tries to make a
              pipe first instead of a socketpair
  &lt;jdeluise2&gt; this socketpair problem seems like a long-standing
              one with cygwin, according to searches on google,
              but never been fixed.
</pre> <h3>MacOS 9</h3>
<p>IO::Pipely supports MacOS 9 for historical reasons. It's unclear whether anyone still uses MacPerl, but the support is cheap since pipes and sockets there have many of the same caveats as they do on Windows.</p> <h3>Symbol::gensym</h3>
<p>IO::Pipely uses <b>Symbol::gensym()</b> instead of autovivifying file handles. The main reasons against <b>gensym()</b> have been stylistic ones so far. Meanwhile, <b>gensym()</b> is compatible farther back than handle autovivification.</p> <h3>Windows</h3>
<p>ActiveState and Strawberry Perl don't support <b>pipe()</b> or UNIX <b>socketpair()</b>. Localhost Internet sockets are used for everything there, including one-way pipes.</p>
<p>For one-way pipes, the unused socket directions are shut down to avoid sending data the wrong way through them. Use <b>socketpairly()</b> instead.</p> <h2>BUGS</h2>
<p>The functions implemented here die outright upon failure, requiring eval{} around their calls.</p>
<p>The following conduit types are currently unsupported because nobody has needed them so far. Please submit a request (and/or a patch) if any of these is needed:</p>

<pre>  UNIX socket()
  INET-domain socketpair()
  IPv4-specific localhost sockets
  IPv6-specific localhost sockets
</pre> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>IO::Pipely is copyright 2000-2021 by Rocco Caputo. All rights reserved. IO::Pipely is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>HISTORY</h2>
<p>IO::Pipely is a spin-off of the POE project's portable pipes. Earlier versions of the code have been tested and used in production systems for over a decade.</p>
