---
title: "AnyEvent::IRC(3)"
name: "anyevent-irc"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-irc/"
description: "AnyEvent::IRC – An event based IRC protocol client API"
---

<p>AnyEvent::IRC – An event based IRC protocol client API</p> <h2>VERSION</h2>
<p>Version 0.97</p> <h2>SYNOPSIS</h2>
<p>Using the simplistic AnyEvent::IRC::Connection:</p><pre><code>   use AnyEvent;
   use AnyEvent::IRC::Connection;
   my $c = AnyEvent-&gt;condvar;
   my $con = new AnyEvent::IRC::Connection;
   $con-&gt;connect ("localhost", 6667);
   $con-&gt;reg_cb (
      connect =&gt; sub {
         my ($con) = @_;
         $con-&gt;send_msg (NICK =&gt; 'testbot');
         $con-&gt;send_msg (USER =&gt; 'testbot', '*', '0', 'testbot');
      },
      irc_001 =&gt; sub {
         my ($con) = @_;
         print "$_[1]-&gt;{prefix} says I'm in the IRC: $_[1]-&gt;{params}-&gt;[-1]!\n";
         $c-&gt;broadcast;
      }
   );
   $c-&gt;wait;</code></pre><p>Using the more sophisticated AnyEvent::IRC::Client:</p><pre><code>   use AnyEvent;
   use AnyEvent::IRC::Client;
   my $c = AnyEvent-&gt;condvar;
   my $timer;
   my $con = new AnyEvent::IRC::Client;
   $con-&gt;reg_cb (registered =&gt; sub { print "I'm in!\n"; });
   $con-&gt;reg_cb (disconnect =&gt; sub { print "I'm out!\n"; $c-&gt;broadcast });
   $con-&gt;reg_cb (
      sent =&gt; sub {
         my ($con) = @_;
         if ($_[2] eq 'PRIVMSG') {
            print "Sent message!\n";
            $timer = AnyEvent-&gt;timer (
               after =&gt; 1,
               cb =&gt; sub {
                  undef $timer;
                  $con-&gt;disconnect ('done')
               }
            );
         }
      }
   );
   $con-&gt;send_srv (
      PRIVMSG =&gt; 'elmex',
      "Hello there I'm the cool AnyEvent::IRC test script!"
   );
   $con-&gt;connect ("localhost", 6667, { nick =&gt; 'testbot' });
   $c-&gt;wait;
   $con-&gt;disconnect;</code></pre><h2>DESCRIPTION</h2>
<p>The AnyEvent::IRC module consists of AnyEvent::IRC::Connection, AnyEvent::IRC::Client and AnyEvent::IRC::Util. AnyEvent::IRC is just a module that holds this overview over the other modules.</p>
<p>AnyEvent::IRC can be viewed as toolbox for handling IRC connections and communications. It won't do everything for you, and you still need to know a few details of the IRC protocol.</p>
<p>AnyEvent::IRC::Client is a more highlevel IRC connection that already processes some messages for you and will generated some events that are maybe useful to you. It will also do PING replies for you, manage channels a bit, nicknames and CTCP.</p>
<p>AnyEvent::IRC::Connection is a lowlevel connection that only connects to the server and will let you send and receive IRC messages. AnyEvent::IRC::Connection does not imply any client behaviour, you could also use it to implement an IRC server.</p>
<p>Note that these modules use AnyEvent as it's IO event subsystem. You can integrate them into any application with a event system that AnyEvent has support for (eg. Gtk2 or Event).</p> <h2>EXAMPLES</h2>
<p>See the samples/ directory for some examples on how to use AnyEvent::IRC.</p> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex@ta-sa.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>AnyEvent::IRC::Util</p>
<p>AnyEvent::IRC::Connection</p>
<p>AnyEvent::IRC::Client</p>
<p>AnyEvent</p>
<p>RFC 1459 - Internet Relay Chat: Client Protocol</p>
<p>RFC 2812 - Internet Relay Chat: Client Protocol</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-net-irc3 at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=AnyEvent-IRC&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc AnyEvent::IRC
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/AnyEvent-IRC&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/AnyEvent-IRC&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=AnyEvent-IRC&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/AnyEvent-IRC&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Marc Lehmann for the new AnyEvent module!</p>
<p>And these people have helped to work on AnyEvent::IRC:</p>

<pre>   * Maximilian Gass - Added support for ISUPPORT and CASEMAPPING.
   * Zaba            - Thanks for the useful input about IRC.
   * tokuhirom       - Thanks for patches for the kick event.
   * Kazuhiro Osawa  - Thanks for the documentation fix.
   * Angel Abad      - Thanks for the spelling fixes.
   * Lee Aylward     - Thanks for bug spotting and fixing.
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006-2009 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
