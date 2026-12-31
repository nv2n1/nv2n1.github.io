---
title: "moderators(5)"
name: "moderators"
section: "5"
letter: "m"
url: "/docs/linux/man/5-moderators/"
description: "moderators – Submission addresses for moderated groups"
---

<p>moderators – Submission addresses for moderated groups</p> <h2>DESCRIPTION</h2>
<p>When an unapproved article is posted locally to a moderated newsgroup, it is not passed off to <b>innd</b> for normal handling; instead, it is sent via e-mail to the submission address for that newsgroup. The submission address is determined using this configuration file.</p>
<p>The file <i>pathetc</i>/moderators is a list of associations between <i>uwildmat</i> patterns matching newsgroups and the submission address for those newsgroups. Blank lines and lines starting with a number sign (&quot;#&quot;) are ignored. All other lines should consist of two fields separated by a colon:</p>

<pre>    &lt;pattern&gt;:&lt;address&gt;
</pre>
<p>The first field is a <i>uwildmat</i> pattern matching the group or groups to which this line applies. The first matching line is used, so more specific patterns should be listed before general patterns.</p>
<p>The second field, the submission address, should be a simple e-mail address with one exception: at most one &quot;%s&quot; may occur anywhere in the address. If present, it will be replaced by the name of the newsgroup, with all periods in the name changed to dashes (&quot;-&quot;). If there is a literal &quot;%&quot; in the submission address, it must be written as &quot;%%&quot;, even if not followed by an &quot;s&quot;.</p>
<p>With the &quot;%s&quot; syntax, periods are converted to dashes for historical reasons, from back in the days when periods in the local part of addresses were not always handled correctly. It's probably no longer necessary, but so much now depends on it that it can't be easily changed.</p>
<p>It's intended that the sample <i>moderators</i> file included in the INN distribution always be sufficient for all world-wide newsgroups. The hosts behind &quot;moderators.isc.org&quot; have graciously volunteered to handle forwarding tasks for all world-wide newsgroups so that individual sites don't have to keep track of the submission addresses for moderated groups. The forwarding database used by &quot;moderators.isc.org&quot; is coordinated by &lt;moderators-request@isc.org&gt;; if you know of a world-wide newsgroup hierarchy that is not correctly handled by &quot;moderators.isc.org&quot;, please send the details to that address.</p>
<p>Given that, the only thing you should have to add to the sample file under normal circumstances are the forwarding addresses for local or limited-distribution moderated groups.</p>
<p>If this file doesn't exist, or if a post is made to a moderated group that has no matching entry in this file, <b>nnrpd</b> falls back on the value of <i>moderatormailer</i> set in <i>inn.conf</i> and, failing that, rejects the post.</p> <h2>EXAMPLES</h2>
<p>Here is a sample file:</p>

<pre>    example.important:announce@example.com
    example.*:%s@smtp.example.com
    *:%s@moderators.isc.org
</pre>
<p>Using the above file, postings to the moderated newsgroup in the left column below will be sent to the address shown in the right column below:</p>

<pre>    example.important   announce@example.com
    example.x-announce  example-x-announce@smtp.example.com
    alt.dev.null        alt-dev-null@moderators.isc.org
</pre>
<p>Note that periods are changed to dashes and dashes are left alone with the &quot;%s&quot; syntax, so two moderated newsgroups whose names differ only by changing a period to a dash would go to the same address. Such newsgroup pairs should therefore not be created.</p> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Rewritten in POD by Russ Allbery &lt;eagle@eyrie.org&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), libinn_uwildmat(3), <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8).</p>
