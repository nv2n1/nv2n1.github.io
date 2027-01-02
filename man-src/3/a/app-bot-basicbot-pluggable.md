---
title: "App::Bot::BasicBot::Pluggable(3)"
name: "app-bot-basicbot-pluggable"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-bot-basicbot-pluggable/"
description: "App::Bot::BasicBot::Pluggable – Base class for bot applications"
---

<p>App::Bot::BasicBot::Pluggable – Base class for bot applications</p> <h2>VERSION</h2>
<p>version 1.30</p> <h2>SYNOPSIS</h2>
<pre><code>  my bot = App::Bot::BasicBot::Pluggable( modules =&gt; [ 'Karma' ] )
  $bot-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>This module is basically intended as base class for Bot::BasicBot::Pluggable frontends. It's attributes can be set by command line options or a configuration file.</p> <h2>ATTRIBUTES</h2>
<p>All subsequently listed attributes are documented in the manpage of bot-basicbot-pluggable. Just replace all dashes with underscores.</p>
<dl> 
<dt>server</dt> 
 
<dt>nick</dt> 
 
<dt>charset</dt> 
 
<dt>password</dt> 
 
<dt>port</dt> 
 
<dt>list_modules</dt> 
 
<dt>list_stores</dt> 
 
<dt>loglevel</dt> 
 
<dt>logconfig</dt> 
 
<dt>configfile</dt> 
 
<dt>module</dt> 

</dl> <h2>METHODS</h2> <h3>run</h3>
<p>If list_modules or list_stores are set to a true value, the according list is printed to stdout. Otherwise the run method of the bot specified by the bot_class method is called.</p> <h2>AUTHOR</h2>
<p>Mario Domgoergen &lt;mdom@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself</p>
