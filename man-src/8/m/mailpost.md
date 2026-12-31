---
title: "mailpost(8)"
name: "mailpost"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mailpost/"
description: "mailpost – Feed an e-mail message into a newsgroup"
---

<p>mailpost – Feed an e-mail message into a newsgroup</p> <h2>SYNOPSIS</h2>
<pre><code>mailpost [-hn] [-a addr] [-b database] [-c wait-time] [-d distribution] [-f addr] [-m mailing-list] [-o output-command] [-p port] [-r addr] [-t tempdir] [-x header[:header...]] [-z header[:header...]] newsgroups</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mailpost</b> program reads a properly formatted e-mail message from stdin and feeds it to <b>inews</b> for posting to a news server. <i>newsgroups</i> is a whitespace-separated list of group names to which to post the article (at least one newsgroup must be specified).</p>
<p>Before feeding the article to <b>inews</b>, it checks that the article has not been seen before, and it changes some header fields (cleaning up some address header fields, removing a few ones like X-Complaints-To and X-Trace, and putting &quot;X-&quot; in front of unknown header fields). The Received and *-To header fields are also altered to prevent spamming the gateway (the name of the news server or the domain name set in <i>fromhost</i>, <i>pathhost</i> and <i>domain</i> in <i>inn.conf</i> are removed).</p>
<p>If the article has been seen before (<b>mailpost</b> records the message-ID of each article it handles), then the article will be dropped with a non-zero error status. Other errors will cause the article to be mailed to the newsmaster (selected at configure time and defaulting to &quot;usenet&quot;).</p>
<p>Normally, <b>mailpost</b> is run by sendmail(8) via an alias entry:</p>

<pre>    local-mail-wreck-bikes: &quot;|&lt;pathbin in inn.conf&gt;/mailpost
        -b /var/spool/mailpost -t /tmp -d local local.bicycles.racing&quot;
