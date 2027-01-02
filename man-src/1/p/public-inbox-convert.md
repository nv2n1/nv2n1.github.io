---
title: "public-inbox-convert(1)"
name: "public-inbox-convert"
section: "1"
letter: "p"
url: "/docs/linux/man/1-public-inbox-convert/"
description: "public-inbox-convert – convert v1 inboxes to v2"
---

<p>public-inbox-convert – convert v1 inboxes to v2</p> <h2>SYNOPSIS</h2>
<pre><code>        public-inbox-convert [OPTIONS] OLD_DIR NEW_DIR</code></pre><h2>DESCRIPTION</h2>
<p>public-inbox-convert copies the contents of an old &quot;v1&quot; inbox into a new &quot;v2&quot; inbox. It makes no changes to the old inbox and users are expected to update the &quot;inboxdir&quot; path in <b>public-inbox-config</b>(5) to point to the path of NEW_DIR once they are satisfied with the conversion.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--no-index</dt> 
<dd>Disables Xapian and overview DB indexing on the new inbox. By default, public-inbox-convert creates a new index in the v2 inbox and indexes all existing messages, a lengthy operation for large inboxes.</dd> 
<dt>-j JOBS</dt> 
 
<dt>--jobs=JOBS</dt> 
<dd>Control the number of indexing jobs and Xapian shards of the v2 inbox. By default, this is the detected CPU count but capped at 4 due to various bottlenecks. The number of Xapian shards will be 1 less than the JOBS value, since there is a single process which distributes work to the Xapian shards.</dd> 
<dt>-L LEVEL, --index-level=LEVEL</dt> 
 
<dt>-c, --compact</dt> 
 
<dt>-v, --verbose</dt> 
 
<dt>--no-fsync</dt> 
 
<dt>--sequential-shard</dt> 
 
<dt>--batch-size=BYTES</dt> 
 
<dt>--max-size=BYTES</dt> 
<dd>These options affect indexing. They have no effect if &quot;--no-index&quot; is specified <p>See <b>public-inbox-index</b>(1) for a description of these options.</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>PI_CONFIG</dt> 
<dd>The default config file, normally &quot;~/.public-inbox/config&quot;. See <b>public-inbox-config</b>(5)</dd>
</dl> <h2>UPGRADING</h2>
<p>Editing &quot;~/.public-inbox/config&quot; (or whatever &quot;PI_CONFIG&quot; is set to) will be required to start using the new directory.</p> <h2>BUGS</h2>
<p>Writes from <b>public-inbox-mda</b>(1) or <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1) to the v1 inbox which occur after the start of the conversion will not be picked up in the v2 inbox.</p>
<p>Users of <b>public-inbox-watch</b>(1) do not have to worry about this. They only need to update the config file to point to the v2 inbox, send &quot;SIGHUP&quot; public-inbox-watch process to reload the config file, and then &quot;SIGUSR1&quot; to rescan existing Maildirs.</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013-2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>public-inbox-init</b>(1), <b>public-inbox-index</b>(1), <b>public-inbox-config</b>(5), <b>public-inbox-v1-format</b>(5), <b>public-inbox-v2-format</b>(5)</p>
