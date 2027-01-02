---
title: "trn4-Rnmail(1)"
name: "trn4-rnmail"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trn4-rnmail/"
description: "Rnmail – a program for replying via mail"
---

<p>Rnmail – a program for replying via mail</p> <h2>SYNOPSIS</h2>
<pre><code>Rnmail destination_list
or
Rnmail -h headerfile [oldarticle]
or
Rnmail</code></pre><h2>DESCRIPTION</h2>
<p>Rnmail is a friendly interface for mailing replies to news articles. It will ask several questions, then allow you to enter your letter, and then mail it off. If you type h and a carriage return at any point, <i>Rnmail</i> will tell you what it wants to know.</p>
<p>If you put a <i>.signature</i> file in your home directory, Rnmail will append it to your message after you are done editing it. If you prefer to see your signature while you are editing, rename your .signature file to be .mail_sig and it will be appended before you begin to edit. Note that both .mail_sig and .signature obey the setting of DOTDIR unless Rnmail was modified to take the .signature appending out of Rnmail's control and that if both files exist you get two signatures appended.</p>
<p>The -h form is used when invoked from <i>trn</i> or <i>rn</i>. If your editor can edit multiple files, and you want the article to which you are replying to show up as an alternate file, define the environment variable MAILPOSTER as &quot;Rnmail -h %h %A&quot;. You can also modify the the MAILHEADER environment variable to change the header file that <i>[t]rn</i> passes to Rnmail.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>DOTDIR</dt> 
<dd>If defined, specifies a place other than your home directory where 'dot' files may be stored. This is primarily for accounts which are shared by more than one person. <p>Default: $HOME</p> </dd> 
<dt>EDITOR</dt> 
<dd>The editor you want to use, if VISUAL is undefined. <p>Default: whatever your news administrator installed, usually vi.</p> </dd> 
<dt>HOME</dt> 
<dd>Your home directory. <p>Default: $LOGDIR</p> </dd> 
<dt>LOGDIR</dt> 
<dd>Your home directory if HOME is undefined.</dd> 
<dt>LOGNAME</dt> 
<dd>Your login name, if USER is undefined. <p>Default: value of &quot;whoami&quot;.</p> </dd> 
<dt>MAILRECORD</dt> 
<dd>If defined, contains the name of a file to which the finished message will be appended. <p>Default: message not saved</p> </dd> 
<dt>NEWSORG</dt> 
<dd>Either the name of your organization, or the name of a file containing the name of your organization. (For use at organizations where the ORGANIZATION environmental variable is in use for other purposes). If both NEWSORG and ORGANIZATION are set, NEWSORG will override ORGANIZATION. <p>Default: whatever your news administrator chose.</p> </dd> 
<dt>ORGANIZATION</dt> 
<dd>Either the name of your organization, or the name of a file containing the name of your organization. <p>Default: whatever your news administrator chose.</p> </dd> 
<dt>REPLYTO</dt> 
<dd>The contents of a &quot;Reply-To:&quot; header line to insert into your message. <p>Default: header line not inserted.</p> </dd> 
<dt>USER</dt> 
<dd>Your login name. <p>Default: $LOGNAME</p> </dd> 
<dt>VISUAL</dt> 
<dd>The editor you want to use. <p>Default: $EDITOR</p> </dd>
</dl> <h2>FILES</h2>
<p>$DOTDIR/.letter <br/> $DOTDIR/.signature <br/> $DOTDIR/.mail_sig <br/> ~/dead.letter</p> <h2>SEE ALSO</h2>
<p>trn(1), rn(1), Pnews(1), <a href="/docs/linux/man/1-mail/">mail</a>(1)</p>  <h2>BUGS</h2>
<p>Uses /bin/mail in the absence of sendmail.</p>
