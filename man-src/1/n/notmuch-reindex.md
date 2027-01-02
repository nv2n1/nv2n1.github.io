---
title: "notmuch-reindex(1)"
name: "notmuch-reindex"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notmuch-reindex/"
description: "notmuch-reindex – re-index matching messages"
---

<p>notmuch-reindex – re-index matching messages</p> <h2>SYNOPSIS</h2>
<pre><code>notmuch reindex [option ...] &lt;search-term&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>Re-index all messages matching the search terms.</p>
<p>See notmuch-search-terms for details of the supported syntax for &lt;<i>search-term</i>&gt;.</p>
<p>The <b>reindex</b> command searches for all messages matching the supplied search terms, and re-creates the full-text index on these messages using the supplied options.</p>
<p>Supported options for <b>reindex</b> include</p> <dl> 
<dt><b>--decrypt=(true|nostash|auto|false)</b></dt> 
<dd>If <b>true</b>, when encountering an encrypted message, try to decrypt it while reindexing, stashing any session keys discovered. If <b>auto</b>, and notmuch already knows about a session key for the message, it will try decrypting using that session key but will not try to access the user's secret keys. If decryption is successful, index the cleartext itself. <p><b>nostash</b> is the same as <b>true</b> except that it will not stash newly-discovered session keys in the database.</p> <p>If <b>false</b>, notmuch reindex will also delete any stashed session keys for all messages matching the search terms.</p> <p>Be aware that the index is likely sufficient (and a stashed session key is certainly sufficient) to reconstruct the cleartext of the message itself, so please ensure that the notmuch message index is adequately protected. DO NOT USE <b>--decrypt=true</b> or <b>--decrypt=nostash</b> without considering the security of your index.</p> <p>See also <b>index.decrypt</b> in notmuch-config.</p> </dd>
</dl><h2>EXAMPLES</h2>
<p>A user just received an encrypted message without indexing its cleartext. After reading it (via <b>notmuch show --decrypt=true</b>), they decide that they want to index its cleartext so that they can easily find it later and read it without having to have access to their secret keys:</p> 
<pre>notmuch reindex --decrypt=true id:1234567@example.com
</pre>
<p>A user wants to change their policy going forward to start indexing cleartext. But they also want indexed access to the cleartext of all previously-received encrypted messages. Some messages might have already been indexed in the clear (as in the example above). They can ask notmuch to just reindex the not-yet-indexed messages:</p> 
<pre>notmuch config set index.decrypt true
notmuch reindex tag:encrypted and not property:index.decryption=success
</pre>
<p>Later, the user changes their mind, and wants to stop indexing cleartext (perhaps their threat model has changed, or their trust in their index store has been shaken). They also want to clear all of their old cleartext from the index. Note that they compact the database afterward as a workaround for &lt;https://trac.xapian.org/ticket/742&gt;:</p> 
<pre>notmuch config set index.decrypt false
notmuch reindex property:index.decryption=success
notmuch compact
</pre>
<h2>SEE ALSO</h2>
<p>notmuch, notmuch-compact, notmuch-config, notmuch-count, notmuch-dump, notmuch-hooks, notmuch-insert, notmuch-new, notmuch-reply, notmuch-restore, notmuch-search, notmuch-search-terms, notmuch-show, notmuch-tag</p> <h2>Author</h2>
<p>Carl Worth and many others</p> <h2>Copyright</h2>
<p>2009-2026, Carl Worth and many others</p>
