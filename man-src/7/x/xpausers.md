---
title: "xpausers(7)"
name: "xpausers"
section: "7"
letter: "x"
url: "/docs/linux/man/7-xpausers/"
description: "XPAUsers – Distinguishing Users"
---

<p><b>XPAUsers - Distinguishing Users</b></p> <h2>SYNOPSIS</h2>
<p>XPA normally distinguishes between users on a given host, but it is possible to send data to access points belonging to other users.</p><h2>DESCRIPTION</h2>
<p>A single XPA name service typically serves all users on a given machine. Two users can register the same XPA access points on the same machine without conflict, because the user's username is registered with each access point and, by default, programs such as xpaget and xpaset only process access points of the appropriate user. For example:</p>

<pre>  XPA xpa1 gs 838e2f67:1262 eric
  XPA xpa2 gs 838e2f67:1266 eric
  XPA xpa1 gs 838e2f67:2523 john
  XPA xpa2 gs 838e2f67:2527 john
</pre>
<p>Here the users &quot;eric&quot; and &quot;john&quot; both have registered the access points xpa1 and xpa2. When either &quot;john&quot; or &quot;eric&quot; retrieves information from xpa1, they will process only the access point registered in their user name.</p>
<p>If you want to access another user's XPA access points on a single machine, use the -u [user] option on xpaset, xpaget, etc. For example, if eric executes:</p>

<pre>  xpaget -u john xpa1
</pre>
<p>he will access John's xpa1 access point.Use &quot;*&quot; to access all users on a given machine:</p>

<pre>  xpaget -u &quot;*&quot; xpa1
</pre>
<p>Note that the XPA Environment Variable XPA_NSUSERS can be used to specify the default list of users to process:</p>

<pre>  setenv XPA_NSUSERS &quot;eric,john&quot;
</pre>
<p>will cause access points from both &quot;eric&quot; and &quot;john&quot; to be processed by default.</p> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
