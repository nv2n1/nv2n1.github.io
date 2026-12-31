---

title: "ldbedit(1)"
name: "ldbedit"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldbedit/"
description: "ldbedit – Edit LDB databases using your preferred editor"
---

<p>ldbedit – Edit LDB databases using your preferred editor</p> <h2>SYNOPSIS</h2>
<pre><code>ldbedit [-?] [--usage] [-s base|one|sub] [-b basedn] [-a] [-e editor] [-H LDB-URL] [expression] [attributes...]</code></pre><h2>DESCRIPTION</h2>
<p>ldbedit is a utility that allows you to edit LDB entries (in database files or LDAP servers) using your preferred editor. ldbedit generates an LDIF file based on your query, allows you to edit the LDIF, and then merges that LDIF back into the LDB backend.</p> <h2>OPTIONS</h2>
<p>-?, --help</p>
<p>Show list of available options, and a phrase describing what that option does.</p>
<p>--usage</p>
<p>Show list of available options. This is similar to the help option, however it does not provide any description, and is hence shorter.</p>
<p>-H &lt;ldb-url&gt;</p>
<p>LDB URL to connect to. For tdb and lmdb databases, this will be of the form tdb://<i>filename</i> or mdb://<i>filename</i>, respectively. The URL ldb://<i>filename</i> will try to detect the file format automatically. For a LDAP connection over unix domain sockets, this will be of the form ldapi://<i>socket</i>. For a (potentially remote) LDAP connection over TCP, this will be of the form ldap://<i>hostname</i>, or ldaps://<i>hostname</i> for a TLS protected connection.</p>
<p>-s one|sub|base</p>
<p>Search scope to use. One-level, subtree or base.</p>
<p>-a, -all</p>
<p>Edit all records. This allows you to apply the same change to a number of records at once. You probably want to combine this with an expression of the form &quot;objectclass=*&quot;.</p>
<p>-e editor, --editor editor</p>
<p>Specify the editor that should be used (overrides the VISUAL and EDITOR environment variables). If this option is not used, and neither VISUAL nor EDITOR environment variables are set, then the vi editor will be used.</p>
<p>-b basedn</p>
<p>Specify Base Distinguished Name to use.</p>
<p>-v, --verbose</p>
<p>Make ldbedit more verbose about the operations that are being performed. Without this option, ldbedit will only provide a summary change line.</p> <h2>ENVIRONMENT</h2>
<p>LDB_URL</p>
<p>LDB URL to connect to. This can be overridden by using the -H command-line option.)</p>
<p>VISUAL and EDITOR</p>
<p>Environment variables used to determine what editor to use. VISUAL takes precedence over EDITOR, and both are overridden by the -e command-line option.</p> <h2>VERSION</h2>
<p>This man page is correct for version 1.1 of LDB.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ldb/">ldb</a>(3), <a href="/docs/linux/man/1-ldbmodify/">ldbmodify</a>(1), <a href="/docs/linux/man/1-ldbdel/">ldbdel</a>(1), <a href="/docs/linux/man/5-ldif/">ldif</a>(5), <a href="/docs/linux/man/1-vi/">vi</a>(1)</p> <h2>AUTHOR</h2>
<p>ldb was written by <b>Andrew Tridgell</b>[1].</p>
<p>If you wish to report a problem or make a suggestion then please see the <b>http://ldb.samba.org/</b> web site for current contact and maintainer information.</p>
<p>This manpage was written by Jelmer Vernooij and updated by Brad Hards.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Andrew Tridgell</dd>
</dl>
<p>https://www.samba.org/~tridge/</p>
