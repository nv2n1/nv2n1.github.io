---
title: "maildirmake.courier(1)"
name: "maildirmake-courier"
section: "1"
letter: "m"
url: "/docs/linux/man/1-maildirmake-courier/"
description: "maildirmake – create maildirs and maildir folders"
---

<p>maildirmake – create maildirs and maildir folders</p> <h2>SYNOPSIS</h2>
<pre><code>maildirmake [options...] {maildir}</code></pre><h2>DESCRIPTION</h2>
<p>The <b>maildirmake</b> command creates maildirs, and maildir folders and performs some routine maintenance on them. This documentation describes the <b>maildirmake</b> command from the Courier mail server, which creates an extended form of maildirs that implements additional extensions beyond the basic maildir properties that were first implemented in the Qmail mail server.</p> <h2>OPTIONS</h2>
<p>-S</p>
<p>create a &quot;sharable&quot; maildir. A sharable maildir has slightly different permissions which allows creation of publicly-shared folders.</p>
<p>-q <i>quota</i></p>
<p>install a quota on the maildir. See <b></b><b><a href="/docs/linux/man/7-maildirquota/">maildirquota</a></b>(7)[1] for more information. The specified maildir gets automatically created if it does not exist; otherwise the existing maildir's quota gets updated. <i>quota</i> may be:</p><p><i>####S</i></p>
<p>Specifies the quota in the total number of bytes for all messages. “10000000S” specifies a quota of ten million bytes.</p>
<p><i>####C</i></p>
<p>Specifies the quota in the total number of messages in the maildir. “10000S” specifies a quota of ten thousand messages.</p> <p>-f <i>folder</i></p>
<p>do not create a maildir, but create a folder in an existing maildir.</p>
<p>-F <i>folder</i></p>
<p>Like the -f option, except that the folder's name is given using the system locale's character set. Non-Latin characters in the folder's name must be given to the -f option using IMAP's UTF8 encoding. The -F option takes the folder name specified using the console's character set.</p>
<p>-s <i>mode</i></p>
<p>create a publicly accessible folder in an existing sharable maildir. First, use the <b>-S</b> option to create a sharable maildir. Then, run <b>maildirmake</b> again with the <b>-s</b> option to create publicly accessible folders. <i>mode</i> is a comma-separated list of the following keywords: read - readonly folder, only you can write messages to this folder; write - anyone can read and write messages to this folder; group - only allow members of your own system group to access messages in this folder (instead of everyone).</p>
<p>--add <i>name</i>=<i>pathname</i>, --del <i>name</i></p>
<p>create or delete the directories and links needed to access shared folders. See below for more information.</p>
<p>--checkutf8 <i>maildir</i> <i>maildirfilter</i></p>
<p>Perform a sanity check to verify that a pre-unicode format maildir can be converted to a unicode-format maildir. See “Converting pre-unicode format maildirs”, below, for more information.</p>
<p>--convutf8 <i>maildir</i> <i>maildirfilter</i></p>
<p>Convert a pre-unicode format maildir can be converted to a unicode-format maildir. See “Converting pre-unicode format maildirs”, below, for more information.</p> <h3>FOLDERS</h3>
<p>This <b>maildirmake</b> command supports enhanced maildirs that contain folders.</p>
<p>By itself, <b>maildirmake</b> makes a new subdirectory <i>maildir</i>, and creates all the necessary structures. The <b>-f</b> option creates a new &quot;folder&quot; within an existing <i>maildir</i>. <i>maildir</i> must already exist, and the <b>maildirmake</b> command will create a new folder in the maildir.</p>
<p>Folders are simply subdirectories inside the main maildir whose names start with a period, and which are themselves maildirs. For example, the command &quot;<b>maildirmake -f Drafts mail/Maildir</b>&quot; creates mail/Maildir/.Drafts, that has the usual tmp, new and cur. You MUST use the <b>-f</b> option, instead of specifying mail/Maildir/.Drafts directly, in order to correctly initialize certain enhanced maildir features.</p>
<p>Folders cannot be created directly within other folders. Running <b>maildirmake -f Urgent mail/Maildir/.Drafts</b> will not work. Instead, the period character is designated as a hierarchy separator, run <b>maildirmake -f Drafts.Urgent mail/Maildir</b> instead. This creates mail/Maildir/.Drafts.Urgent, and all mail software that supports enhanced maildirs will interpret it as a subfolder Urgent of the Drafts folder.</p> <h3>SHARED FOLDERS</h3>
<p>This is another extension to the Maildir format that allows folders to be shared between multiple clients.</p>

