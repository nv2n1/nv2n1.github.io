---
title: "Mail::MIMEDefang::Antispam(3)"
name: "mail-mimedefang-antispam"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mimedefang-antispam/"
description: "Mail::MIMEDefang::Antispam – antispam related methods for email filters"
---

<p>Mail::MIMEDefang::Antispam – antispam related methods for email filters</p> <h2>DESCRIPTION</h2>
<p>Mail::MIMEDefang::Antispam are a set of methods that can be called from <i>mimedefang-filter</i> to check email messages with antispam softwares.</p> <h2>METHODS</h2>
<dl> 
<dt>spam_assassin_is_spam</dt> 
<dd>Method that scans a mmessage using SpamAssassin and returns True if the email message has been detected as spam.</dd> 
<dt>spam_assassin_check</dt> 
<dd>Method that scans a message using SpamAssassin and returns an array of four elements,</dd>
</dl> <ul> <li>Weight of message ('hits')</li> <li>Number of hits required before SA considers a message spam</li> <li>Comma separated list of symbolic test names that were triggered</li> <li>A 'report' string, detailing tests that failed and their weights</li>
</ul> 
<dl> 
<dt>spam_assassin_status</dt> 
<dd>Method that scans a mmessage using SpamAssassin and returns a &quot;Mail::SpamAssassin:PerMsgStatus&quot; object. The caller is responsible for calling the &quot;finish&quot; method.</dd> 
<dt>spam_assassin_init</dt> 
<dd>Initialize Apache SpamAssassin and returns a &quot;Mail::SpamAssassin&quot; object.</dd> 
<dt>spam_assassin_mail</dt> 
<dd>Method that calls SpamAssassin and returns a &quot;Mail::SpamAssassin::Message&quot; object.</dd> 
<dt>md_spamc_init</dt> 
<dd>Initialize Apache SpamAssassin and returns a &quot;Mail::SpamAssassin::Client&quot; object. &quot;md_spamc_init&quot; and &quot;md_spamc_check&quot; subs should be used only with Apache SpamAssassin starting from version 4.0.1.</dd>
</dl> 
<p>The sub returns a Mail::SpamAssassin::Client object.</p> <p>Optional parameters are SpamAssassin host, SpamAssassin port, the username to pass to SpamAssassin server and the maximum size of the email message.</p> <dl> 
<dt>md_spamc_check</dt> 
<dd>Method that scans the message using SpamAssassin Perl client and returns an array of four elemets:</dd>
</dl> <ul> <li>Weight of message ('score')</li> <li>Number of hits required before Apache SpamAssassin considers a message spam</li> <li>A 'report' string, detailing tests that failed and their weights</li> <li>A flag explaining if the email is a spam message or not (true/false).</li>
</ul> <p>Required parameters is a Mail::SpamAssassin::Client object initialized by calling &quot;md_spamc_init&quot; sub.</p> <dl> 
<dt>rspamd_check</dt> 
<dd>Method that scans the message using Rspamd and returns an array of six elemets:</dd>
</dl> <ul> <li>Weight of message ('hits')</li> <li>Number of hits required before Rspamd considers a message spam</li> <li>Comma separated list of symbolic test names that were triggered</li> <li>A 'report' string, detailing tests that failed and their weights <br/> or a Json report if JSON and LWP modules are present</li> <li>An action that should be applied to the email</li> <li>A flag explaining if the email is a spam message or not (true/false).</li>
</ul> <p>An optional rspamd url can be passed to the method, its default value is http://127.0.0.1:11333.</p>
