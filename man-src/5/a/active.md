---
title: "active(5)"
name: "active"
section: "5"
letter: "a"
url: "/docs/linux/man/5-active/"
description: "active – List of newsgroups carried by the server"
---

<p>active – List of newsgroups carried by the server</p> <h2>DESCRIPTION</h2>
<p>The file <i>pathdb</i>/active lists the newsgroups carried by INN. This file is generally maintained using <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8) to create and remove groups, or by letting <a href="/docs/linux/man/8-controlchan/">controlchan</a>(8) do so on the basis of received control messages; this file is then updated and a backup stored in <i>pathdb</i>/active.old. Note that the <a href="/docs/linux/man/5-newsgroups/">newsgroups</a>(5) file normally contains the descriptions of the newsgroups carried by the news server.</p>
<p>The <i>active</i> file should not be edited directly without throttling <b>innd</b>, and must be reloaded using <b>ctlinnd</b> before <b>innd</b> is unthrottled. Editing it directly even with those precautions may make it inconsistent with the overview database and won't update <i>active.times</i>, so <b>ctlinnd</b> should be used to make modifications whenever possible.</p>
<p>Each newsgroup should be listed only once. Each line specifies one group. The order of groups does not matter. Within each newsgroup, received articles for that group are assigned monotonically increasing numbers as unique names. If an article is posted to newsgroups not mentioned in this file, those newsgroups are ignored.</p>
<p>If none of the newsgroups listed in the Newsgroups header field body of an article are present in this file, the article is either rejected (if <i>wanttrash</i> is false in <i>inn.conf</i>), or is filed into the newsgroup &quot;junk&quot; and, when &quot;Aj&quot; is not set in the <i>newsfeeds</i> feed pattern, only propagated to sites that receive the &quot;junk&quot; newsgroup (if <i>wanttrash</i> is true).</p>
<p>Each line of this file consists of four fields separated by a space:</p>

<pre>    &lt;name&gt; &lt;high&gt; &lt;low&gt; &lt;status&gt;
</pre>
<p>The first field is the name of the newsgroup. The newsgroup &quot;junk&quot; is special, as mentioned above. The newsgroup &quot;control&quot; and any newsgroups beginning with &quot;control.&quot; are also special; control messages are filed into a control.* newsgroup named after the type of control message if that group exists, and otherwise are filed into the newsgroup &quot;control&quot; (without regard to what newsgroups are listed in the Newsgroups header field body). If <i>mergetogroups</i> is set to true in <i>inn.conf</i>, newsgroups that begin with &quot;to.&quot; are also treated specially; see <a href="/docs/linux/man/8-innd/">innd</a>(8).</p>
<p>The second field is the highest article number that has been used in that newsgroup. The third field is the lowest article number in the group; this number is not guaranteed to be accurate, and should only be taken to be a hint. It is normally updated nightly as part of the expire process; see <a href="/docs/linux/man/8-news-daily/">news.daily</a>(8) and look for &quot;lowmark&quot; or &quot;renumber&quot; for more details. Note that because of article cancellations, there may be gaps in the numbering sequence. If the lowest article number is greater than the highest article number, then there are no articles in the newsgroup. In order to make it possible to update an entry in-place without rewriting the entire file, the second and third fields are padded out with leading zeros to make them a fixed width.</p>
<p>The fourth field contains one of the following status:</p>

<pre>    y         Local postings and articles from peers are allowed.
    m         The group is moderated and all postings must be approved.
    n         No local postings are allowed, only articles from peers.
    j         Articles from peers are filed in the junk group instead.
    x         No local postings, and articles from peers are ignored.
    =foo.bar  Articles are filed in the group foo.bar instead.
</pre>
<p>If a newsgroup has the &quot;j&quot; status, no articles will be filed in that newsgroup. Local postings are not accepted; if an article for that newsgroup is received from a remote site, and if it is not crossposted to some other valid group, it will be filed into the &quot;junk&quot; newsgroup instead. This is different than simply not listing the group, since the article will still be accepted and can be propagated to other sites, and the &quot;junk&quot; group can be made available to readers if wished.</p>
<p>If the &lt;status&gt; field begins with an equal sign, the newsgroup is an alias. Articles cannot be posted to that newsgroup, but they can be received from other sites. Any articles received from peers for that newsgroup are treated as if they were actually posted to the group named after the equal sign. Note that the Newsgroups header field of the articles is not modified. (Alias groups are typically used during a transition and are typically created manually with <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8).) An alias should not point to another alias.</p>
<p>Note that <i>readers.conf</i> can be configured so that local posts to newsgroups with status &quot;j&quot;, &quot;n&quot; or &quot;x&quot; are accepted.</p> <h2>MINIMAL ACTIVE FILE</h2>
<p>For <b>innd</b> to be able to start, the three groups &quot;control&quot;, &quot;control.cancel&quot; and &quot;junk&quot; need to be in the <i>active</i> file. Besides, if <i>mergetogroups</i> is set to true in <i>inn.conf</i>, the newsgroup &quot;to&quot; also needs to exist.</p>
<p>The minimal <i>active</i> file shipped with INN is:</p>

<pre>    control 0000000000 0000000001 n
    control.cancel 0000000000 0000000001 n
    control.checkgroups 0000000000 0000000001 n
    control.newgroup 0000000000 0000000001 n
    control.rmgroup 0000000000 0000000001 n
    junk 0000000000 0000000001 n
</pre>
<p>(Note that the second and the third field may differ if the news server has already been in use.)</p>
<p>There are more control.* pseudogroups here than needed by <b>innd</b> to start; the corresponding control messages will be filed into them. The &quot;n&quot; status is so that users cannot post directly to these groups (control messages should only be posted to the groups that they affect). If you do not want these groups to be visible to clients, do not delete them but simply hide them in <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5).</p>
<p>To create additional groups after the server is running, you can use &quot;ctlinnd newgroup&quot;. You can also synchronize your newsgroup list to that of another server by using <a href="/docs/linux/man/8-actsync/">actsync</a>(8) or get the <i>active</i> file of another NNTP server with <a href="/docs/linux/man/1-getlist/">getlist</a>(1). And do not forget to update your <i>newsgroups</i> file, which can be automatically done thanks to <b>docheckgroups</b> called with the <b>-u</b> flag.</p> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Converted to POD by Russ Allbery &lt;eagle@eyrie.org&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-active-times/">active.times</a>(5), <a href="/docs/linux/man/8-actsync/">actsync</a>(8), <a href="/docs/linux/man/8-controlchan/">controlchan</a>(8), <a href="/docs/linux/man/8-ctlinnd/">ctlinnd</a>(8), <a href="/docs/linux/man/8-docheckgroups/">docheckgroups</a>(8), <a href="/docs/linux/man/1-getlist/">getlist</a>(1), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/8-innd/">innd</a>(8), <a href="/docs/linux/man/8-mod-active/">mod-active</a>(8), <a href="/docs/linux/man/8-news-daily/">news.daily</a>(8), <a href="/docs/linux/man/5-newsgroups/">newsgroups</a>(5), <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5).</p>
