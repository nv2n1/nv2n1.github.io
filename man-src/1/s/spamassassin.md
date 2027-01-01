---

title: "spamassassin(1)"
name: "spamassassin"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spamassassin/"
description: "spamassassin – extensible email filter used to identify spam"
---

<p>spamassassin – extensible email filter used to identify spam</p> <h2>DESCRIPTION</h2>
<p>SpamAssassin is an intelligent email filter which uses a diverse range of tests to identify unsolicited bulk email, more commonly known as &quot;spam&quot;. These tests are applied to email headers and content to classify email using advanced statistical methods. In addition, SpamAssassin has a modular architecture that allows other technologies to be quickly wielded against spam and is designed for easy integration into virtually any email system.</p> <h2>SYNOPSIS</h2>
<p>For ease of access, the SpamAssassin manual has been split up into several sections. If you're intending to read these straight through for the first time, the suggested order will tend to reduce the number of forward references.</p><p>Extensive additional documentation for SpamAssassin is available, primarily on the SpamAssassin web site and wiki.</p><p>You should be able to view SpamAssassin's documentation with your <a href="/docs/linux/man/1-man/">man</a>(1) program or <a href="/docs/linux/man/1-perldoc/">perldoc</a>(1).</p><h3>OVERVIEW</h3><pre><code>    spamassassin              SpamAssassin overview (this section)</code></pre><h3>CONFIGURATION</h3><pre><code>    Mail::SpamAssassin::Conf  SpamAssassin configuration files</code></pre><h3>USAGE</h3><pre><code>    spamassassin-run          "spamassassin" front-end filtering script
    sa-learn                  train SpamAssassin's Bayesian classifier
    spamc                     client for spamd (faster than spamassassin)
    spamd                     spamassassin server (needed by spamc)</code></pre><h3>DEFAULT PLUGINS</h3><pre><code>    Mail::SpamAssassin::Plugin::ARC
    Mail::SpamAssassin::Plugin::AskDNS
    Mail::SpamAssassin::Plugin::AutoLearnThreshold
    Mail::SpamAssassin::Plugin::Bayes
    Mail::SpamAssassin::Plugin::BodyEval
    Mail::SpamAssassin::Plugin::Check
    Mail::SpamAssassin::Plugin::DKIM
    Mail::SpamAssassin::Plugin::DMARC
    Mail::SpamAssassin::Plugin::DNSEval
    Mail::SpamAssassin::Plugin::FreeMail
    Mail::SpamAssassin::Plugin::HTMLEval
    Mail::SpamAssassin::Plugin::HTTPSMismatch
    Mail::SpamAssassin::Plugin::HashBL
    Mail::SpamAssassin::Plugin::HeaderEval
    Mail::SpamAssassin::Plugin::ImageInfo
    Mail::SpamAssassin::Plugin::MIMEEval
    Mail::SpamAssassin::Plugin::MIMEHeader
    Mail::SpamAssassin::Plugin::Pyzor
    Mail::SpamAssassin::Plugin::Razor2
    Mail::SpamAssassin::Plugin::RelayEval
    Mail::SpamAssassin::Plugin::ReplaceTags
    Mail::SpamAssassin::Plugin::SPF
    Mail::SpamAssassin::Plugin::SpamCop
    Mail::SpamAssassin::Plugin::URIDNSBL
    Mail::SpamAssassin::Plugin::URIDetail
    Mail::SpamAssassin::Plugin::URIEval
    Mail::SpamAssassin::Plugin::VBounce
    Mail::SpamAssassin::Plugin::WLBLEval
    Mail::SpamAssassin::Plugin::WelcomeListSubject</code></pre><h2>WEB SITES</h2>
<pre>    SpamAssassin web site:     https://spamassassin.apache.org/
    Wiki-based documentation:  https://wiki.apache.org/spamassassin/
