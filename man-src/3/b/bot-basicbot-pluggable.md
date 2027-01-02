---
title: "Bot::BasicBot::Pluggable(3)"
name: "bot-basicbot-pluggable"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bot-basicbot-pluggable/"
description: "Bot::BasicBot::Pluggable – extended simple IRC bot for pluggable modules"
---

<p>Bot::BasicBot::Pluggable – extended simple IRC bot for pluggable modules</p> <h2>VERSION</h2>
<p>version 1.30</p> <h2>SYNOPSIS</h2>
<h3>Creating the bot module</h3><pre><code>  # with all defaults.
  my $bot = Bot::BasicBot-&gt;new();
  # with useful options. pass any option
  # that's valid for Bot::BasicBot.
my $bot = Bot::BasicBot::Pluggable-&gt;new(
    channels =&gt; ["#bottest"],
    server   =&gt; "irc.example.com",
    port     =&gt; "6667",
    nick      =&gt; "pluggabot",
    alt_nicks =&gt; ["pbot", "pluggable"],
    username  =&gt; "bot",
    name      =&gt; "Yet Another Pluggable Bot",
    ignore_list =&gt; [qw(hitherto blech muttley)],
);</code></pre><h3>Running the bot (simple)</h3><p>There's a shell script installed to run the bot.</p><pre><code>  $ bot-basicbot-pluggable --nick MyBot --server irc.perl.org</code></pre><p>Then connect to the IRC server, /query the bot, and set a password. See Bot::BasicBot::Pluggable::Module::Auth for further details.</p><h3>Running the bot (advanced)</h3><p>There are two useful ways to create a Pluggable bot. The simple way is:</p><pre><code>  # Load some useful modules.
  my $infobot_module = $bot-&gt;load("Infobot");
  my $google_module  = $bot-&gt;load("Google");
  my $seen_module    = $bot-&gt;load("Seen");
  # Set the Google key (see http://www.google.com/apis/).
  $google_module-&gt;set("google_key", "some google key");
  $bot-&gt;run();</code></pre><p>The above lets you run a bot with a few modules, but not change those modules during the run of the bot. The complex, but more flexible, way is as follows:</p><pre><code>  # Load the Loader module.
  $bot-&gt;load('Loader');
  # run the bot.
  $bot-&gt;run();</code></pre><p>This is simpler but needs further setup once the bot is joined to a server. The Loader module lets you talk to the bot in-channel and tell it to load and unload other modules. The first one you'll want to load is the 'Auth' module, so that other people can't load and unload modules without permission. Then you'll need to log in as an admin and change the default password, per the following /query:</p><pre><code>  !load Auth
  !auth admin julia
  !password julia new_password
  !auth admin new_password</code></pre><p>Once you've done this, your bot is safe from other IRC users, and you can tell it to load and unload other installed modules at any time. Further information on module loading is in Bot::BasicBot::Pluggable::Module::Loader.</p><pre><code>  !load Seen
  !load Google
  !load Join</code></pre><p>The Join module lets you tell the bot to join and leave channels:</p><pre><code>  &lt;botname&gt;, join #mychannel
  &lt;botname&gt;, leave #someotherchannel</code></pre><p>The perldoc pages for the various modules will list other commands.</p><h2>DESCRIPTION</h2>
<p>Bot::BasicBot::Pluggable started as Yet Another Infobot replacement, but now is a generalised framework for writing infobot-type bots that lets you keep each specific function separate. You can have separate modules for factoid tracking, 'seen' status, karma, googling, etc. Included default modules are below. Use &quot;perldoc Bot::BasicBot::Pluggable::Module::&lt;module name&quot;&gt; for help on their individual terminology.</p>

<pre>  Auth    - user authentication and admin access.
  DNS     - host lookup (e.g. nslookup and dns).
  Google  - search Google for things.
  Infobot - handles infobot-style factoids.
  Join    - joins and leaves channels.
  Karma   - tracks the popularity of things.
  Loader  - loads and unloads modules as bot commands.
  Seen    - tells you when people were last seen.
  Title   - gets the title of URLs mentioned in channel.
  Vars    - changes module variables.
