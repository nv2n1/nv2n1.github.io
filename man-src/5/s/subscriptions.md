---
title: "subscriptions(5)"
name: "subscriptions"
section: "5"
letter: "s"
url: "/docs/linux/man/5-subscriptions/"
description: "subscriptions – Default recommended subscriptions"
---

<p>subscriptions – Default recommended subscriptions</p> <h2>DESCRIPTION</h2>
<p>The <i>pathetc</i>/subscriptions file contains a list of newsgroups that is returned by the NNTP command LIST SUBSCRIPTIONS.</p>
<p>Clients that support this command usually send it the first time they connect to a new news server. They use the returned list to initialize the list of subscribed newsgroups. The <i>subscriptions</i> file therefore should contain groups intended for new users, for testing, or that contain FAQs and other useful information for first-time Usenet users.</p>
<p>The syntax of the <i>subscriptions</i> file is trivial; it is a simple list of newsgroup names, one per line. The order of newsgroups may be significant; the news reading client may present the groups in that order to the user.</p>
<p>Be aware that use of the LIST SUBSCRIPTIONS command is not widespread (though documented in RFC 6048) and most news clients will never ask for this file.</p> <h2>EXAMPLE</h2>
<p>A typical <i>subscriptions</i> file may look like:</p>

<pre>    news.announce.newusers
    news.newusers.questions
    local.test
    local.general
    local.talk
    misc.test
    misc.test.moderated
    news.answers
    news.announce.newgroups
</pre>
<p>This gives the client the FAQs and question newsgroup for new users first, then a local newsgroup for testing and various commonly-read local discussion groups, followed by the world-wide test groups, all the FAQs, and announcements of new world-wide newsgroups. If there is a local new users group, one might want to list it first.</p> <h2>HISTORY</h2>
<p>Written by Bettina Fink &lt;laura@hydrophil.de&gt; for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8).</p>
