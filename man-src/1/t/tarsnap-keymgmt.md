---

title: "tarsnap-keymgmt(1)"
name: "tarsnap-keymgmt"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tarsnap-keymgmt/"
description: "tarsnap-keymgmt – generate subsets of tarsnap(1) key files"
---

<p><code>tarsnap-keymgmt</code> – generate subsets of <a href="/docs/linux/man/1-tarsnap/">tarsnap</a>(1) key files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tarsnap-keymgmt</code></td> <td><code>--outkeyfile</code> <var>new-key-file</var> [<code>-r</code>] [<code>-w</code>] [<code>-d</code>] [<code>--nuke</code>] [<code>--passphrased</code>] [<code>--passphrase-mem</code> <var>maxmem</var>] [<code>--passphrase-time</code> <var>maxtime</var>] <var>key-file ...</var></td> </tr>
</table><table> <tr> <td><code>tarsnap-keymgmt</code></td> <td><code>--print-key-id</code> <var>key-file</var></td> </tr>
</table><table> <tr> <td><code>tarsnap-keymgmt</code></td> <td><code>--print-key-permissions</code> <var>key-file</var></td> </tr>
</table><table> <tr> <td><code>tarsnap-keymgmt</code></td> <td><code>--version</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>tarsnap-keymgmt</code> reads the provided key files and writes a new key file (specified by <code>--outkeyfile</code> <var>new-key-file</var>) containing only the keys required for the operations specified via the <code>-r</code> (list and extract archives), <code>-w</code> (write archives), <code>-d</code> (delete archives), and <code>--nuke</code> flags. Note that <code>-d</code> implies <code>-r</code> since it is impossible to delete an individual archive without being able to read it; while a key file generated with <code>--nuke</code> can be used to delete all the archives stored, but not individual archives.</p>
<p>The following list shows which permissions are required for various <a href="/docs/linux/man/1-tarsnap/">tarsnap</a>(1) <i>command modes</i>.</p> <dl> 
<dt><i>--recover</i></dt> 
<dd>requires either (1) <code>-d</code> (archive deleting), (2) <code>-w</code> (archive creating), or (3) <code>--nuke</code> keys.</dd> 
<dt><i>--fsck</i></dt> 
<dd>requires either (1) both <code>-w</code> (archive writing) and <code>-r</code> (archive reading) keys, or (2) <code>-d</code> (archive deleting) keys.</dd> 
<dt><i>--fsck-prune</i></dt> 
<dd>requires <code>-d</code> (archive deleting) keys, since it needs to be able to delete corrupted archives.</dd>
</dl> <p>If the <code>--passphrased</code> option is specified, the user will be prompted to enter a passphrase (twice) to be used to encrypt the key file.</p>
<p>If the <code>--passphrase-mem</code> <var>maxmem</var> option is specified, a maximum of <var>maxmem</var> bytes of RAM will be used in the scrypt key derivation function to encrypt the key file; it may be necessary to set this option if a key file is being created on a system with far more RAM than the system on which the key file will be used.</p>
<p>If the <code>--passphrase-time</code> <var>maxtime</var> option is specified, a maximum of approximately <var>maxtime</var> seconds will be used in the scrypt key derivation function to encrypt the key file.</p>
<p>Note that if none of the <code>-w</code>, <code>-r</code>, <code>-d</code>, or <code>--nuke</code> options are specified, a key file will be produced which does not contain any keys. This is probably not very useful.</p>
<p>The <code>--print-key-id</code> <var>key-file</var> option displays the 64-bit integer corresponding to the key's machine number. This may be useful for scripts or GUIs which manage a user's Tarsnap account, but is not likely to be helpful for command-line use.</p>
<p>The <code>--print-key-permissions</code> <var>key-file</var> option displays the permissions which the key possesses.</p>
<p>The <code>--version</code> option prints the version number of <code>tarsnap-keymgmt</code>, then exits.</p>
