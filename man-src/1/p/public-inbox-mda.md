---
title: "public-inbox-mda(1)"
name: "public-inbox-mda"
section: "1"
letter: "p"
url: "/docs/linux/man/1-public-inbox-mda/"
description: "public-inbox-mda – mail delivery agent for public-inbox"
---

<p>public-inbox-mda – mail delivery agent for public-inbox</p> <h2>SYNOPSIS</h2>
<pre><code>  public-inbox-mda &lt;/path/to/RFC2822_message</code></pre><h2>DESCRIPTION</h2>
<p>Mail Delivery Agent (MDA) for public-inbox installations. Each system user may have their own public-inbox instances. This may be invoked via <b><a href="/docs/linux/man/1-procmail/">procmail</a></b>(1) or similar tools.</p>
<p>By default, it relies on <b><a href="/docs/linux/man/1-spamc/">spamc</a></b>(1) for filtering mail, but may be disabled via &quot;publicinboxmda.spamcheck&quot; in <b>public-inbox-config</b>(5)</p> <h2>OPTIONS</h2>
<dl> 
<dt>--no-precheck</dt> 
<dd>By default, public-inbox-mda does some simple checks before invoking <b><a href="/docs/linux/man/1-spamc/">spamc</a></b>(1) since it is intended to receive mail before it goes to a mailing list. <p>However, some users prefer to use public-inbox-mda to mirror mailing lists. This option exists to support those users.</p> <p>Using this option, the following prechecks are disabled:</p>  <pre>  * multiple Message-IDs
  * non-existent Message-IDs
  * Message-IDs longer than 244 characters long
  * From: header shorter than 3 characters
  * Subject: header shorter than 2 characters
  * unusable Date: headers
  * inbox address specified in To: or Cc: header
    </pre> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>ORIGINAL_RECIPIENT</dt> 
<dd>The original recipient email address, set by the MTA. Postfix sets it by default, untested on other MTAs. <p>This does not have to be set if relying on &quot;publicinbox.$NAME.listid&quot; directives configured in <b>public-inbox-config</b>(5).</p> </dd> 
<dt>PI_CONFIG</dt> 
<dd>Per-user config file parseable by <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1). See <b>public-inbox-config</b>(5). <p>Default: ~/.public-inbox/config</p> </dd> 
<dt>PI_EMERGENCY</dt> 
<dd>emergency Maildir destination. <p>Default: ~/.public-inbox/emergency/</p> </dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013-2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1), <b>public-inbox-v1-format</b>(5)</p>