</pre>
<p>The way the Pluggable bot works is very simple. You create a new bot object and tell it to load various modules (or, alternatively, load just the Loader module and then interactively load modules via an IRC /query). The modules receive events when the bot sees things happen and can, in turn, respond. See &quot;perldoc Bot::BasicBot::Pluggable::Module&quot; for the details of the module API.</p> <h2>METHODS</h2>
<dl> 
<dt>new(key =&gt; value, ...)</dt> 
<dd>Create a new Bot. Except of the additional attributes loglevel and logconfig identical to the &quot;new&quot; method in Bot::BasicBot. Please refer to their accessor for documentation.</dd> 
<dt>load($module)</dt> 
<dd>Load a module for the bot by name from &quot;./ModuleName.pm&quot; or &quot;./modules/ModuleName.pm&quot; in that order if one of these files exist, and falling back to &quot;Bot::BasicBot::Pluggable::Module::$module&quot; if not.</dd> 
<dt>reload($module)</dt> 
<dd>Reload the module $module - equivalent to unloading it (if it's already loaded) and reloading it. Will stomp the old module's namespace - warnings are expected here. Not totally clean - if you're experiencing odd bugs, restart the bot if possible. Works for minor bug fixes, etc.</dd> 
<dt>unload($module)</dt> 
<dd>Removes a module from the bot. It won't get events any more.</dd> 
<dt>module($module)</dt> 
<dd>Returns the handler object for the loaded module $module. Used, e.g., to get the 'Auth' handler to check if a given user is authenticated.</dd> 
<dt>modules</dt> 
<dd>Returns a list of the names of all loaded modules as an array.</dd> 
<dt>available_modules</dt> 
<dd>Returns a list of all available modules whether loaded or not</dd> 
<dt>add_handler($handler_object, $handler_name)</dt> 
<dd>Adds a handler object with the given name to the queue of modules. There is no order specified internally, so adding a module earlier does not guarantee it'll get called first. Names must be unique.</dd> 
<dt>remove_handler($handler_name)</dt> 
<dd>Remove a handler with the given name.</dd> 
<dt>store</dt> 
<dd>Returns the bot's object store; see Bot::BasicBot::Pluggable::Store.</dd> 
<dt>log</dt> 
<dd>Logs all of its argument to loglevel info. Please do not use this function in new code, it's simple provided as fallback for old modules.</dd> 
<dt>loglevel</dt> 
<dd>Returns the bots loglevel or sets it if an argument is supplied. It expects trace, debug, info, warn, error or fatal as value.</dd> 
<dt>logconfig</dt> 
<dd>Returns the bot configuration file for logging. Please refer to Log::Log4perl::Config for the configurations files format. Setting this to a different file after calling <b>init()</b> has no effect. <p>Returns or set</p> </dd> 
<dt>dispatch($method_name, $method_params)</dt> 
<dd>Call the named $method on every loaded module with that method name.</dd> 
<dt>help</dt> 
<dd>Returns help for the ModuleName of message 'help ModuleName'. If no message has been passed, return a list of all possible handlers to return help for.</dd> 
<dt>run</dt> 
<dd>Runs the bot. POE core gets control at this point; you're unlikely to get it back.</dd>
</dl> <h2>BUGS</h2>
<p>During the &quot;make&quot;, &quot;make test&quot;, &quot;make install&quot; process, POE will moan about its kernel not being run. This is a &quot;Bot::BasicBot problem&quot;, apparently. Reloading a module causes warnings as the old module gets its namespace stomped. Not a lot you can do about that. All modules must be in Bot::Pluggable::Module:: namespace. Well, that's not really a bug.</p> <h2>REQUIREMENTS</h2>
<p>Bot::BasicBot::Pluggable is based on POE, and really needs the latest version. Because POE is like that sometimes. You also need POE::Component::IRC. Oh, and Bot::BasicBot. Some of the modules will need more modules, e.g. Google.pm needs Net::Google. See the module docs for more details.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>David Precious (BIGPRESH) &lt;davidp@preshweb.co.uk&gt;</p>
<p>I am merely the current maintainer; however, the AUTHOR heading is traditional.</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Mario Domgoergen &lt;mdom@cpan.org&gt;</li> <li>Tom Insam &lt;tom@jerakeen.org&gt;</li> <li>David Precious &lt;davidp@preshweb.co.uk&gt;</li> <li>Mike Eldridge &lt;diz@cpan.org&gt;</li>
</ul> <h2>CREDITS</h2>
<p>Bot::BasicBot was written initially by Mark Fowler, and worked on heavily by Simon Kent, who was kind enough to apply some patches we needed for Pluggable. Eventually. Oh, yeah, and I stole huge chunks of docs from the Bot::BasicBot source too. I spent a lot of time in the mozbot code, and that has influenced my ideas for Pluggable. Mostly to get round its awfulness.</p>
<p>Various people helped with modules. Convert was almost ported from the infobot code by blech. But not quite. Thanks for trying... blech has also put a lot of effort into the chump.cgi &amp; chump.tem files in the examples/ folder, including some /inspired/ calendar evilness.</p>
<p>And thanks to the rest of #2lmc who were my unwilling guinea pigs during development. And who kept suggesting totally stupid ideas for modules that I then felt compelled to go implement. Shout.pm owes its existence to #2lmc.</p>
<p>Thanks to Mike Eldridge (DIZ), maintainer until 2016, for kindly transferring maintainership to me, BIGPRESH, so I can keep this useful bot framework alive.</p> <h2>SEE ALSO</h2>
<ul> <li>POE</li> <li>POE::Component::IRC</li> <li>Bot::BasicBot</li> <li>Infobot: http://www.infobot.org/</li> <li>Mozbot: http://www.mozilla.org/projects/mozbot/</li>
</ul>
