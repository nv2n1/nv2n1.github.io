---
title: "App::KGB::Client::Fake(3)"
name: "app-kgb-client-fake"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-kgb-client-fake/"
description: "App::KGB::Client::Fake – Fake KGB client"
---

<p>App::KGB::Client::Fake – Fake KGB client</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::KGB::Client::Fake;
    my $client = App::KGB::Client::Fake(
        # common App::KGB::Client parameters
        repo_id =&gt; 'my-repo',
        ...
    );
    $client-&gt;process;</code></pre><h2>DESCRIPTION</h2>
<p><b>App::KGB::Client::Fake</b> generates a fake commit. It is useful when testing client-server communication separately from SCM setup. See <b><a href="/docs/linux/man/1-kgb-client/">kgb-client</a></b>(1)'s &quot;--fake&quot; option.</p> <h2>CONSTRUCTOR</h2> <h3><b>new</b> ()</h3>
<p>Standard constructor. Accepts no arguments.</p> <h2>FIELDS</h2>
<p>None.</p> <h2>METHODS</h2>
<dl> 
<dt>describe_commit</dt> 
<dd>The first time this method is called, it returns an instance of App::KGB::Commit containing random information. <p>All subsequential invocations return <b>undef</b>.</p> </dd>
</dl>
