---
title: "notmuch-new(1)"
name: "notmuch-new"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notmuch-new/"
description: "notmuch-new – incorporate new mail into the notmuch database"
---

<p>notmuch-new – incorporate new mail into the notmuch database</p> <h2>SYNOPSIS</h2>
<pre><code>notmuch new [options]</code></pre><h2>DESCRIPTION</h2>
<p>Find and import any new messages to the database.</p>
<p>The <b>new</b> command scans all sub-directories of the database, performing full-text indexing on new messages that are found. Each new message will automatically be tagged with both the <b>inbox</b> and <b>unread</b> tags.</p>
<p>You should run <b>notmuch new</b> once after first running notmuch to create the initial database. The first run may take a long time if you have a significant amount of mail (several hundred thousand messages or more). Subsequently, you should run <b>notmuch new</b> whenever new mail is delivered and you wish to incorporate it into the database. These subsequent runs will be much quicker than the initial run.</p>
<p>Invoking <b>notmuch</b> with no command argument will run <b>new</b> if notmuch has previously been completed, but <b>notmuch</b> <b>new</b> has not previously been run.</p>
<p><b>notmuch new</b> updates tags according to maildir flag changes if the <b>maildir.synchronize_flags</b> configuration option is enabled. See notmuch-config for details.</p>
<p>The <b>new</b> command supports hooks. See notmuch-hooks for more details on hooks.</p>
<p>Supported options for <b>new</b> include</p> <dl> 
<dt><b>--no-hooks</b></dt> 
<dd>Prevents hooks from being run.</dd>
</dl><dl> 
<dt><b>--quiet</b></dt> 
<dd>Do not print progress or results.</dd>
</dl><dl> 
<dt><b>--verbose</b></dt> 
<dd>Print file names being processed. Ignored when combined with <b>--quiet</b>.</dd>
</dl><dl> 
<dt><b>--decrypt=(true|nostash|auto|false)</b></dt> 
<dd>If <b>true</b>, when encountering an encrypted message, try to decrypt it while indexing, and stash any discovered session keys. If <b>auto</b>, try to use any session key already known to belong to this message, but do not attempt to use the user's secret keys. If decryption is successful, index the cleartext of the message. <p>Be aware that the index is likely sufficient (and the session key is certainly sufficient) to reconstruct the cleartext of the message itself, so please ensure that the notmuch message index is adequately protected. DO NOT USE <b>--decrypt=true</b> or <b>--decrypt=nostash</b> without considering the security of your index.</p> <p>See also <b>index.decrypt</b> in notmuch-config.</p> </dd>
</dl><dl> 
<dt><b>--full-scan</b></dt> 
<dd>By default notmuch-new uses directory modification times (mtimes) to optimize the scanning of directories for new mail. This option turns that optimization off.</dd>
</dl><h2>CONFIGURATION</h2>
<p>Indexing is influenced by the configuration options index.decrypt, index.header.&lt;prefix&gt; and new.ignore. Tagging is controlled by new.tags and maildir.synchronize_flags. See notmuch-config for details.</p> <h2>EXIT STATUS</h2>
<p>This command supports the following special exit status code</p> <dl> 
<dt><b><b>75 (EX_TEMPFAIL)</b></b></dt> 
<dd>A temporary failure occurred; the user is invited to retry.</dd>
</dl><h2>SEE ALSO</h2>
<p>notmuch, notmuch-config, notmuch-count, notmuch-dump, notmuch-hooks, notmuch-insert, notmuch-reply, notmuch-restore, notmuch-search, notmuch-search-terms, notmuch-show, notmuch-tag</p> <h2>Author</h2>
<p>Carl Worth and many others</p> <h2>Copyright</h2>
<p>2009-2026, Carl Worth and many others</p>
