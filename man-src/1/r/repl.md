---

title: "repl(1)"
name: "repl"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repl/"
description: "repl – reply to an nmh message"
---

<p>repl – reply to an nmh message</p> <h2>SYNOPSIS</h2>
<pre><code>repl [-help] [-version] [+folder] [msg] [-annotate | -noannotate] [-group | -nogroup] [-cc all/to/cc/me] [-nocc all/to/cc/me] [-query | -noquery] [-form formfile] [-format | -noformat] [-filter filterfile] [-inplace | -noinplace] [-mime | -nomime] [-fcc +folder] [-width columns] [-draftfolder +folder] [-draftmessage msg] [-nodraftfolder] [-editor editor] [-noedit] [-convertargs type argstring] [-whatnowproc program] [-nowhatnowproc] [-atfile] [-noatfile] [-fmtproc program] [-nofmtproc] [-build] [-file msgfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>repl</b> may be used to reply to a message.</p>
<p>In its simplest form (with no arguments), <b>repl</b> will set up a message-form skeleton in reply to the current message in the current folder, and invoke the <b>whatnow</b> shell.</p>
<p><b>repl</b> uses a reply template to construct the draft of the reply. A reply template is simply an <b>mhl</b> format file (see <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) for details).</p>
<p>If the switch <b>-nogroup</b> is given (it is on by default), then <b>repl</b> will use the standard forms file “replcomps”. This will construct a draft message that is intended to be sent only to the author of the message to which you are replying. If a file named “replcomps” exists in the user's <b>nmh</b> directory, it will be used instead of this default forms file.</p>
<p>The default reply template “replcomps” will direct <b>repl</b> to construct the reply message draft as follows:</p>
 <pre>To: &lt;Mail-Reply-To&gt; or &lt;Reply-To&gt; or &lt;From&gt;
cc: &lt;To&gt; and &lt;cc&gt; and &lt;personal address&gt;
Fcc: {fcc switch} or +outbox
Subject: Re: &lt;Subject&gt;
In-Reply-To: &lt;Message-Id&gt;
References: &lt;Message-Id&gt;
Comments: In-Reply-To &lt;From&gt; or &lt;apparently from&gt; or &lt;Sender&gt;
message dated &lt;date&gt;
--------</pre> <p>where field names enclosed in angle brackets (&lt; &gt;) indicate the contents of the named field from the message to which the reply is being made.</p>
<p>By default, the “cc:” field is empty. You may selectively add addresses to this default with the <b>-cc</b> <i>type</i> switch. This switch takes an argument (<i>all</i>/<i>to</i>/<i>cc</i>/<i>me</i>) which specifies who gets added to the default “cc:” list of the reply. You may give this switch multiple times (with different arguments) if you wish to add multiple types of address.</p>
<p>If the switch <b>-group</b> is given, then <b>repl</b> will use the standard forms file “replgroupcomps”. This will construct a draft message that is intended as a group or followup reply. If a file named “replgroupcomps” exists in the user's nmh directory, it will be used instead of this default forms file, unless you specify another forms file on the command line or in your profile.</p>
<p>The default group reply template “replgroupcomps” will direct <b>repl</b> to construct the reply message draft as follows:</p>
 <pre>To: &lt;Mail-Followup-To&gt;
Subject: Re: &lt;Subject&gt;
In-Reply-To: Message from &lt;From&gt; of &lt;Date&gt;.
&lt;Message-Id&gt;
--------</pre> <p>or if the field &lt;Mail-Followup-To&gt; is not available:</p>
 <pre>To: &lt;Mail-Reply-To&gt; or &lt;Reply-To&gt; or &lt;From&gt;
