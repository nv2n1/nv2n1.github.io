---
title: "mu-easy(7)"
name: "mu-easy"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mu-easy/"
description: "mu-easy – a quick introduction to mu"
---

<p>mu-easy – a quick introduction to <b>mu</b></p> <h2>DESCRIPTION</h2>
<p><b>mu</b> is a set of tools for dealing with e-mail messages in Maildirs. There are many options, which are all described in the man pages for the various sub-commands. This man pages jumps over all of the details and gives examples of some common use cases. If the use cases described here do not precisely do what you want, please check the more extensive information in the man page about the sub-command you are using -- for example, the <b>mu-index</b>(1) or <b>mu-find</b>(1) man pages.</p>

<p><b>NOTE</b>: the <b>index</b> command (and therefore, the ones that depend on that, such as <b>find</b>), require that you store your mail in the Maildir-format. If you don't do so, you can still use the other commands, but you won't be able to index/search your mail.</p>

<p>By default, <b>mu</b> uses colorized output when it thinks your terminal is capable of doing so. If you don't like color, you can use the <b>--nocolor</b> command-line option, or set the <b>NO_COLOR</b> environment variable to non-empty.</p> <h2>SETTING THINGS UP</h2>
<p>The first time you run the <b>mu</b> commands, you need to initialize it. This is done with the <b>init</b> command.</p>
 <pre>$ mu init
</pre> 
<p>This uses the defaults (see <b>mu-init</b>(1) for details on how to change that).</p> <h2>INDEXING YOUR E-MAIL</h2>
<p>Before you can search e-mails, you'll first need to index them:</p>
 <pre>$ mu index
</pre> 
<p>The process can take a few minutes, depending on the amount of mail you have, the speed of your computer, hard drive etc. Usually, indexing should be able to reach a speed of a few hundred messages per second.</p>

<p><b>mu index</b> guesses the top-level Maildir to do its job; if it guesses wrong, you can use the <b>--maildir</b> option to specify the top-level directory that should be processed. See the <b>mu-index</b>(1) man page for more details.</p>

