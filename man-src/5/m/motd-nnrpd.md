---
title: "motd.nnrpd(5)"
name: "motd-nnrpd"
section: "5"
letter: "m"
url: "/docs/linux/man/5-motd-nnrpd/"
description: "motd.news – Message of the day information for feeders or readers"
---

<p>motd.news – Message of the day information for feeders or readers</p> <h2>DESCRIPTION</h2>
<p>Two files, found in <i>pathetc</i>, contain local information for news feeders or news readers in a free-form format. The entire files are returned verbatim to any client that issues the LIST MOTD command. This might be used for new information, notification of upcoming downtime, or similar purposes.</p>
<p>These files are named <i>motd.innd</i> (for news feeders) and <i>motd.nnrpd</i> (for news readers); they are used by <b>innd</b> and <b>nnrpd</b>, respectively.</p>
<p>Make sure that these files are encoded in UTF-8. They should also be &quot;dot-stuffed&quot;, that is to say that a line beginning with a dot should have that dot doubled.</p>
<p>Be aware that use of the LIST MOTD command is not widespread (though documented in RFC 6048) and most news clients will never ask for this file.</p>
<p>If one or both of these files are missing, it is not an error. The server will just send the client the appropriate response for an unmaintained <i>motd.innd</i> or <i>motd.nnrpd</i> file.</p>
<p>On a fresh INN install, samples for these files are installed in <i>pathetc</i>; you will therefore find in <i>motd.innd.sample</i> and <i>motd.nnrpd.sample</i> a few examples of messages that can be communicated to news clients.</p> <h2>HISTORY</h2>
<p>Rewritten in POD by Russ Allbery &lt;eagle@eyrie.org&gt; for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5).</p>
