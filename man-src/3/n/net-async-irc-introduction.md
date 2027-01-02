---
title: "Net::Async::IRC::Introduction(3)"
name: "net-async-irc-introduction"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-async-irc-introduction/"
description: "Net::Async::IRC::Introduction – an introduction"
---

<p>Net::Async::IRC::Introduction – an introduction</p> <h2>INTRODUCTION</h2> <h3>Hello, World</h3>
<p>This first example is the &quot;hello world&quot; of IRC; a script that connects to the server and immediately sends a hello message to a preconfigured user.</p>
<p>This program starts with the usual boilerplate for any IO::Async-based program; namely loading the required modules and creating a containing IO::Async::Loop instance. It then constructs the actual Net::Async::IRC object and adds it to this containing loop. As these actions are standard to every program, they won't be repeated in later examples; just presumed to have already taken place:</p>

<pre>   use strict;
   use warnings;
   use Future::AsyncAwait;
   use IO::Async::Loop;
   use Net::Async::IRC;
   my $loop = IO::Async::Loop-&gt;new;
   my $irc = Net::Async::IRC-&gt;new;
   $loop-&gt;add( $irc );
</pre>
<p>Now this is created, we can move on to the specifics of this example. As it's a tiny example script, we'll just hard-code the parameters for the message. A larger program of course would read these from somewhere better - a config file, commandline arguments, etc...</p>

<pre>   my $SERVER = &quot;irc.example.net&quot;;
   my $NICK = &quot;MyNick&quot;;
   my $TARGET = &quot;TargetNick&quot;;
</pre>
<p>Finally we can connect to the IRC server and send the message:</p>

<pre>   await $irc-&gt;login(
      host =&gt; $SERVER,
      nick =&gt; $NICK,
   );
   await $irc-&gt;do_PRIVMSG(
      target =&gt; $TARGET,
      text   =&gt; &quot;Hello, World&quot;
   );
</pre>
<p>The program calls &quot;login&quot; in Net::Async::IRC, which connects the client to the given IRC server and logs in as the given nick. This method returns a Future instance to represent its eventual completion, giving us an easy way to sequence further code after it. After login is complete, the next task is simply to send the message. This is done with the &quot;PRIVMSG&quot; IRC command as wrapped by &quot;do_PRIVMSG&quot; in Net::Async::IRC. This takes the message target name and text string.</p>
<p>The trailing call to &quot;get&quot; in Future makes the script stop here waiting for this chain of futures to actually complete. Without this, the returned future would simply be lost (as the &quot;then&quot; in Future method appears in void context), and the second stage of code within it would probably never get called. In later examples we'll see other techniques, but for now every constructed future will simply be forced by calling &quot;get&quot; on it. If either of these stages fails, it will cause the &quot;get&quot; call to throw an exception instead.</p>
<p>Once this is sent, the script terminates, closing its connection to the server.</p> <h3>Receiving Messages</h3>
<p>As a second example, lets now consider also how we handle messages that arrive from IRC.</p>

<pre>   $irc-&gt;configure(
      on_message_PRIVMSG =&gt; sub {
         my ( $irc, $message, $hints ) = @_;
         return unless $hints-&gt;{prefix_nick_folded} eq
                       $irc-&gt;casefold_name( $TARGET );
   
         print &quot;The user said: $hints-&gt;{text}\n&quot;;
      }
   );
   await $irc-&gt;login(
      host =&gt; $SERVER,
      nick =&gt; $NICK,
   );
   await $irc-&gt;do_PRIVMSG(
      target =&gt; $TARGET,
      text   =&gt; &quot;Hello, what's your name?&quot;
   );
   
   $loop-&gt;run;
