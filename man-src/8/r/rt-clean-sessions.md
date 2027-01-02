---
title: "rt-clean-sessions(8)"
name: "rt-clean-sessions"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rt-clean-sessions/"
description: "rt-clean-sessions – clean old and duplicate RT sessions"
---

<p>rt-clean-sessions – clean old and duplicate RT sessions</p> <h2>SYNOPSIS</h2>
<pre><code>     rt-clean-sessions [--debug] [--older &lt;NUM&gt;[H|D|M|Y]] [--skip-user] [--all]
     rt-clean-sessions
     rt-clean-sessions --debug
     rt-clean-sessions --older 10D
     rt-clean-sessions --debug --older 1M
     rt-clean-sessions --older 10D --skip-user
     rt-clean-sessions --all</code></pre><h2>DESCRIPTION</h2>
<p>Script cleans RT sessions from DB or dir with sessions data. Leaves in DB only one session per RT user and sessions that aren't older than specified (see options).</p>
<p>Script is safe because data in the sessions is temporary and can be deleted.</p> <h2>OPTIONS</h2>
<dl> 
<dt>older</dt> 
<dd>Date interval in the &quot;&lt;NUM&gt;[&lt;unit&gt;]&quot; format. Default unit is D(ays), H(our), M(onth) and Y(ear) are also supported. <p>For example: &quot;rt-clean-sessions --older 1M&quot; would delete all sessions that are older than 1 month.</p> </dd> 
<dt>skip-user</dt> 
<dd>By default only one session per user left in the DB, so users that have sessions on multiple computers or in different browsers will be logged out. Use this option to avoid this.</dd> 
<dt>all</dt> 
<dd>Use this option to clean all sessions.</dd> 
<dt>debug</dt> 
<dd>Turn on debug output.</dd>
</dl> <h2>NOTES</h2>
<p>Functionality similar to this is implemented in html/Elements/SetupSessionCookie ; however, that does not guarantee that a session will be removed from disk and database soon after the timeout expires. This script, if run from a cron job, will ensure that the timed out sessions are actually removed from disk; the Mason component just ensures that the old sessions are not reusable before the cron job gets to them.</p>
