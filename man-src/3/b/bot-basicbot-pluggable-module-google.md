---
title: "Bot::BasicBot::Pluggable::Module::Google(3)"
name: "bot-basicbot-pluggable-module-google"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bot-basicbot-pluggable-module-google/"
description: "Bot::BasicBot::Pluggable::Module::Google – searches Google for terms and spellings"
---

<p>Bot::BasicBot::Pluggable::Module::Google – searches Google for terms and spellings</p> <h2>VERSION</h2>
<p>version 1.30</p> <h2>IRC USAGE</h2>
<dl> 
<dt>google &lt;terms&gt;</dt> 
<dd>Returns Google hits for the terms given.</dd> 
<dt>spell &lt;term&gt;</dt> 
<dd>Returns a Google spelling suggestion for the term given.</dd>
</dl> <h2>VARS</h2>
<p>To set module variables, use Bot::BasicBot::Pluggable::Module::Vars.</p>
<dl> 
<dt>google_key</dt> 
<dd>A valid Google API key is required for lookups.</dd> 
<dt>languages</dt> 
<dd>Defaults to 'en'; a space-separated list of language restrictions.</dd> 
<dt>num_results</dt> 
<dd>Defaults to 3; the number of Google search results to return (maximum 10).</dd> 
<dt>require_addressing</dt> 
<dd>Defaults to 1; whether you need to address the bot for Google searches.</dd>
</dl> <h2>REQUIREMENTS</h2>
<p>Net::Google</p>
<p>&lt;http://www.google.com/apis/&gt;</p> <h2>AUTHOR</h2>
<p>Mario Domgoergen &lt;mdom@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
