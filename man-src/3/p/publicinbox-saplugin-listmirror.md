---
title: "PublicInbox::SaPlugin::ListMirror(3)"
name: "publicinbox-saplugin-listmirror"
section: "3"
letter: "p"
url: "/docs/linux/man/3-publicinbox-saplugin-listmirror/"
description: "PublicInbox::SaPlugin::ListMirror – SpamAssassin plugin for mailing list mirrors"
---

<p>PublicInbox::SaPlugin::ListMirror – SpamAssassin plugin for mailing list mirrors</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin PublicInbox::SaPlugin::ListMirror</code></pre><p>Declare some mailing lists based on the expected List-Id value, expected servers, and mailing list address:</p><pre><code>  list_mirror List-Id &lt;foo.example.com&gt; *.example.com foo@example.com
  list_mirror List-Id &lt;bar.example.com&gt; *.example.com bar@example.com</code></pre><p>Bump the score for messages which come from unexpected servers:</p><pre><code>  header LIST_MIRROR_RECEIVED eval:check_list_mirror_received()
  describe LIST_MIRROR_RECEIVED Received does not match expected
  score LIST_MIRROR_RECEIVED 10</code></pre><p>Bump the score for messages which Bcc the list:</p><pre><code>  header LIST_MIRROR_BCC eval:check_list_mirror_bcc()
  describe LIST_MIRROR_BCC Mailing list was Bcc-ed
  score LIST_MIRROR_BCC 5</code></pre><h2>DESCRIPTION</h2>
<p>This plugin contains common functions to provide accurate, ongoing mirrors of existing mailing lists. It may be used independently of the rest of public-inbox, it does not depend on any public-inbox code, only SpamAssassin.</p> <h2>ADMINISTRATOR SETTINGS</h2>
<p>This plugin has no administrator settings, aside from the need to load it via &quot;loadplugin&quot; and enabling user rules &quot;allow_user_rules 1&quot;</p> <h2>USER SETTINGS</h2>
<dl> 
<dt>list_mirror HEADER HEADER_VALUE HOSTNAME_GLOB [LIST_ADDRESS]</dt> 
<dd>Declare a list based on an expected &quot;HEADER&quot; matching &quot;HEADER_NAME&quot; exactly coming from &quot;HOSTNAME_GLOB&quot;. &quot;LIST_ADDRESS&quot; is optional, but may specify the address of the mailing list being mirrored. <p>&quot;List-Id&quot; or &quot;X-Mailing-List&quot; are common values of &quot;HEADER&quot;</p> <p>An example of &quot;HEADER_VALUE&quot; is &quot;&lt;foo.example.org&gt;&quot; if &quot;HEADER&quot; is &quot;List-Id&quot;.</p> <p>&quot;HOSTNAME_GLOB&quot; may be a wildcard match for machines where mail can come from or an exact match.</p> <p>&quot;LIST_ADDRESS&quot; is only required if using the &quot;check_list_mirror_bcc&quot; eval rule</p> <p>&quot;list_mirror&quot; may be specified multiple times.</p> </dd>
</dl> <h2>EVAL FUNCTIONS</h2>
<dl> 
<dt>header LIST_MIRROR_RECEIVED <b>eval:check_list_mirror_received()</b></dt> 
<dd>The &quot;check_list_mirror_received&quot; function implements &quot;Received:&quot; header checking based on &quot;list_mirror&quot; configuration values. <p>This rule can be used to score and prevent messages from being injected directly into your mirror without going through the expected mailing list servers:</p>  <pre>  ifplugin PublicInbox::SaPlugin::ListMirror
    header LIST_MIRROR_RECEIVED eval:check_list_mirror_received()
    describe LIST_MIRROR_RECEIVED Received does not match expected
  endif
    </pre> </dd> 
<dt>header LIST_MIRROR_BCC <b>eval:check_list_mirror_bcc()</b></dt> 
<dd>The &quot;check_list_mirror_bcc&quot; function checks for Bcc to mailing lists declared with a &quot;LIST_ADDRESS&quot; via &quot;list_mirror&quot; <p>Spammers will often Bcc mailing lists; while it's uncommon and strange for valid messages to be Bcc-ed to any public mailing list. This rule allows users to assign a score to Bcc-ed messages</p>  <pre>  ifplugin PublicInbox::SaPlugin::ListMirror
    header LIST_MIRROR_BCC eval:check_list_mirror_bcc()
    describe LIST_MIRROR_BCC Mailing list was Bcc-ed
  endif
    </pre> </dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016-2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;http://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::SpamAssassin::Conf</p>