</pre> <h2>USER MAILING LIST</h2>
<p>A users mailing list exists where other experienced users are often able to help and provide tips and advice. Subscription instructions are located on the SpamAssassin web site.</p> <h2>CONFIGURATION FILES</h2>
<p>The SpamAssassin rule base, text templates, and rule description text are loaded from configuration files.</p>
<p>Default configuration data is loaded from the first existing directory in:</p>
<dl> 
<dt>/var/lib/spamassassin/4.000003</dt> 
 
<dt>/usr/share/spamassassin</dt> 
 
<dt>/usr/share/spamassassin</dt> 
 
<dt>/usr/local/share/spamassassin</dt> 
 
<dt>/usr/share/spamassassin</dt> 

</dl>
<p>Site-specific configuration data is used to override any values which had already been set. This is loaded from /etc/spamassassin.</p>
<p>From those directories, SpamAssassin will first read files ending in &quot;.pre&quot; in lexical order and then it will read files ending in &quot;.cf&quot; in lexical order (most files begin with two numbers to make the sorting order obvious).</p>
<p>In other words, it will read <i>init.pre</i> first, then <i>10_default_prefs.cf</i> before <i>50_scores.cf</i> and <i>20_body_tests.cf</i> before <i>20_head_tests.cf</i>. Options in later files will override earlier files.</p>
<p>Individual user preferences are loaded from the location specified on the &quot;spamassassin&quot;, &quot;sa-learn&quot;, or &quot;spamd&quot; command line (see respective manual page for details). If the location is not specified, <i>~/.spamassassin/user_prefs</i> is used if it exists. SpamAssassin will create that file if it does not already exist, using <i>user_prefs.template</i> as a template. That file will be looked for in:</p>
<dl> 
<dt>/etc/spamassassin</dt> 
 
<dt>/usr/etc/mail/spamassassin</dt> 
 
<dt>/usr/share/spamassassin</dt> 
 
<dt>/etc/spamassassin</dt> 
 
<dt>/etc/mail/spamassassin</dt> 
 
<dt>/usr/local/share/spamassassin</dt> 
 
<dt>/usr/share/spamassassin</dt> 

</dl> <h2>TAGGING</h2>
<p>The following two sections detail the default tagging and markup that takes place for messages when running &quot;spamassassin&quot; or &quot;spamc&quot; with &quot;spamd&quot; in the default configuration.</p>
<p>Note: before header modification and addition, all headers beginning with &quot;X-Spam-&quot; are removed to prevent spammer mischief and also to avoid potential problems caused by prior invocations of SpamAssassin.</p> <h3>TAGGING FOR SPAM MAILS</h3>
<p>By default, all messages with a calculated score of 5.0 or higher are tagged as spam.</p>
<p>If an incoming message is tagged as spam, instead of modifying the original message, SpamAssassin will create a new report message and attach the original message as a message/rfc822 MIME part (ensuring the original message is completely preserved and easier to recover).</p>
<p>The new report message inherits the following headers (if they are present) from the original spam message:</p>
<dl> 
<dt>From: header</dt> 
 
<dt>To: header</dt> 
 
<dt>Cc: header</dt> 
 
<dt>Subject: header</dt> 
 
<dt>Date: header</dt> 
 
<dt>Message-ID: header</dt> 

