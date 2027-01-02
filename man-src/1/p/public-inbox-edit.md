---
title: "public-inbox-edit(1)"
name: "public-inbox-edit"
section: "1"
letter: "p"
url: "/docs/linux/man/1-public-inbox-edit/"
description: "public-inbox-edit – destructively edit messages in a public inbox"
---

<p>public-inbox-edit – destructively edit messages in a public inbox</p> <h2>SYNOPSIS</h2>
<pre><code>        public-inbox-edit -m MESSAGE-ID --all|INBOX_DIR
        public-inbox-edit -F RAW_FILE --all|INBOX_DIR [.. INBOX_DIR]</code></pre><h2>DESCRIPTION</h2>
<p>public-inbox-edit allows editing messages in a given inbox to remove sensitive information. It is only intended as a last resort, as it will cause discontiguous git history and draw more attention to the sensitive data in mirrors.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--all</dt> 
<dd>Edit the message in all inboxes configured in ~/.public-inbox/config. This is an alternative to specifying individual inboxes directories on the command-line.</dd> 
<dt>-m MESSAGE-ID</dt> 
<dd>Edits the message corresponding to the given &quot;MESSAGE-ID&quot;. If the &quot;MESSAGE-ID&quot; is ambiguous, &quot;--force&quot; or using the &quot;--file&quot; of the original will be required.</dd> 
<dt>-F FILE</dt> 
<dd>Edits the message corresponding to the Message-ID: header and content given in &quot;FILE&quot;. This requires the unmodified raw message, and the contents of &quot;FILE&quot; will not itself be modified. This is useful if a Message-ID is ambiguous due to filtering/munging rules or other edits.</dd> 
<dt>--force</dt> 
<dd>Forcibly perform the edit even if Message-ID is ambiguous.</dd> 
<dt>--raw</dt> 
<dd>Do not perform &quot;From &quot; line escaping. By default, this generates a mboxrd variant file to detect unpurged messages in the new mbox. This makes sense if your configured &quot;publicinbox.mailEditor&quot; is a regular editor and not something like &quot;mutt -f&quot;</dd>
</dl> <h2>CONFIGURATION</h2>
<dl> 
<dt>publicinbox.mailEditor</dt> 
<dd>The command to perform the edit with. An example of this would be &quot;mutt -f&quot;, and the user would then use the facilities in <b><a href="/docs/linux/man/1-mutt/">mutt</a></b>(1) to edit the mail. This is useful for editing attachments or Base64-encoded emails which are more difficult to edit with a normal editor (configured via &quot;GIT_EDITOR&quot;, &quot;VISUAL&quot; or &quot;EDITOR&quot;). <p>Default: none</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>GIT_EDITOR / VISUAL / EDITOR</dt> 
<dd>public-inbox-edit will fall back to using one of these variables (in that order) if &quot;publicinbox.mailEditor&quot; is unset.</dd> 
<dt>PI_CONFIG</dt> 
<dd>The default config file, normally &quot;~/.public-inbox/config&quot;. See <b>public-inbox-config</b>(5)</dd>
</dl> <h2>LIMITATIONS</h2>
<p>Only v2 repositories are supported.</p>
<p>This is safe to run while normal inbox writing tools (<b>public-inbox-mda</b>(1), <b>public-inbox-watch</b>(1), <b>public-inbox-learn</b>(1)) are active.</p>
<p>Running this in parallel with <b>public-inbox-xcpdb</b>(1) or &quot;public-inbox-index --reindex&quot; can lead to errors or edited data remaining indexed.</p>
<p>Incremental <b>public-inbox-index</b>(1) (without &quot;--reindex&quot;) is fine.</p>
<p>Keep in mind this is a last resort, as it will be disruptive to anyone using <b><a href="/docs/linux/man/1-git/">git</a></b>(1) to mirror the inbox being edited.</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>public-inbox-purge</b>(1)</p>
