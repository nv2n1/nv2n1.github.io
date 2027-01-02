---
title: "Bot::BasicBot::Pluggable::Module(3)"
name: "bot-basicbot-pluggable-module"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bot-basicbot-pluggable-module/"
description: "Bot::BasicBot::Pluggable::Module – base module for all BasicBot plugins"
---

<p>Bot::BasicBot::Pluggable::Module – base module for all BasicBot plugins</p> <h2>VERSION</h2>
<p>version 1.30</p> <h2>SYNOPSIS</h2>
<p>You MUST override help(), which MUST return help text for the module.</p><p>You MUST override at least said(), though it is preferred that you override the more specific seen(), admin(), told() and fallback() for cleaner code without relying on checks against $pri.</p><p>You MAY override chanjoin(), chanpart(), "userquit", "nick_change", "topic", "kicked" and tick().</p><p>You MAY return a response from said() to the event.</p><h2>DESCRIPTION</h2> <h3>Object Store</h3>
<p>Every pluggable module gets an object store to save variables in. Access this store using the get() and set() accessors. Do not access the store through any other means - the location of the store, and its method of storage, may change at any time:</p>

<pre>  my $count = $self-&gt;get(&quot;count&quot;);
  $self-&gt;set( count =&gt; $count + 1 );
</pre>
<p>Keys that begin &quot;user_&quot; are considered _USER_ variables, and can be changed by administrators in the IRC channel using Bot::BasicBot::Pluggable::Module::Vars. Don't use them as unchecked input data.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Standard &quot;new&quot; method, blesses a hash into the right class and puts any key/value pairs passed to it into the blessed hash. Calls &quot;init&quot; to load any internal or user variables you may have set in your module.</dd> 
<dt><b>init()</b></dt> 
<dd>Called as part of new class construction. May or may not be after server connection. Override this to do things when your module is added to the bot.</dd> 
<dt>config($config)</dt> 
<dd>Set every key in the hash reference $config to its default value if it is not already defined in the module store. In that case the value from the store is used to initialise the variable. Typically called in the module's init functions.</dd> 
<dt><b>start()</b></dt> 
<dd>Indicates that the module is added to the bot, and that the bot is connected to the IRC server. Do things here that need to be done after you're connected. <p>TODO - this method not yet implemented.</p> </dd> 
<dt><b>stop()</b></dt> 
<dd>Called just before your module is removed from the bot. Do cleanup here.</dd> 
<dt><b>bot()</b></dt> 
<dd>Returns the Bot::BasicBot::Pluggable bot we're running under.</dd> 
<dt>store</dt> 
<dd>Returns Bot::BasicBot::Pluggable::Store subclass used to store variables.</dd> 
<dt>get($name)</dt> 
<dd>Returns the value of a local variable from the object store.</dd> 
<dt>set($name =&gt; $value)</dt> 
<dd>Set a local variable into the object store.</dd> 
<dt>unset($name)</dt> 
<dd>Unsets a local variable - removes it from the store, not just &quot;undef&quot;s it.</dd> 
<dt>var($name, [$value])</dt> 
<dd>get() or set() a local variable from the module store.</dd> 
<dt>store_keys</dt> 
<dd>Returns a list of all keys in the object store.</dd> 
<dt>connected</dt> 
<dd>Called when the bot connects to the server. The return value is meaningless.</dd> 
<dt>chanjoin($message)</dt> 
<dd>Called when a user joins a channel.</dd> 
<dt>userquit($message)</dt> 
<dd>Called when a user client quits. See Bot::BasicBot for a description of the arguments.</dd> 
<dt>chanpart($message)</dt> 
<dd>Called when a user leaves a channel.</dd> 
<dt>topic($message)</dt> 
<dd>Called when the topic of a channel is changed. See Bot::BasicBot for a description of the arguments.</dd> 
<dt>kicked($message)</dt> 
<dd>Called when a user is kicked from a channel. See Bot::BasicBot for a description of the arguments.</dd> 
<dt>nick_change($message)</dt> 
<dd>When a user changes nicks, this will be called. See Bot::BasicBot for a description of the arguments.</dd> 
<dt>help</dt> 
<dd>Called when a user asks for help on a topic and thus should return some useful help text. For Bot::BasicBot::Pluggable, when a user asks the bot 'help', the bot will return a list of modules. Asking the bot 'help &lt;modulename&gt;' will call the &quot;help&quot; function of that module, passing in the first parameter the message object that represents the question.</dd> 
<dt>say($message)</dt> 
<dd>Passing through Bot::BasicBot, send messages without replying to a said():  <pre>  $self-&gt;say({ who =&gt; 'tom', body =&gt; 'boo', channel =&gt; 'msg' });
    </pre> </dd> 
