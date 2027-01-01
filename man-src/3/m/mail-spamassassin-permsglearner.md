---
title: "Mail::SpamAssassin::PerMsgLearner(3)"
name: "mail-spamassassin-permsglearner"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-permsglearner/"
description: "Mail::SpamAssassin::PerMsgLearner – per-message status (spam or not-spam)"
---

<p>Mail::SpamAssassin::PerMsgLearner – per-message status (spam or not-spam)</p> <h2>SYNOPSIS</h2>
<pre><code>  my $spamtest = Mail::SpamAssassin-&gt;new({
    'rules_filename'      =&gt; '/etc/spamassassin.rules',
    'userprefs_filename'  =&gt; $ENV{HOME}.'/.spamassassin/user_prefs'
  });
  my $mail = $spamtest-&gt;parse();
  my $status = $spamtest-&gt;learn($mail,$id,$isspam,$forget);
  my $didlearn = $status-&gt;did_learn();
  $status-&gt;finish();</code></pre><h2>DESCRIPTION</h2>
<p>The Mail::SpamAssassin learn() method returns an object of this class. This object encapsulates all the per-message state for the learning process.</p> <h2>METHODS</h2>
<dl> 
<dt>$didlearn = $status-&gt;<b>did_learn()</b></dt> 
<dd>Returns 1 if the message was learned from or forgotten successfully.</dd> 
<dt>$status-&gt;<b>finish()</b></dt> 
<dd>Finish with the object.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>Mail::SpamAssassin</b>(3) <b><a href="/docs/linux/man/1-spamassassin/">spamassassin</a></b>(1)</p>
