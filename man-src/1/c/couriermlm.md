---
title: "couriermlm(1)"
name: "couriermlm"
section: "1"
letter: "c"
url: "/docs/linux/man/1-couriermlm/"
description: "couriermlm – The Courier mailing list manager"
---

<p>couriermlm – The Courier mailing list manager</p> <h2>SYNOPSIS</h2>
<pre><code>couriermlm {command} {directory} [arg...]</code></pre><h2>DESCRIPTION</h2>
<p><b>couriermlm</b> is the Courier mail server's mailing list manager. This command sets up, maintains, and manages mailing lists. <b>couriermlm</b> automatically handles requests to subscribe and unsubscribe list members, detects undeliverable addresses and removes them from the subscription rolls. Mailing lists managed by <b>couriermlm</b> require zero human administrative oversight. <b>couriermlm</b> supports digests, write-only posting aliases, and moderated mailing lists.</p> <h3>CREATING A MAILING LIST</h3>
<p>Anyone can use <b>couriermlm</b>, not just the system administrator. The Courier mail server mail server translates an address list-name@domain as a local address with a corresponding <b></b><b>dot-courier</b>(5)[1] file. Anyone who can install a <b></b><b>dot-courier</b>(5)[1] file, and can schedule <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8) jobs, can run a <b>couriermlm</b> mailing list.</p>
<p>Note that the system administrator can optionally remove the <b></b><b>dot-courier</b>(5)[1] support from the the Courier mail server. <b>couriermlm</b> will not work in that case.</p>
<p>Setting up a mailing list consists of the following steps:</p>
<p>Run <b>couriermlm create</b></p>
<p>Use this command to create a directory where <b>couriermlm</b> keeps all mailing list related files.</p>
<p>Configure the mailing list</p>
<p>The <b>couriermlm create</b> command initializes the mailing list subdirectory with some default template responses. It is necessary to customize them for your mailing list, and it may be necessary to issue some additional commands in order to configure appropriate mailing list options -- such as enabling unrestricted posting privileges, and enabling moderation.</p>
<p>Create <b></b><b>dot-courier</b>(5)[1] files</p>
<p>Set up to run <b>couriermlm</b> to distribute mailing list messages, and process requests.</p>
<p>Set up <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8)</p>
<p>You need to set up <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8) jobs to run the <b>couriermlm hourly</b> and <b>couriermlm daily</b> commands, which perform regular mailing list maintenance.</p>
<p>Enable SMTP pre-filtering</p>
<p>This step configures a hook that runs <b>couriermlm</b> as part of the SMTP transaction when receiving mail to a mailing list address, and rejects the mail if it would not be accepted to the mailing list instead of receiving the message and then generating a non-delivery report.</p><p>This is an optional step that adds some complexity, but reduces mailing list management issues.</p> <p>Back up subscription lists</p>
<p>As part of your daily job you should also run the <b>export</b> command, in order to back up the mailing list subscriber information. In the event that the mailing list database gets corrupted or lost, you can restore it from this backup file. See the <b>export</b> command for more information.</p>

<p><br/>
<b>Note</b>
</p><p>Setting up a digest for the mailing list requires additional steps. See &quot;<b>Setting up a mailing list digest</b>[2]&quot; below for more information.</p>
 <p>The first step is to run the following command:</p>
 <pre>couriermlm create <i>directory</i> ADDRESS=<i>list@domain</i>
</pre> <p><i>directory</i> is the mailing list directory that will be managed by <b>couriermlm</b>. This directory should not be created in advance, this command creates this directory, and initializes it.</p>
<p><i>list@domain</i> is the mailing list's address, the address that sends messages to the mailing list.</p>
<p>An additional setting, URL may also be specified:</p>
 <pre>couriermlm create <i>directory</i> ADDRESS=<i>list@domain</i> URL=<i>url</i>
</pre> <p>“url” would be the URL of the WebMLM web page for this mailing list. See <b></b><b>webmlmd</b>(1)[3] for more information.</p>
<p>The directory created by <b>couriermlm create</b> is initialized to contain a number of text files that <b>couriermlm</b> sends back as replies to administrative commands. It is necessary to edit these template files and adjust the text in those files for this mailing list. All template filenames end with .tmpl, and their contents are self explanatory. Some important template files are:</p>
<p>help.tmpl</p>
<p>This text is returned in response to the help command. This text must be modified depending upon whether this mailing list is a moderated mailing list, has a digest version, or if any other non-default configuration options are set for the mailing list.</p>
<p>sub.tmpl</p>
<p>This is the reply that's sent back in response to a subscription request. Less important is unsub.tmpl, which is the response to a request to unsubscribe.</p>
<p>sub2.tmpl</p>
<p>This is the successful subscription confirmation. A brief overview of the mailing list might be appropriate here.</p>
<p><b>couriermlm</b> has rudimentary support for non-English templates. The <b>couriermlm create</b> command has a single, optional parameter, <b>--lang=</b><b></b><i>suffix</i> The option must be specified after the mailing list directory's name:</p>
 <pre>couriermlm create <i>directory</i> --lang=es ADDRESS=<i>list@domain</i> URL=<i>url</i>
