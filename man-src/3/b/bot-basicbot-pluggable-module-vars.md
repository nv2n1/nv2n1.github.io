---
title: "Bot::BasicBot::Pluggable::Module::Vars(3)"
name: "bot-basicbot-pluggable-module-vars"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bot-basicbot-pluggable-module-vars/"
description: "Bot::BasicBot::Pluggable::Module::Vars – change internal module variables"
---

<p>Bot::BasicBot::Pluggable::Module::Vars – change internal module variables</p> <h2>VERSION</h2>
<p>version 1.30</p> <h2>SYNOPSIS</h2>
<p>Bot modules have variables that they can use to change their behaviour. This module, when loaded, gives people who are logged in and authenticated the ability to change these variables from the IRC interface. The variables that are set are in the object store, and begin "user_", so:</p><pre><code>  !set Module foo bar</code></pre><p>will set the store key 'user_foo' to 'bar' in the 'Module' module.</p><h2>IRC USAGE</h2>
<dl> 
<dt>!set &lt;module&gt; &lt;variable&gt; &lt;value&gt;</dt> 
<dd>Sets the variable to value in a given module. Module must be loaded.</dd> 
<dt>!unset &lt;module&gt; &lt;variable&gt;</dt> 
<dd>Unsets a variable (deletes it entirely) for the current load of the module.</dd> 
<dt>!vars &lt;module&gt;</dt> 
<dd>Lists the variables and their current values in a module.</dd>
</dl> <h2>AUTHOR</h2>
<p>Mario Domgoergen &lt;mdom@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
