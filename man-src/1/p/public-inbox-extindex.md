---
title: "public-inbox-extindex(1)"
name: "public-inbox-extindex"
section: "1"
letter: "p"
url: "/docs/linux/man/1-public-inbox-extindex/"
description: "public-inbox-extindex – create and update external search indices"
---

<p>public-inbox-extindex – create and update external search indices</p> <h2>SYNOPSIS</h2>
<p>public-inbox-extindex [OPTIONS] EXTINDEX_DIR INBOX_DIR...</p><p>public-inbox-extindex [OPTIONS] [EXTINDEX_DIR] --all</p><h2>DESCRIPTION</h2>
<p>public-inbox-extindex creates and updates an external search and overview database used by the read-only public-inbox PSGI (HTTP), NNTP, and IMAP interfaces. This requires either the Search::Xapian XS bindings OR the Xapian SWIG bindings, along with DBD::SQLite and DBI Perl modules.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-j JOBS</dt> 
 
<dt>--jobs=JOBS</dt> 
 
<dt>--no-fsync</dt> 
 
<dt>--dangerous</dt> 
 
<dt>--rethread</dt> 
 
<dt>--max-size SIZE</dt> 
 
<dt>--batch-size SIZE</dt> 
<dd>These switches behave as they do for <b>public-inbox-index</b>(1)</dd> 
<dt>--all</dt> 
<dd>Index all &quot;publicinbox&quot; entries in &quot;PI_CONFIG&quot;. <p>&quot;publicinbox&quot; entries indexed by &quot;public-inbox-extindex&quot; can have full Xapian searching abilities with the per-&quot;publicinbox&quot; &quot;indexlevel&quot; set to &quot;basic&quot; and their respective Xapian (&quot;xap15&quot; or &quot;xapian15&quot;) directories removed. For multiple public-inboxes where cross-posting is common, this allows significant space savings on Xapian indices.</p> </dd> 
<dt>--gc</dt> 
<dd>Perform garbage collection instead of indexing. Use this if inboxes are removed from the extindex, or if messages are purged or removed from some inboxes.</dd> 
<dt>--reindex</dt> 
<dd>Forces a re-index of all messages in the extindex. This can be used for in-place upgrades and bugfixes while read-only server processes are utilizing the index. Keep in mind this roughly doubles the size of the already-large Xapian database. <p>The extindex locks will be released roughly every 10s to allow <b>public-inbox-mda</b>(1) and <b>public-inbox-watch</b>(1) processes to write to the extindex.</p> </dd> 
<dt>--fast</dt> 
<dd>Used with &quot;--reindex&quot;, it will only look for new and stale entries and not touch already-indexed messages.</dd>
</dl> <h2>FILES</h2>
<p><b>public-inbox-extindex-format</b>(5)</p> <h2>CONFIGURATION</h2>
<p>public-inbox-extindex does not currently write to the <b>public-inbox-config</b>(5) file, configuration may be entered manually. The extindex name of &quot;all&quot; is a special case which corresponds to indexing &quot;--all&quot; inboxes. An example for &quot;--all&quot; is as follows:</p>

<pre>        [extindex &quot;all&quot;]
                topdir = /path/to/extindex_dir
                url = all
                coderepo = foo
                coderepo = bar
</pre>
<p>See <b>public-inbox-config</b>(5) for more details.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>PI_CONFIG</dt> 
<dd>Used to override the default &quot;~/.public-inbox/config&quot; value.</dd> 
<dt>XAPIAN_FLUSH_THRESHOLD</dt> 
<dd>The number of documents to update before committing changes to disk. This environment is handled directly by Xapian, refer to Xapian API documentation for more details. <p>Setting &quot;XAPIAN_FLUSH_THRESHOLD&quot; or &quot;publicinbox.indexBatchSize&quot; for a large &quot;--reindex&quot; may cause <b>public-inbox-mda</b>(1), <b>public-inbox-learn</b>(1) and <b>public-inbox-watch</b>(1) tasks to wait long and unpredictable periods of time during &quot;--reindex&quot;.</p> <p>Default: none, uses &quot;publicinbox.indexBatchSize&quot;</p> </dd>
</dl> <h2>UPGRADING</h2>
<p>Occasionally, public-inbox will update it's schema version and require a full index by running this command.</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p>Search::Xapian, DBD::SQLite</p>
