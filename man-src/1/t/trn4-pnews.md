---
title: "trn4-Pnews(1)"
name: "trn4-pnews"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trn4-pnews/"
description: "Pnews – a program for posting news articles"
---

<p>Pnews – a program for posting news articles</p> <h2>SYNOPSIS</h2>
<pre><code>Pnews newsgroup title
or
Pnews -h headerfile [oldarticle]
or
Pnews</code></pre><h2>DESCRIPTION</h2>
<p>Pnews is a friendly interface for posting news articles. It will ask several questions, then allow you to enter your article, and then post it using the <a href="/docs/linux/man/1-inews/">inews</a>(1) program. If you type h and a carriage return at any point, <i>Pnews</i> will tell you what it wants to know.</p>
<p>If you put a <i>.signature</i> file in your home directory, your inews program will usually append it to your message after you are done editing it. If you prefer to see your signature while you are editing, rename your .signature file to be .news_sig and it will be appended before you begin to edit. Note that .news_sig obeys the setting of DOTDIR, but .signature may not, since it is out of Pnews's control. If both .news_sig and .signature exist you'll get two signatures appended.</p>
<p>The -h form is used when invoked from <i>trn</i> or <i>rn</i>. If your editor can edit multiple files, and you want the article to which you are replying to show up as an alternate file, define the environment variable NEWSPOSTER as &quot;Pnews -h %h %A&quot;. You can also modify the the NEWSHEADER environment variable to change the header file that <i>[t]rn</i> passes to Pnews.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>AUTHORCOPY</dt> 
<dd>If defined, contains the name of a file to which the finished article will be appended. <p>Default: article not saved</p> </dd> 
<dt>DOTDIR</dt> 
<dd>Where to find your dot files, if they aren't in your home directory. This is primarily for accounts which are shared by more than one person. <p>Default: $HOME</p> </dd> 
<dt>EDITOR</dt> 
<dd>The editor you want to use, if VISUAL is undefined. <p>Default: whatever your news administrator installed, usually vi.</p> </dd> 
<dt>HOME</dt> 
<dd>Your home directory. <p>Default: $LOGDIR</p> </dd> 
<dt>LOGDIR</dt> 
<dd>Your home directory if HOME is undefined.</dd> 
<dt>LOGNAME</dt> 
<dd>Your login name, if USER is undefined. <p>Default: value of &quot;whoami&quot;.</p> </dd> 
<dt>NAME</dt> 
<dd>Your full name. <p>Default: name from /etc/passwd, or ~/.fullname.</p> </dd> 
<dt>NEWSORG</dt> 
<dd>Either the name of your organization, or the name of a file containing the name of your organization. (For use at organizations where the ORGANIZATION environmental variable is in use for other purposes). If both NEWSORG and ORGANIZATION are set, NEWSORG will override ORGANIZATION.</dd> 
<dt>ORGANIZATION</dt> 
<dd>Either the name of your organization, or the name of a file containing the name of your organization. <p>Default: whatever your news administrator chose.</p> </dd> 
<dt>REPLYTO</dt> 
<dd>The contents of a &quot;Reply-To:&quot; header line to insert into your message. <p>Default: header line not inserted.</p> </dd> 
<dt>USER</dt> 
<dd>Your login name. <p>Default: $LOGNAME</p> </dd> 
<dt>VISUAL</dt> 
<dd>The editor you want to use. <p>Default: $EDITOR</p> </dd>
</dl> <h2>FILES</h2>
<p>$DOTDIR/.article <br/> $DOTDIR/.news_sig <br/> ~/dead.article</p> <h2>SEE ALSO</h2>
<p>trn(1), rn(1), Rnmail(1), <a href="/docs/linux/man/1-inews/">inews</a>(1)</p>  <h2>BUGS</h2>
<p>Not the speediest program in the world, but maybe that's a blessing to the net.</p>
