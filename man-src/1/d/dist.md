---

title: "dist(1)"
name: "dist"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dist/"
description: "dist – distribute an nmh message to additional addresses"
---

<p>dist – distribute an nmh message to additional addresses</p> <h2>SYNOPSIS</h2>
<pre><code>dist [-help] [-version] [+folder] [msg] [-form formfile] [-annotate | -noannotate] [-inplace | -noinplace] [-draftfolder +folder] [-draftmessage msg] [-nodraftfolder] [-editor editor] [-noedit] [-width columns] [-from address] [-to address] [-cc address] [-fcc +folder] [-whatnowproc program] [-nowhatnowproc] [-atfile] [-noatfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>dist</b> is similar to <b>forw</b>. It prepares the specified message for redistribution to addresses that (presumably) are not on the original address list.</p>
<p>The default message form contains the following elements:</p>
 <pre>Resent-From: {from switch} or &lt;Local-Mailbox&gt; or &lt;username@hostname&gt;
Resent-To: {to switch} or blank
Resent-cc: {cc switch} or blank
Resent-fcc: {fcc switch} or blank</pre> <p>If a file named “<i>distcomps</i>” exists in the user's nmh directory, it will be used instead of this default form. You may specify an alternate forms file with the switch <b>-form</b> <i>formfile</i>. Forms are processed via the <b>nmh</b> template system; see <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) for details. Components from the redistributed message are available as standard component escapes in the forms file.</p>
<p>In addition to the standard <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) escapes, the following <i>component</i> escapes are also supported:</p>
 <pre><i>Escape	Returns	Description</i>