</pre>
<p>The <b>-b</b> and <b>-t</b> flags are useful to change the directories used by <b>mailpost</b> by default. As a matter of fact, though it is recommended to run <b>mailpost</b> as the news user, it is as often as not run as another user, notably the mail user. Therefore, you should make sure to create and set to be writable by the user that <b>mailpost</b> runs as the directories where to put the database and the temporary files. Also, <b>mailpost</b> must be executable by that user.</p>
<p>Instead of <i>/var/spool/mailpost</i>, the mail spool directory can be specified, or any other directory where the <b>mailpost</b> process has write access.</p>
<p>A common practice to gateway a newsgroup to a mailing-list is to create a moderated newsgroup (running for instance the command &quot;ctlinnd newgroup local.bicycles.racing m&quot;) and set the moderation address for this newsgroup in the <i>moderators</i> file in <i>pathetc</i> to the mailing-list address. If you add an <b>-a</b> flag in the above example, then on the one hand, when a message is sent to the mailing-list, <b>mailpost</b> will be run, mark it as approved, and the message will directly reach the newsgroup. On the other hand, when a message is posted to the newsgroup, it normally does not have an Approved header field, so it will be sent (by <b>nnrpd</b>) to the mailing-list address configured in the <i>moderators</i> file, which means the message reaches the mailing-list and, like any other messages posted to the mailing-list, it will be processed by <b>mailpost</b>, approved, and finally reach the newsgroup.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> <i>addr</i></dt> 
<dd>If the <b>-a</b> flag is used, <i>addr</i> (which is usually the e-mail address of the poster) is added to the article as the body of an Approved header field. It is useful if one of the newsgroup to which the article should be posted is moderated. (Of course, this flag should be added only if you are supposed to auto-approve your posts.) <p>Be sure that the reader connection made by <b>inews</b> to post the article is allowed to post approved articles (see the &quot;A&quot; letter in the <i>access</i> parameter of access blocks in <i>readers.conf</i>).</p> </dd> 
<dt><b>-b</b> <i>database</i></dt> 
<dd>If the <b>-b</b> flag is used, then it defines the location of the persistent database used to store the message-IDs of articles sent on. This is to prevent articles looping around if a news-to-mail gateway sends them back here. This option may be required if the <b>mailpost</b> process does not have write access to the news database directory (notably when it is executed as the mail user). The default value is <i>pathdb</i> as set in <i>inn.conf</i>. <p>Make sure the specified location exists and is writable by the user <b>mailpost</b> runs as.</p> </dd> 
<dt><b>-c</b> <i>wait-time</i></dt> 
<dd>The <b>-c</b> flag indicates a length of time to sleep before posting. If duplicate messages are received in this interval (by any instance of <b>mailpost</b> using the same database), the article is only posted once, but with Newsgroups header field body modified to crosspost the article to all indicated groups. The units for <i>wait-time</i> are seconds; a reasonable value may be anywhere from tens to hundreds of seconds, or even higher, depending on how long mail can be delayed on its way to your system.</dd> 
<dt><b>-d</b> <i>distribution</i></dt> 
<dd>If the <b>-d</b> flag is used, the value given is added to the article as the body of the Distribution header field.</dd> 
<dt><b>-f</b> <i>addr</i></dt> 
<dd>The <b>-f</b> flag is a synonym for the <b>-r</b> flag.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage information and exit.</dd> 
<dt><b>-m</b> <i>mailing-list</i></dt> 
<dd>If the <b>-m</b> flag is used, the value given is added to the article in a List-ID header field, if such a header field doesn't already exist.</dd> 
<dt><b>-n</b></dt> 
<dd>If the <b>-n</b> flag is used, neither an article is posted nor a mail is sent in case an error occurs. Everything is written to the standard output.</dd> 
<dt><b>-o</b> <i>output-command</i></dt> 
<dd>Specifies the program to which the resulting article processed by <b>mailpost</b> should be sent. For debugging purpose, &quot;-o cat&quot; can be used. The default value is &quot;inews -S -h&quot;.</dd> 
<dt><b>-p</b> <i>port</i></dt> 
<dd>Specifies the port on which <b>nnrpd</b> is listening, used for article posting. If given, <b>-p</b> is passed along to <b>inews</b>.</dd> 
<dt><b>-r</b> <i>addr</i></dt> 
<dd>A heuristic is used to determine a reasonable value for the Path header field body. The <b>-r</b> flag indicates what to use if no other value can be determined.</dd> 
<dt><b>-t</b> <i>tempdir</i></dt> 
<dd>If the <b>-t</b> flag is used, then it defines the location of the directory to use to temporarily store error messages that are sent to the newsmaster. This option may be required if the default value refers to a path that does not exist or the <b>mailpost</b> process does not have write access to (notably when it is executed as the mail user). Two paths are tried by default: <i>pathtmp</i> as set in <i>inn.conf</i>, and then <i>/var/tmp</i> if <i>pathtmp</i> is not writable. <p>Make sure the specified location exists and is writable by the user <b>mailpost</b> runs as.</p> </dd> 
<dt><b>-x</b> <i>header</i>[<b>:</b><i>header</i>...]</dt> 
<dd>A colon-separated list of additional header fields which should be treated as known header fields; these header fields will be passed through to <b>inews</b> without having &quot;X-&quot; prepended. <p>By default, known header fields are:</p>  <pre>    Archive
    Archived-At
    Comments
    Content-*
    Date
    Distribution
    From
    Injection-Date
    Keywords
    List-ID
    Message-ID
    MIME-*
    Organization
    References
    Return-Path
    Sender
    Subject
    Summary
    </pre> </dd> 
<dt><b>-z</b> <i>header</i>[<b>:</b><i>header</i>...]</dt> 
<dd>A colon-separated list of additional header fields which should be removed. <p>By default, removed header fields are:</p>  <pre>    X-Complaints-To
    X-Trace
    </pre> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>pathbin</i>/mailpost</dt> 
<dd>The Perl script itself used to feed an e-mail message to a newsgroup.</dd> 
<dt><i>pathdb</i>/mailpost-msgid.dir and <i>pathdb</i>/mailpost-msgid.pag</dt> 
<dd>The default database files which record previously seen message-IDs.</dd>
</dl> <h2>HISTORY</h2>
<p>Written by Paul Vixie long ago and then hacked up by James Brister for INN integration. Documentation improved by Julien Élie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-inews/">inews</a>(1), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), libinn_uwildmat(3), <a href="/docs/linux/man/5-moderators/">moderators</a>(5), <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8), <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5).</p>