<p><br/>
<b>Note</b>
</p><p>The Courier IMAP server implements two types of shared folders: filesystem permission-based shared folders, as well as virtual shared folders based on IMAP access control lists. Use the <b>maildirmake</b> command to implement shared folders based on filesystem permissions. The <b></b><b>maildiracl</b>(1)[2] command manages access control lists, which are used by virtual shared folders.</p>
<p>See the Courier IMAP server documentation for more information.</p>
 <p>First, you need to create a collection of sharable folders, as a separate maildir:</p>
 <pre><b>maildirmake -S /usr/local/share/maildirs/notices</b></pre> <p>Then, create individuals folders that will be accessed in shared mode:</p>
 <pre><b>maildirmake -s write -f Weekly /usr/local/share/maildirs/notices</b></pre> <p>In this example, the &quot;Weekly&quot; folder is created, with read/write access to everyone. Multiple folders can be created in the same maildir, with different access permissions. Everyone can create a sharable maildir. The access privileges for individual folders are set by the <b>-s</b> option, and are implemented using traditional filesystem permissions.</p>
<p>Use the <b>--add</b> and <b>--del</b> options to add a sharable maildir to an existing maildir. Client software that implements this extension will now know where to find sharable folders:</p>
 <pre><b>maildirmake --add notices=/usr/local/share/maildirs/notices $HOME/Maildir</b></pre> <p>$HOME/Maildir is your main maildir. The argument to <b>-add</b> is <i>nick</i>=<i>path</i>. <i>nick</i> is a nickname for this collection of sharable folders, and <i>path</i> is the location of the sharable maildir. All folders in the sharable maildir that you have access to -- such as &quot;Weekly&quot;, in this case, will now be accessible. Multiple sharable maildirs can be added, by giving each one a unique <i>nick</i>.</p>
<p>The <b>--del</b> option &quot;disconnects&quot; the sharable maildir from the main maildir.</p> <h3>GLOBAL SHARED FOLDERS</h3>
<p>Normally <b>-add</b> command must be run for every maildir which needs to access the sharable maildir. Alternatively the file /etc/courier/maildirshared can be created, to specify a default set of sharable maildirs. Each line in this file takes the following format:</p>
 <pre><i>nick</i>&lt;tab&gt;<i>path</i></pre> <p><i>nick</i> is a short nickname for the sharable maildir, &lt;tab&gt; is a single tab character, <i>path</i> is the pathname to the sharable maildir.</p> <h3>ACCESSING SHARED FOLDERS</h3>
<p>You may have read or write access to a shared folder. If you have write access, you can add messages to the shared folder. You can also delete messages that you've added.</p>
<p>Anyone can create a sharable maildir, so if the sharable maildir is actually created by you, can can delete any message, not just your own.</p> <h2>CONVERTING PRE-UNICODE FORMAT MAILDIRS</h2>
<p>This section is relevant to:</p>

<p>•Updating Courier-IMAP to version 5.0, and later, from prior versions of Courier-IMAP, or:</p>

<p>•Updating SqWebmail to version 6.0, and later, from prior versions of SqWebmail, or:</p>

<p>•Updating Courier to version 1.0, and later, from prior versions of Courier.</p>
<p>These versions have been updated to implement native Unicode support in several E-mail-related protocols. It is already expected that updating Internet standards to use native Unicode-formatted E-mail messages will not be 100% backwards-compatible, in terms of E-mail client support. Given that, this major update to Unicode will also introduce some backwards-incompatible changes to the internal structure of maildirs, as a major upgrade to simplify Unicode support going forward. Might as well go through the pain of a major upgrade once.</p>
<p><b>maildirmake</b>'s <b>--checkutf8</b> and <b>--convutf8</b> options are tools to aid in conversion of existing mailboxes to the new Unicode-based naming standard.</p> <h3>Background</h3>
<p>Mail folders in a maildir are hidden subdirectories. For example: a folder name “Mailing list” is a maildir subdirectory named $HOME/Maildir/.Mailing list ($HOME/Maildir is the main mailbox).</p>
<p>Prior to the unicode update, non-English characters in folder names used a convention based on the non-standard “modified-UTF7” encoding used by IMAP. A folder named “Résumé” is a maildir subdirectory named $HOME/Maildir/.R&amp;AOk-sum&amp;AOk-. The current versions of Courier, Courier-IMAP, and SqWebmail, now creates $HOME/Maildir/.Résumé using the UTF8 encoding. This appears as plain “.Résumé” (hidden) subdirectory on modern UTF8-based systems.</p>
<p>Consequently, any existing maildirs with folders that use non-English names must be converted as part of updating to the current version of Courier, Courier-IMAP, and SqWebmail from pre-unicode versions. This does not happen automatically when updating to the current version. This must be done manually given the wide variety of individual mail server configurations that are possible.</p> <h3>Unicode conversion overview</h3>
<p>Updating from pre-unicode versions involves:</p>

