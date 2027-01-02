---
title: "gfsec-split(1)"
name: "gfsec-split"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfsec-split/"
description: "gfsec-split – Split a file into shares and dispatch them"
---

<p>gfsec-split – Split a file into shares and dispatch them</p>
 <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gfsec-split</code></td> <td>[<b>-h</b>|<b>--help</b>] [<b>-v</b>|<b>--version</b>] [<b>-n</b>|<b>--threshold</b> <i>N</i>] [<b>-c</b>|<b>--config</b> <i>file</i>] [<b>-i</b>|<b>--interactive</b>] [<b>-k</b>|<b>--keep</b>] [<b>-o</b>|<b>--output</b> <i>file</i>] [<b>-r</b>|<b>--restore-cmd</b> <i>command</i>] [<b>-d</b>|<b>--destroy-cmd</b> <i>command</i>] [<b>-l</b>|<b>--list-supports</b>] <b>file</b> <b>URI...</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>gfsec-split</b> splits a file into a number of shares and dispatches the resulting shares onto external storage supports.</p>
<p>The split file can then be temporarily reconstructed using the accompanying program <b>gfsec-use</b>(1).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display the version message.</dd> 
<dt><b>-n</b>, <b>--threshold</b> <b>N</b></dt> 
<dd>Specify the minimal number of shares required to re-assemble the split file. Default is 2.</dd> 
<dt><b>-c</b>, <b>--config</b> <b>file</b></dt> 
<dd>Write the configuration file (allowing to reconstruct the secret with <b>gfsec-use</b>(1) ) to the specified file. Default is the basename of the split file in $XDG_CONFIG_HOME/gfsecret. If FILE is a single filename without extension and without a directory part, the file will be placed under the $XDG_CONFIG_HOME/gfsecret directory with a .conf extension.</dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Present the user with an interactive menu to specify the shares to create.</dd> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>By default, <b>gfsec-split</b> will delete the original file once it has been successfully split. Use this option to prevent the file to be deleted. <b>-o</b>, <b>--output</b> <b><i>file</i></b> Specify the location where gfsec-use will write the reconstructed secret. The default is to use the original location. If set to an empty string, no location will be written in the configuration file. <b>-r</b>, <b>--restore-cmd</b> <b><i>command</i></b> Specify the command that gfsec-use will call to restore the secret. <b>-d</b>, <b>--destroy-cmd</b> <b><i>command</i></b> Specify the command that gfsec-use will call to destroy the secret when it is no longer needed. The same command will also be called by gfsec-split to destroy the secret once it has been split, unless the -k option has been used.</dd> 
<dt><b>-l</b>, <b>--list-supports</b></dt> 
<dd>List all the currently available supports which can be used to store shares, then quit.  </dd>
</dl> <h2>SHARE URIs</h2>
<p>Shares are described using a URI-like syntax. For each share, the URI indicates a storage device and a pathname on that device.</p>

<p>Supported URI schemes are:</p>
<dl> 
<dt>file:///</dt> 
<dd>Indicates a file on the local filesystem.</dd> 
<dt>uuid://<i>uuid</i>/</dt> 
<dd>Indicates a file on the external volume identified by the specified UUID.</dd> 
<dt>label://<i>label</i>/</dt> 
<dd>Indicates a file on the external volume identified by the specified label.</dd> 
<dt>mtp://<i>serial</i>/</dt> 
<dd>Indicates a file on the MTP device identified by the specified serial number.</dd> 
<dt>http://<i>host</i>/</dt> 
<dd>Indicates a file on a web server identified by its hostname.</dd> 
<dt>https://<i>host</i>/</dt> 
<dd>Same as the previous one, but the web server is to be accessed through a secure connection.  </dd>
</dl> <h2>EXAMPLE INVOCATION</h2>
<pre>gfsec-split \
  /home/alice/mysecret \
  file:///home/alice/.local/share/gfsecret/mysecret \
  label://USBSTICK/mysecret \
  mtp://RF2GB6X704P/Documents/mysecret \</pre>

<p>The above example will split the file <i>/home/alice/mysecret</i> into three shares: one on the local filesystem, one on the USB mass storage device with the label <i>USBSTICK</i>, and one on the MTP-compliant device with the serial <i>RF2GB6X704P</i>. A configuration file will be written in <i>$XDG_CONFIG_HOME/gfsecret/mysecret</i> allowing to automatically reconstruct the file with <b>gfsec-use</b>(1) provided at least one of the two removable supports are present.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to <a href="mailto:devel@incenp.org">Damien Goutte-Gattat</a>.</p>
 <h2>SEE ALSO</h2>
<p><b>gfsec-use</b>(1), <b>gfsplit</b>(1), <b>gfcombine</b>(1), <b>libgfshare</b>(3), <b>gfshare</b>(7)</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2017,2021 Damien Goutte-Gattat</p>
<p>This program is released under the GNU General Public License. See the COPYING file in the source distribution or <a href="http://www.gnu.org/licenses/gpl.html">http://www.gnu.org/licenses/gpl.html</a>.</p>
