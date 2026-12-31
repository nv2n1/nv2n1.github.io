---

title: "forw(1)"
name: "forw"
section: "1"
letter: "f"
url: "/docs/linux/man/1-forw/"
description: "forw – forward nmh messages"
---

<p>forw – forward nmh messages</p> <h2>SYNOPSIS</h2>
<p>forw [-help] [-version] [+folder] [msgs] [-annotate | -noannotate] [-form formfile] [-format | -noformat] [-filter filterfile] [-inplace | -noinplace] [-mime | -nomime] [-draftfolder +folder] [-draftmessage msg] [-nodraftfolder] [-editor editor] [-noedit] [-width columns] [-from address] [-to address] [-cc address] [-fcc +folder] [-subject text] [-whatnowproc program] [-nowhatnowproc] [-dashstuffing | -nodashstuffing] [-build] [-file msgfile]</p><p>forw [-help] [-version] [+folder] [msgs] [-digest list] [-issue number] [-volume number] [other switches for forw]</p><h2>DESCRIPTION</h2>
<p><b>forw</b> constructs a new message from a forms (components) file, with a body composed of the message(s) to be forwarded. An editor is invoked and, after editing is complete, the user is prompted before the message is sent.</p>
<p>The default message template will direct <b>forw</b> to construct the draft as follows:</p>
 <pre>From: {from switch} or &lt;Local-Mailbox&gt; or &lt;username@hostname&gt;
To: {to switch} or blank
Fcc: {fcc switch} or +outbox
Subject: {subject switch} or &quot;{original subject} (fwd)&quot;
--------</pre> <p>If a file named “<i>forwcomps</i>” exists in the user's nmh directory, it will be used instead of this default form. You may also specify an alternate forms file with the switch <b>-form</b> <i>formfile</i>. Forms are processed via the <b>nmh</b> template system; see <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) for details. Components from the first forwarded message are available as standard component escapes in the forms file.</p>
<p>In addition to the standard <i>mh-format</i> escapes, the following <i>component</i> escapes are also supported:</p>
 <pre><i>Escape	Returns	Description</i>
