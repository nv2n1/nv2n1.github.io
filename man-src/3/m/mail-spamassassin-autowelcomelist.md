---
title: "Mail::SpamAssassin::AutoWelcomelist(3)"
name: "mail-spamassassin-autowelcomelist"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-autowelcomelist/"
description: "Mail::SpamAssassin::AutoWelcomelist – auto-welcomelist handler for SpamAssassin"
---

<p>Mail::SpamAssassin::AutoWelcomelist – auto-welcomelist handler for SpamAssassin</p> <h2>SYNOPSIS</h2>
<pre><code>  (see Mail::SpamAssassin)</code></pre><h2>DESCRIPTION</h2>
<p>Mail::SpamAssassin is a module to identify spam using text analysis and several internet-based realtime blocklists.</p>
<p>This class is used internally by SpamAssassin to manage the automatic welcomelisting functionality. Please refer to the &quot;Mail::SpamAssassin&quot; documentation for public interfaces.</p> <h2>METHODS</h2>
<dl> 
<dt>$meanscore = awl-&gt;check_address($addr, $originating_ip, $signedby);</dt> 
<dd>This method will return the mean score of all messages associated with the given address, or undef if the address hasn't been seen before. <p>If <b>$originating_ip</b><b></b> is supplied, it will be used in the lookup.</p> </dd> 
<dt>awl-&gt;<b>count()</b>;</dt> 
<dd>This method will return the count of messages used in determining the welcomelist correction.</dd> 
<dt>awl-&gt;add_score($score);</dt> 
<dd>This method will add half the score to the current entry. Half the score is used, so that repeated use of the same From and IP address combination will gradually reduce the score.</dd> 
<dt>awl-&gt;add_known_good_address($addr);</dt> 
<dd>This method will add a score of -100 to the given address -- effectively &quot;bootstrapping&quot; the address as being one that should be welcomelisted.</dd> 
<dt>awl-&gt;add_known_bad_address($addr);</dt> 
<dd>This method will add a score of 100 to the given address -- effectively &quot;bootstrapping&quot; the address as being one that should be blocklisted.</dd>
</dl>
