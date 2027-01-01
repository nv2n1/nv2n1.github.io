---
title: "spamassassin-maint(8)"
name: "spamassassin-maint"
section: "8"
letter: "s"
url: "/docs/linux/man/8-spamassassin-maint/"
description: "spamassassin-maint – perform spamassassin maintenance tasks"
---

<p>spamassassin-maint – perform spamassassin maintenance tasks</p> <h2>DESCRIPTION</h2>
<p>spamassassin-maint performs periodic spamassassin maintainance, including executing <b>sa-update</b> and <b>sa-compile.</b> It is typically executed via the spamassassin-maintenance.timer timer or cron.</p>
<p>spamassassin-maint takes no options</p>
 <h2>RETURN VALUE</h2>
<p>The program generates no output and exits with a zero status if successful. If unsuccessful, it prints the output of <b>spamassassin --lint</b> and exits with a nonzero status.</p> <h2>FILES</h2>
<pre><i>/etc/spamassassin/</i>	Sitewide spamassassin configuration
<i>/etc/default/spamassassin</i>	environment for this and other spamassassin programs
<i>/var/lib/spamassassin/</i>	Directory containing downloaded updates and compiled spamassassin rules</pre> <h2>AUTHOR</h2>
<p>spamassassin-maint was written for Debian by Noah Meyerhans &lt;noahm@debian.org&gt;</p> <h2>HISTORY</h2>
<p>Much of the content of spamassassin-maint originated with spamassassin's daily cron script, originally written by Duncan Findlay &lt;duncf@debian.org&gt; and subsequently modified by Noah Meyerhans &lt;noahm@debian.org&gt;. It was converted to a standalone program to facilitate its use outside of cron.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-spamassassin/">spamassassin</a></b>(1), <b>spamd</b>(8), <b><a href="/docs/linux/man/1-sa-compile/">sa-compile</a></b>(1), <b><a href="/docs/linux/man/1-sa-update/">sa-update</a></b>(1).</p>
