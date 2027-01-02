---
title: "Bot::BasicBot::Pluggable::Module::Seen(3)"
name: "bot-basicbot-pluggable-module-seen"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bot-basicbot-pluggable-module-seen/"
description: "Bot::BasicBot::Pluggable::Module::Seen – track when and where people were seen"
---

<p>Bot::BasicBot::Pluggable::Module::Seen – track when and where people were seen</p> <h2>VERSION</h2>
<p>version 1.30</p> <h2>IRC USAGE</h2>
<dl> 
<dt>seen &lt;nick&gt;</dt> 
<dd>Find out when the last time a nick was seen and where.</dd> 
<dt>hide</dt> 
<dd>Hide yourself from the seen reporting.</dd> 
<dt>unhide</dt> 
<dd>Stops hiding yourself from the seen reporting.</dd>
</dl> <h2>VARS</h2>
<dl> 
<dt>allow_hiding</dt> 
<dd>Defaults to 1; whether or not a nick can hide themselves from seen status.</dd>
</dl> <h2>AUTHOR</h2>
<p>Mario Domgoergen &lt;mdom@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