</pre> <p>The templates for the stock text files come from /usr/lib/courier/couriermlm. This directory contains all the *.tmpl and *.html template files that <b>couriermlm create</b> installs in the new mailing list <i>directory</i>.</p>
<p>Translated versions of template files are installed in the same directory, /usr/lib/courier/couriermlm. The translated version of <i>file</i> must be installed as <i>file</i>.<i>suffix</i>, for example: help.tmpl.es is the translated version of help.tmpl, with the “es” suffix.</p>
<p>The <b>--lang=</b><b></b><i>suffix</i> option installs the the .suffix version of each text template file, if available. If not, the stock English template file gets copied, as usual.</p>

<p><br/>
<b>Note</b>
</p><p>Do not remove the English template files, even if you never use them. They must be left in place, in /usr/lib/courier/couriermlm, for <b>couriermlm create</b> to work correctly.</p>
 <p>Example:</p>
 <pre>couriermlm create /home/lists/users-list --lang=es ...
</pre> <p>This example installs the *.es versions of mailing list template files. Only the stock, English template files come with the Courier mail server. This mechanism only provides an easy integration ability with template files from other sources.</p>
<p>There are some additional configuration files that can be modified to suit your taste:</p>
<p>headeradd</p>
<p>This file can be initialized to contain any mail headers that will be automatically added to every mailing list message. The contents of this file are simply prepended to every message that goes out. Blank lines are not allowed.</p>
<p>headerdel</p>
<p>This file lists any headers that will be automatically removed from every mailing list message before it's sent. List each header one per line, including the : character. For example, to remove all <i>Received:</i> and <i>Date:</i> headers from every message, initialize this file to contain the following two lines:</p> <pre>Received:
Date:
</pre> <p>Both the headeradd and headerdel files can be used to implement a popular feature of setting the replies to every message to go to the mailing list. Having &quot;Reply-To:&quot; in headerdel, removes any existing <i>Reply-To:</i> header, and then having &quot;Reply-To: <i>list@domain</i>&quot; in headeradd appends a fixed <i>Reply-To:</i> header to every message.</p>
<p>The <i>create</i> command also creates the following subdirectories in the mailing list directory:</p>
<p>sublist</p>
<p>This subdirectory has the database files that contain the mailing list's subscription list.</p>
<p>unsublist</p>
<p>This subdirectory stores files that contain information about addresses that have been unsubscribed from the mailing list. This information might be of some use when tracking down an old subscription. The contents of this directory are not automatically purged, you must set up your own purging mechanism for this directory.</p>
<p>commands, commands.dat</p>
<p>These directories store temporary files that contain pending (unconfirmed) commands for the mailing list manager. The <b>couriermlm</b> commands <i>hourly</i> and <i>daily</i> must be executed regularly in order to periodically purge stale entries.</p>
<p>modqueue</p>
<p>Messages awaiting moderator approval (for moderated lists).</p>
<p>archive</p>
<p>Messages received by this mailing list will be stored here, in addition to being forwarded to subscribers. <b>couriermlm</b> does not automatically do any purging on this subdirectory, you must set up your own archiving mechanism that cleans out this subdirectory.</p>
<p>The last step involves installing a couple of <b></b><b>dot-courier</b>(5)[1] files that run <b>couriermlm</b> to receive mailing list messages and administrative commands. The mailing list address, <i>list@domain</i>, corresponds to some <b></b><b>dot-courier</b>(5)[1] file. For example, if your system account is <i>john</i>, and your mail domain is <i>example.com</i>, then the <b></b><b>dot-courier</b>(5)[1] file for the mailing list <i>&lt;john-list@example.com&gt;</i> is $HOME/.courier-list.</p>
<p>Let's say that the <b></b><b>dot-courier</b>(5)[1] file is $HOME/.courier-list. To properly support the mailing list, the following <b></b><b>dot-courier</b>(5)[1] files will have to be initialized as follows:</p>
<p>$HOME/.courier-list</p>
<p>This file should be initialized to contain the following delivery instruction:</p> <pre>| /usr/bin/couriermlm msg <i>directory</i>
</pre>
<p><i>directory</i> is the created mailing list directory.</p>
<p><br/>
<b>Note</b>
<br/>
Messages to “POST=subscribers” lists from non-subscribers get rejected by <b>couriermlm</b> resulting in delivery failure. This generates a undeliverable message report, a “bounce”. Unfortunately this can be abused to generate a bandwidth amplification attack. Append &quot;; exit 0&quot; to the .courier command, to suppress bounces from delivery failures:</p> <pre>| /usr/bin/couriermlm msg <i>directory</i>; exit 0
</pre>
<p>This will suppress all bounces, though, not just the ones resulting from messages from non-subscribers. A better solution is to configure SMTP pre-filtering, as described below. SMTP pre-filtering checks each message before it's accepted from the sending SMTP server. A rejected message does not generate a bounce message, but returns an error to the sending SMTP server, leaving it on the hook for generating bounces.</p> <p>$HOME/.courier-list-owner</p>
<p>This file should contain the appropriate delivery instructions for forwarding all mail addressed to &lt;list-owner@domain&gt; to the address of the owner of the mailing list. This can be another E-mail address, or a mailbox specification.</p>
<p>$HOME/.courier-list-default</p>
<p>This file should be initialized to contain the following delivery instruction:</p> <pre>| /usr/bin/couriermlm ctlmsg <i>directory</i>
</pre>
<p><i>directory</i> is the created mailing list directory. This <b></b><b>dot-courier</b>(5)[1] file provides support for all other addresses of the form &lt;list-<i>command</i>@domain&gt;, where <i>command</i> is a mailing list administrative command. Commands are sent to this mailing list manager by sending a message to one of several special addresses, described more fully in &quot;<b>Mailing list commands</b>[4]&quot;, below.</p> <h3>Configuring SMTP pre-filtering of mailing list messages</h3>
<p>This is an optional step that implements filtering of mailing list messages before each message is received from the sending SMTP server. Otherwise, Courier accepts all messages, and the rejected ones generate a non-delivery report. The report gets E-mailed to the purported sender. Another option is to quietly ignore the rejections, as described above. Either way, non-delivery notifications can sometimes be problematic. This step adds some complexity to the mailing list configuration, but mostly eliminates this problem.</p>
<p>SMTP pre-filtering uses the <b></b><b>localmailfilter</b>(7)[5] interface. The following instructions repeat some of the information from the <b>localmailfilter</b>(7) documentation, for convenience. See that documentation for complete information.</p>
<p>The following instructions reference a typical mailing list configuration setup:</p>

