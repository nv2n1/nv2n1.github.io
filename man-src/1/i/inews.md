---

title: "inews(1)"
name: "inews"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inews/"
description: "inews – Post an article to a news server"
---

<p>inews – Post an article to a news server</p> <h2>SYNOPSIS</h2>
<pre><code>inews [-ADEhHILNOPRSvVWXY] [-acdefFimnorstwx value] [-p port] [file]</code></pre><h2>DESCRIPTION</h2>
<p><b>inews</b> reads a Usenet news article, perhaps with headers, from <i>file</i> or standard input if no file is given. It adds some header fields and performs some consistency checks. If the article does not meet those checks, the article is rejected. If it passes the checks, <b>inews</b> sends the article to the news server specified in the <i>server</i> parameter in <i>inn.conf</i> or overridden by the &quot;NNTPSERVER&quot; environment variable when running <b>inews</b>.</p>
<p><b>inews</b> submits articles via POST and is suitable for posting articles that have not already been injecting into Usenet. Submitting articles received from other sources should generally use <a href="/docs/linux/man/1-rnews/">rnews</a>(1) instead.</p>
<p>By default, if a file named <i>.signature</i> exists in the home directory of the posting user, it is appended to the post, preceded by a line that contains only &quot;-- &quot;. Signatures are not allowed to be more than four lines long.</p>
<p>Control messages other than cancel messages are only allowed if <b>inews</b> is being run by the news user or by a user in the news group and if the control message is recognized. If the article contains a Distribution header field with a distribution that matches one of the bad distribution patterns in <i>inn/options.h</i> (anything containing a period by default), the message will be rejected. The message will also be rejected if <i>checkincludedtext</i> is true in <i>inn.conf</i>, it contains more quoted text than original text, and it is over 40 lines long.</p>
<p>If not provided, the Path header field body will be &quot;not-for-mail&quot;. If <b>-x</b> is given, its value will be added to the beginning of the Path header field. You may for instance want to add a special &quot;path-identity&quot; value related to the host running <b>inews</b>, which will appear as &quot;path-identity!not-for-mail&quot; in the Path header field.</p>
<p>If posting fails, a copy of the failed post will be saved in a file named <i>dead.article</i> in the home directory of the user running <b>inews</b>. <b>inews</b> exits with a non-zero status if posting failed or with a zero status if posting was successful.</p> <h2>OPTIONS</h2>
<p>Most of the options to <b>inews</b> take a single value and set the corresponding header field body in the message that is posted. If the value is more than one word or contains any shell metacharacters, it must be quoted to protect it from the shell. Here are all the options that set header fields and the corresponding header field body:</p>

<pre>    -a  Approved
    -c  Control
    -d  Distribution
    -e  Expires
    -F  References
    -f  From
    -m  Message-ID
    -n  Newsgroups
    -o  Organization
    -r  Reply-To
    -t  Subject
    -w  Followup-To
    -x  Path (prefix)