</dl>
<p>The above headers can be modified if the relevant &quot;rewrite_header&quot; option is given (see &quot;Mail::SpamAssassin::Conf&quot; for more information).</p>
<p>By default these message headers are added to spam:</p>
<dl> 
<dt>X-Spam-Flag: header</dt> 
<dd>Set to &quot;YES&quot;.</dd>
</dl>
<p>The headers that added are fully configurable via the &quot;add_header&quot; option (see &quot;Mail::SpamAssassin::Conf&quot; for more information).</p>
<dl> 
<dt>spam mail body text</dt> 
<dd>The SpamAssassin report is added to top of the mail message body, if the message is marked as spam.</dd>
</dl> <h3>DEFAULT TAGGING FOR ALL MAILS</h3>
<p>These headers are added to all messages, both spam and ham (non-spam).</p>
<dl> 
<dt>X-Spam-Checker-Version: header</dt> 
<dd>The version and subversion of SpamAssassin and the host where SpamAssassin was run.</dd> 
<dt>X-Spam-Level: header</dt> 
<dd>A series of &quot;*&quot; characters where each one represents a full score point.</dd> 
<dt>X-Spam-Status: header</dt> 
<dd>A string, &quot;(Yes|No), score=nn required=nn tests=xxx,xxx autolearn=(ham|spam|no|unavailable|failed)&quot; is set in this header to reflect the filter status. For the first word, &quot;Yes&quot; means spam and &quot;No&quot; means ham (non-spam).</dd>
</dl>
<p>The headers that added are fully configurable via the &quot;add_header&quot; option (see &quot;Mail::SpamAssassin::Conf&quot; for more information).</p> <h2>INSTALLATION</h2>
<p>The <b>spamassassin</b> command is part of the <b>Mail::SpamAssassin</b> Perl module. Install this as a normal Perl module, using &quot;perl -MCPAN -e shell&quot;, or by hand.</p>
<p>Note that it is not possible to use the &quot;PERL5LIB&quot; environment variable to affect where SpamAssassin finds its perl modules, due to limitations imposed by perl's &quot;taint&quot; security checks.</p>
<p>For further details on how to install, please read the &quot;INSTALL&quot; file from the SpamAssassin distribution.</p> <h2>DEVELOPER DOCUMENTATION</h2>
<pre>    Mail::SpamAssassin
        Spam detector and markup engine
    Mail::SpamAssassin::ArchiveIterator
        find and process messages one at a time
    Mail::SpamAssassin::AutoWelcomelist
        auto-welcomelist handler for SpamAssassin
    Mail::SpamAssassin::Bayes
        determine spammishness using a Bayesian classifier
    Mail::SpamAssassin::BayesStore
        Bayesian Storage Module
    Mail::SpamAssassin::BayesStore::SQL
        SQL Bayesian Storage Module Implementation
    Mail::SpamAssassin::Conf::LDAP
        load SpamAssassin scores from LDAP database
    Mail::SpamAssassin::Conf::Parser
        parse SpamAssassin configuration
    Mail::SpamAssassin::Conf::SQL
        load SpamAssassin scores from SQL database
    Mail::SpamAssassin::Message
        decode, render, and hold an RFC-2822 message
    Mail::SpamAssassin::Message::Metadata
        extract metadata from a message
    Mail::SpamAssassin::Message::Node
        decode, render, and make available MIME message parts
    Mail::SpamAssassin::PerMsgLearner
        per-message status (spam or not-spam)
    Mail::SpamAssassin::PerMsgStatus
        per-message status (spam or not-spam)
    Mail::SpamAssassin::PersistentAddrList
        persistent address list base class
    Mail::SpamAssassin::Plugin
        SpamAssassin plugin base class
    Mail::SpamAssassin::Plugin::RelayCountry
        add message metadata indicating the country code of each relay
    Mail::SpamAssassin::Plugin::SPF
        perform SPF verification tests
    Mail::SpamAssassin::Plugin::URIDNSBL
        look up URLs against DNS blocklists
    Mail::SpamAssassin::SQLBasedAddrList
        SpamAssassin SQL Based Auto Welcomelist
</pre> <h2>BUGS</h2>
<p>See &lt;https://bz.apache.org/SpamAssassin/&gt;</p> <h2>AUTHORS</h2>
<p>The SpamAssassin(tm) Project &lt;https://spamassassin.apache.org/&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>SpamAssassin is distributed under the Apache License, Version 2.0, as described in the file &quot;LICENSE&quot; included with the distribution.</p>
<p>Copyright (C) 2015 The Apache Software Foundation</p>