</pre>
<p>Here we have used the &quot;configure&quot; method to attach an event handler to the &quot;on_message_PRIVMSG&quot; event. This handler code ignores any messages except from the user we are interested in, and simply prints the contents of those we are interested in to the terminal.</p>
<p>Like all IRC message handlers, this one is passed both the plain IRC message itself (in <i></i><i>$message</i><i></i> as an instance of Protocol::IRC::Message), and the hints hash (in <i></i><i>$hints</i><i></i> as a plain hash reference). While the code could operate on the message instance itself, this requries knowing that, in this case, the text field happens to be at &quot;$message-&gt;arg(1)&quot;. An easier and more powerful way to work on incoming messages is to use fields of the hint hash. In this case, the text comes in a field named simply &quot;text&quot;. In this case for &quot;PRIVMSG&quot; there aren't too many other fields of interest, but for some message types, especially server numeric replies, the hints hash will contain lots of additional detail parsed out of the raw message, so it's always worth looking there first. It's entirely reasonable for a program never to actually inspect the $message object itself; it is passed only for completeness, or in case the hints parsing has failed to recognise some server-extended detail about it and such raw access is required.</p>
<p>Having established this event handler, we can then log in and send a message to the target user, similar to the first example. Instead of stopping the script entirely afterwards, we need to ensure that the program keeps running after this initial start so it can continue to receive messages. To do that we enter the main &quot;run&quot; in IO::Async::Loop method, which will wait indefinitely, processing any events that are received.</p> <h3>Case-folded Names</h3>
<p>The use of the &quot;folded&quot; strings ensures that this code can correctly cope with any odd case-folding rules the IRC server has. By comparison, both of the following lines are incorrect, and may cause missed messages on some servers:</p>

<pre>   return unless $hints-&gt;{prefix_name} eq $TARGET;   # don't do this
   return unless lc $hints-&gt;{prefix_name} eq lc $TARGET;  # don't do this
</pre>
<p>The first does not case-fold the string at all, so will fail in the case of &quot;User&quot; vs &quot;user&quot;. The second attempts to solve this, but does not take account of the odd case-folding logic most IRC servers have, in which the characters &quot;[\]&quot; are &quot;uppercase&quot; versions of &quot;{|}&quot;. The &quot;casefold_name&quot; in Protocol::IRC method is provided as a server-aware alternative to &quot;lc()&quot;, which handles this. A correct implementation could be written:</p>

<pre>   return unless $irc-&gt;casefold_name( $hints-&gt;{prefix_name} ) eq
                 $irc-&gt;casefold_name( $TARGET );
</pre>
<p>However, since this is a very common pattern, the hints hash conveniently supplies already-folded strings for any name or nick fields it finds. Furthermore, as the case folded version of the target name won't change after startup, we could store that initially to save re-calculating it at every event:</p>

<pre>   await $irc-&gt;login(
      host =&gt; $SERVER,
      nick =&gt; $NICK,
   );
   my $target_folded = $irc-&gt;casefold_name( $TARGET );
   $irc-&gt;configure(
      on_message_PRIVMSG =&gt; sub {
         my ( undef, $message, $hints ) = @_;
         return unless $hints-&gt;{prefix_nick_folded} eq $target_folded;
         print &quot;The user said: $hints-&gt;{text}\n&quot;;
      }
   );
</pre> <h3>&quot;PRIVMSG&quot; vs &quot;text&quot; and CTCPs</h3>
<p>This example has used the basic &quot;on_message_PRIVMSG&quot; event. A better version would be to use &quot;on_message_text&quot; instead. This is a synthesized event created on receipt of either &quot;PRIVMSG&quot; or &quot;NOTICE&quot;, and itself handles details like &quot;CTCP&quot; parsing, freeing the user code from having to handle it). For example, the plain &quot;PRIVMSG&quot; event will get quite confused by an incoming &quot;CTCP ACTION&quot;, such as is created by most IRC clients by the &quot;/me&quot; command. Instead, we can handle that by attaching a handler specifically for &quot;CTCP ACTION&quot;:</p>

<pre>   $irc-&gt;configure(
      on_message_text =&gt; sub {
         my ( undef, $message, $hints ) = @_;
         return unless $hints-&gt;{prefix_nick_folded} eq $target_folded;
         print &quot;The user said: $hints-&gt;{text}\n&quot;;
      },
      on_message_ctcp_ACTION =&gt; sub {
         my ( undef, $message, $hints ) = @_;
         return unless $hints-&gt;{prefix_nick_folded} eq $target_folded;
         print &quot;The user acted: $hints-&gt;{ctcp_args}\n&quot;;
      },
   );
</pre>
<p>This second handlers is invoked on receipt of a &quot;PRIVMSG&quot; containing a &quot;CTCP ACTION&quot;. The first is only invoked on receipt of a plain &quot;PRIVMSG&quot; that doesn't contain a &quot;CTCP&quot; subcommand.</p> <h2>TODO</h2>
<p>Encodings</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
