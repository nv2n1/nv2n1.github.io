---
title: "Mail::SpamAssassin::Plugin::AccessDB(3)"
name: "mail-spamassassin-plugin-accessdb"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-accessdb/"
description: "Mail::SpamAssassin::Plugin::AccessDB – check message against Access Database"
---

<p>Mail::SpamAssassin::Plugin::AccessDB – check message against Access Database</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin     Mail::SpamAssassin::Plugin::AccessDB
  header   ACCESSDB  eval:check_access_database('/etc/mail/access.db')
  describe ACCESSDB  Message would have been caught by accessdb
  tflags   ACCESSDB  userconf
  score    ACCESSDB  2</code></pre><h2>DESCRIPTION</h2>
<p>Many MTAs support access databases, such as Sendmail, Postfix, etc. This plugin does similar checks to see whether a message would have been flagged.</p>
<p>The rule returns false if an entry isn't found, or the entry has a RHS of <i>OK</i> or <i>SKIP</i>.</p>
<p>The rule returns true if an entry exists and has a RHS of <i>REJECT</i>, <i>ERROR</i>, or <i>DISCARD</i>.</p>
<p>Note: only the first word (split on non-word characters) of the RHS is checked, so &quot;error:5.7.1:...&quot; means &quot;ERROR&quot;.</p>
<p><b>AccessDB Pointers:</b></p>

<pre>  http://www.faqs.org/docs/securing/chap22sec178.html
  http://www.postfix.org/access.5.html
</pre>
