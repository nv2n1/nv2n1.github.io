---
title: "gfsec-split-gpg(1)"
name: "gfsec-split-gpg"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfsec-split-gpg/"
description: "gfsec-split-gpg – Split a GnuPG primary private key"
---

<p>gfsec-split-gpg – Split a GnuPG primary private key</p>
 <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gfsec-split</code></td> <td>[<b>-h</b>|<b>--help</b>] [<b>-v</b>|<b>--version</b>] [<b>-u</b>|<b>--user-id</b> <i>id</i>] [<b>-k</b>|<b>--keep</b>] [<b>-c</b>|<b>--config</b> <i>file</i>] [<b>-i</b>|<b>--interactive</b>] [<b>-n</b>|<b>--threshold</b> <i>N</i>] <b>URI...</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>gfsec-split-gpg</b> is a wrapper script around <b>gfsec-split</b> to facilitate splitting a GnuPG private primary key into a number of shares and dispatching the resulting shares onto external storage supports.</p>
<p>The split key can then be temporarily reconstructed <b>gfsec-use</b>(1).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display the version message.</dd> 
<dt><b>-u</b>, <b>--user-id</b> <b>uid</b></dt> 
<dd>Split the primary key associated with the specified OpenPGP User ID. This option is only needed if the GnuPG private keyring contains more than one primary private key.</dd> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>By default, <b>gfsec-split-gpg</b> will remove the key from the GnuPG keyring once it has been successfully split. Use this option to prevent the key from being removed.</dd> 
<dt><b>-c</b>, <b>--config</b> <b>file</b></dt> 
<dd>Write the configuration file (allowing to reconstruct the secret with <b>gfsec-use</b>(1) ) to the specified file. Default is $XDG_CONFIG_HOME/gfsecret/masterkey.conf. If FILE is a single filename without extension and without a directory part, the file will be placed under the $XDG_CONFIG_HOME/gfsecret directory with a .conf extension.</dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Present the user with an interactive menu to specify the shares to create.</dd> 
<dt><b>-n</b>, <b>--threshold</b> <b>N</b></dt> 
<dd>Specify the minimal number of shares required to re-assemble the split file. Default is 2.  </dd>
</dl> <h2>NOTES</h2>
<p>This script will only work with GnuPG 2.1 or higher. It will abort before attempting anything if it cannot detect a binary for the correct GnuPG version.</p>
 <h2>EXAMPLE INVOCATION</h2>
<pre>gfsec-split-gpg alice \
  file:///home/alice/.local/share/gfsecret/mykey \
  label://USBSTICK/mykey \
  mtp://RF2GB6X704P/Documents/mykey \</pre>

<p>The above example will split Alice's primary private key into three shares: one on the local filesystem, one on the USB mass storage device with the label <i>USBSTICK</i>, and one on the MTP-compliant device with the serial <i>RF2GB6X704P</i>. A configuration file will be written in <i>$XDG_CONFIG_HOME/gfsecret/mysecret</i> allowing to automatically reconstruct the file with <b>gfsec-use</b>(1) provided at least one of the two removable supports are present.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to <a href="mailto:devel@incenp.org">Damien Goutte-Gattat</a>.</p>
 <h2>SEE ALSO</h2>
<p><b>gfsec-split</b>(1), <b>gfsec-use</b>(1)</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2017 Damien Goutte-Gattat</p>
<p>This program is released under the GNU General Public License. See the COPYING file in the source distribution or <a href="http://www.gnu.org/licenses/gpl.html">http://www.gnu.org/licenses/gpl.html</a>.</p>
