---

title: "kwalletcli_getpin(1)"
name: "kwalletcli_getpin"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kwalletcli_getpin/"
description: "kwalletcli_getpin – command line interface to pinentry"
---

<p><code>kwalletcli_getpin</code> – command line interface to pinentry</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kwalletcli_getpin</code></td> <td>[<code>-q</code>] [<code>-b</code> | <code>-m</code> | <code>-p</code> <var>prompt</var>] [<code>-E</code> | <code>-e</code> <var>errortext</var>] <br/> [<code>-N</code> <var>NoText</var>] [<code>-t</code> <var>desctext</var>] [<code>-Y</code> <var>YesText</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>kwalletcli_getpin</code> utility is a shell wrapper speaking to <code>pinentry</code> using the Assuan protocol. It will ask the user for a passphrase and print it, without any trailing newline, to standard output. There are options for asking a boolean question or displaying a message.</p>
<p>If <code>PINENTRY</code> is not empty but points to a non-existing or failing program, <code>pinentry</code> is not called. Instead, <a href="/docs/linux/man/1-xmessage/">xmessage</a>(1) is used for boolean queries and messages if <code>DISPLAY</code> is set; otherwise, <code>kwalletcli_getpin</code> uses simple terminal I/O on <code>GPG_TTY</code> using <a href="/docs/linux/man/1-stty/">stty</a>(1) to disable echo of terminal input for passphrase queries.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-b</code></dt> 
<dd>Ask for a confirmation (boolean) instead of a passphrase.</dd> 
<dt><code>-E</code></dt> 
<dd>Unset a previously set error text.</dd> 
<dt><code>-E</code> <var>errtxt</var></dt> 
<dd>Set the error text to <var>errtxt</var>, displaying a dialogue box with a red X icon indicating that this is a retry question.</dd> 
<dt><code>-m</code></dt> 
<dd>Display a message (one-button query) instead of asking.</dd> 
<dt><code>-N</code> <var>NoText</var></dt> 
<dd>Use <var>NoText</var> instead of <code>Cancel</code> for the text of the abort button, if any.</dd> 
<dt><code>-p</code> <var>prompt</var></dt> 
<dd>Set the small descriptive text shown in front of the input field (“the Prompt”) to <var>prompt</var>.</dd> 
<dt><code>-q</code></dt> 
<dd>Be more quiet.</dd> 
<dt><code>-t</code> <var>desctxt</var></dt> 
<dd>Set the descriptive text (the input challenge) to <var>desctxt</var>.</dd> 
<dt><code>-Y</code> <var>YesText</var></dt> 
<dd>Use <var>YesText</var> instead of <code>OK</code> for the text of the confirm button.</dd>
</dl>
<p>All input and output is assumed to be in UTF-8.</p> <h2>RETURN VALUES</h2>
<p>The <code>kwalletcli_getpin</code> utility exits 0 on success, 1 if the passphrase input was cancelled by the user, or &gt;1 if an error occurred. Confirmation (boolean) error codes are 0 for Yes, 1 for No, or &gt;1 if an error occurred. Messages return &gt;0 if an error occurred, 0 otherwise.</p>
<p>A summary of the error codes follows:</p>
<dl> 
<dt>0</dt> 
<dd>Read password successfully. Boolean question returned Yes/OK.</dd> 
<dt>1</dt> 
<dd>Boolean question returned No/Cancel.</dd> 
<dt>2</dt> 
<dd>Wrong command line syntax.</dd> 
<dt>3</dt> 
<dd>The process reading user input unexpectedly terminated or errored out.</dd> 
<dt>4</dt> 
<dd>Unexpected result reading from pinentry.</dd> 
<dt>5</dt> 
<dd>Unable to determine controlling tty, caller must set <code>GPG_TTY</code>.</dd> 
<dt>6</dt> 
<dd>Caught SIGHUP, SIGINT, SIGQUIT, SIGTRAP, SIGPIPE, or SIGTERM.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>DISPLAY</code></dt> 
<dd>If not set, pass current terminal information to <code>pinentry</code>.</dd> 
<dt><code>GPG_TERM</code></dt> 
<dd>Terminal type of the current tty. Defaults to the value of the environment variable <code>TERM</code>, or “vt100” if unset.</dd> 
<dt><code>GPG_TTY</code></dt> 
<dd>The current terminal, determined by <a href="/docs/linux/man/1-tty/">tty</a>(1) if unset.</dd> 
<dt><code>LC_CTYPE</code></dt> 
<dd>Passed to <code>pinentry</code>. Default: “en_US.UTF-8”</dd> 
<dt><code>LC_MESSAGES</code></dt> 
<dd>Passed to <code>pinentry</code>. Unset by default.</dd> 
<dt><code>PINENTRY</code></dt> 
<dd>The <code>pinentry</code> program to use. Default: “pinentry”</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gpg-agent/">gpg-agent</a>(1), <a href="/docs/linux/man/1-kwalletcli/">kwalletcli</a>(1), <a href="/docs/linux/man/1-pinentry/">pinentry</a>(1), <a href="/docs/linux/man/1-stty/">stty</a>(1), <a href="/docs/linux/man/1-tset/">tset</a>(1), <a href="/docs/linux/man/1-tty/">tty</a>(1)</p> <h2>AUTHORS</h2>
<p><code>kwalletcli_getpin</code> was written by mirabilos ⟨m@mirbsd.org⟩ mostly for tarent solutions GmbH.</p> <h2>CAVEATS</h2>
<p>Some newer pinentry features, such as three-button operation or setting the window title, are not supported yet.</p> <h2>BUGS</h2>
<p>Some <code>pinentry</code> programs may not support messages correctly and display them as boolean queries instead.</p>
<p>Some implementations display labels with the wrong charset.</p>
<p>Neither of these two problems is an issue in <code>kwalletcli_getpin</code> but a bug of the backend implementation.</p>
