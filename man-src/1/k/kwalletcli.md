---

title: "kwalletcli(1)"
name: "kwalletcli"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kwalletcli/"
description: "kwalletcli – command line interface to the KDE Wallet"
---

<p><code>kwalletcli</code> – command line interface to the KDE Wallet</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kwalletcli</code></td> <td>[<code>-q</code>] <code>-hV</code></td> </tr>
</table><table> <tr> <td><code>kwalletcli</code></td> <td>[<code>-q</code>] <code>-f</code> <var>folder</var> <code>-e</code> <var>entry</var> [<code>-P</code> | <code>-p</code> <var>password</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>kwalletcli</code> utility is a command line interface to KWallet. It will only work if KDE is running (DCOP) and reachable (via X11). <code>kwalletcli</code> can be used to get password entries from the default Wallet, or to write them there.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-e</code> <var>entry</var></dt> 
<dd>Define the key (<var>entry</var>) to use when accessing the Wallet. Mandatory.</dd> 
<dt><code>-f</code> <var>folder</var></dt> 
<dd>Set the <var>folder</var> to use when accessing the Wallet. Mandatory.</dd> 
<dt><code>-h</code></dt> 
<dd>Display the usage.</dd> 
<dt><code>-P</code></dt> 
<dd>Read the password to write from standard input. Currently limited to 65535 octets.</dd> 
<dt><code>-p</code> <var>password</var></dt> 
<dd>Write <var>password</var> into the designated location in the Wallet.</dd> 
<dt><code>-q</code></dt> 
<dd>Be more quiet. In combination with <code>-V</code>, do not display anything.</dd> 
<dt><code>-V</code></dt> 
<dd>Display the <code>kwalletcli</code> version information.</dd>
</dl>
<p>Default mode of operation, that is, unless <code>-P</code> or <code>-p</code> are used, is to read the password from the default Wallet and print it to standard output as-is, without any trailing newline.</p>
<p>There is currently no way to specify a Wallet other than the default.</p>
<p>All input and output is assumed to be in UTF-8. The password string (whether read from standard input or command line) is now converted from “possibly UTF-8 but binary transparent” to standards-conformant UTF-8 for the Qt side, and back upon reading out.</p> <h2>RETURN VALUES</h2>
<p>The <code>kwalletcli</code> utility exits 0 on success or &gt;0 if an error occurred:</p>
<dl> 
<dt>1</dt> 
<dd>The entry specified cannot be found (read access).</dd> 
<dt>2</dt> 
<dd>The usage was shown.</dd> 
<dt>3</dt> 
<dd>The Wallet could not be opened. May be a missing DCOP connection. Perhaps <code>DISPLAY</code> is not set.</dd> 
<dt>4</dt> 
<dd>The folder specified cannot be found (read access).</dd> 
<dt>5</dt> 
<dd>The folder specified cannot be opened.</dd> 
<dt>6</dt> 
<dd>The value to the key specified could not be retrieved.</dd> 
<dt>8</dt> 
<dd>An error occurred trying to write the value.</dd>
</dl>
<p>The exit codes 1 and 4, on reading, are not fatal; they merely indicate that the folder or entry specified does not exist. The other errors are fatal and may be used to indicate the user that the KWallet should not be used any more during the current session.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>DISPLAY</code></dt> 
<dd>The X11 display to use for communicating with the KDE Wallet.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command...</p>

<p><code>$ printf '%s\n' &quot;secret&quot; | kwalletcli -f passwords -e sitename -P</code></p>
<p>... stores the password “secret” as <code>passwords\sitename</code> inside the default Wallet. To read it out, use:</p>

<p><code>$ password=$(kwalletcli -f passwords -e sitename)</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-kwalletcli_getpin/">kwalletcli_getpin</a>(1)</p> <h2>AUTHORS</h2>
<p><code>kwalletcli</code> was written by mirabilos ⟨m@mirbsd.org⟩ mostly for tarent solutions GmbH.</p> <h2>CAVEATS</h2>
<p>Do not use <code>-p</code> <var>password</var> to store it, unless you absolutely must. It is a security risk, because the command line invocation is public information in a normal Unix environment. Use <code>-P</code> instead and provide the <var>password</var> on standard input.</p>
<p>Beware of trailing newlines, especially outside of <a href="/docs/linux/man/1-mksh/">mksh</a>(1) scripts!</p> <h2>BUGS</h2>
<p>If <code>DISPLAY</code> is not set, not valid, or <code>kdeinit</code> or <code>kdeinit4</code> cannot start for other reasons, <code>kwalletcli</code> may not recover gracefully. In KDE 4 versions, this may even result in a Segmentation fault. The author does not know of a way to catch this early; patches are welcome.</p>