cc: &lt;To&gt; and &lt;cc&gt; and &lt;personal address&gt;
Subject: Re: &lt;Subject&gt;
In-Reply-To: Message from &lt;From&gt; of &lt;Date&gt;.
&lt;Message-Id&gt;
--------</pre> <p>By default, the “cc:” contains all the addresses shown. You may selectively remove addresses from this default with the <b>-nocc</b> <i>type</i> switch. This switch takes an argument ( <i>all</i>/<i>to</i>/<i>cc</i>/<i>me</i>) which specifies who gets removed from the default “cc:” list of the reply. You may give this switch multiple times (with different arguments) if you wish to remove multiple types of address.</p>
<p>In any case, you may specify an alternative forms file with the switch <b>-form</b> <i>formfile</i>.</p>
<p>The <b>-query</b> switch modifies the action of <b>-nocc</b> <i>type</i> switch by interactively asking you if each address that normally would be placed in the “To:” and “cc:” list should actually be sent a copy. This is useful for special-purpose replies. Note that the position of the <b>-cc</b> and <b>-nocc</b> switches, like all other switches which take a positive and negative form, is important.</p>
<p>Lines beginning with the fields “To:”, “cc:”, and ”Bcc:” will be standardized and have duplicate addresses removed. In addition, the <b>-width</b> <i>columns</i> switch will guide <b>repl</b>'s formatting of these fields.</p>
<p>If the draft already exists, <b>repl</b> will ask you as to the disposition of the draft. A reply of <b>quit</b> will abort <b>repl</b>, leaving the draft intact; <b>replace</b> will replace the existing draft with a blank skeleton; and <b>list</b> will display the draft.</p>
<p>See <i><a href="/docs/linux/man/1-comp/">comp</a></i>(1) for a description of the <b>-editor</b> and <b>-noedit</b> switches. Note that while in the editor, with <b>-atfile</b> and if the current directory is writable, the message being replied to is available through a link named “@” (assuming the default <i>whatnowproc</i>). In addition, the actual pathname of the message is stored in the environment variable <b>$editalt</b>, and the pathname of the folder containing the message is stored in the environment variable <b>$mhfolder</b>. The creation of the “@” file is controlled via the <b>-atfile</b> and <b>-noatfile</b> options.</p>
<p>The <b>-convertargs</b> switch directs <b>repl</b> to pass the arguments for <i>type</i> to <b>mhbuild</b>. Both arguments are required; <i>type</i> must be non-empty while <i>argstring</i> can be empty, e.g., '' in a shell command line. The <b>-convertargs</b> switch can be used multiple times. See the Convert Interface section of <i><a href="/docs/linux/man/1-mhbuild/">mhbuild</a></i>(1) for a description of the convert mechanism, and <i>/usr/share/doc/nmh/contrib/replaliases</i> for examples of its use.</p>
<p>Although <b>repl</b> uses a forms file to direct it how to construct the beginning of the draft, it uses a message filter file to direct it as to how the message to which you are replying should be filtered (re-formatted) in the body of the draft. The filter file for <b>repl</b> should be a standard form file for <b>mhl</b>, as <b>repl</b> will invoke <b>mhl</b> to format the message to which you are replying.</p>
<p>The switches <b>-noformat</b>, <b>-format</b>, and <b>-filter</b> <i>filterfile</i> specify which message filter file to use.</p>
<p>If the switch <b>-noformat</b> is given (it is the default) and the <b>-filter</b> switch is not used, then the message to which you are replying is not included in the body of the draft.</p>
<p>If the switch <b>-format</b> is given, then a default message filter file is used. This default message filter should be adequate for most users. This default filter “<i>mhl.reply</i>” is:</p>
 <pre>; mhl.reply
;
; default message filter for `repl' (repl -format)
;
from:nocomponent,formatfield=&quot;%(unquote(decode(friendly{text}))) writes:&quot;
body:component=&quot;&gt; &quot;,overflowtext=&quot;&gt; &quot;,overflowoffset=0</pre> <p>which outputs each line of the body of the message prefaced with the “&gt;” character and a space.</p>
<p>If a file named “<i>mhl.reply</i>” exists in the user's <b>nmh</b> directory, it will be used instead of this form. You may specify an alternate message filter file with the switch <b>-filter</b> <i>filterfile</i>.</p>
<p>Other reply filters are commonly used, such as:</p>
 <pre>:
body:nocomponent,compwidth=9,offset=9</pre> <p>which says to output a blank line, and then the body of the message being replied to, indented by one tab stop. Another popular format is:</p>
 <pre>message-id:nocomponent,nonewline,\
formatfield=“In message %{text}, ”
from:nocomponent,formatfield=“%(decode(friendly{text})) writes:”
body:component=“&gt;”,overflowtext=“&gt;”,overflowoffset=0</pre> <p>This message filter file cites the Message-ID and author of the message being replied to, and then outputs each line of the body prefaced with the “&gt;” character.</p>
<p>You can also use an external format program to format the message body. The format program is specified by the <i>formatproc</i> profile entry, and is enabled by the “format” flag. A message filter using an external format program would look like this:</p>
 <pre>body:component=“&gt;”,nowrap,format</pre> <p>See the <i><a href="/docs/linux/man/1-mhl/">mhl</a></i>(1) documentation for more information. The format program can be changed by the <b>-fmtproc</b> <i>program</i> and <b>-nofmtproc</b> switches.</p>
<p>To use the MIME rules for encapsulation, specify the <b>-mime</b> switch. This directs <b>repl</b> to generate an <b>mhbuild</b> composition file. Note that <b>nmh</b> will not invoke <b>mhbuild</b> automatically; you must specifically give the command</p>

<p>What now? mime</p>
<p>prior to sending the draft.</p>
<p>If the <b>-annotate</b> switch is given, the message being replied to will be annotated with the lines</p>

<p>Replied: date Replied: addrs</p>
<p>where the address list contains one line for each addressee. The annotation will be done only if the message is sent directly from <b>repl</b>. If the message is not sent immediately from <b>repl</b>, “<b>comp -use</b>” may be used to re-edit and send the constructed message, but the annotations won't take place. Normally annotations are done inplace in order to preserve any links to the message. You may use the <b>-noinplace</b> switch to change this.</p>
<p>Although the default template specifies that a copy of the reply will be put in the folder `outbox', if the <b>-fcc</b> <i>+folder</i> switch is given it will override the default value. More than one folder, each preceded by <b>-fcc</b> can be named.</p>
<p>In addition to the standard <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) escapes, <b>repl</b> also recognizes the following additional <i>component</i> escape:</p>
 <pre><i>Escape	Returns	Description</i>
