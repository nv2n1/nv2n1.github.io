---

title: "stoken-gui(1)"
name: "stoken-gui"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stoken-gui/"
description: "stoken-gui – GTK+ software token"
---

<p>stoken-gui – GTK+ software token</p> <h2>SYNOPSIS</h2>
<pre><code>stoken-gui [opts]</code></pre><h2>DESCRIPTION</h2>
<p><b>stoken-gui</b> is a software token compatible with RSA SecurID 128-bit (AES) tokens. The graphical user interface provides limited support for password entry and viewing the current token. Initial token importation and other configuration items are handled through the command-line interface, <b><a href="/docs/linux/man/1-stoken/">stoken</a>(1)</b>.</p>
<p>After using <b>stoken import</b> to populate <i>~/.stokenrc</i>, <b>stoken-gui</b> may be invoked to display the tokencode and counter. The tokencode changes once a minute; <b>stoken-gui</b> may be left running forever and will copy the current tokencode to the clipboard on demand.</p>
<p>If a password and/or PIN is required, <b>stoken-gui</b> will pop up a dialog box requesting the appropriate information.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--small</b></dt> 
<dd>Show a minimal window that only displays a tokencode and a progress bar. Clicking on the tokencode copies it to the clipboard.</dd> 
<dt><b>--rcfile=</b><i>file</i><b></b></dt> 
<dd>Use an alternate <i>.stokenrc</i> file. This is typically used to support multiple tokens on the same user account.</dd> 
<dt><b>--password=</b><i>password</i><b>, </b><b>-p</b><b> </b><i>password</i><b></b></dt> 
<dd>Use a password supplied from the command line, instead of prompting the user. See notes in <b>SECURITY CONSIDERATIONS</b> on the <b><a href="/docs/linux/man/1-stoken/">stoken</a>(1)</b> man page.</dd> 
<dt><b>--pin=</b><i>pin</i><b>, </b><b>-n</b><b> </b><i>pin</i><b></b></dt> 
<dd>Use a PIN supplied from the command line, instead of prompting the user. See notes in <b>SECURITY CONSIDERATIONS</b> on the <b><a href="/docs/linux/man/1-stoken/">stoken</a>(1)</b> man page.</dd> 
<dt><b>--force</b>, <b>-f</b></dt> 
<dd>Override token expiration date check.</dd> 
<dt><b>--file=</b><i>file</i><b></b></dt> 
<dd>Use a token from <i>file</i> instead of the <i>.stokenrc</i> file. For testing purposes only.</dd> 
<dt><b>--token=</b><i>token_string</i><b></b></dt> 
<dd>Use a token from the command line instead of the <i>.stokenrc</i> file. See above notes on <b>--file</b>.</dd> 
<dt><b>--random</b></dt> 
<dd>Generate a random token on the fly. Used for testing or demonstrations only. These tokens should <b>not</b> be used for real authentication.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Display basic usage information.</dd> 
<dt><b>--version</b>, <b>-v</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-stoken/">stoken</a></b>(1).</p> <h2>FILES</h2>
<dl> 
<dt>~/.stokenrc</dt> 
<dd>Default configuration file.</dd>
</dl> <h2>AUTHOR</h2>
<p>Kevin Cernekee &lt;cernekee@gmail.com&gt;</p>
