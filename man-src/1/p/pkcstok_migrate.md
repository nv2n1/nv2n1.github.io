---
title: "pkcstok_migrate(1)"
name: "pkcstok_migrate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkcstok_migrate/"
description: "pkcstok_migrate – utility to migrate an ICA, CCA, Soft, or EP11 token repository to the FIPS compliant format introduced with openCryptoki 3.12."
---

<p>pkcstok_migrate – utility to migrate an ICA, CCA, Soft, or EP11 token repository to the FIPS compliant format introduced with openCryptoki 3.12.</p>
 <h2>SYNOPSIS</h2>
<pre><code>pkcstok_migrate [-h]
pkcstok_migrate --slotid slot-number --datastore datastore --confdir confdir [--sopin sopin] [--userpin userpin] [--verbose level]</code></pre><h2>DESCRIPTION</h2>
<p>Convert all objects inside a token repository to the new format introduced with version 3.12. All encrypted data inside the new format is stored using FIPS compliant methods. The new format affects the token's master key files (MK_SO and MK_USER), the NVTOK.DAT, and the token object files in the TOK_OBJ folder.</p>
<p>While using this tool no process using the token to be migrated must be running. Especially the pkcsslotd must be stopped before running this tool.</p>
<p>The tool creates a backup of the token repository to be migrated, and performs all migration actions on this backup, leaving the original repository folder completely untouched. The backup folder is located in the same directory as the original repository and is suffixed with _PKCSTOK_MIGRATE_TMP.</p>
<p>After a successful migration, the original repository is renamed with a suffix of _BAK and the backup folder is renamed to the original repository name, so that the migrated repository can immediately be used. The old folder may be deleted by the user manually later.</p>
<p>After a successful migration, the tool adds parameter 'tokversion = 3.12' to the token's slot configuration in the opencryptoki.conf file. The original config file is still available as opencryptoki.conf_BAK and may be removed by the user manually.</p>
<p>After an unsuccessful migration, the original repository is still available unchanged.</p>
<p>The <b>pkcstok_migrate</b> utility must be run as root.</p>
 <h2>OPTIONS SUMMARY</h2>
<dl> 
<dt><b>--slotid -s</b> <i>SLOT-NUMBER</i></dt> 
<dd>specifies the token slot number of the token repository to be migrated</dd> 
<dt><b>--datastore -d</b> <i>DATASTORE</i></dt> 
<dd>specifies the directory of the token repository to be migrated.</dd> 
<dt><b>--confdir -c</b> <i>CONFDIR</i></dt> 
<dd>specifies the directory where the opencryptoki.conf file is located.</dd> 
<dt><b>--sopin -p</b> <i>SOPIN</i></dt> 
<dd>specifies the SO pin. If not specified, the SO pin is prompted.</dd> 
<dt><b>--userpin -u</b> <i>USERPIN</i></dt> 
<dd>specifies the user pin. If not specified, the user pin is prompted.</dd> 
<dt><b>--verbose -v</b> <i>LEVEL</i></dt> 
<dd>specifies the verbose level: <i>none</i>, error, warn, info, devel, debug</dd> 
<dt><b>--help -h</b></dt> 
<dd>show usage information  </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-pkcsconf/">pkcsconf</a></b>(1),</dt> 
 
<dt><b><a href="/docs/linux/man/7-opencryptoki/">opencryptoki</a></b>(7),</dt> 
 
<dt><b><a href="/docs/linux/man/8-pkcsslotd/">pkcsslotd</a></b>(8).</dt> 

</dl>