fcc	string	Any folders specified with `-fcc folder'
nmh-from	string	Addresses specified with `-from address'
nmh-to	string	Addresses specified with `-to address'
nmh-cc	string	Addresses specified with `-cc address'</pre> <p>See <i><a href="/docs/linux/man/1-forw/">forw</a></i>(1) for descriptions of the <b>-from</b>, <b>-to</b>, <b>-cc</b>, and <b>-fcc</b> switches.</p>
<p>If the draft already exists, <b>dist</b> will ask you as to the disposition of the draft. A reply of <b>quit</b> will abort <b>dist</b>, leaving the draft intact; <b>replace</b> will replace the existing draft with a blank skeleton; and <b>list</b> will display the draft.</p>
<p>Only those addresses in “<i>Resent-To:</i>”, “<i>Resent-cc:</i>”, and “<i>Resent-Bcc:</i>” will be sent. Also, a “<i>Resent-Fcc: folder</i>” will be honored (see <i><a href="/docs/linux/man/1-send/">send</a></i>(1)). Note that with <b>dist</b>, the draft should contain only “<i>Resent-xxx:</i>” fields and no body. The headers and the body of the original message are copied to the draft when the message is sent. Use care in constructing the headers for the redistribution.</p>
<p>Because the draft is minimal, the <i><a href="/docs/linux/man/1-prompter/">prompter</a></i>(1) editor is quite useful with <b>dist</b>.</p>
<p>If the <b>-annotate</b> switch is given, the message being distributed will be annotated with the lines:</p>
<p>Resent: date
<br/>
Resent: addrs</p><p>where each address list contains as many lines as required. This annotation will be done only if the message is sent directly from <b>dist</b>. If the message is not sent immediately from <b>dist</b>, “<b>comp</b> <b>-use</b>” may be used to re-edit and send the constructed message, but the annotations won't take place. Normally annotations are done in place in order to preserve any links to the message. You may use the <b>-noinplace</b> switch to change this.</p><p>See <i><a href="/docs/linux/man/1-comp/">comp</a></i>(1) for a description of the <b>-editor</b> and <b>-noedit</b> switches. Note that while in the editor, with <b>-atfile</b> and if the current directory is writable, the message being resent is available through a link named “@” (assuming the default <i>whatnowproc</i>). In addition, the actual pathname of the message is stored in the environment variable <b>$editalt</b>, and the pathname of the folder containing the message is stored in the environment variable <b>$mhfolder</b>. The creation of the “@” file is controlled via the <b>-atfile</b> and <b>-noatfile</b> options.</p>
<p>The <b>-draftfolder</b> <i>+folder</i> and <b>-draftmessage</b> <i>msg</i> switches invoke the <b>nmh</b> draft folder facility. This is an advanced (and highly useful) feature. Consult <i><a href="/docs/linux/man/5-mh-draft/">mh-draft</a></i>(5) for more information.</p>
<p>Upon exiting from the editor, <b>dist</b> will invoke the <b>whatnow</b> program. See <i><a href="/docs/linux/man/1-whatnow/">whatnow</a></i>(1) for a discussion of available options. The invocation of this program can be inhibited by using the <b>-nowhatnowproc</b> switch. (In fact, it is the <b>whatnow</b> program which starts the initial edit. Hence, <b>-nowhatnowproc</b> will prevent any edit from occurring.)</p> <h2>FILES</h2>
<dl> 
<dt>/etc/nmh/distcomps</dt> 
<dd>The default message skeleton.</dd> 
<dt>&lt;mh-dir&gt;/distcomps</dt> 
<dd>The user's message skeleton.</dd> 
<dt>$HOME/.mh_profile</dt> 
<dd>The user's profile.</dd> 
<dt>&lt;mh-dir&gt;/draft</dt> 
<dd>The draft file.</dd>
</dl> <h2>PROFILE COMPONENTS</h2>
<dl> 
<dt>Path:</dt> 
<dd>To determine the user's nmh directory.</dd> 
<dt>Current-Folder:</dt> 
<dd>To find the default current folder.</dd> 
<dt>Draft-Folder:</dt> 
<dd>To specify the default draftfolder.</dd> 
<dt>Editor:</dt> 
<dd>To override the default editor.</dd> 
<dt>fileproc:</dt> 
<dd>Program to refile the message.</dd> 
<dt>whatnowproc:</dt> 
<dd>Program to ask the “What now?” questions.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-comp/">comp</a></i>(1), <i><a href="/docs/linux/man/1-forw/">forw</a></i>(1), <i><a href="/docs/linux/man/5-mh-draft/">mh-draft</a></i>(5), <i><a href="/docs/linux/man/1-prompter/">prompter</a></i>(1), <i><a href="/docs/linux/man/1-repl/">repl</a></i>(1), <i><a href="/docs/linux/man/1-send/">send</a></i>(1), <i><a href="/docs/linux/man/1-whatnow/">whatnow</a></i>(1)</p> <h2>DEFAULTS</h2>
<dl> 
<dt>+folder</dt> 
<dd>The current folder.</dd> 
<dt>msg</dt> 
<dd>The current message.</dd> 
<dt>-noannotate</dt> 
 
<dt>-nodraftfolder</dt> 
 
<dt>-inplace</dt> 
 
<dt>-noatfile</dt> 

</dl> <h2>CONTEXT</h2>
<p>If a folder is given, it will become the current folder. The message distributed will become the current message.</p> <h2>HISTORY</h2>
<p><b>dist</b> originally used headers of the form “<i>Distribute-xxx:</i>” instead of “<i>Resent-xxx:</i>”. In order to conform with the ARPA Internet standard, RFC 822, the “<i>Resent-xxx:</i>” form is now used. <b>dist</b> will recognize “<i>Distribute-xxx:</i>” type headers and automatically convert them to “<i>Resent-xxx:</i>”.</p> <h2>BUGS</h2>
<p><b>dist</b> does not rigorously check the message being distributed for adherence to the transport standard, but <b>post</b> called by <b>send</b> does. The <b>post</b> program will balk (and rightly so) at poorly formatted messages, and <b>dist</b> won't correct things for you.</p>
<p>If <i>whatnowproc</i> is <b>whatnow</b>, then <b>comp</b> uses a built-in <b>whatnow</b>, it does not actually run the <b>whatnow</b> program. Hence, if you define your own <i>whatnowproc</i>, don't call it <b>whatnow</b> since <b>comp</b> won't run it.</p>
