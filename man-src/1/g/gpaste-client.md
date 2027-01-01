---

title: "gpaste-client(1)"
name: "gpaste-client"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpaste-client/"
description: "GPaste – A lightweight clipboard manager for the Gnome desktop"
---

<p>GPaste – A lightweight clipboard manager for the Gnome desktop</p>
 <h2>SYNOPSIS</h2>
<pre><code>[command |] gpaste-client [options...]</code></pre><h2>DESCRIPTION</h2>
<p>GPaste is a modular clipboard management system with a fully DBus-based daemon, a CLI client and a gtk+ tray icon.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>gpaste-client [history]</b></dt> 
<dd>Display the history with indexes</dd> 
<dt><b>gpaste-client history-size</b></dt> 
<dd>Display this size of the history</dd> 
<dt><b>gpaste-client get-history</b></dt> 
<dd>Get the name of the current history</dd> 
<dt><b>gpaste-client backup-history</b></dt> 
<dd>Backup the current history</dd> 
<dt><b>gpaste-client switch-history</b></dt> 
<dd>Switch to another history</dd> 
<dt><b>gpaste-client delete-history</b></dt> 
<dd>Delete a history</dd> 
<dt><b>gpaste-client list-histories</b></dt> 
<dd>List available histories</dd> 
<dt><b>gpaste-client add &lt;text&gt;</b></dt> 
<dd>Add the text into the history</dd> 
<dt><b>gpaste-client add-password &lt;name&gt; &lt;password&gt;</b></dt> 
<dd>Add the name - password couple to the history</dd> 
<dt><b>gpaste-client delete-password &lt;name&gt;</b></dt> 
<dd>Delete the password &lt;name&gt;</dd> 
<dt><b>gpaste-client set-password &lt;uuid&gt; &lt;name&gt;</b></dt> 
<dd>Mark the item matching &lt;uuid&gt; from the history as being a password named &lt;name&gt;</dd> 
<dt><b>gpaste-client rename-password &lt;old name&gt; &lt;new name&gt;</b></dt> 
<dd>Rename the password</dd> 
<dt><b>gpaste-client get &lt;uuid&gt;</b></dt> 
<dd>Get the item matching &lt;uuid&gt; from the history</dd> 
<dt><b>gpaste-client select &lt;uuid&gt;</b></dt> 
<dd>Put the item matching &lt;uuid&gt; from the history into the clipboard</dd> 
<dt><b>gpaste-client replace &lt;uuid&gt; &lt;contents&gt;</b></dt> 
<dd>Replace the contents of the item matching &lt;uuid&gt; from the history with the provided one</dd> 
<dt><b>gpaste-client merge [--decoration|-d &lt;string&gt;] [--separator|-s &lt;string&gt;] &lt;uuid&gt; … &lt;uuid&gt;</b></dt> 
<dd>Merge the items matching the uuids from the history and put the result in the clipboard <br/> If foo bar and baz are respectively uuids 5cb227f9-857d-490b-8ea1-f5f33f59f04e b4a7aa02-ef9a-4c29-b951-ebbdb4ed279b and 99da883b-0544-4cb4-92dd-733420a9db6d in history and you run <br/> gpaste-client merge -d '&quot;' -s ',' 5cb227f9-857d-490b-8ea1-f5f33f59f04e b4a7aa02-ef9a-4c29-b951-ebbdb4ed279b 99da883b-0544-4cb4-92dd-733420a9db6d <br/> You will end up with &quot;foo&quot;,&quot;bar&quot;,&quot;baz&quot; in your clipboard</dd> 
<dt><b>gpaste-client delete &lt;uuid&gt;</b></dt> 
<dd>Delete the item matching &lt;uuid&gt; from the history</dd> 
<dt><b>gpaste-client file &lt;path&gt;</b></dt> 
<dd>Put the content of the file at &lt;path&gt; into the clipboard</dd> 
<dt><b>command | gpaste-client</b></dt> 
<dd>Put the output of the command into the history</dd> 
<dt><b>gpaste-client empty</b></dt> 
<dd>Empty the history</dd> 
<dt><b>gpaste-client start</b></dt> 
<dd>Start tracking clipboard changes</dd> 
<dt><b>gpaste-client stop</b></dt> 
<dd>Stop tracking clipboard changes</dd> 
<dt><b>gpaste-client upload &lt;uuid&gt;</b></dt> 
<dd>Upload the item matching &lt;uuid&gt; to a pastebin service</dd> 
<dt><b>gpaste-client ui</b></dt> 
<dd>Launch the graphical tool</dd> 
<dt><b>gpaste-client daemon-reexec</b></dt> 
<dd>Reexecute the daemon, for example after upgrading GPaste</dd> 
<dt><b>gpaste-client settings</b></dt> 
<dd>Launch the configuration tool</dd> 
<dt><b>gpaste-client version</b></dt> 
<dd>Display the version</dd> 
<dt><b>gpaste-client daemon-version</b></dt> 
<dd>Display the daemon version</dd> 
<dt><b>gpaste-client help</b></dt> 
<dd>Display the help</dd> 
<dt><b>gpaste-client about</b></dt> 
<dd>Display the about dialog</dd> 
<dt><b>gpaste-client show-history</b></dt> 
<dd>Make the applet or extension display the history  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--use-index</b></dt> 
<dd>Use the item index instead of its uuid</dd> 
<dt><b>--oneline</b></dt> 
<dd>Display each item on one line, without new lines</dd> 
<dt><b>--raw</b></dt> 
<dd>Display the item raw (without index)</dd> 
<dt><b>--reverse</b></dt> 
<dd>Display the items in reverse order</dd> 
<dt><b>--zero</b></dt> 
<dd>Use NUL character instead of new lines between each item</dd>
</dl>