<p>Normally, <b>mu index</b> visits all the directories under the top-level Maildir; however, you can exclude certain directories (say, the `trash' or `spam' folders) by creating a file called <i>.noindex</i> in the directory. When <b>mu</b> sees such a file, it will exclude this directory and its sub-directories from indexing. Also see <b>.noupdate</b> in the <b>mu-index</b>(1) manpage.</p> <h2>SEARCHING YOUR E-MAIL</h2>
<p>After you have indexed your mail, you can start searching it. By default, the search results are printed on standard output. Alternatively, the output can take the form of Maildir with symbolic links to the found messages. This enables integration with e-mail clients; see the <b>mu-find</b>(1) man page for details, the syntax of the search parameters and so on. Here, we just give some examples for common cases.</p>

<p>You can use the <b>mu fields</b> command to get information about all possible fields and flags.</p>

<p>First, let's search for all messages sent to Julius (Caesar) regarding fruit:</p>
 <pre>$ mu find t:julius fruit
</pre> 
<p>This should return something like:</p>
 <pre>2008-07-31T21:57:25 EEST John Milton &lt;jm@example.com&gt; Fere libenter homines id quod volunt credunt
</pre> 
<p>This means there is a message to `julius' with `fruit' somewhere in the message. In this case, it's a message from John Milton. Note that the date format depends on your the language/locale you are using.</p>

<p>How do we know that the message was sent to Julius Caesar? Well, it's not visible from the results above, because the default fields that are shown are date/sender/subject. However, we can change this using the <b>--fields</b> parameter (try <b>mu fields</b> to see all the details):</p>
 <pre>$ mu find --fields=&quot;t s&quot; t:julius fruit
</pre> 
<p>In other words, display the `To:'-field (t) and the subject (s). This should return something like:</p> <pre>Julius Caesar &lt;jc@example.com&gt; Fere libenter homines id quod volunt credunt
</pre> 
<p>This is the same message found before, only with some different fields displayed.</p>

<p>By default, <b>mu</b> uses the logical <i>AND</i> for the search parameters -- that is, it displays messages that match all the parameters. However, we can use logical <i>OR</i> as well:</p>
 <pre>$ mu find t:julius OR f:socrates
</pre> 
<p>In other words, display messages that are either sent to Julius Caesar <b>or</b> are from Socrates. This could return something like:</p>
 <pre>2008-07-31T21:57:25 EEST Socrates &lt;soc@example.com&gt; cool stuff
2008-07-31T21:57:25 EEST John Milton &lt;jm@example.com&gt; Fere libenter homines id quod volunt credunt
</pre> 
<p>What if we want to see some of the body of the message? You can get a `summary' of the first lines of the message using the <b>--summary-len</b> option, which will `summarize' the first <i>n</i> lines of the message:</p>
 <pre>$ mu find --summary-len=3 napoleon m:/archive
</pre>  <pre>1970-01-01T02:00:00 EET Napoleon Bonaparte &lt;nb@example.com&gt; rock on dude
Summary: Le 24 février 1815, la vigie de Notre-Dame de la Garde signala le
trois-mâts le Pharaon, venant de Smyrne, Trieste et Naples. Comme
d'habitude, un pilote côtier partit aussitôt du port, rasa le château
</pre> 
<p>The summary consists of the first <i>n</i> lines of the message with all superfluous whitespace removed.</p>

<p>Also note the <b>m:/archive</b> parameter in the query. This means that we only match messages in a maildir called <i>'/archive'</i>.</p> <h2>MORE QUERIES</h2>
<p>Let's list a few more queries that may be interesting; please note that searches for message flags, priority and date ranges are only available in <b>mu</b> version 0.9 or later.</p>

<p>Get all important messages which are signed:</p> <pre>*$ mu find flag:signed prio:high *
</pre> 
<p>Get all messages from Jim without an attachment:</p> <pre>*$ mu find from:jim AND NOT flag:attach*
</pre> 
<p>Get all messages where Jack is in one of the contact fields:</p> <pre>*$ mu find contact:jack*
</pre> <p>This uses the special contact: pseudo-field which matches (<b>from</b>, <b>to</b>, <b>cc</b> and <b>bcc</b>).</p>

<p>Get all messages in the Sent Items folder about yoghurt:</p> <pre>*$mu find maildir:'/Sent Items' yoghurt*
</pre> <p>Note how we need to quote search terms that include spaces.</p>

<p>Get all unread messages where the subject mentions Ångström:</p> <pre>*$ mu find subject:Ångström flag:unread*
</pre> <p>which is equivalent to:</p> <pre>*$ mu find subject:angstrom flag:unread*
</pre> <p>because does <b>mu</b> is case-insensitive and accent-insensitive.</p>

<p>Get all unread messages between March 2002 and August 2003 about some bird (or a Swedish rock band):</p> <pre>*$ mu find date:20020301..20030831 nightingale flag:unread*
</pre> 
<p>Get all messages received today:</p> <pre>*$ mu find date:today..now*
</pre> 
<p>Get all messages we got in the last two weeks about emacs:</p> <pre>*$ mu find date:2w..now emacs*
</pre> 
<p>Another powerful feature (since 0.9.6) are wildcard searches, where you can search for the last <i>n</i> characters in a word. For example, you can search for:</p> <pre>*$ mu find 'subject:soc*'*
</pre> <p>and get mails about soccer, Socrates, society, and so on. Note, it's important to quote the search query, otherwise the shell will interpret the `*'.</p>

<p>You can also search for messages with a certain attachment using their filename, for example:</p>
 <pre>*$ mu find 'file:pic*'*
</pre> <p>will get you all messages with an attachment starting with `pic'.</p>

<p>If you want to find attachments with a certain MIME-type, you can use the following:</p>

<p>Get all messages with PDF attachments:</p> <pre>*$ mu find mime:application/pdf*
</pre> 
<p>or even:</p>

<p>Get all messages with image attachments:</p> <pre>*$ mu find 'mime:image/*'*
</pre> 

<p>Note that (1) the `*' wildcard can only be used as the rightmost thing in a search query, and (2) that you need to quote the search term, because otherwise your shell will interpret the `*' (expanding it to all files in the current directory -- probably not what you want).</p> <h2>DISPLAYING MESSAGES</h2>
<p>We might also want to display the complete messages instead of the header information. This can be done using <b>mu view</b> command. Note that this command does not use the database; you simply provide it the path to a message.</p>

<p>Therefore, if you want to display some message from a search query, you'll need its path. To get the path (think *l*ocation) for our first example we can use:</p>
 <pre>$ mu find --fields=&quot;l&quot; t:julius fruit
</pre> 
<p>And we'll get something like:</p> <pre>/home/someuser/Maildir/archive/cur/1266188485_0.6850.cthulhu:2,
</pre> 
<p>We can now display this message:</p>
 <pre>$ mu view /home/someuser/Maildir/archive/cur/1266188485_0.6850.cthulhu:2,
From: John Milton &lt;jm@example.com&gt;
To: Julius Caesar &lt;jc@example.com&gt;
Subject: Fere libenter homines id quod volunt credunt
Date: 2008-07-31T21:57:25 EEST
OF Mans First Disobedience, and the Fruit
Of that Forbidden Tree, whose mortal taste
Brought Death into the World, and all our woe,
[...]
</pre> <h2>FINDING CONTACTS</h2>
<p>While <b>mu find</b> searches for messages, there is also <b>mu cfind</b> to find <i>contacts</i>, that is, names + addresses. Without any search expression, <b>mu cfind</b> lists all of your contacts.</p>
 <pre>$ mu cfind julius
</pre> 
<p>will find all contacts with `julius' in either name or e-mail address. Note that <b>mu cfind</b> accepts a <i>regular expression</i> (as per <b><a href="/docs/linux/man/3-pcre/">pcre</a></b>(3)).</p>

<p><b>mu cfind</b> also supports a <b>--format=</b>-parameter, which sets the output to some specific format, so the results can be imported into another program. For example, to export your contact information to a <b>mutt</b> address book file, you can use something like:</p>
 <pre>$ mu cfind --format=mutt-alias &gt; ~/mutt-aliases
</pre> 
<p>Then, you can use them in <b>mutt</b> if you add something like <b>source ~/mutt-aliases</b> to your muttrc<b>.</b></p> <h2>LABELING MESSAGES</h2>
<p>It is possible to associate <i>labels</i> with messages. These are user-provided strings you can search for. They are a bit different from the other search fields, since labels are not intrinsic parts of messages, so removing your message database, and then re-indexing won't bring back your labels.</p>

<p>For that reason, you can export labels to a file and later import them again (see <b>mu-labels</b>(1))</p>

<p>Some examples:</p>
 <pre># label optimization-related messages with a label optimization
$ mu label update --labels=+performance &quot;subject:performance or subject:optimization or subject:profiling&quot;
</pre> 
<p>Now, we can search for such messages: #+begin_example mu find label:performance #+end_example&gt;</p>

<p>You can also remove labels, for instance: #+begin_example</p>

<p>$ mu label update --labels=-performance &quot;from:bill&quot; #+end_example&gt;</p>

<p>There's also <b>mu label clear</b> to remove all labels from matching messages; and the the mutating <b>label</b> subcommands (<b>update</b>, <b>clear</b>, <b>import</b>) accept a <b>--dry-run</b> option for just printing what they <i>would</i> change, without actually changing anything.</p>

<p><b>mu-labels</b>(1) has all the details.</p> <h2>REPORTING BUGS</h2>
<p>Please report bugs at <i>https://github.com/djcb/mu/issues</i>.</p> <h2>AUTHOR</h2>
<p>Dirk-Jan C. Binnema &lt;djcb@djcbsoftware.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>This manpage is part of <b>mu</b> 1.14.2.</p>

<p>Copyright © 2008-2026 Dirk-Jan C. Binnema. License GPLv3+: GNU GPL version 3 or later <i>https://gnu.org/licenses/gpl.html</i>. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b>mu</b>(1), <b>mu-init</b>(1), <b>mu-index</b>(1), <b>mu-find</b>(1), <b>mu-mfind</b>(1), <b>mu-mkdir</b>(1), <b>mu-view</b>(1), <b>mu-extract</b>(1) <b>mu-labels</b>(1)</p>