<p>•Renaming the actual maildir folders, $HOME/Maildir/.<i>names</i> into unicode names (using UTF8).</p>

<p>•Updating the $HOME/Maildir/courierimapsubscribed file, which is a list of subscribed IMAP folders, if it exists.</p>

<p>•Updating any maildrop mail filtering recipes, $HOME/.mailfilter, if it exists, to reference the unicode maildir folders; or updating any custom site mail filtering engine that delivers to maildir folders, to reference the correct subdirectory names.</p> <h3>Unicode conversion steps</h3>
<p>The <b>--checkutf8</b> and <b>--convutf8</b> options to <b>maildirmake</b> convert a single maildir to the new unicode format:</p>
 <pre>$ ./maildirmake --checkutf8 ~/Maildir ~/.mailfilter
Checking /home/mrsam/Maildir:
Mail filter to INBOX.R&amp;AOk-sum&amp;AOk- updated to INBOX.Résumé
Subscription to INBOX.R&amp;AOk-sum&amp;AOk- changed to INBOX.Résumé
Rename INBOX.R&amp;AOk-sum&amp;AOk- to INBOX.Résumé
Verified /home/mrsam/Maildir/courierimapsubscribed
Verified /home/mrsam/.mailfilter
$ ./maildirmake --convutf8 ~/Maildir ~/.mailfilter
Checking /home/mrsam/Maildir:
Mail filter to INBOX.R&amp;AOk-sum&amp;AOk- updated to INBOX.Résumé
Subscription to INBOX.R&amp;AOk-sum&amp;AOk- changed to INBOX.Résumé
Rename INBOX.R&amp;AOk-sum&amp;AOk- to INBOX.Résumé
Updating /home/mrsam/Maildir/courierimapsubscribed
Updating /home/mrsam/.mailfilter</pre> <p><b>--checkutf8</b> goes through the motions of converting a single maildir to Unicode, but without making any actual changes. <b>--convutf8</b> does the conversion for real. The first required parameter is the maildir to convert. The second parameter is optional, and specifies the corresponding <b>maildrop</b> filtering recipe, <i>but only if </i><i>SqWebMail</i> generates the mail filtering recipes. SqWebMail's mail filtering recipes are parsable, and can be automatically-converted. Non-SqWebMail-generated .mailfilters cannot be converted automatically. The second parameter must be omitted, and the mail filtering recipe must be converted by hand.</p>

<p><br/>
<b>Note</b>
</p><p>All this work is only needed if maildirs have folders with non-English names. Ignore everything you've just read if all folder names are English-only. <b>--checkutf8</b> and <b>--convutf8</b> will not do anything, and nothing needs to be done.</p>
 <p>To convert all mailboxes to Unicode all at once:</p>

<p>•A shell script needs to run the <b>--checkutf8</b> option for every mailbox. A list of all accounts' maildirs needs to be prepared in advance, together with the corresponding .mailfilters (where appropriate). courier-authlib's <b>authenumerate</b> command is usually a good starting point. It's ok to explicitly specify each mailbox's .mailfilter, when using SqWebMail even if a particular mailbox does not use it. It will be ignored. The list of all accounts' maildirs gets converted to a shell script that runs <b>maildirmake</b> with the <b>--checkutf8</b> option. The script should report any maildir whose <b>--checkutf8</b> option reports an error, and <b>maildirmake</b> exits with a non-zero status.</p><p>It is safe to run <b>--checkutf8</b> without shutting down your mail server. A non-zero exit from <b>--checkutf8</b> indicates a problem (see below) for a particular maildir.</p> 
<p>•Once <b>--checkutf8</b> does not find any problems with any mailbox, shut down the mail server, run <b>--checkutf8</b> one more time for all mailboxes, then if everything goes well, upgrade Courier, Courier-IMAP, or SqWebMail and run <b>--convutf8</b> on every mailbox before restarting the server.</p>

