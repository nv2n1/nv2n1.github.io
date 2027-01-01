---
title: "App::KGB::Client::RelayMsg(3)"
name: "app-kgb-client-relaymsg"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-kgb-client-relaymsg/"
description: "App::KGB::Client::RelayMsg – Simple message relay KGB client"
---

<p>App::KGB::Client::RelayMsg – Simple message relay KGB client</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::KGB::Client::RelayMsg;
    my $client = App::KGB::Client::RelayMsg-&gt;new(
        # common App::KGB::Client parameters
        repo_id =&gt; 'my-repo',
        ...
        relay_message =&gt; "It's alive!",
    );
    $client-&gt;process;</code></pre><h2>DESCRIPTION</h2>
<p><b>App::KGB::Client::RelayMsg</b> passes a simple text message to the bot to put on IRC. It is useful for notifications not connected with a source repository like bug submission etc.</p>
<p>See also <b><a href="/docs/linux/man/1-kgb-client/">kgb-client</a></b>(1)'s &quot;--relay-msg&quot; option.</p> <h2>CONSTRUCTOR</h2> <h3><b>new</b> ()</h3>
<p>Standard constructor. Accepts no arguments.</p> <h2>FIELDS</h2>
<dl> 
<dt><b>relay_message</b> <i>message</i> (<b>mandatory</b>)</dt> 
<dd>The message to relay.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>process</dt> 
<dd>Overrides App::KGB::Client's process method.</dd>
</dl>