<dt>reply($message, $body)</dt> 
<dd>Replies to the given message with the given text. Another passthrough to &quot;Bot::BasicBot&quot;. The message is used to pre-populate the reply, so it'll be in the same channel as the question, directed to the right user, etc.</dd> 
<dt>tell($nick | $channel, $message)</dt> 
<dd>Convenience method to send message to nick (privmsg) or channel (public):  <pre>  $self-&gt;tell('tom', &quot;hello there, fool&quot;);
  $self-&gt;tell('#sailors', &quot;hello there, sailor&quot;);
    </pre> </dd> 
<dt>said($message, $priority)</dt> 
<dd>This method is called whenever the bot sees something said. The first parameter is a Bot::BasicBot 'message' object, as passed to it's 'said' function - see those docs for further details. The second parameter is the priority of the message - all modules will have the 'said' function called up to 4 times, with priorities of 0, 1, 2, and 3. The first module to return a non-null value 'claims' the message, and the bot will reply to it with the value returned - unless the value is &quot;1&quot;, in which case the message is considered claimed (no other module will see it) but no reply will be issued. <p>The exception to this is the 0 priority, which a module MUST NOT respond to (any response will be ignored). This is so that all modules will at least see all messages. I suggest:</p>  <pre>  sub said {
    my ($self, $mess, $pri) = @_;
    my $body = $mess-&gt;{body};
    return unless ($pri == 2); # most common
    my ($command, $param) = split(/\s+/, $body, 2);
    $command = lc($command);
    # do something here
    return;       # allows other modules to see this message, or:
    return 1;     # &quot;eat&quot; the message, no other module sees it, no reply, or:
    return &quot;OK!&quot;; # &quot;eat&quot; the message and send a reply back to the user
  }
    </pre> <p>The preferred way, however, is to override one of the separate seen(), admin(), told() and fallback() methods, corresponding to priorities 0, 1, 2 and 3 in order - this will lead to nicer code. This approach is new, though, which is why it's not yet used in most of the shipped modules yet. It will eventually become the only thing to do, and I will deprecate said().</p> </dd> 
<dt>replied($message,$reply)</dt> 
<dd>This method is called every time a module returns an reply. The first argument is the original message and the second is the returned string. The return value of this method is actually discarded, so you can't do anything to prevent the message from being sent. This is mainly meant to log the bots activity.</dd> 
<dt>seen($message)</dt> 
<dd>Like said(); called if you don't override said(), but only for priority 0. <p>As it is called at priority 0, you cannot return a reply from this method.</p> </dd> 
<dt>admin($message)</dt> 
<dd>Like said(); called if you don't override said(), but only for priority 1.</dd> 
<dt>told($message)</dt> 
<dd>Like said(); called if you don't override said(), but only for priority 2.</dd> 
<dt>fallback($message)</dt> 
<dd>Like said(); called if you don't override said(), but only for priority 3.</dd> 
<dt>emoted($message, $priority)</dt> 
<dd>Called when a user emotes something in channel.</dd> 
<dt>tick</dt> 
<dd>Called every five seconds. It is probably worth having a counter and not responding to every single one, assuming you want to respond at all. The return value is ignored.</dd> 
<dt>authed($who)</dt> 
<dd>This is a convenient method that tries to check for the users authentication level via Auth.pm. It is exactly equivalent to  <pre>    $self-&gt;bot-&gt;module('Auth')
      and $self-&gt;bot-&gt;module('Auth')-&gt;authed($who);
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Mario Domgoergen &lt;mdom@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
