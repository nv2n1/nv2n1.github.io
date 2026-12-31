---

title: "comp(1)"
name: "comp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-comp/"
description: "comp – compose an nmh message"
---

<p>comp – compose an nmh message</p> <h2>SYNOPSIS</h2>
<pre><code>comp [-help] [-version] [+folder] [msg] [-form formfile] [-use | -nouse] [-file file] [-draftfolder +folder] [-draftmessage msg] [-nodraftfolder] [-editor editor] [-noedit] [-width columns] [-from address] [-to address] [-cc address] [-fcc +folder] [-subject text] [-whatnowproc program] [-nowhatnowproc] [-build]</code></pre><h2>DESCRIPTION</h2>
<p><b>comp</b> is used to create a new message to be mailed. It copies a message form to the draft being composed and then invokes an editor on the draft (unless <b>-noedit</b> is given, in which case the initial edit is suppressed).</p>
<p>The default message template “components” will direct <b>comp</b> to construct the message draft as follows:</p>
 <pre>From: {from switch} or &lt;Local-Mailbox&gt; or &lt;username@hostname&gt;
To: {to switch} or blank
cc: {cc switch} or blank
Fcc: {fcc switch} or +outbox
Subject: {subject switch} or blank
--------</pre> <p>If a file named “<i>components</i>” exists in the user's nmh directory, it will be used instead of this form. You may specify an alternate forms file with the switch <b>-form</b> <i>formfile</i>.</p>
<p>You may also start <b>comp</b> using the contents of an existing message as the form. If you supply either a <i>+folder</i> or <i>msg</i> argument, that message will be used as the message form. You may not supply both a <b>-form</b> <i>formfile</i> and a <i>+folder</i> or <i>msg</i> argument. The line of dashes or a blank line must be left between the header and the body of the message for the message to be identified properly when it is sent (see <i><a href="/docs/linux/man/1-send/">send</a></i>(1)).</p>
<p>The switch <b>-use</b> directs <b>comp</b> to continue editing an already started message. That is, if a <b>comp</b> (or <b>dist</b>, <b>repl</b>, or <b>forw</b>) is terminated without sending the draft, the draft can be edited again via “<b>comp</b> <b>-use</b>”.</p>
<p>The <b>-file</b> <i>file</i> switch says to use the named file as the message draft.</p>
<p>Forms that are selected via the <b>-form</b> switch are processed via the <b>nmh</b> template system; see <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) for details. Drafts constructed from another message or with the <b>-use</b> or <b>-file</b> switches will <i>not</i> be processed with <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5).</p>
<p>In addition to the standard <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) escapes, the following <i>component</i> escapes are either new or have an alternate meaning:</p>
 <pre><i>Escape	Returns	Description</i>
fcc	string	Any folders specified with `-fcc folder'
from	string	Any addresses specified with `-from address'
to	string	Any addresses specified with `-to address'
cc	string	Any addresses specified with `-cc address'
subject	string	Any text specified with `-subject text'</pre> <p>By default the “To:” and “cc:” fields are empty. You may add addresses to these fields with the <b>-to</b> <i>address</i> and <b>-cc</b> <i>address</i> switches. You may give these switches multiple times to add multiple addresses.</p>
<p>By default the “From:” field has either the value of the <b>Local-Mailbox</b> profile entry or a system default email address. This default can be overridden by using the <b>-from</b> <i>address</i> switch. The default mailbox in the “Fcc:” field is <i>+outbox</i>. This can be overridden by the <b>-fcc</b> switch.</p>
<p>Any text you give to the <b>-subject</b> switch will be placed in the “Subject:” field in the draft.</p>
<p>If the draft already exists, <b>comp</b> will ask you as to the disposition of the draft. A reply of <b>quit</b> will abort <b>comp</b>, leaving the draft intact; <b>replace</b> will replace the existing draft with the appropriate form; <b>list</b> will display the draft; <b>use</b> will use the draft for further composition; and <b>refile</b> <i>+folder</i> will file the draft in the given folder, and give you a new draft with the appropriate form. (The <i>+folder</i> argument to <b>refile</b> is required.)</p>
<p>The <b>-draftfolder</b> <i>+folder</i> and <b>-draftmessage</b> <i>msg</i> switches invoke the <b>nmh</b> draft folder facility. This is an advanced (and highly useful) feature. Consult <i><a href="/docs/linux/man/5-mh-draft/">mh-draft</a></i>(5) for more information.</p>
<p>The <b>-editor</b> <i>editor</i> switch indicates the editor to use for the initial edit. Upon exiting from the editor, <b>comp</b> will invoke the <b>whatnow</b> program (see <i><a href="/docs/linux/man/1-whatnow/">whatnow</a></i>(1) for a discussion of available options). The invocation of this program can be inhibited by using the <b>-nowhatnowproc</b> switch. (In fact, it is the <i>whatnow</i> program which starts the initial edit. Hence, <b>-nowhatnowproc</b> will prevent any edit from occurring.)</p>
<p>The <b>-build</b> switch is intended to be used by the Emacs mh-e interface to <b>nmh</b>. It implies <b>-nowhatnowproc</b>. It causes a file &lt;mh-dir&gt;/draft to be created, containing the draft message that would normally be presented to the user for editing. No mail is actually sent.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/nmh/components</dt> 
<dd>The default message skeleton.</dd> 
<dt>&lt;mh-dir&gt;/components</dt> 
<dd>The user's message skeleton.</dd> 
<dt>$HOME/.mh_profile</dt> 
<dd>The user's profile.</dd>
</dl> <h2>PROFILE COMPONENTS</h2>
<dl> 
<dt>Path:</dt> 
<dd>To determine the user's nmh directory.</dd> 
<dt>Draft-Folder:</dt> 
<dd>To specify the default draftfolder.</dd> 
<dt>Editor:</dt> 
<dd>To override the default editor.</dd> 
<dt>Msg-Protect:</dt> 
<dd>To set mode when creating a new message (draft).</dd> 
<dt>fileproc:</dt> 
<dd>Program to refile the message.</dd> 
<dt>whatnowproc:</dt> 
<dd>Program to ask the “What now?” questions</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-dist/">dist</a></i>(1), <i><a href="/docs/linux/man/1-forw/">forw</a></i>(1), <i><a href="/docs/linux/man/1-repl/">repl</a></i>(1), <i><a href="/docs/linux/man/1-send/">send</a></i>(1), <i><a href="/docs/linux/man/1-whatnow/">whatnow</a></i>(1), <i><a href="/docs/linux/man/5-mh-draft/">mh-draft</a></i>(5), <i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5)</p> <h2>DEFAULTS</h2>
<dl> 
<dt>+folder</dt> 
<dd>The current folder.</dd> 
<dt>msg</dt> 
<dd>The current message.</dd> 
<dt>-nodraftfolder</dt> 
 
<dt>-nouse</dt> 

</dl> <h2>CONTEXT</h2>
<p>None</p> <h2>BUGS</h2>
<p>If <i>whatnowproc</i> is <b>whatnow</b>, then <b>comp</b> uses a built-in <b>whatnow</b>, it does not actually run the <b>whatnow</b> program. Hence, if you define your own <i>whatnowproc</i>, don't call it <b>whatnow</b> since <b>comp</b> won't run it.</p>
