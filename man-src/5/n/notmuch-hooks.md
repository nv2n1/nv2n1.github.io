---
title: "notmuch-hooks(5)"
name: "notmuch-hooks"
section: "5"
letter: "n"
url: "/docs/linux/man/5-notmuch-hooks/"
description: "notmuch-hooks – hooks for notmuch"
---

<p>notmuch-hooks – hooks for notmuch</p> <h2>SYNOPSIS</h2>
<pre><code>&lt;hook_dir&gt;/{pre-new, post-new, post-insert}</code></pre><h2>DESCRIPTION</h2>
<p>Hooks are scripts (or arbitrary executables or symlinks to such) that notmuch invokes before and after certain actions. These scripts reside in a directory defined as described in notmuch-config. They must have executable permissions.</p>
<p>The currently available hooks are described below.</p> <dl> 
<dt><b>pre-new</b></dt> 
<dd>This hook is invoked by the notmuch-new command before scanning or importing new messages into the database. If this hook exits with a non-zero status, notmuch will abort further processing of the notmuch-new command. <p>Typically this hook is used for fetching or delivering new mail to be imported into the database.</p> </dd> 
<dt><b>post-new</b></dt> 
<dd>This hook is invoked by the notmuch-new command after any new messages have been imported into the database and initial tags have been applied. The hook will not be run if there have been any errors during the scan or import. <p>Typically this hook is used to perform additional query-based tagging on the imported messages.</p> </dd> 
<dt><b>post-insert</b></dt> 
<dd>This hook is invoked by the notmuch-insert command after the message has been delivered, added to the database, and initial tags have been applied. The hook will not be run if there have been any errors during the message delivery; what is regarded as successful delivery depends on the <b>--keep</b> option. <p>Typically this hook is used to perform additional query-based tagging on the delivered messages.</p> </dd>
</dl><h2>SEE ALSO</h2>
<p>notmuch, notmuch-config, notmuch-count, notmuch-dump, notmuch-insert, notmuch-new, notmuch-reply, notmuch-restore, notmuch-search, notmuch-search-terms, notmuch-show, notmuch-tag</p> <h2>Author</h2>
<p>Carl Worth and many others</p> <h2>Copyright</h2>
<p>2009-2026, Carl Worth and many others</p>
