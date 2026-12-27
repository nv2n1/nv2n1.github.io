---
title: "ktutil.mit(1)"
name: "ktutil-mit"
section: "1"
letter: "k"
url: "/docs/linux/man/1-ktutil-mit/"
description: "ktutil – Kerberos keytab file maintenance utility"
---

<p>ktutil – Kerberos keytab file maintenance utility</p> <h2>SYNOPSIS</h2>
<pre><code>ktutil</code></pre><h2>DESCRIPTION</h2>
<p>The ktutil command invokes a command interface from which an administrator can read, write, or edit entries in a keytab. (Kerberos V4 srvtab files are no longer supported.)</p> <h2>COMMANDS</h2> <h3>list</h3> <p><b>list</b> [<b>-t</b>] [<b>-k</b>] [<b>-e</b>]</p><p>Displays the current keylist. If <b>-t</b>, <b>-k</b>, and/or <b>-e</b> are specified, also display the timestamp, key contents, or enctype (respectively).</p>
<p>Alias: <b>l</b></p> <h3>read_kt</h3> <p><b>read_kt</b> <i>keytab</i></p><p>Read the Kerberos V5 keytab file <i>keytab</i> into the current keylist.</p>
<p>Alias: <b>rkt</b></p> <h3>write_kt</h3> <p><b>write_kt</b> <i>keytab</i></p><p>Write the current keylist into the Kerberos V5 keytab file <i>keytab</i>.</p>
<p>Alias: <b>wkt</b></p> <h3>clear_list</h3> <p><b>clear_list</b></p><p>Clear the current keylist.</p>
<p>Alias: <b>clear</b></p> <h3>delete_entry</h3> <p><b>delete_entry</b> <i>slot</i></p><p>Delete the entry in slot number <i>slot</i> from the current keylist.</p>
<p>Alias: <b>delent</b></p> <h3>add_entry</h3> <p><b>add_entry</b> {<b>-key</b>|<b>-password</b>} <b>-p</b> <i>principal</i> <b>-k</b> <i>kvno</i> [<b>-e</b> <i>enctype</i>] [<b>-f</b>|<b>-s</b> <i>salt</i>]</p><p>Add <i>principal</i> to keylist using key or password. If the <b>-f</b> flag is specified, salt information will be fetched from the KDC; in this case the <b>-e</b> flag may be omitted, or it may be supplied to force a particular enctype. If the <b>-f</b> flag is not specified, the <b>-e</b> flag must be specified, and the default salt will be used unless overridden with the <b>-s</b> option.</p>
<p>Alias: <b>addent</b></p> <h3>list_requests</h3> <p><b>list_requests</b></p><p>Displays a listing of available commands.</p>
<p>Aliases: <b>lr</b>, <b>?</b></p> <h3>quit</h3> <p><b>quit</b></p><p>Quits ktutil.</p>
<p>Aliases: <b>exit</b>, <b>q</b></p> <h2>EXAMPLE</h2> 
<pre>ktutil:  add_entry -password -p alice@BLEEP.COM -k 1 -e
    aes128-cts-hmac-sha1-96
Password for alice@BLEEP.COM:
ktutil:  add_entry -password -p alice@BLEEP.COM -k 1 -e
    aes256-cts-hmac-sha1-96
Password for alice@BLEEP.COM:
ktutil:  write_kt alice.keytab
ktutil:
</pre>
<h2>ENVIRONMENT</h2>
<p>See <i>kerberos</i> for a description of Kerberos environment variables.</p> <h2>SEE ALSO</h2>
<p><i>kadmin</i>, <i>kdb5_util</i>, <i>kerberos</i></p> <h2>AUTHOR</h2>
<p>MIT</p> <h2>COPYRIGHT</h2>
<p>1985-2025, MIT</p>
