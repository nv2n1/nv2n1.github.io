---
title: "Bot::BasicBot::Pluggable::Module::Title(3)"
name: "bot-basicbot-pluggable-module-title"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bot-basicbot-pluggable-module-title/"
description: "Bot::BasicBot::Pluggable::Module::Title – speaks the title of URLs mentioned"
---

<p>Bot::BasicBot::Pluggable::Module::Title – speaks the title of URLs mentioned</p> <h2>VERSION</h2>
<p>version 1.30</p> <h2>IRC USAGE</h2>
<p>None. If the module is loaded, the bot will speak the titles of all URLs mentioned.</p> <h2>VARS</h2>
<dl> 
<dt>asciify</dt> 
<dd>Defaults to 1; whether or not we should convert all titles to ascii from Unicode</dd> 
<dt>ignore_re</dt> 
<dd>If set to a nonempty string, ignore URLs matching this re</dd>
</dl> <h2>REQUIREMENTS</h2>
<p>URI::Title</p>
<p>URI::Find::Simple</p> <h2>AUTHOR</h2>
<p>Mario Domgoergen &lt;mdom@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
