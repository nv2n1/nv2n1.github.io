---
title: "notmuch-insert(1)"
name: "notmuch-insert"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notmuch-insert/"
description: "notmuch-insert – add a message to the maildir and notmuch database"
---

<p>notmuch-insert – add a message to the maildir and notmuch database</p> <h2>SYNOPSIS</h2>
<pre><code>notmuch insert [option ...] [+&lt;tag&gt;|-&lt;tag&gt; ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>notmuch insert</b> reads a message from standard input and delivers it into the maildir directory given by configuration option database.mail_root, then incorporates the message into the notmuch database. It is an alternative to using a separate tool to deliver the message then running notmuch-new afterwards.</p>
<p>The new message will be tagged with the tags specified by the new.tags configuration option, then by operations specified on the command-line: tags prefixed by '+' are added while those prefixed by '-' are removed.</p>
<p>If the new message is a duplicate of an existing message in the database (it has same Message-ID), it will be added to the maildir folder and notmuch database, but the tags will not be changed.</p>
<p>The <b>insert</b> command supports hooks. See notmuch-hooks for more details on hooks.</p>
<p>Option arguments must appear before any tag operation arguments. Supported options for <b>insert</b> include</p> <dl> 
<dt><b>--folder=&lt;folder&gt;</b></dt> 
<dd>Deliver the message to the specified folder, relative to the top-level directory given by the value of database.mail_root. The default is the empty string, which means delivering to the top-level directory.</dd>
</dl><dl> 
<dt><b>--create-folder</b></dt> 
<dd>Try to create the folder named by the <b>--folder</b> option, if it does not exist. Otherwise the folder must already exist for mail delivery to succeed.</dd>
</dl><dl> 
<dt><b>--keep</b></dt> 
<dd>Keep the message file if indexing fails, and keep the message indexed if applying tags or maildir flag synchronization fails. Ignore these errors and return exit status 0 to indicate successful mail delivery.</dd>
</dl><dl> 
<dt><b>--no-hooks</b></dt> 
<dd>Prevent hooks from being run.</dd>
</dl><dl> 
<dt><b>--world-readable</b></dt> 
<dd>When writing mail to the mailbox, allow it to be read by users other than the current user. Note that this does not override umask. By default, delivered mail is only readable by the current user.</dd>
</dl><dl> 
<dt><b>--decrypt=(true|nostash|auto|false)</b></dt> 
<dd>If <b>true</b> and the message is encrypted, try to decrypt the message while indexing, stashing any session keys discovered. If <b>auto</b>, and notmuch already knows about a session key for the message, it will try decrypting using that session key but will not try to access the user's secret keys. If decryption is successful, index the cleartext itself. Either way, the message is always stored to disk in its original form (ciphertext). <p><b>nostash</b> is the same as <b>true</b> except that it will not stash newly-discovered session keys in the database.</p> <p>Be aware that the index is likely sufficient (and a stashed session key is certainly sufficient) to reconstruct the cleartext of the message itself, so please ensure that the notmuch message index is adequately protected. DO NOT USE <b>--decrypt=true</b> or <b>--decrypt=nostash</b> without considering the security of your index.</p> <p>See also index.decrypt in notmuch-config.</p> </dd>
</dl><h2>CONFIGURATION</h2>
<p>Indexing is influenced by the configuration options index.decrypt and index.header.&lt;prefix&gt;. Tagging is controlled by options new.tags and maildir.synchronize_flags. See notmuch-config for details.</p> <h2>EXIT STATUS</h2>
<p>This command returns exit status 0 on successful mail delivery, non-zero otherwise. The default is to indicate failed mail delivery on any errors, including message file delivery to the filesystem, message indexing to Notmuch database, changing tags, and synchronizing tags to maildir flags. The <b>--keep</b> option may be used to settle for successful message file delivery.</p>
<p>This command supports the following special exit status code for errors most likely to be temporary in nature, e.g. failure to get a database write lock.</p> <dl> 
<dt><b><b>75 (EX_TEMPFAIL)</b></b></dt> 
<dd>A temporary failure occurred; the user is invited to retry.</dd>
</dl><p>The exit status of the <b>post-insert</b> hook does not affect the exit status of the <b>insert</b> command.</p> <h2>SEE ALSO</h2>
<p>notmuch, notmuch-config, notmuch-count, notmuch-dump, notmuch-hooks, notmuch-reply, notmuch-restore, notmuch-search, notmuch-search-terms, notmuch-show, notmuch-tag</p> <h2>Author</h2>
<p>Carl Worth and many others</p> <h2>Copyright</h2>
<p>2009-2026, Carl Worth and many others</p>
