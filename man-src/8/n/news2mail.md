---
title: "news2mail(8)"
name: "news2mail"
section: "8"
letter: "n"
url: "/docs/linux/man/8-news2mail/"
description: "news2mail – Channel script to gateway news into e-mails"
---

<p>news2mail – Channel script to gateway news into e-mails</p> <h2>SYNOPSIS</h2>
<pre><code>news2mail</code></pre><h2>DESCRIPTION</h2>
<p><b>news2mail</b> runs as a channel process underneath <b>innd</b>. It is set up as channel feed in <i>newsfeeds</i>, with different mailing-lists as funnel entries pointing to it (see below); <b>news2mail</b> expects the token of an article followed by a sequence of list names.</p>
<p><b>news2mail</b> uses the configuration file <i>pathetc</i>/news2mail.cf to map mailing-list names to e-mail addresses. <b>news2mail</b> causes the mail transport agent (usually <b>sendmail</b>, as set in the <i>mta</i> parameter in <i>inn.conf</i>) to queue the messages for later delivery (to avoid DOS attacks by mass postings). You must run &quot;sendmail -q&quot; periodically to get the queue processed.</p>
<p>If the gatewaying is being set up with a software like Mailman which has the feature of pulling and posting news articles on its own, you should just rely on that feature (and grant Mailman read and post access to the newsgroup), and do not use <b>news2mail</b> at all. It will indeed save you the time of configuring it correctly and investigating possible circular loops or rejects.</p>
<p>There is also another possibility to gate a newsgroup to a mailing-list, that is making the newsgroup a moderated newsgroup, and setting the Mailman list address as the moderator address of the newsgroup in the <a href="/docs/linux/man/5-moderators/">moderators</a>(5) configuration file, and having everything go through Mailman. In this setup, Mailman can even be used as a moderation interface.</p> <h2>CONFIGURATION FILE</h2>
<p>The configuration file format is simple: comments (starting with a hash sign &quot;#&quot;) and blank lines are ignored. All other lines have two or three fields on them. The first is the list name and is what <b>innd</b> uses (i.e. the site field of the entry in the <i>newsfeeds</i> file). The second field is the actual e-mail address to send the article to. The third field is optional: it sets the envelope-from address (for instance a list member's address; if not set, it defaults to the &quot;news&quot; user).</p>
<p>In e-mail messages, the To header field body will have the mailing-list address (i.e. the second field). Besides, <b>news2mail</b> strips most article header fields from the article before mailing.</p>
<p>In <i>newsfeeds</i>, the channel feed should look like:</p>

<pre>    news2mail!:!*:Ac,Tc,Wn*:&lt;pathbin&gt;/news2mail
</pre>
<p>and for each mailing-list, you only have to add to <i>newsfeeds</i> an entry list like:</p>

<pre>    list-big-red-ants/lists.ucsd.edu\
        :!*,rec.pets.red-ants\
        :Ap,Tm:news2mail!
</pre>
<p>Please note the use of &quot;Ap&quot; and the exclusion of the list owner domain to protect the list from feeding back new arrivals from the list. The site name used in the <i>newfeeds</i> entry for a mailing-list (above &quot;list-big-red-ants&quot;) must be the same as the first field in an entry in <i>news2mail.cf</i>. For instance:</p>

<pre>    # newsfeeds-name   list-to-address      [list-sender-address]
    list-big-red-ants  ants@lists.ucsd.edu  news+ants@news.server.org
</pre> <h2>FILES</h2>
<dl> 
<dt><i>pathbin</i>/news2mail</dt> 
<dd>The Perl program itself used to gateway news into e-mails.</dd> 
<dt><i>pathetc</i>/news2mail.cf</dt> 
<dd>The configuration file which specifies the mapping to use for gatewaying.</dd>
</dl> <h2>BUGS</h2>
<p>The <b>news2mail</b> program is set up as a funnelled channel in <i>newsfeeds</i>, implying multiple matches should be handled as one - and multiple matching funnelled feeds will result in a single call to the script. Therefore, since only one mail is sent, crossposts are not currently properly handled as for the envelope-from address (which then defaults to the &quot;news&quot; user).</p> <h2>HISTORY</h2>
<p><b>news2mail</b> was written by Brian Kantor in 1998. This man page was written by James Brister and converted to POD by Julien Elie. The third optional field in <i>news2mail.cf</i> was added by D. Stussy in 2008.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-innd/">innd</a>(8), <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5).</p>