fcc	string	Any folders specified with `-fcc folder'
nmh-from	string	Addresses specified with `-from address'
nmh-to	string	Addresses specified with `-to address'
nmh-cc	string	Addresses specified with `-cc address'
nmh-subject	string	Any text specified with `-subject text'</pre> <p>By default, the “To:” and “cc:” fields are empty. You may add addresses to these fields with the <b>-to</b> <i>address</i> and <b>-cc</b> <i>address</i> switches. You may give these switches multiple times to add multiple addresses.</p>
<p>By default, the “From:” field contains either the value of the <b>Local-Mailbox</b> profile entry, or a system default email address. This default can be overridden by using the <b>-from</b> <i>address</i> switch. The default mailbox in the “Fcc:” field is <i>+outbox</i>. This can be overridden by the <b>-fcc</b> switch.</p>
<p>Any text given to the <b>-subject</b> switch will be placed in the “Subject:” field in the draft.</p>
<p>If the draft already exists, <b>forw</b> will ask you as to the disposition of the draft. A reply of <b>quit</b> will abort <b>forw</b>, leaving the draft intact; <b>replace</b> will replace the existing draft with a blank skeleton; and <b>list</b> will display the draft.</p>
<p>If the <b>-annotate</b> switch is given, each message being forwarded will be annotated with the lines:</p>
 <pre>Forwarded: date
Forwarded: addrs</pre> <p>where each address list contains as many lines as required. This annotation will be done only if the message is sent directly from <b>forw</b>. If the message is not sent immediately from <b>forw</b>, “<b>comp</b> <b>-use</b>” may be used to re-edit and send the constructed message, but the annotations won't take place. Normally, annotations are done in place in order to preserve any links to the message. You may change this by using the <b>-noinplace</b> switch.</p>
<p>See <i><a href="/docs/linux/man/1-comp/">comp</a></i>(1) for a description of the <b>-editor</b> and <b>-noedit</b> switches.</p>
<p>Although <b>forw</b> uses a forms (components) file to construct the initial draft, a message filter file is used to format each forwarded message in the body of the draft. The filter file for <i>forw</i> should be a standard form file for <i><a href="/docs/linux/man/1-mhl/">mhl</a></i>(1), as <b>forw</b> will invoke <b>mhl</b> to filter (re-format) the forwarded messages prior to being output to the body of the draft.</p>
<p>The switches <b>-noformat</b>, <b>-format</b>, and <b>-filter</b> <i>filterfile</i> specify which message filter file to use. If <b>-noformat</b> is specified (this is the default), then each forwarded message is output into the draft exactly as it appears, with no <b>mhl</b> filtering. If <b>-format</b> is specified, then the following default message filter file, “<i>mhl.forward</i>”<i>,</i> which should be adequate for most users, is used:</p>
 <pre>; mhl.forward
;
; default message filter for `forw' (forw -format)
;
width=80,overflowtext=,overflowoffset=10
leftadjust,compress,compwidth=9
Date:formatfield=&quot;%&lt;(nodate{text})%{text}%|%(tws{text})%&gt;&quot;
From:
To:
cc:
Subject:
:
body:nocomponent,overflowoffset=0,noleftadjust,nocompress</pre> <p>If a file named “<i>mhl.forward</i>” exists in the user's nmh directory, it will be used instead. You may specify an alternate message filter file with the switch <b>-filter</b> <i>filterfile</i>.</p>
<p>Each forwarded message is separated with an encapsulation delimiter. By default, any dashes in the first column of the forwarded messages will be prepended with `- ' so that when received, the message is suitable for bursting by <i><a href="/docs/linux/man/1-burst/">burst</a></i>(1). This follows the guidelines in RFC 934. You may use the <b>-nodashstuffing</b> switch to suppress this form of quoting.</p>
<p>Users of <i><a href="/docs/linux/man/1-prompter/">prompter</a></i>(1) can, by specifying <b>prompter</b>'s <b>-prepend</b> switch in the <i>.mh_profile</i> file, prepend any commentary text before the forwarded messages.</p>
<p>To use the MIME rules for encapsulation, specify the <b>-mime</b> switch. This directs <b>forw</b> to generate an <b>mhbuild</b> composition file. Note that <b>nmh</b> will not invoke <b>mhbuild</b> automatically; you must specifically give the command</p>
 <pre>What now? mime</pre> <p>prior to sending the draft.</p>
<p>The <b>-draftfolder</b> <i>+folder</i> and <b>-draftmessage</b> <i>msg</i> switches invoke the <b>nmh</b> draft folder facility. This is an advanced (and highly useful) feature. Consult <i><a href="/docs/linux/man/5-mh-draft/">mh-draft</a></i>(5) for more information.</p>
<p>The <b>-editor</b> <i>editor</i> switch indicates the editor to use for the initial edit. Upon exiting from the editor, <b>comp</b> will invoke the <b>whatnow</b> program. See <i><a href="/docs/linux/man/1-whatnow/">whatnow</a></i>(1) for a discussion of available options. The invocation of this program can be inhibited by using the <b>-nowhatnowproc</b> switch. (In fact, it is the <i>whatnow</i> program which starts the initial edit. Hence, <b>-nowhatnowproc</b> will prevent any edit from occurring.)</p>
<p>The <b>-build</b> switch is intended to be used by the Emacs mh-e interface to <b>nmh</b>. It implies <b>-nowhatnowproc</b>. It causes a file &lt;mh-dir&gt;/draft to be created, containing the draft message that would normally be presented to the user for editing. No mail is actually sent.</p>
<p>The <b>-file</b> <i>msgfile</i> switch specifies the message to be forwarded as an exact filename rather than as an <b>nmh</b> folder and message number. This switch implies <b>-noannotate</b>. The forwarded message is simply copied verbatim into the draft; the processing implied by the <b>-filter</b>, <b>-mime</b>, and <b>-digest</b> switches is bypassed, and the usual leading and trailing 'Forwarded Message' delimiters are not added. The same caveats apply to this option as to the <b>-build</b> switch.</p>
<p>The <b>-digest</b> <i>list</i>, <b>-issue</b> <i>number</i>, and <b>-volume</b> <i>number</i> switches implement a digest facility for <b>nmh</b>. Specifying these switches enables and/or overloads the following escapes:</p>
 <pre><i>Type	Escape	Returns	Description</i>
component	digest	string	Argument to `-digest'
function	cur	integer	Argument to `-volume'
function	msg	integer	Argument to `-issue'</pre> <h2>FILES</h2>
<p><b>forw</b> looks for format and filter files in multiple locations: absolute pathnames are accessed directly, tilde expansion is done on usernames, and files are searched for in the user's <i>Mail</i> directory as specified in their profile. If not found there, the directory “<i>/etc/nmh</i>” is checked.</p>

