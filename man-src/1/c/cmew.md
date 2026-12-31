---

title: "cmew(1)"
name: "cmew"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmew/"
description: "cmew – create Mew's database file"
---

<p>cmew – create Mew's database file</p> <h2>SYNOPSIS</h2>
<pre><code>cmew [-f] [db_file [maildir [ignore_regex [target_folder]]]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cmew</b> utility creates a Message-ID database file with SQLite 3 for Mew.</p>
<p><i>db_file</i> is a database file name. (default: &quot;~/Mail/id.db&quot;)</p>
<p><i>maildir</i> is a mail directory name. (default: &quot;~/Mail&quot;)</p>
<p><i>ignore_regex</i> is a regular expression for the mail directory names to not create the database. (default: &quot;^\./casket$|^\./casket/|/\.&quot;)</p>
<p><i>target_folder</i> is a target folder. Information about messages contained in this folder only are updated.</p>
<p>The options are as follows:</p>
<dl> 
<dt><b>-f</b></dt> 
<dd>Full update. Unless this option is specified, incremental update is used.</dd>
</dl>
