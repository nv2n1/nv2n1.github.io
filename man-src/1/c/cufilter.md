---
title: "cufilter(1)"
name: "cufilter"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cufilter/"
description: "cufilter – Filter emails through Mail::CheckUser"
---

<p>cufilter – Filter emails through Mail::CheckUser</p> <h2>SYNOPSIS</h2>
<p>Add the following lines to your ~/.procmailrc:</p><pre><code>  # Filter mail through Mail::CheckUser
  :0f
  | /usr/bin/cufilter</code></pre><h2>DESCRIPTION</h2>
<p>When email messages are filtered through this program using the procmail settings as outlined in the SYNOPSYS, the email address in the &quot;From:&quot; header is passed through Mail::CheckUser to ensure validity. If there is a problem with the email address, the &quot;Subject:&quot; header is modified to show which email address failed along with the failure reason. No messages are lost, but it provides an easy way for the mail client to organize, sort, or filter based on the subject tweaks.</p> <h2>EXAMPLES</h2>
<p>Lets say a spammer sends a message with the following headers:</p>

<pre>  From: god@heaven.org
  To: you@host.com
  Subject: Happy Pill
</pre>
<p>Then the new headers might change to the following:</p>

<pre>  From: god@heaven.org
  To: you@host.com
  Subject: [CU!god@heaven.org!DNS failure: SERVFAIL] Happy Pill
</pre>
<p>This makes it easy to filter for mail clients.</p> <h2>INSTALL</h2>
<p>This file can be installed into /usr/bin/cufilter and is intended to be utilized through the procmail functionality by adding the following lines to your ~/.procmailrc configuration.</p>

<pre>  # Filter mail through Mail::CheckUser
  :0f
  | /usr/bin/cufilter
</pre> <h2>AUTHORS</h2>
<p>Rob Brown bbb@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003 Rob Brown bbb@cpan.org. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>$Id: cufilter,v 1.3 2003/09/18 15:36:26 hookbot Exp $</p> <h2>SEE ALSO</h2>
<p><b>Mail::CheckUser</b>(3), <b><a href="/docs/linux/man/1-procmail/">procmail</a></b>(1).</p>