</pre>
<p>The <b>-x</b> argument will be added to the beginning of the normal Path header field body; it will not replace it contrary to what other options do. This behaviour is historical, and was first implemented in the <b>inews</b> program shipped with B News (the original meaning of <b>-x</b> was to say not to forward the article to a specified site).</p>
<dl> 
<dt><b>-A</b>, <b>-V</b>, <b>-W</b></dt> 
<dd>Accepted for compatibility with C News. These options have no effect.</dd> 
<dt><b>-i</b>, <b>-I</b>, <b>-L</b>, <b>-s</b>, <b>-v</b>, <b>-X</b></dt> 
<dd>Accepted for compatibility with <b>tinews.pl</b>, shipped with the news reader tin. These options have no effect.</dd> 
<dt><b>-D</b>, <b>-N</b></dt> 
<dd>Perform the consistency checks and add header fields where appropriate, but then print the article to standard output rather than sending it to the server. <b>-N</b> is accepted as a synonym for compatibility with C News.</dd> 
<dt><b>-E</b></dt> 
<dd>If the article is empty (that is to say with no body), <b>inews</b> bails out with an error. When <b>-E</b> is used, <b>inews</b> will just silently discard the message and exit. <p>Note that control messages with no body are not rejected.</p> </dd> 
<dt><b>-h</b></dt> 
<dd>Normally, this flag should always be given. It indicates that the article consists of headers, a blank line, and then the message body. If it is omitted, the input is taken to be just the body of the message, and any desired header fields have to be specified with command-line options as described above.</dd> 
<dt><b>-H</b></dt> 
<dd>Print to standard output a help message.</dd> 
<dt><b>-O</b></dt> 
<dd>By default, an Organization header field will be added if none is present in the article. To prevent adding the default (from <i>organization</i> in <i>inn.conf</i>), use this flag.</dd> 
<dt><b>-p</b> <i>port</i></dt> 
<dd>Connect to the specified port on the server rather than to the default (port 119).</dd> 
<dt><b>-P</b></dt> 
<dd><b>inews</b> computes a sender address with the username of the user running <b>inews</b> and the hostname of the news server. It represents the actual poster of the article. <p>By default, a Sender header field will be added with that value if none is present in the article or if the From header field is not already set to that value. Moreover, if a Sender header field is already present, it will be replaced with that value.</p> <p>To prevent adding or overwriting the Sender header field, use this flag.</p> </dd> 
<dt><b>-R</b></dt> 
<dd>Reject all control messages.</dd> 
<dt><b>-S</b></dt> 
<dd>Do not attempt to append <i>~/.signature</i> to the message, even if it exists.</dd> 
<dt><b>-Y</b></dt> 
<dd>By default, <b>inews</b> authenticates to the remote news server only if asked to, or if the initial NNTP banner corresponds to a state in which postings are not allowed. Using this flag leads <b>inews</b> to always authenticate, even if not asked to.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following examples show how to post an article with headers and body, separated by a blank line, written in a file named <i>article</i>.</p>
<p>To post it to the news server set in the <i>server</i> parameter of <i>inn.conf</i> (which can be &quot;localhost&quot; if it is the local server), without adding a Sender header field:</p>

<pre>    inews -h -P &lt; article
</pre>
<p>To force &quot;news.uu.net&quot; as the server to send the article to:</p>

<pre>   NNTPSERVER=news.uu.net inews -h -P &lt; article
</pre>
<p>For testing purpose, to see the article that will be posted, without actually sending it but only writing it to the standard output:</p>

<pre>    inews -h -P -D &lt; article
</pre>
<p>If <i>article</i> only contains a message without headers, you may use:</p>

<pre>    inews -t 'Hello' -n misc.test -f 'Bob &lt;bob@uu.net&gt;' -P &lt; article
</pre> <h2>NOTES</h2>
<p>If the NNTP server requests authentication, <b>inews</b> will try to read <i>passwd.nntp</i> to get the username and password to use and will therefore need read access to that file. This is typically done by making that file group-readable and adding all users who should be able to use <b>inews</b> to post to that server to the appropriate group.</p>
<p><b>inews</b> used to do even more than it does now, and all of the remaining checks that are not dependent on the user running <b>inews</b> should probably be removed in favor of letting the news server handle them.</p>
<p>Since INN's <b>inews</b> uses <i>inn.conf</i> and some other corners of an INN installation, it's not very appropriate as a general standalone <b>inews</b> program for general use on a system that's not running a news server. Other, more suitable versions of <b>inews</b> are available as part of various Unix news clients or by themselves. We try to keep compatibility with the flags other implementations use (like C News, inews-xt, and the still actively maintained <b>tinews.pl</b> shipped with the news reader tin or downloadable from &lt;http://bzr.tin.org/tools/tinews.pl&gt; for a standalone use).</p> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Rewritten in POD by Russ Allbery &lt;eagle@eyrie.org&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/5-passwd-nntp/">passwd.nntp</a>(5), <a href="/docs/linux/man/1-rnews/">rnews</a>(1).</p>
