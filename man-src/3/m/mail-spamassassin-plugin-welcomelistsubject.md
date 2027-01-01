---
title: "Mail::SpamAssassin::Plugin::WelcomeListSubject(3)"
name: "mail-spamassassin-plugin-welcomelistsubject"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-welcomelistsubject/"
description: "Mail::SpamAssassin::Plugin::WelcomeListSubject – welcomelist by Subject header"
---

<p>Mail::SpamAssassin::Plugin::WelcomeListSubject – welcomelist by Subject header</p> <h2>SYNOPSIS</h2>
<pre><code> loadplugin Mail::SpamAssassin::Plugin::WelcomeListSubject
 header SUBJECT_IN_WELCOMELIST eval:check_subject_in_welcomelist()
 header SUBJECT_IN_BLOCKLIST eval:check_subject_in_blocklist()
 score SUBJECT_IN_WELCOMELIST -100
 score SUBJECT_IN_BLOCKLIST 100
 welcomelist_subject [Bug *]
 blocklist_subject Make Money Fast</code></pre><h2>DESCRIPTION</h2>
<p>This SpamAssassin plugin module provides eval tests for welcomelisting and blocklisting particular strings in the Subject header. String will match anywhere in the subject. The value for welcomelist_subject or blocklist_subject are strings which may contain file -glob -style patterns, similar to the other welcomelist_* config options. Note that each subject/string must be a separate *_subject command, all whitespace is included in the string.</p>
