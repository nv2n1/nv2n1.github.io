---
title: "goid-tool(1)"
name: "goid-tool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-goid-tool/"
description: "goid-tool – smart card utility for GoID fingerprint card"
---

<p>goid-tool – smart card utility for GoID fingerprint card</p> <h2>SYNOPSIS</h2>
<pre><code>goid-tool [OPTIONS] [mode]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>goid-tool</b> utility can be used from the command line to read and write data of the <b>GoID fingerprint card</b>[1].</p> <h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>
<p>Print help message on screen.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Print the OpenSC package release version.</p>
<p><b>--reader</b> <i>string</i>, <b>-r</b> <i>string</i></p>
<p>Specify the number of the reader to use. By default, the first reader with present card is used. If the argument is an ATR, the reader with a matching card will be chosen.</p>
<p><b>--verbose</b>, <b>-v</b></p>
<p>Cause <b>goid-tool</b> to be more verbose. Use it multiple times to be even more verbose.</p>
<p><b>--verify-pin</b>, <b>-p</b></p>
<p>Verify PIN.</p>
<p><b>--verify-bio</b>, <b>-b</b></p>
<p>Verify finger print.</p>
<p><b>--verify-pin-or-bio</b></p>
<p>Verify PIN or finger print (user's choice).</p> <h2>OPTIONS FOR SOCMANAGER APPLET</h2>
<p><b>--new-pin</b></p>
<p>Change PIN</p>
<p><b>--new-bio</b></p>
<p>Use (several times) to change one or more biometric templates</p>
<p><b>--info</b></p>
<p>Dump Information about the SoCManager's configuration</p> <h2>OPTIONS FOR PACCESS APPLET</h2>
<p><b>--certificate</b> <i>filename</i>, <b>-c</b> <i>filename</i></p>
<p>Use (several times) to pass CV certificates</p>
<p><b>--key</b>, <b>-k</b>,</p>
<p>Private key for the CV certificate</p>
<p><b>--print-cardid</b></p>
<p>Print the card ID</p>
<p><b>--write-cardid</b> <i>data</i></p>
<p>Write the specified card ID</p>
<p><b>--print-paccessid</b></p>
<p>Print the PAccess ID</p>
<p><b>--write-paccessid</b> <i>data</i></p>
<p>Write the specified PAccess ID</p>
<p><b>--read-dg</b> <i>id</i></p>
<p>Read the specified data group; use several times to read out multiple files</p>
<p><b>--out-file</b> <i>filename</i></p>
<p>Write output to a file instead of printing it; use once for each use of <b>--read-dg</b></p>
<p><b>--write-dg</b> <i>id</i></p>
<p>Write the specified data group; use several times to write multiple files</p>
<p><b>--in-file</b> <i>filename</i></p>
<p>Read input from a file; use once for each use of <b>--write-dg</b></p>
<p><b>--delete-dg</b> <i>id</i></p>
<p>Delete the specified data group; use several times to delete multiple files</p>
<p><b>--create-dg</b> <i>id</i></p>
<p>Create the specified data group; use several times to create multiple files</p>
<p><b>--new-size</b> <i>size</i></p>
<p>File size of newly created DGs</p>
<p><b>--new-read-ac</b> <i>condition</i></p>
<p>Access condition for reading newly created DGs</p>
<p><b>--new-read-ac</b> <i>condition</i></p>
<p>Access condition for reading newly created DGs</p>
<p><b>--new-read-ac-chatbit</b> <i>index</i></p>
<p>Required access bit in certificate's CHAT for reading newly created DGs</p>
<p><b>--new-write-ac</b> <i>condition</i></p>
<p>Access condition for writing newly created DGs</p>
<p><b>--new-write-ac-chatbit</b> <i>index</i></p>
<p>Required access bit in certificate's CHAT for writing newly created DGs</p> <h2>SEE ALSO</h2>
<p><b>opensc.conf</b>(5)</p> <h2>AUTHORS</h2>
<p><b>goid-tool</b> was written by Frank Morgner &lt;frankmorgner@gmail.com&gt;.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>GoID fingerprint card</dd>
</dl>
<p>https://github.com/OpenSC/OpenSC/wiki/GoID-fingerprint-card</p>
