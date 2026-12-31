---

title: "whatnow(1)"
name: "whatnow"
section: "1"
letter: "w"
url: "/docs/linux/man/1-whatnow/"
description: "whatnow – prompting front-end for writing nmh messages"
---

<p>whatnow – prompting front-end for writing nmh messages</p> <h2>SYNOPSIS</h2>
<pre><code>whatnow [-help] [-version] [-draftfolder +folder] [-draftmessage msg] [-nodraftfolder] [-editor editor] [-noedit] [-prompt string] [file]</code></pre><h2>DESCRIPTION</h2>
<p><b>whatnow</b> is the default program that queries the user about the disposition of a composed draft. It is normally automatically invoked by one of the <b>nmh</b> commands <b>comp</b>, <b>dist</b>, <b>forw</b>, or <b>repl</b> after the initial edit.</p>
<p>When started, the editor is started on the draft (unless <b>-noedit</b> is given, in which case the initial edit is suppressed). Then, <b>whatnow</b> repetitively prompts the user with “What now?” and awaits a response. The valid responses are:</p>
 <dl> 
<dt><b>edit</b></dt> 
<dd>Re-edit using the same editor that was used on the preceding round unless a profile entry “&lt;lasteditor&gt;-next: &lt;editor&gt;” names an alternate editor.</dd> 
<dt><b>edit</b> <i>editor</i></dt> 
<dd>Invoke <i>editor</i> for further editing.</dd> 
<dt><b>refile</b> <i>+folder</i></dt> 
<dd>Refile the draft into <i>folder .</i></dd> 
<dt><b>mime</b></dt> 
<dd>Process the draft as a MIME composition file using the <i>buildmimeproc</i> command which defaults to <i><a href="/docs/linux/man/1-mhbuild/">mhbuild</a></i>(1).</dd> 
<dt><b>display</b></dt> 
<dd>List the message being replied to or distributed on the terminal.</dd> 
<dt><b>list</b></dt> 
<dd>List the draft on the terminal.</dd> 
<dt><b>send</b></dt> 
<dd>Send the message.</dd> 
<dt><b>send -watch</b></dt> 
<dd>Send the message and monitor the delivery process.</dd> 
<dt><b>push</b></dt> 
<dd>Send the message in the background.</dd> 
<dt><b>whom</b></dt> 
<dd>List the addresses to whom the message will go.</dd> 
<dt><b>whom -check</b></dt> 
<dd>List the addresses and verify that they are acceptable to the transport service.</dd> 
<dt><b>quit</b></dt> 
<dd>Preserve the draft and exit.</dd> 
<dt><b>quit -delete</b></dt> 
<dd>Delete the draft and exit.</dd> 
<dt><b>delete</b></dt> 
<dd>Delete the draft and exit.</dd> 
<dt><b>cd</b> <i>directory</i></dt> 
<dd>Use <i>directory</i> when interpreting attachment file names. This does not change <i>whatnow</i>'s process's current working directory so it and child processes, e.g. <i>edit</i>'s, do not see the change.</dd> 
<dt><b>pwd</b></dt> 
<dd>Print the working directory for attachment files.</dd> 
<dt><b>ls</b> [<i>ls-options</i>]</dt> 
<dd>List files in the attachment working directory using <i><a href="/docs/linux/man/1-ls/">ls</a></i>(1).</dd> 
<dt><b>attach [-v]</b> <i>files</i></dt> 
<dd>Add the named files to the message as MIME attachments; <b>-v</b> displays the <i><a href="/docs/linux/man/1-mhbuild/">mhbuild</a></i>(1) directive that <i><a href="/docs/linux/man/1-send/">send</a></i>(1) will use.</dd> 
<dt><b>alist [-ln]</b></dt> 
<dd>List the MIME attachments' filenames. <b>-l</b> gives a long listing showing their full path. <b>-n</b> numbers them for use with <b>detach .</b></dd> 
<dt><b>detach [-n]</b> <i>files-or-numbers</i></dt> 
<dd>Remove MIME attachments, either by file name or by number with <b>-n</b>.</dd>
</dl> <p>When entering your response, you need only type enough characters to uniquely identify the response.</p>
<p>For the <b>edit</b> response, any valid switch to the editor is valid.</p>
<p>For the <b>send</b> and <b>push</b> responses, any valid switch to <i><a href="/docs/linux/man/1-send/">send</a></i>(1) is valid (as <b>push</b> merely invokes <b>send</b> with the <b>-push</b> option).</p>
<p>For the <b>whom</b> response, any valid switch to <i><a href="/docs/linux/man/1-whom/">whom</a></i>(1) is valid.</p>
<p>For the <b>refile</b> response, any valid switch to the <i>fileproc</i> is valid.</p>
<p>For the <b>display</b> and <b>list</b> responses, any valid argument to the <i>lproc</i> is valid. If any non-switch arguments are present, then the pathname of the draft will be excluded from the argument list given to the <i>lproc</i> (this is useful for listing another <b>nmh</b> message).</p>
<p>See <i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5) for further information about how editors are used by <b>nmh</b>. It also discusses how environment variables can be used to direct <b>whatnow</b>'s actions in complex ways.</p>
<p>The <b>-prompt</b> <i>string</i> switch sets the prompting string for <b>whatnow</b>.</p>
<p>The <b>-draftfolder</b> <i>+folder</i> and <b>-draftmessage</b> <i>msg</i> switches invoke the <b>nmh</b> draft folder facility. This is an advanced (and highly useful) feature. Consult <i><a href="/docs/linux/man/5-mh-draft/">mh-draft</a></i>(5) for more information.</p>
<p>If your <b>nmh</b> was configured with readline enabled, you'll be able to use filename completion and other readline features at the prompt. These are particularly useful with the <b>cd</b>, <b>ls</b>, <b>attach</b>, and <b>detach</b> commands for managing MIME attachments.</p> <h2>FILES</h2>
<pre>^$HOME/.mh_profile~^The user profile
^&lt;mh-dir&gt;/draft~^The draft file</pre> <h2>PROFILE COMPONENTS</h2>
<pre>^Path:~^To determine the user's nmh directory
^Draft-Folder:~^To specify the default draftfolder
^Editor:~^To override the default editor
^&lt;lasteditor&gt;-next:~^To name an editor to be used after exit
^~^from &lt;lasteditor&gt;
^buildmimeproc:~^Program to translate MIME composition files
^fileproc:~^Program to refile the message
^lproc:~^Program to list the contents of a message
^sendproc:~^Program to use to send the message
^whomproc:~^Program to determine who a message would go to</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-mh-draft/">mh-draft</a></i>(5), <i><a href="/docs/linux/man/1-send/">send</a></i>(1), <i><a href="/docs/linux/man/1-whom/">whom</a></i>(1)</p> <h2>DEFAULTS</h2>
<pre>`<b>-prompt</b>' defaults to “What Now? ”</pre> <h2>BUGS</h2>
<p>If the initial edit fails, <b>whatnow</b> deletes your draft (by renaming it with a site-dependent prefix (usually a comma); failure of a later edit preserves the draft.</p>
<p>If the <i>buildmimeproc</i> fails (returns a nonzero status), <b>whatnow</b> simply prints a “What now?” prompt. <b>whatnow</b> depends on the <i>buildmimeproc</i> to tell the user that something went wrong.</p>
<p>If <i>whatnowproc</i> is <b>whatnow</b>, then <b>comp</b>, <b>dist</b>, <b>forw</b>, and <b>repl</b> use a built-in <b>whatnow</b>, and do not actually run the <b>whatnow</b> program. Hence, if you define your own <i>whatnowproc</i>, don't call it <b>whatnow</b> since it won't be run.</p>
<p>If <i>sendproc</i> is <b>send</b>, then <b>whatnow</b> uses a built-in <b>send</b>, it does not actually run the <b>send</b> program. Hence, if you define your own <i>sendproc</i>, don't call it <b>send</b> since <b>whatnow</b> won't run it.</p>