<p>•A reserved system account called “lists”.</p>

<p>•A mailing list's address of “lists-announcements@example.com”, set up by installing $HOME/.courier-announcements and $HOME/.courier-announcements-default (and $HOME/.courier-announcements-owner) in lists's home directory, as described above.</p>

<p>•The mailing list directory (created by <b>couriermlm create</b>) is $HOME/announcements.</p>
<p>The first two steps enable SMTP mail filtering using <b>maildrop</b>, and this should be done as root:</p>
 <pre># echo /usr/bin/maildrop &gt;/etc/courier/maildropfilter</pre> 
<p><br/>
<b>Note</b>
</p><p>This enables SMTP mail filtering to all local mailboxes. All local mailboxes will be able to specify their SMTP mail filters, as explained in <b>localmailfilter</b>(7).</p>
 <p>The second step installs <b>couriermlm</b> wrappers for SMTP filters:</p>
 <pre># mkdir /etc/courier/maildroprcs
# d=&quot;/usr/lib/courier/couriermlm&quot;
# ln -s $d/couriermlm-rcptfilter-ctlmsg /etc/courier/maildroprcs
# ln -s $d/couriermlm-rcptfilter-msg /etc/courier/maildroprcs
# ln -s $d/couriermlm-smtpfilter-ctlmsg /etc/courier/maildroprcs
# ln -s $d/couriermlm-smtpfilter-msg /etc/courier/maildroprcs</pre> <p>The remaining steps are done while logged in as the mailing list owner's account:</p>
 <pre>$ mkdir $HOME/.mailfilters
$ chmod 700 $HOME/.mailfilters</pre> <p>Each mailing list needs four <b>maildrop</b> scripts installed in .mailfilters. Using the “lists-announcements@example.com” list as an example, owned by lists's account:</p>
 <pre>$ cd $HOME/.mailfilters