<dl> 
<dt>/etc/nmh/forwcomps</dt> 
<dd>The default message skeleton.</dd> 
<dt>&lt;mh-dir&gt;/forwcomps</dt> 
<dd>The user's message skeleton.</dd> 
<dt>/etc/nmh/digestcomps</dt> 
<dd>The default message skeleton if <b>-digest</b> is given.</dd> 
<dt>&lt;mh-dir&gt;/digestcomps</dt> 
<dd>The user's <b>-digest</b> skeleton.</dd> 
<dt>^/etc/nmh/mhl.forward</dt> 
<dd>The default message filter.</dd> 
<dt>&lt;mh-dir&gt;/mhl.forward</dt> 
<dd>The user's message filter.</dd> 
<dt>^$HOME/.mh_profile</dt> 
<dd>The user's profile.</dd>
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
<dt>Msg-Protect:</dt> 
<dd>To set mode when creating a new message (draft).</dd> 
<dt>fileproc:</dt> 
<dd>Program to refile the message.</dd> 
<dt>mhlproc:</dt> 
<dd>Program to filter messages being forwarded.</dd> 
<dt>whatnowproc:</dt> 
<dd>Program to ask the “What now?” questions.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-burst/">burst</a></i>(1), <i><a href="/docs/linux/man/1-comp/">comp</a></i>(1), <i><a href="/docs/linux/man/5-mh-draft/">mh-draft</a></i>(5), <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5), <i><a href="/docs/linux/man/1-mhbuild/">mhbuild</a></i>(1), <i><a href="/docs/linux/man/1-mhl/">mhl</a></i>(1), <i><a href="/docs/linux/man/1-prompter/">prompter</a></i>(1), <i><a href="/docs/linux/man/1-repl/">repl</a></i>(1), <i><a href="/docs/linux/man/1-send/">send</a></i>(1), <i><a href="/docs/linux/man/1-whatnow/">whatnow</a></i>(1)</p>
<p><i>Proposed Standard for Message Encapsulation</i> (RFC 934)</p> <h2>DEFAULTS</h2>
<dl> 
<dt>+folder</dt> 
<dd>The current folder.</dd> 
<dt>msgs</dt> 
<dd>The current message.</dd> 
<dt>-noannotate</dt> 
 
<dt>-nodraftfolder</dt> 
 
<dt>-noformat</dt> 
 
<dt>-inplace</dt> 
 
<dt>-dashstuffing</dt> 
 
<dt>-nomime</dt> 

</dl> <h2>CONTEXT</h2>
<p>If a folder is given, it will become the current folder. The first message forwarded will become the current message.</p> <h2>BUGS</h2>
<p>If <i>whatnowproc</i> is <b>whatnow</b>, then <b>forw</b> uses a built-in <b>whatnow</b>, it does not actually run the <b>whatnow</b> program. Hence, if you define your own <i>whatnowproc</i>, don't call it <b>whatnow</b> since <b>forw</b> won't run it.</p>
<p>When <b>forw</b> is told to annotate the messages it forwards, it doesn't actually annotate them until the draft is successfully sent. If, from the <i>whatnowproc</i>, you <b>push</b> instead of <b>send</b>, it is possible to confuse <b>forw</b> by re-ordering the file (e.g. by using “<b>folder</b> <b>-pack</b>”) before the message is successfully sent. <b>dist</b> and <b>repl</b> don't have this problem.</p>
