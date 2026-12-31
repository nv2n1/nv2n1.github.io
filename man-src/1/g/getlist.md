---

title: "getlist(1)"
name: "getlist"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getlist/"
description: "getlist – Get a list from an NNTP server"
---

<p>getlist – Get a list from an NNTP server</p> <h2>SYNOPSIS</h2>
<pre><code>getlist [-AR] [-h host] [-p port] [list [pattern [types]]]</code></pre><h2>DESCRIPTION</h2>
<p><b>getlist</b> obtains a list from an NNTP server and sends it to standard output. <i>list</i> may be one of &quot;active&quot; (which is the default value), &quot;active.times&quot;, &quot;distrib.pats&quot;, or &quot;newsgroups&quot;. &quot;active&quot; contains a list of all newsgroups carried by the server with the high and low article numbers in the group, and the group status field. &quot;active.times&quot; is a list of newsgroups, their creation times (in seconds since epoch), and the creator of the group. &quot;distrib.pats&quot; is a list of relevant distributions and the newsgroups they apply to. &quot;newsgroups&quot; is a list of newsgroups along with their short descriptions.</p>
<p>For more information on the formats of these files, see <a href="/docs/linux/man/5-active/">active</a>(5), <a href="/docs/linux/man/5-active-times/">active.times</a>(5), <a href="/docs/linux/man/5-distrib-pats/">distrib.pats</a>(5) and <a href="/docs/linux/man/5-newsgroups/">newsgroups</a>(5).</p>
<p>The listing files other than the <i>active</i> file are common extensions to the NNTP protocol and may not be available on all servers. For instance, &quot;counts&quot; &quot;distributions&quot;, &quot;headers&quot;, &quot;moderators&quot;, &quot;motd&quot;, &quot;overview.fmt&quot; and &quot;subscriptions&quot;, amongst others, may be available. Moreover, a <i>uwildmat</i> pattern <i>pattern</i> may also be usable for some of these listing files.</p>
<p>For more information on the formats of these files, see <a href="/docs/linux/man/5-distributions/">distributions</a>(5), <a href="/docs/linux/man/5-moderators/">moderators</a>(5), <a href="/docs/linux/man/5-motd-news/">motd.news</a>(5) and <a href="/docs/linux/man/5-subscriptions/">subscriptions</a>(5). The overview fields obtained with &quot;overview.fmt&quot; are the ones for which the overview database is consistent (see <i>extraoverviewadvertised</i> in <i>inn.conf</i> for more information). The list obtained with &quot;headers&quot; contains the fields that can be retrieved using the HDR command (<i>pattern</i> can then be either &quot;msgid&quot; or &quot;range&quot;). The list obtained with &quot;counts&quot; is like the &quot;active&quot; one except that the number of articles in a newsgroup is mentioned just before the flag of this newsgroup.</p>
<p>The <i>pattern</i> parameter may be used with a <i>list</i> value of &quot;active&quot;, &quot;active.times&quot; or &quot;newsgroups&quot; to limit the output. If given, only entries corresponding to newsgroups that match the <i>uwildmat</i> pattern <i>pattern</i> will be printed.</p>
<p>If the <i>list</i> parameter is &quot;active&quot;, a third parameter, <i>types</i>, may also be used to restrict the list. If given, only entries corresponding to newsgroups with a newsgroup mode found in <i>types</i> will be printed. For example, a <i>types</i> value of &quot;y&quot; would only show unmoderated groups, and a <i>types</i> value of &quot;ym&quot; would show all unmoderated and moderated groups but not aliased groups or groups that disallow postings.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b></dt> 
<dd>Try to authenticate using the username and password information in <a href="/docs/linux/man/5-passwd-nntp/">passwd.nntp</a>(5) before issuing the LIST command.</dd> 
<dt><b>-h</b> <i>host</i></dt> 
<dd>Connect to the server <i>host</i> rather than to the value of <i>server</i> in <i>inn.conf</i> or the value of the NNTPSERVER environment variable.</dd> 
<dt><b>-p</b> <i>port</i></dt> 
<dd>Connect to the port <i>port</i>, which is by default &quot;119&quot;.</dd> 
<dt><b>-R</b></dt> 
<dd>Try to switch to <b>nnrpd</b> with a MODE READER command before issuing the LIST request. It can be useful in case a feeding access exists for the news server: more information can be retrieved from <b>nnrpd</b>, compared with <b>innd</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command will obtain the one-line descriptions of all newsgroups found on UUNET:</p>

<pre>    getlist -h news.uu.net newsgroups
</pre>
<p>The following command will show the active file entries for all moderated comp.* groups on the default server:</p>

<pre>    getlist active 'comp.*' m
</pre>
<p>The following command lists all groups where local postings are permitted, are moderated or aliased:</p>

<pre>    getlist active '*' ym=
</pre>
<p>Note that the wildcard character &quot;*&quot; has to be quoted by simple quotes to protect it from the shell.</p> <h2>HISTORY</h2>
<p>Written by Landon Curt Noll &lt;chongo@toad.com&gt; for InterNetNews. Rewritten in POD by Russ Allbery &lt;eagle@eyrie.org&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-active/">active</a>(5), <a href="/docs/linux/man/5-active-times/">active.times</a>(5), <a href="/docs/linux/man/5-distrib-pats/">distrib.pats</a>(5), <a href="/docs/linux/man/5-distributions/">distributions</a>(5), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), libinn_uwildmat(3), <a href="/docs/linux/man/5-moderators/">moderators</a>(5), <a href="/docs/linux/man/5-motd-news/">motd.news</a>(5), <a href="/docs/linux/man/5-newsgroups/">newsgroups</a>(5), <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8), <a href="/docs/linux/man/5-passwd-nntp/">passwd.nntp</a>(5), <a href="/docs/linux/man/5-subscriptions/">subscriptions</a>(5).</p>
