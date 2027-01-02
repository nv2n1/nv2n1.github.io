---
title: "lei(1)"
name: "lei"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei/"
description: "lei – local email interface"
---

<p>lei – local email interface</p> <h2>SYNOPSIS</h2>
<pre><code>lei [OPTIONS] COMMAND</code></pre><h2>DESCRIPTION</h2>
<p>lei is a command-line tool for importing and searching email, regardless of whether it is from a personal mailbox or a public-inbox. lei supports a local, writable store built on top of <b>public-inbox-v2-format</b>(5) and <b>public-inbox-extindex</b>(1). <b>lei-q</b>(1) provides an interface for querying messages across the lei store and read-only local and remote &quot;externals&quot; (inboxes and external indices).</p>
<p>Warning: lei is still in its early stages and may destroy mail. Be sure to have backups of destinations lei writes to.</p>
<p>Available in public-inbox 1.7.0+.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-c NAME=VALUE</dt> 
<dd>Override configuration &quot;NAME&quot; to &quot;VALUE&quot;.</dd> 
<dt>-C DIR</dt> 
<dd>Change current working directory to the specified directory before running the command. This option can be given before or after &quot;COMMAND&quot; and is accepted by all lei subcommands except <b>lei-daemon-kill</b>(1).</dd>
</dl> <h2>COMMANDS</h2>
<p>Subcommands for initializing and managing local, writable storage:</p>
<ul> <li><b>lei-init</b>(1)</li> <li><b>lei-import</b>(1)</li> <li><b>lei-tag</b>(1)</li>
</ul>
<p>The following subcommands can be used to manage and inspect external locations:</p>
<ul> <li><b>lei-add-external</b>(1)</li> <li><b>lei-forget-external</b>(1)</li> <li><b>lei-ls-external</b>(1)</li>
</ul>
<p>Subcommands related to searching and inspecting messages from the lei store and configured externals are</p>
<ul> <li><b>lei-blob</b>(1)</li> <li><b>lei-config</b>(1)</li> <li><b>lei-edit-search</b>(1)</li> <li><b>lei-forget-search</b>(1)</li> <li><b>lei-lcat</b>(1)</li> <li><b>lei-ls-search</b>(1)</li> <li><b>lei-p2q</b>(1)</li> <li><b>lei-q</b>(1)</li> <li><b>lei-rediff</b>(1)</li> <li><b>lei-up</b>(1)</li>
</ul>
<p>Other subcommands include</p>
<ul> <li><b>lei-add-watch</b>(1)</li> <li><b>lei-config</b>(1)</li> <li><b>lei-convert</b>(1)</li> <li><b>lei-daemon-kill</b>(1)</li> <li><b>lei-daemon-pid</b>(1)</li> <li><b>lei-forget-mail-sync</b>(1)</li> <li><b>lei-mail-diff</b>(1)</li> <li><b>lei-inspect</b>(1)</li> <li><b>lei-ls-label</b>(1)</li> <li><b>lei-ls-mail-source</b>(1)</li> <li><b>lei-ls-mail-sync</b>(1)</li> <li><b>lei-ls-watch</b>(1)</li> <li><b>lei-rm-watch</b>(1)</li>
</ul> <h2>FILES</h2>
<p>By default storage is located at &quot;$XDG_DATA_HOME/lei/store&quot;. The configuration for lei resides at &quot;$XDG_CONFIG_HOME/lei/config&quot;.</p> <h2>ERRORS</h2>
<p>Errors and dianostics for interactive commands are reported to stderr. Some errors for background tasks are emitted via <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) as <b>lei-daemon</b>(8) for the top-level daemon, and &quot;lei/store&quot; for the <b>lei-store-format</b>(5) worker.</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-overview</b>(7), <b>lei-daemon</b>(8)</p>
