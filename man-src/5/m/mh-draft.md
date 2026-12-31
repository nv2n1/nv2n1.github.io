---
title: "mh-draft(5)"
name: "mh-draft"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mh-draft/"
description: "mh-draft – draft folder facility for nmh message system"
---

<p>mh-draft – draft folder facility for nmh message system</p> <h2>DESCRIPTION</h2>
<p>There are a number of interesting advanced facilities for the composition of outgoing mail.</p> <h3>The Draft Folder</h3>
<p>The <b>comp</b>, <b>dist</b>, <b>forw</b>, <b>repl</b>, <b>send</b>, and <b>whom</b> commands each take the switches <b>-draftfolder</b> <i>+folder</i> and <b>-draftmessage</b> <i>msg</i>, which allow you to manipulate the various draft messages you are composing.</p>
<p>If <b>-draftfolder</b> <i>+folder</i> is used, draft messages will be constructed in the indicated folder. The “<i>Draft-Folder</i>” profile entry may be used to specify a default draft folder.</p>
<p>If the switch <b>-draftmessage</b> <i>msg</i> is given, the specified draft is used to compose the message. If <b>-draftmessage</b> <i>msg</i> is not used, then the draft defaults to `new' (create a new draft) unless the user invokes <b>comp</b> with <b>-use</b>, in which case the default is `cur'.</p>
<p>Hence, the user may have several message compositions in progress simultaneously. Now, all of the <b>nmh</b> tools are available on each of the user's message drafts (e.g. <b>show</b>, <b>scan</b>, <b>pick</b>, and so on). If the folder does not exist, the user is asked if it should be created (just like with <b>refile</b>). The last draft message the user was composing is known as `cur' in the draft folder.</p>
<p>Using <b>send</b>, the user can send drafts using the standard <b>nmh</b> `msgs' convention with <b>-draftmessage</b> <i>msgs</i>. If no `msgs' are given, it defaults to `cur'.</p>
<p>In addition, all of these programs have a <b>-nodraftfolder</b> switch, which undoes the last occurrence of <b>-draftfolder</b> <i>folder</i> (useful if a default is specified in the user's <b>nmh</b> profile).</p>
<p>If the user does not give the <b>-draftfolder</b> <i>+folder</i> switch, then all these commands act “normally”. Note that the <b>-draft</b> switch to <b>send</b> and <b>show</b> still refers to the file called `draft' in the user's <b>nmh</b> directory. In the interests of economy of expression, when using <b>comp</b> or <b>send</b>, the user needn't prefix the draft `msg' or `msgs' with <b>-draftmessage</b>. Both of these commands accept a `file' or `files' argument and they will, if given <b>-draftfolder</b> <i>+folder</i>, treat these arguments as `msg' or `msgs'. (This may appear to be inconsistent, at first, but it saves a lot of typing.) Hence,</p>
 <pre>send -draftfolder +drafts first</pre> <p>is the same as</p>
 <pre>send -draftfolder +drafts -draftmessage first</pre> <p>To make all this a bit more clear, here are some examples. Let's assume that the following entries are in the <b>nmh</b> profile:</p>
 <pre>Draft-Folder: drafts
sendf: -draftfolder +drafts</pre> <p>Furthermore, let's assume that the program <b>sendf</b> is a (symbolic) link in the user's <i>$HOME/bin/</i> directory to <b>send</b>. Now,</p>
 <pre>comp
dist
forw
repl</pre> <p>will construct the message draft in the `drafts' folder using the `new' message number. Furthermore, they each define `cur' in this folder to be that message draft. If the user were to use the <b>quit</b> option at the `What now?' prompt, then later on, if no other draft composition was done, the draft could be sent with simply</p>
 <pre>sendf</pre> <p>Or, if more editing was required, the draft could be edited with</p>
 <pre>comp -use</pre> <p>If other drafts had been composed in the meantime, so that this message draft was no longer known as `cur' in the `draft' folder, then the user could <b>scan</b> the folder to see which message draft should be used for editing or sending. Clever users could even employ a backquoted <b>pick</b> to do the work:</p>
 <pre>comp -use `pick +drafts -to nmh-workers`</pre> <p>or</p>
 <pre>sendf `pick +drafts -to nmh-workers`</pre> <p>Note that in the <b>comp</b> example, the output from <b>pick</b> must resolve to a single message draft (it makes no sense to talk about composing two or more drafts with one invocation of <b>comp</b>). In contrast, in the <b>send</b> example, as many message drafts as desired can appear, since <b>send</b> doesn't mind sending more than one draft at a time.</p>
<p>Note that the argument <b>-draftfolder</b> <i>+folder</i> is not included in the profile entry for <b>send</b>, since when <b>comp</b>, et al, invoke <b>send</b> directly, they supply <b>send</b> with the Unix pathname of the message draft; <i>not</i> a <b>-draftmessage</b> <i>msg</i> argument. As far as <b>send</b> is concerned, a draft folder is not being used.</p>
<p>It is important to realize that <b>nmh</b> treats the draft folder like a standard <b>nmh</b> folder in nearly all respects. There are two exceptions:</p>
<p>First, under no circumstances will the <b>-draftfolder</b> <i>folder</i> switch cause the named folder to become the current folder. Obviously, if the folder appeared in the context of a standard <i>+folder</i> argument to an <b>nmh</b> program, as in</p>
 <pre>scan +drafts</pre> <p>it might become the current folder, depending on the context changes of the <b>nmh</b> program in question.</p>
<p>Second, although conceptually <b>send</b> deletes the `msgs' named in the draft folder, it does not call <i>delete-prog</i> to perform the deletion.</p> <h3>What Happens if the Draft Exists</h3>
<p>When the <b>comp</b>, <b>dist</b>, <b>forw</b>, and <b>repl</b> commands are invoked and the draft you indicated already exists, these programs will prompt the user for a response directing the program's action. The prompt is</p>
 <pre>Draft &quot;/home/foobar/nmhbox/draft&quot; exists (xx bytes).
Disposition?</pre> <p>The appropriate responses and their meanings are:</p>
 <dl> 
<dt><b>replace</b></dt> 
<dd>deletes the draft and starts afresh</dd> 
<dt><b>list</b></dt> 
<dd>lists the draft</dd> 
<dt><b>refile</b></dt> 
<dd>files the draft into a folder and starts afresh</dd> 
<dt><b>quit</b></dt> 
<dd>leaves the draft intact and exits</dd>
</dl> <p>In addition, if you specified <b>-draftfolder</b> <i>folder</i> to the command, then one other response will be accepted:</p>
 <dl> 
<dt><b>new</b></dt> 
<dd>creates a new draft</dd>
</dl> <p>just as if <b>-draftmessage</b> <i>new</i> had been given. Finally, the <b>comp</b> command will accept one more response:</p>
 <dl> 
<dt><b>use</b></dt> 
<dd>re-uses the draft</dd>
</dl> <p>just as if <b>-use</b> had been given.</p> <h2>FILES</h2>
<dl> 
<dt>$HOME/.mh_profile</dt> 
<dd>The user's profile.</dd>
</dl> <h2>PROFILE COMPONENTS</h2>
<dl> 
<dt>Draft-Folder:</dt> 
<dd>For a default draft folder</dd>
</dl> <h2>CONTEXT</h2>
<p>None</p>
