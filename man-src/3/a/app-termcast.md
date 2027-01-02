---
title: "App::Termcast(3)"
name: "app-termcast"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-termcast/"
description: "App::Termcast – broadcast your terminal sessions for remote viewing"
---

<p>App::Termcast – broadcast your terminal sessions for remote viewing</p> <h2>VERSION</h2>
<p>version 0.13</p> <h2>SYNOPSIS</h2>
<pre><code>  my $tc = App::Termcast-&gt;new(user =&gt; 'foo');
  $tc-&gt;run('bash');</code></pre><h2>DESCRIPTION</h2>
<p>App::Termcast is a client for the &lt;http://termcast.org/&gt; service, which allows broadcasting of a terminal session for remote viewing.</p> <h2>ATTRIBUTES</h2> <h3>host</h3>
<p>Server to connect to (defaults to noway.ratry.ru, the host for the termcast.org service).</p> <h3>port</h3>
<p>Port to use on the termcast server (defaults to 31337).</p> <h3>user</h3>
<p>Username to use (defaults to the local username).</p> <h3>password</h3>
<p>Password for the given user. The password is set the first time that username connects, and must be the same every subsequent time. It is sent in plaintext as part of the connection process, so don't use an important password here. Defaults to 'asdf' since really, a password isn't all that important unless you're worried about being impersonated.</p> <h3>bell_on_watcher</h3>
<p>Whether or not to send a bell to the terminal when a watcher connects or disconnects. Defaults to false.</p> <h3>timeout</h3>
<p>How long in seconds to use for the timeout to the termcast server. Defaults to 5.</p> <h2>METHODS</h2> <h3>establishment_message</h3>
<p>Returns the string sent to the termcast server when connecting (typically containing the username and password)</p> <h3>termsize_message</h3>
<p>Returns the string sent to the termcast server whenever the terminal size changes.</p> <h3>write_to_termcast $BUF</h3>
<p>Sends $BUF to the termcast server.</p> <h3>run @ARGV</h3>
<p>Runs the given command in the local terminal as though via &quot;system&quot;, but streams all output from that command to the termcast server. The command may be an interactive program (in fact, this is the most useful case).</p> <h2>TODO</h2>
<p>Use MooseX::SimpleConfig to make configuration easier.</p> <h2>BUGS</h2>
<p>No known bugs.</p>
<p>Please report any bugs to GitHub Issues at &lt;https://github.com/doy/app-termcast/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;http://termcast.org/&gt;</p> <h2>SUPPORT</h2>
<p>You can find this documentation for this module with the perldoc command.</p>

<pre>    perldoc App::Termcast
</pre>
<p>You can also look for information at:</p>
<ul> <li>MetaCPAN <p>&lt;https://metacpan.org/release/App-Termcast&gt;</p> </li> <li>Github <p>&lt;https://github.com/doy/app-termcast&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=App-Termcast&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/App-Termcast&gt;</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Jesse Luehrs.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
