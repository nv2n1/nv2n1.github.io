---

title: "k5srvutil(1)"
name: "k5srvutil"
section: "1"
letter: "k"
url: "/docs/linux/man/1-k5srvutil/"
description: "k5srvutil – host key table (keytab) manipulation utility"
---

<p>k5srvutil – host key table (keytab) manipulation utility</p> <h2>SYNOPSIS</h2>
<pre><code>k5srvutil operation [-i] [-f filename] [-e keysalts]</code></pre><h2>DESCRIPTION</h2>
<p>k5srvutil allows an administrator to list keys currently in a keytab, to obtain new keys for a principal currently in a keytab, or to delete non-current keys from a keytab.</p>
<p><i>operation</i> must be one of the following:</p> <dl> 
<dt><b>list</b></dt> 
<dd>Lists the keys in a keytab, showing version number and principal name.</dd> 
<dt><b>change</b></dt> 
<dd>Uses the kadmin protocol to update the keys in the Kerberos database to new randomly-generated keys, and updates the keys in the keytab to match. If a key's version number doesn't match the version number stored in the Kerberos server's database, then the operation will fail. If the <b>-i</b> flag is given, k5srvutil will prompt for confirmation before changing each key. If the <b>-k</b> option is given, the old and new keys will be displayed. Ordinarily, keys will be generated with the default encryption types and key salts. This can be overridden with the <b>-e</b> option. Old keys are retained in the keytab so that existing tickets continue to work, but <b>delold</b> should be used after such tickets expire, to prevent attacks against the old keys.</dd> 
<dt><b>delold</b></dt> 
<dd>Deletes keys that are not the most recent version from the keytab. This operation should be used some time after a change operation to remove old keys, after existing tickets issued for the service have expired. If the <b>-i</b> flag is given, then k5srvutil will prompt for confirmation for each principal.</dd> 
<dt><b>delete</b></dt> 
<dd>Deletes particular keys in the keytab, interactively prompting for each key.</dd>
</dl><p>In all cases, the default keytab is used unless this is overridden by the <b>-f</b> option.</p>
<p>k5srvutil uses the <i>kadmin</i> program to edit the keytab in place.</p> <h2>ENVIRONMENT</h2>
<p>See <i>kerberos</i> for a description of Kerberos environment variables.</p> <h2>SEE ALSO</h2>
<p><i>kadmin</i>, <i>ktutil</i>, <i>kerberos</i></p> <h2>AUTHOR</h2>
<p>MIT</p> <h2>COPYRIGHT</h2>
<p>1985-2025, MIT</p>
