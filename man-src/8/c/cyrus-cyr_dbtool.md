---
title: "cyrus-cyr_dbtool(8)"
name: "cyrus-cyr_dbtool"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-cyr_dbtool/"
description: "cyr_dbtool – Cyrus IMAP documentation"
---

<p>cyr_dbtool – Cyrus IMAP documentation</p>
<p>Manage Cyrus databases</p> <h2>SYNOPSIS</h2>
<pre><code>cyr_dbtool [ -C config-file ] [ -n ] [ -o ] [ -T ]
        db-file db-backend action [ key ] [ value ]</code></pre><h2>DESCRIPTION</h2>
<p><b>cyr_dbtool</b> is used to manage a cyrusdb file. The usable actions are:</p> <p><b>show</b> <i>[&lt;prefix&gt;]</i></p><p><b>get</b> <i>&lt;key&gt;</i></p>
<p><b>set</b> <i>&lt;key&gt; &lt;value&gt;</i></p>
<p><b>delete</b> <i>&lt;key&gt;</i></p>
<p><b>consistency</b></p>
<p><b>repack</b></p>
<p>You may omit <i>key</i> or <i>key/value</i> and specify one per line on stdin. Keys are terminated by tab or newline, values are terminated by newline.</p>
<p>Running without any options will list the available database backends and usable actions.</p>
<p>The <i>consistency</i> action runs a consistency check on the DB by calling 'myconsistent' on it.</p>
<p>The <i>repack</i> action will compress the database by removing stale data on backends which support it. It's a NOOP otherwise.</p>
<p><b>cyr_dbtool</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p>
<p><b>NOTE:</b></p> <p>Note that the file locations are NOT read out of the configuration file, and must be supplied on the command line.</p><p><b>TIP:</b></p> <p>The format of all Cyrus databases is detailed in the distribution in file doc/internal/database-formats.html. Please consult that for details.</p><h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-n, --create</b></dt> 
<dd>Create the database file if it doesn't already exist.</dd>
</dl><dl> 
<dt><b>-T, --use-transaction</b></dt> 
<dd>Use a transaction to do the action (most especially for 'show') - the default used to be transactions.</dd>
</dl><h2>EXAMPLES</h2>
<p>This series of examples address manipulating the <i>user_deny.db</i> database, which is used to deny users access to specific services. This is typically a Cyrus &quot;flat&quot; format database.</p>
<p><i>user_deny.db</i> is indexed by userid and each record contains the database version number (currently 2), a list of &quot;wildmat&quot; patterns specifying Cyrus services to be denied, and a text message to be displayed to the user upon denial. The service names to be matched are those as used in <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i>. <i>cyr_deny(8)</i> provides more convenient way to manage <i>user_deny.db</i>.</p>
<p><b>NOTE:</b></p> <p>Given that <i>keys</i> are tab-delimited, these examples use the notation &lt;tab&gt; to indicate the tab character. When entering this via the command line, remember to escape tabs. In a normal shell, one can do so with &lt;ctrl-v&gt; (^v). The sequence &quot;&lt;ctrl-v&gt;&lt;ctrl-i&gt;&quot; (^v^i) works well to enter tab characters.</p>
<pre><b>cyr_dbtool</b> /var/lib/imap/user_deny.db flat baduser &quot;2&lt;tab&gt;pop3,imap&lt;tab&gt;Denied&quot;
</pre>
<p>Deny the user 'baduser' access to imap and pop3.</p>
<pre><b>cyr_dbtool</b> /var/lib/imap/user_deny.db flat show
</pre>
<p>Show all current database records.</p>
<pre><b>cyr_dbtool</b> /var/lib/imap/user_deny.db flat get baduser
</pre>
<p>Get the current database record(s) for user 'baduser'.</p><h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight), Jeroen van Meeuwen (Kolab Systems)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