fcc	string	Any folders specified with `-fcc folder'</pre> <p>To avoid reiteration, <b>repl</b> strips any leading `Re: ' strings from the <i>subject</i> component.</p>
<p>The <b>-draftfolder</b> <i>+folder</i> and <b>-draftmessage</b> <i>msg</i> switches invoke the <b>nmh</b> draft folder facility. This is an advanced (and highly useful) feature. Consult <i><a href="/docs/linux/man/5-mh-draft/">mh-draft</a></i>(5) for more information.</p>
<p>Upon exiting from the editor, <b>repl</b> will invoke the <b>whatnow</b> program. See <i><a href="/docs/linux/man/1-whatnow/">whatnow</a></i>(1) for a discussion of available options. The invocation of this program can be inhibited by using the <b>-nowhatnowproc</b> switch. (In fact, it is the <b>whatnow</b> program which starts the initial edit. Hence, <b>-nowhatnowproc</b> will prevent any edit from occurring.)</p>
<p>The <b>-build</b> switch is intended to be used by the Emacs mh-e interface to <b>nmh</b>. It implies <b>-nowhatnowproc</b>. It causes a file <i>&lt;mh-dir&gt;/reply</i> to be created, containing the draft message that would normally be presented to the user for editing. No mail is actually sent.</p>
<p>The <b>-file</b> <i>msgfile</i> switch specifies the message to be replied to as an exact filename rather than as an <b>nmh</b> folder and message number. The same caveats apply to this option as to the <b>-build</b> switch.</p> <h2>FILES</h2>
<p><b>repl</b> looks for all format, filter and template files in multiple locations: absolute pathnames are accessed directly, tilde expansion is done on usernames, and files are searched for in the user's <i>Mail</i> directory as specified in their profile. If not found there, the directory “<i>/etc/nmh</i>” is checked.</p>

<pre>^/etc/nmh/replcomps~^The standard reply template
^or &lt;mh-dir&gt;/replcomps~^Rather than the standard template
^/etc/nmh/replgroupcomps~^The standard `reply -group' template
^or &lt;mh-dir&gt;/replgroupcomps~^Rather than the standard template
^/etc/nmh/mhl.reply~^The standard message filter
^or &lt;mh-dir&gt;/mhl.reply~^Rather than the standard filter
^$HOME/.mh_profile~^The user profile
^&lt;mh-dir&gt;/draft~^The draft file</pre> <h2>PROFILE COMPONENTS</h2>
<pre>^Path:~^To determine the user's nmh directory
^Alternate-Mailboxes:~^To determine the user's mailboxes
^Current-Folder:~^To find the default current folder
^Draft-Folder:~^To specify the default draftfolder
^Editor:~^To override the default editor
^Msg-Protect:~^To set mode when creating a new message (draft)
^fileproc:~^Program to refile the message
^mhlproc:~^Program to filter message being replied-to
^whatnowproc:~^Program to ask the “What now?” questions</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-comp/">comp</a></i>(1), <i><a href="/docs/linux/man/1-forw/">forw</a></i>(1), <i><a href="/docs/linux/man/5-mh-draft/">mh-draft</a></i>(5), <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5), <i><a href="/docs/linux/man/1-mhbuild/">mhbuild</a></i>(1), <i><a href="/docs/linux/man/1-send/">send</a></i>(1), <i><a href="/docs/linux/man/1-whatnow/">whatnow</a></i>(1)</p>
<p><i>/usr/share/doc/nmh/contrib/replaliases</i></p> <h2>DEFAULTS</h2>
<pre>`<b>+folder</b>' defaults to the current folder
`<b>msg</b>' defaults to cur
`<b>-nogroup</b>'
`<b>-nocc all</b>' with `-nogroup', `-cc all' with `-group'
`<b>-noannotate</b>'
`<b>-nodraftfolder</b>'
`<b>-noformat</b>'
`<b>-inplace</b>'
`<b>-nomime</b>'
`<b>-noquery</b>'
`<b>-noatfile</b>'
`<b>-width 72</b>'</pre> <h2>CONTEXT</h2>
<p>If a folder is given, it will become the current folder. The message replied to will become the current message.</p> <h2>BUGS</h2>
<p>If any addresses occur in the reply template, addresses in the template that do not contain hosts are defaulted incorrectly. Instead of using the localhost for the default, <b>repl</b> uses the sender's host. Moral of the story: if you're going to include addresses in a reply template, include the host portion of the address.</p>
<p>The <b>-width</b> <i>columns</i> switch is only used to do address-folding; other headers are not line-wrapped.</p>
<p>If <i>whatnowproc</i> is <b>whatnow</b>, then <b>repl</b> uses a built-in <b>whatnow</b>, it does not actually run the <b>whatnow</b> program. Hence, if you define your own <i>whatnowproc</i>, don't call it <b>whatnow</b> since <b>repl</b> won't run it.</p>