<p><br/>
<b>Note</b>
</p><p><b>--convutf8</b> is a one-shot deal. Do not run <b>--convutf8</b> a second time after it successfully converted a maildir. In nearly all cases nothing will happen, but there are rare edge cases where some folder names may get garbled, or it fails completely.</p>
 <h3>Resolving unicode conversion problems</h3>
<p>The only likely problems that might be encountered is the fall-out from buggy IMAP clients that did not follow the pre-Unicode naming convention for non-Latin folder names. The customized IMAP “modified-UTF7” encoding convention for non-Latin folder names is mostly an IMAP client convention, and the pre-Unicode version of Courier-IMAP did not enforce it. The server took the name from the IMAP client, as is.</p>
<p>Unicode conversion (<b>--checkutf8</b> or <b>--convutf8</b>) fails if it finds a folder name that does not correctly use IMAP's “modified-UTF7” encoding. This can only be resolved manually, by renaming the folder. This may also involve manually editing courierimapsubscribed and .mailfilter if they exist. The bad folder name should be removed from courierimapsubscribed. For .mailfilter it is sufficient to remove only the comments that precede the actual <b>maildrop</b> rule, and <b>--convutf8</b> will remove the entire rule, by itself. <b>--convutf8</b> actually reads only the machine-parsable comments in <b>SqWebMail</b>-generated .mailfilter (plus a few other things in the file), and replaces the .mailfilter with the Unicode version based solely on the parsed data.</p> <h3>After the Unicode conversion</h3>
<p>The current, Unicode version of Courier-IMAP supports both Unicode and non-Unicode IMAP clients; however unlike the pre-Unicode version, Courier-IMAP rejects requests from non-Unicode IMAP clients to use or create folders that are not properly encoded.</p>
<p>Encountering a bad folder during conversion strongly suggests the presence of an IMAP client that does not correctly encode non-English folder names. Such an IMAP client will likely have problems after the conversion.</p> <h2>SEE ALSO</h2>
<p><b></b><b><a href="/docs/linux/man/5-maildir/">maildir</a></b>(5)[3], <b></b><b>maildiracl</b>(1)[2], <b></b><b><a href="/docs/linux/man/1-maildirkw/">maildirkw</a></b>(1)[4], <b></b><b><a href="/docs/linux/man/1-maildirwatch/">maildirwatch</a></b>(1)[5], <b></b><b><a href="/docs/linux/man/1-maildrop/">maildrop</a></b>(1)[6], <b></b><b><a href="/docs/linux/man/7-maildirquota/">maildirquota</a></b>(7)[1], <b></b><b><a href="/docs/linux/man/8-deliverquota/">deliverquota</a></b>(8)[7], <b></b><b><a href="/docs/linux/man/7-maildropfilter/">maildropfilter</a></b>(7)[8].</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b><a href="/docs/linux/man/7-maildirquota/">maildirquota</a></b>(7)</dd>
</dl>
<p>http://www.courier-mta.org/maildirquota.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b>maildiracl</b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildiracl.html</p>
<dl> 
<dt> 3.</dt> 
<dd><b><a href="/docs/linux/man/5-maildir/">maildir</a></b>(5)</dd>
</dl>
<p>http://www.courier-mta.org/maildir.html</p>
<dl> 
<dt> 4.</dt> 
<dd><b><a href="/docs/linux/man/1-maildirkw/">maildirkw</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildirkw.html</p>
<dl> 
<dt> 5.</dt> 
<dd><b><a href="/docs/linux/man/1-maildirwatch/">maildirwatch</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildirwatch.html</p>
<dl> 
<dt> 6.</dt> 
<dd><b><a href="/docs/linux/man/1-maildrop/">maildrop</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop.html</p>
<dl> 
<dt> 7.</dt> 
<dd><b><a href="/docs/linux/man/8-deliverquota/">deliverquota</a></b>(8)</dd>
</dl>
<p>http://www.courier-mta.org/deliverquota.html</p>
<dl> 
<dt> 8.</dt> 
<dd><b><a href="/docs/linux/man/7-maildropfilter/">maildropfilter</a></b>(7)</dd>
</dl>
<p>http://www.courier-mta.org/maildropfilter.html</p>
