---
title: "at.deny(5)"
name: "at-deny"
section: "5"
letter: "a"
url: "/docs/linux/man/5-at-deny/"
description: "at.allow, at.deny – determine who can submit jobs via at or batch"
---

<p>at.allow, at.deny – determine who can submit jobs via at or batch</p> <h2>DESCRIPTION</h2>
<p>The <i>/etc/at.allow</i> and <i>/etc/at.deny</i> files determine which user can submit commands for later execution via <b><a href="/docs/linux/man/1-at/">at</a></b>(1) or <b><a href="/docs/linux/man/1-batch/">batch</a></b>(1)<b>.</b></p>
<p>The format of the files is a list of usernames, one on each line. Whitespace is not permitted.</p>
<p>If the file <i>/etc/at.allow</i> exists, only usernames mentioned in it are allowed to use <b>at</b>.</p>
<p>If <i>/etc/at.allow</i> does not exist, <i>/etc/at.deny</i> is checked, every username not mentioned in it is then allowed to use <b>at</b>.</p>
<p>An empty <i>/etc/at.deny</i> means that every user may use <b>at</b>.</p>
<p>If neither exists, only the superuser is allowed to use at.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-at/">at</a></b>(1), <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8), <b><a href="/docs/linux/man/1-crontab/">crontab</a></b>(1), <b><a href="/docs/linux/man/8-atd/">atd</a></b>(8).</p>
