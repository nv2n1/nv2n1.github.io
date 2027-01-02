---
title: "AnyEvent::XMPP::TestClient(3)"
name: "anyevent-xmpp-testclient"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-testclient/"
description: "AnyEvent::XMPP::TestClient – XMPP Test Client for tests"
---

<p>AnyEvent::XMPP::TestClient – XMPP Test Client for tests</p>  <h2>DESCRIPTION</h2>
<p>This module is a helper module to ease the task of testing. If you want to run the developer test suite you have to set the environment variable &quot;NET_XMPP2_TEST&quot; to something like this:</p>

<pre>   NET_XMPP2_TEST=&quot;test_me@your_xmpp_server.tld:secret_password&quot;
</pre>
<p>Most tests will try to connect two accounts, so please take a server that allows two connections from the same IP.</p>
<p>If you also want to run the MUC tests (see AnyEvent::XMPP::Ext::MUC) you also need to setup the environment variable &quot;NET_XMPP2_TEST_MUC&quot; to contain the domain of a MUC service:</p>

<pre>   NET_XMPP2_TEST_MUC=&quot;conference.your_xmpp_server.tld&quot;
</pre>
<p>If you see some tests fail and want to know more about the protocol flow you can enable the protocol debugging output by setting &quot;NET_XMPP2_TEST_DEBUG&quot; to '1':</p>

<pre>   NET_XMPP2_TEST_DEBUG=1
</pre>
<p>(NOTE: You will only see the output of this by running a single test)</p>
<p>If one of the tests takes longer than the preconfigured 20 seconds default timeout in your setup you can set &quot;NET_XMPP2_TEST_TIMEOUT&quot;:</p>

<pre>   NET_XMPP2_TEST_TIMEOUT=60  # for a 1 minute timeout
</pre> <h2>CLEANING UP</h2>
<p>If the tests went wrong somewhere or you interrupted the tests you might want to delete the accounts from the server manually, then run:</p>

<pre>   perl t/z_*_unregister.t
</pre> <h2>MANUAL TESTING</h2>
<p>If you just want to run a single test yourself, just execute the register test before doing so:</p>

<pre>   perl t/z_00_register.t
</pre>
<p>And then you could eg. run:</p>

<pre>   perl t/z_03_iq_auth.t
</pre> <h2>METHODS</h2> <h3>new (%args)</h3>
<p>Following arguments can be passed in %args:</p> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