$ cat rcptfilter-announcements
LISTDIR=&quot;announcements&quot;
include '/etc/courier/maildroprcs/couriermlm-rcptfilter-msg'
$ cat rcptfilter-announcements-default
LISTDIR=&quot;announcements&quot;
FILENAMEPREFIX=&quot;rcptfilter-announcements&quot;
include '/etc/courier/maildroprcs/couriermlm-rcptfilter-ctlmsg'
$ cat smtpfilter-announcements
LISTDIR=&quot;announcements&quot;
include '/etc/courier/maildroprcs/couriermlm-smtpfilter-msg'
$ cat smtpfilter-announcements-default
LISTDIR=&quot;announcements&quot;
FILENAMEPREFIX=&quot;smtpfilter-announcements&quot;
include '/etc/courier/maildroprcs/couriermlm-smtpfilter-ctlmsg'
</pre> <p>And the permissions must be nailed down, as always:</p>
 <pre>$ chmod 600 $HOME/.mailfilters/*</pre> <p>Each <b>maildrop</b> script sets the <i>LISTDIR</i> variable before invoking the <b>couriermlm</b> wrapper. <i>LISTDIR</i> is the name of the mailing list's directory, in the account's home directory. In this case the mailing list directory, created by <b>couriermlm create</b> is $HOME/announcements, so <i>LISTDIR</i> is announcements. It's possible to put mailing list directories in a subdirectory, and reference the subdirectory here. Mailing list directories' names cannot contain periods.</p>
<p>Additionally, the two -default scripts must set <i>FILENAMEPREFIX</i> to their own names, with the “-default” suffix stripped off.</p>
<p>The easiest way to test this configuration is to use the default mailing list configuration that allows messages only from the list's subscribers, then attempt to send a message to the mailing list, from another SMTP server, using a return address that's not subscribed to the list. The resulting non-delivery report should come from the other SMTP server, and not <b>couriermlm</b>'s mail server.</p> <h3>MANUAL COMMANDS</h3>
<p><b>couriermlm</b> may also be run manually from the command line as follows:</p>
 <pre>/usr/bin/couriermlm <i>command</i> <i>directory</i> [ options... ]
</pre> <p><i>command</i> is a command from the following list. <i>directory</i> is the mailing list directory. The commands are:</p>
<p>create</p>
<p>Create a mailing list.</p>
<p>update</p>
<p>Update/restore mailing list templates. The original, default, mailing list message template files (*.tmpl and *.tmpl.html) are reinstalled into the mailing list directory. This command must be processed for every mailing list directory after upgrading to the Courier server version 0.55, or later, from earlier versions (but see below). <b>couriermlm</b> in version 0.55 of the Courier mail server uses updated templates files, which must be installed in every mailing list directory. Although the names of many template files have not changed, the embedded markup codes in the template files work differently.</p>
<p>1.Begin by making a backup copy of all *.tmpl files in the existing <b>couriermlm</b> mailing list directory.</p>

<p>2.Run the “update” command on the list directory.</p>

<p>3.Review the backed up template files, identify your customized changes, then retype them into new template files installed by the “update” command.</p>

<p>4.Proceed to the next mailing list directory.</p>
<p>Yes, this is going to be a pain. This is the first overhaul of <b>couriermlm</b>'s infrastructure in many years. Once a decade, some elbow grease must be sacrificed in the name of progress. It's not the end of the world.</p>
<p>In an extreme emergency, preserve the <b>couriermlm</b> from the previous version of the Courier mail server. Mass-update all existing lists' .courier-<i>list</i> and .courier-<i>list</i>-default files to run the old <b>couriermlm</b>. Then, migrate each mailing list on a predetermined schedule. After migrating each list, put the default path back into the list's .courier files.</p>
<p>Keep in mind the following issues, while migrating the lists:</p>

<p>•The help.tmpl template file is usually the one that gets customized the most. In most cases, large bits and pieces of this file, that document certain list options that do not apply to this list, must be removed.</p>

<p>•There are several new template files, including a number of *.html files that refer to new HTML-formatted responses from <b>couriermlm</b>, and the WebMLM interface.</p>

<p>•Be aware of updated mail headers declared in several template files. The MIME character set is now given as utf-8. Some templates no longer contain the Mime-Version and Subject headers. The Subject headers are moved to separate template files. Many existing template files now contain both a plain text and an HTML-formatted version of the <b>couriermlm</b> response. Always scroll to the end of each template file, to reveal any appended HTML portion of template's text.</p> <p>set</p>
<p>Set mailing list options, see below.</p>
<p>sub</p>
<p>Manually subscribe an address to the mailing list.</p>
<p>unsub</p>
<p>Manually unsubscribe an address from the mailing list.</p>
<p>lsub</p>
<p>List all the subscribers to this mailing list.</p>
<p>laliases</p>
<p>List write-only aliases for this mailing list.</p>
<p>export</p>
<p>Export mailing list subscriber information.</p>
<p>import</p>
<p>Import mailing list subscriber information.</p>
<p>ctlmsg</p>
<p>Receive and interpret a control message.</p>
<p>info</p>
<p>Display a subscription record.</p>
<p>msg</p>
<p>Post a message to the mailing list.</p>
<p>hourly</p>
<p>Perform hourly maintenance. It is necessary to set up a <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8) job to execute the <i>hourly</i> command once an hour.</p>
<p>daily</p>
<p>Perform daily maintenance. It is necessary to set up a <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8) job to execute the <i>daily</i> command once a day.</p>
<p>digest</p>
<p>Create a digest. See &quot;<b>Setting up a mailing list digest</b>[2]&quot; below for more information.</p> <h3>MANUAL SUBSCRIPTION MANAGEMENT</h3>
<p>The sub, unsub, lsub, laliases, export, and import commands allow manual subscription list management. Normally, subscription-related commands are done by sending an appropriate mailing list command, see &quot;<b>Mailing List Commands</b>[4]&quot;, below.</p>
 <pre>couriermlm sub <i>directory</i> <i>user@domain</i>
</pre> <p>This command adds the address &lt;user@domain&gt; to the subscription list. <b>couriermlm</b> will now read a free-form comment or a note from standard input, terminated by an end-of-file (usually CTRL-D). The free-form comment is stored in the subscription database, together with the address, and is shown by the &quot;info&quot; command.</p>
 <pre>couriermlm unsub <i>directory</i> <i>user@domain</i>
</pre> <p>This command remove the address &lt;user@domain&gt; from the subscription rolls. <b>couriermlm</b> will also read a free-form comment, which is added to the subscription record. After removing this address from the subscription rolls, its subscription record is archived in the <i>directory/unsublist</i> directory.</p>
 <pre>couriermlm lsub <i>directory</i>
</pre> <p>This command lists all the addresses subscribed to the list, on standard output, one per line.</p>
 <pre>couriermlm laliases <i>directory</i>
</pre> <p>This command lists all write-only aliases that have been subscribed to the list, together with the subscriber address that added each alias. See &quot;<b>Write-Only Aliases</b>[6]&quot; for more information.</p>
 <pre>couriermlm export <i>directory</i>
</pre> <p>The <i>export</i> command lists the contents of the subscription database on standard output. The export command produces the following output format:</p>
 <pre><i>address</i>
<i>subscription information</i>
 ...
<i>address</i>
<i>subscription information</i>
 ...
</pre> <p>&quot;<i>address</i>&quot;, is an address subscribed to the mailing list. This is followed by its corresponding subscription information, usually a copy of the subscription request that was used to add the address to the mailing list. The subscription information is terminated by a line containing a single period. Any lines in the subscription information that begin with a period have an extra period prepended to them.</p>
 <pre>couriermlm import <i>directory</i>
</pre> <p>The <i>import</i> command reads on standard input a previously exported mailing list subscription database, and adds those addresses to the indicated mailing list.</p>
<p>It is highly recommended to make a regular backup of subscriber information using the <i>export</i> command, in the event that the subscription database gets corrupted. In which case the <i>import</i> command can be used to rebuild the subscription database, in absence of any direct backups of the database files.</p> <h3>SETTING MAILING LIST OPTIONS</h3>
<p>The <i>set</i> command sets various list options:</p>
 <pre>couriermlm set <i>directory</i> <i>option=value</i> <i>option=value...</i>
</pre> 
<p><br/>
<b>Note</b>
</p><p>Setting the ADDRESS or the URL options, described below, automatically updates the contents of the headeradd configuration file. Its existing “List-” headers are removed and replaced by updated “List-” headers that reflect the revised list address or URL.</p>
 <p>One or more options can be set with the same command. The available options are:</p>
<p>ADDRESS=<i>address</i></p>
<p>The base E-mail address for this mailing list.</p>
<p>URL=<i>address</i></p>
<p>The URL of WebMLM web page for this mailing list.</p>
<p><br/>
<b>Note</b>
<br/>
WebMLM determines its own URL automatically, by reading its HTTP headers. This setting is used by <b>couriermlm</b>, which has no knowledge of the web server's configuration, and needs to know the correct URL to insert into generated messages.</p> <p>CASESENSITIVE=<i>flag</i></p>
<p>If flag is &quot;1&quot;, the userid portion of E-mail addresses are case-sensitive. The domain address portion is always case-insensitive. The default setting is &quot;0&quot; making both userid and domain address portions of E-mail addresses case-insensitive.</p>
<p><br/>
<b>Note</b>
<br/>
Be careful when changing this setting on an active list. Changing this option to “CASESENSITIVE=1”, forces all existing subscribers to make sure their addresses are lowercase-only, otherwise they will no longer be recognized as subscribers. Changing this option to “CASESENSITIVE=0” blocks all subscribed addresses that have uppercase characters in the userid portion of their E-mail address. They will continue to receive mailing list traffic, but unable to post messages to the list, or unsubscribe from it. It will not be possible to unsubscribe those addresses even by running the <b>couriermlm</b> command manually.</p> <p>DIGEST=<i>directory</i></p>
<p>Enable digests. <i>directory</i> is the pathname to the previously-createddigest list directory. See &quot;<b>Setting up a mailing list digest</b>[2]&quot; below for more information.</p>
<p>KEYWORD=<i>keyword</i></p>
<p>Set the subject line keyword for mailing list messages. If set, <b>couriermlm</b> inserts &quot;[keyword]&quot; into the subject of every mailing list message, to aid sorting by the recipients.</p>
<p>MAXBOUNCES=<i>n</i></p>
<p>Maximum number of bounce notifications sent by the <i>hourly</i> command, in order to prevent the mail system from being overloaded. The default is 20 bounce notifications. Any unsent notifications will be carried over to the next hourly job.</p>
<p>MAXMODNOTICES=<i>n</i></p>
<p>Maximum number of moderation reminders sent by the <i>hourly</i> command, in order to prevent the mail system from being overloaded. The default is 20 moderation reminders. Any unsent reminders will be carried over to the next hourly job.</p>
<p>MAXFETCHSIZE=<i>K</i></p>
<p>Maximum size, in kilobytes, of a response to the <i>fetch</i> command. The default is 100Kb. This option is used to minimize the impact of abusive requests for the entire archive, with a forged return address.</p>
<p>NAME=<i>name</i></p>
<p>The name that's listed on the return address of administrative messages. Note that if <i>name</i> contains spaces, you should quote this argument in the shell. The default value is &quot;Courier Mailing List Manager&quot;.</p>
<p>NOBOZOS=<i>flag</i></p>
<p>If flag is &quot;0&quot; <b>couriermlm</b> will not attempt to block misdirected subscribes and unsubscribes that are sent to the mailing list's posting address. If flag is &quot;1&quot; (the default), those kinds of messages will be bounced appropriately.</p>
<p>NODSN=<i>flag</i></p>
<p>If flag is &quot;1&quot; <b>couriermlm</b> will use a Delivery Status Notification setting of &quot;never&quot; when it sends confirmation requests and help messages: this should reduce the amount of useless failure notifications generated when <b>couriermlm</b> dutifully replies to spam received by the mailing list administrative addresses, i.e. -(un)subscribe and -help. If flag is &quot;0&quot; (the default), a DSN setting of &quot;fail&quot; will be used. Please see <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1)'s -n option for more details on the DSN setting.</p>
<p>POST=<i>option</i></p>
<p>Set posting options. <i>option</i> is one of three values: &quot;subscribers&quot; - only subscribers may post messages to this mailing list (this is the default); &quot;all&quot; - anyone can post messages to this mailing list; &quot;mod&quot; - only subscribers may post, and messages are sent to the list owner for approval (moderation).</p>
<p>UNICODE=<i>flag</i></p>
<p>Accept mailing list messages with Unicode-formatted headers. The default setting of 0 rejects messages with Unicode headers, and rejects subscription requests from E-mail addresses with Unicode mailbox names.</p><p>Most mail servers on the Internet do not implement support for Unicode messages at this time. Accepting a Unicode message and redistributing it to a mailing list results in delivery failures to all mailing list subscribers that do not implement Unicode support, so by default this setting is turned off. Set UNICODE to 1 to accept mailing list messages with Unicode headers, and subscription requests from Unicode mailbox names.</p>

<p><br/>
<b>Note</b>
<br/>
Subscription requests from E-mail addresses that have an international domain name are always accepted if the internal domain name uses ASCII-compatible encoding.</p> <p>POSTARCHIVE=<i>option</i></p>
<p>Set access to archived messages. <i>option</i> is either: &quot;all&quot; - Anyone can access the mailing list archive; or &quot;subscribers&quot; - only subscribers can access the archive. The default is &quot;all&quot;.</p>
<p>PURGEARCHIVE=<i>d</i></p>
<p>Purge archived mailing list messages after <i>d</i> days. The default is 0 days - messages are never removed from the archive subdirectory.</p>
<p>PURGEBOUNCE=<i>d</i></p>
<p>Wait <i>d</i> days for the probe message, that automatically unsubscribes undeliverable addresses, to bounce (default: 14 days). Probe messages are sent three days (default) after the first message to an address bounces.</p>
<p>PURGECMD=<i>h</i></p>
<p>Purge unconfirmed subscribe/unsubscribe requests after <i>h</i> hours (default: 48 hours).</p>
<p>REMODERATE=<i>h</i></p>
<p>Resend a moderation reminder after <i>h</i> hours (default: 12 hours).</p>
<p>REPORTADDR=<i>address</i></p>
<p>Mail daily reports of new and removed subscribers to this address. Must be set in order to receive reports. Provide an empty address to stop reporting.</p>
<p>SIMPLECONFIRM=<i>n</i></p>
<p>If <i>n</i> is 1, confirmation requests may be acknowledged without adding “yes” to the subject line.</p>
<p><br/>
<b>Note</b>
<br/>
The text in sub.tmpl, unsub.tmpl, and help.tmpl may need adjusting.</p> <p>SUBSCRIBE=<i>option</i></p>
<p>Set subscription options. <i>option</i> is either &quot;all&quot;, meaning that anyone can subscribe, or &quot;mod&quot;, meaning moderated subscription requests, where all subscription requests are sent to the mailing list owner for approval. The default is &quot;all&quot;.</p>
<p>STARTPROBE=<i>n</i></p>
<p>Send a probe to a bouncing address <i>n</i> days after receiving the first bounce. Basically this means that an address must bounce for at least <i>n</i> days before it gets a probe message. The default is 3 days.</p>
<p>Option names and settings are case sensitive.</p>

<p><br/>
<b>Note</b>
</p><p>If you set up a digest list, you MUST set identical POSTARCHIVE option for both the main list and the digest list.</p>
 <h3>DISPLAYING A SUBSCRIPTION RECORD</h3>
<p>The info command displays the subscription record for the requested address:</p>
 <pre>couriermlm info <i>directory</i> <i>user@domain</i>
</pre> <p>This displays the subscription record for &quot;<i>user@domain</i>&quot;, which typically consists of a copy of the initial subscription request, and confirmation.</p> <h3>SENDING MESSAGES TO THE MAILING LIST</h3>
<p>The <i>msg</i> commands reads an E-mail message on standard input, and mails the contents of the message to the mailing list's subscribers.</p>
<p>If the POST option is set to &quot;subscribers&quot;, the message is rejected unless the address in its From: header is a subscriber to this mailing list.</p>
<p>Control files headeradd and headerdel are read, and are applied to the message, as described previously.</p> <h3>MAILING LIST COMMANDS</h3>
<p>Mailing list commands can be sent via E-mail to <b>couriermlm</b> by sending a message to &lt;list-<i>command</i>@domain&gt;. The &quot;default&quot; <b></b><b>dot-courier</b>(5)[1] file runs <b>couriermlm</b> to receive mail for all addresses of this form.</p>
<p><b>couriermlm</b> reads the <b>DEFAULT</b> environment variable, which is set by the Courier mail server, that indicates the specific command. The available commands are:</p>
<p>help</p>
<p>A simple autoresponder. <b>couriermlm</b> mails the sender the contents of the help.tmpl file.</p>
<p>subscribe</p>
<p>A request to subscribe to this mailing list. <b>couriermlm</b> reads the sender's address in order to determine what address to subscribe.</p>
<p>subscribe-<i>name=domain</i></p>
<p>Explicitly specify the address to subscribe to the mailing list, instead of using a return address. In the previous example, sending a message addressed to &lt;my-widgets-subscribe-john=domain.com@example.com&gt; would result in a subscription request for &lt;john=domain.com&gt;. Any unusual punctuation characters in the address must be replaced by a plus sign, followed by two hexadecimal digits that represent the punctuation character's ASCII code.</p>
<p>unsubscribe</p>
<p>A request to unsubscribe to this mailing list.</p>
<p>unsubscribe-<i>name=domain</i></p>
<p>Explicitly specify the address to unsubscribe from the mailing list.</p>
<p>alias-subscribe</p>
<p>Set up a write-only alias (see below).</p>
<p>alias-subscribe-<i>name=domain</i></p>
<p>Explicitly specify the subscriber address for which a write-only alias needs to be set up.</p>
<p>There are other commands that are used internally for maintaining the mailing list.</p> <h3>WRITE-ONLY ALIASES</h3>
<p>Write-only E-mail aliases can send messages to the mailing list, but they do not receive any mailing list messages themselves. A write-only alias can be set up by any subscriber. Only one write-only alias is allowed per subscribed E-mail address. Write-only aliases are not needed for mailing list that has the POST=all option set.</p>
<p>To set up a write-only alias, the subscriber sends a <b>couriermlm</b> alias-subscribe command. The subscriber's E-mail address can be explicitly specified in a similar manner as the subscribe command.</p>
<p>The subject line of the E-mail message must contain the E-mail write-only alias to be set up, and nothing else. <b>couriermlm</b> responds with a confirmation request, just like when subscribing to the list. This request must be acknowledged in the same way.</p>
<p>A subscriber's write-only alias can be changed at any time by repeating this procedure. The new alias replaces the previous one. To prevent abuse, there's a limit of at most one alias-subscribe command every 30 minutes.</p>
<p>Leave the subject of the E-mail message blank in order to remove an existing write-only alias,</p> <h3>SETTING UP A MAILING LIST DIGEST</h3>
<p><b>couriermlm</b> supports mailing list digests. Mailing list digests are created as a second, separate, mailing list. The <i>create</i> command initializes a second mailing list directory, and then additional configuration takes place which links the main mailing list to the digest list.</p>
<p>If the mailing list address is list-address@example.com, the address of the digest version of the mailing list is usually list-address-digest@example.com, but it doesn't have to be this address. The only requirement is that the directory for the digest version of the mailing list must reside on the same file system as the directory for the mailing list itself, and both must be owned by the same userid.</p>
<p>To set up a mailing list digest, first proceed with the steps to create the mailing list itself. After the mailing list is created and configured, proceed as follows:</p>
<p>Create the digest list directory</p>
<p>Execute the <i>create</i> command to create the digest version of the list:</p> <pre>/usr/bin/couriermlm create \
   <i>/path/to/digest/list/directory</i> \
   ADDRESS=<i>list-address-digest@example.com</i>
</pre>
<p>Use the full pathname to the mailing list directory, and the address of the digest version of the mailing list.</p>
<p>Configure the digest list</p>
<p>Execute the <i>set</i> command to set any appropriate options for the digest list. There one important differences to note: messages are not posted to the digest list directly, so there is no moderation option, however the digest version of the list can have moderated subscription requests.</p>
<p>Link the two lists</p>
<p>Set the DIGEST option for the main mailing list, specifying the directory of the digest list. This keyword lets <b>couriermlm</b> know that a digest version is available.</p>
<p><br/>
<b>Note</b>
<br/>
You MUST set identical POSTARCHIVE option for both the main list, and the digest list.</p> <p>Create <b></b><b>dot-courier</b>(5)[1] files</p>
<p>It is necessary to create <b></b><b>dot-courier</b>(5)[1] files for the digest list just like the main list, except for some important differences, which are noted below.</p>
<p>Create <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8) jobs</p>
<p>It is also necessary to create cron jobs for the digest list exactly like the main list, to run the <i>hourly</i> and <i>daily</i> cleanup. It's possible to set up one set of cron jobs to run <i>hourly</i> and <i>daily</i> cleanups consecutively for both lists.</p>
<p>Create a <i>digest</i> <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8) job</p>
<p>The <i>digest</i> creates and distributes the digest version of the list. It can be executed by a <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8) job, or the command can be executed manually.</p>
<p>The main mailing list is supported by three <b></b><b>dot-courier</b>(5)[1] files, as previously described: the posting address, the owner forwarding address, and the default address that handles administrative control messages. In the following example, the names $HOME/.courier-list, $HOME/.courier-list-owner, and $HOME/.courier-list-default are used to represent each one of these files, and the following names are used to represent the <b></b><b>dot-courier</b>(5)[1] files that correspond to the digest version of the mailing list: $HOME/.courier-list-digest, $HOME/.courier-list-digest-owner, and $HOME/.courier-list-digest-default. Note, however, that the digest version of the mailing list can have any name, not necessary the name of the list, followed by &quot;digest&quot;.</p>
<p>The contents of both $HOME/.courier-list $HOME/.courier-list-digest must be the same. Sending a message to the digest address should really end up sending a message to the main mailing list. Do not put the address of the digest mailing list directory in $HOME/.courier-list-digest, instead specify the address of the main mailing list directory. Just copy $HOME/.courier-list to $HOME/.courier-list-digest.</p>
<p>However, the contents of $HOME/.courier-list-digest-default must specify the directory of the digest version of the mailing list. The digest list is managed separately from the main list, it has its own subscriber list that is separate from the list of subscribers to the main list. $HOME/.courier-list-default can simply be copied to $HOME/.courier-list-digest-default, then the directory can be changed in the latter.</p>
<p>$HOME/.courier-list-owner may use the same mailing list owner address as $HOME/.courier-list-digest-owner, or it can specify a different address. The both the digest and the main mailing list can have the same mailing list owner/moderator, or have a different owner/moderator.</p>
<p>The following command must be executed in order to link the two lists together:</p>
 <pre>/usr/bin/couriermlm set \
    <i>/path/to/main/list/directory</i> \
    DIGEST=<i>/path/to/digest/list/directory</i>
</pre> <p>Setting the DIGEST option on the main list lets <b>couriermlm</b> know that a digest version is available. The DIGEST option must either use an absolute pathname, or a pathname that's relative to the main list directory (NOT the current directory).</p>
<p>When the DIGEST option is set, messages are simultaneously distributed to the mailing list's subscribers, saved in the archive subdirectory of the main list, then placed in the modqueue subdirectory of the digest list. Digest list do not employ moderation -- any moderation must take place on the main list -- so the modqueue subdirectory is recycled to compile individual messages for the digest.</p>
<p>Finally, something needs to be done in order to actually distribute the digest to the digest list's subscribers. This is done by running the following command:</p>
 <pre>/usr/bin/couriermlm digest <i>/path/to/digest/directory</i> <i>N</i> <i>H</i>
</pre> <p>This command creates a digest, and sends it out. The <i>N</i> and <i>H</i> arguments are optional. The digest is created only if there's at least <i>N</i> messages that are waiting to be sent in the digest list, or if the oldest message is at least <i>H</i> hours old. Both options default to 0, so the default behavior is to send a digest with all unsent messages.</p>
<p>Note that when the digest is created, ALL unsent messages are packaged into the digest, even if some messages are more recent than the time interval specified by the <i>H</i> option. A <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8) job can be set up to run the <i>digest</i> command, or run it manually.</p>
<p><b>couriermlm</b> automatically provides the From:, To: headers on a message digest. Additional headers may be specified by the headeradd file in the digest list directory. The headerdel file has no effect. Note that the individual messages in the digest are copies of the messages from the main mailing list, and thus have the headeradd and headerdel headers processed from the main mailing list directory.</p> <h2>BUGS</h2>
<p><b>couriermlm</b> will not work if the Courier mail server's support for <b></b><b>dot-courier</b>(5)[1] extensions is disabled.</p> <h2>SEE ALSO</h2>
<p><b></b><b>courier</b>(8)[7], <b></b><b>dot-courier</b>(5)[1], <b></b><b>webmlmd</b>(1)[3].</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>dot-courier</b>(5)</dd>
</dl>
<p>https://www.courier-mta.org/dot-courier.html</p>
<dl> 
<dt> 2.</dt> 
<dd>Setting up a mailing list digest</dd>
</dl>
<p>https://www.courier-mta.org/#digest</p>
<dl> 
<dt> 3.</dt> 
<dd><b>webmlmd</b>(1)</dd>
</dl>
<p>https://www.courier-mta.org/webmlmd.html</p>
<dl> 
<dt> 4.</dt> 
<dd>Mailing list commands</dd>
</dl>
<p>https://www.courier-mta.org/#command</p>
<dl> 
<dt> 5.</dt> 
<dd><b>localmailfilter</b>(7)</dd>
</dl>
<p>https://www.courier-mta.org/localmailfilter.html</p>
<dl> 
<dt> 6.</dt> 
<dd>Write-Only Aliases</dd>
</dl>
<p>https://www.courier-mta.org/#wonly</p>
<dl> 
<dt> 7.</dt> 
<dd><b>courier</b>(8)</dd>
</dl>
<p>https://www.courier-mta.org/courier.html</p>
