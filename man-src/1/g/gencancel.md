---
title: "gencancel(1)"
name: "gencancel"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gencancel/"
description: "gencancel – Generate cancel control messages"
---

<p>gencancel – Generate cancel control messages</p> <h2>SYNOPSIS</h2>
<pre><code>gencancel [-adkLm] [-b body] [-c charset] [-f from] [-n newsgroups] [-s subject] message-id</code></pre><h2>DESCRIPTION</h2>
<p><b>gencancel</b> provides the news administrator with a helpful tool to generate cancel control messages, writing them to standard output. The generated cancel article can then be injected by <b>inews</b> (see examples below).</p>
<p><b>gencancel</b> expects the Message-ID of the article to cancel; this <i>message-id</i> argument should properly be quoted for the shell and surrounded by angle brackets. <b>gencancel</b> will then try to read the original article in the news spool to determine the original newsgroups it was posted to, and re-use that information for the cancel control message. If you want to modify that, or if the information was not found, you'll have to set it with the <b>-n</b> flag.</p>
<p>If INN was built with Cancel-Lock support, <b>gencancel</b> will generate the right admin Cancel-Key header field to use in order to authenticate cancels. If, for whatever reason, you need cancelling an article posted from your news server with a Cancel-Lock header field, the corresponding admin Cancel-Key hashes are needed to authenticate the withdrawal request. That information is computed with the <i>canlockadmin</i> parameter set in <i>inn-secrets.conf</i>.</p>
<p>In case you only need the admin Cancel-Key hashes, you can use the <b>-k</b> flag. Only the body of the Cancel-Key header field will then be written to standard output. You can then re-use it for instance in a supersede request or from another script.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd><b>gencancel</b> outputs by default an Approved header field, using the same value as the From header field body. If <b>-a</b> is used, no Approved header field is output. <p>This header field is useful for cancelling articles originally posted to moderated newsgroups. If a cancel control article lists a moderated newsgroup in its Newsgroups header field, and no Approved header field is present, the cancel will be sent to the moderator first for approval. Cancel control messages are not required to contain an Approved header field outside of moderated newsgroups, but can, so you shouldn't generally use <b>-a</b> unless you really want your cancels to be approved by a moderator, or are sure the Newsgroups header field does not list any moderated newsgroups.</p> </dd> 
<dt><b>-b</b> <i>body</i></dt> 
<dd><b>gencancel</b> writes by default &quot;Admin cancel.&quot; in the body of cancel control messages. Using this argument permits writing a different value, which may be empty or multi-line.</dd> 
<dt><b>-c</b> <i>charset</i></dt> 
<dd>By default, &quot;ISO-8859-1&quot; is specified as the used charset in the Content-Type header field. In case you change the default body with <b>-b</b>, you may want to also change <i>charset</i> accordingly.</dd> 
<dt><b>-d</b></dt> 
<dd><b>gencancel</b> generates a Date header field in the local time of your news server. Using <b>-d</b> will make use of a UTC date.</dd> 
<dt><b>-f</b> <i>from</i></dt> 
<dd><b>gencancel</b> uses by default the value of <i>complaints</i> in <i>inn.conf</i> for the From header field. Using this argument permits setting the value you want. The same value will be used for the Approved header field (if generated, when <b>-a</b> is not given).</dd> 
<dt><b>-k</b></dt> 
<dd>Instead of outputting a whole cancel control message, <b>gencancel</b> will just output the body of the Cancel-Key header field with admin hashes. <p>This flag is only available if INN was built with Cancel-Lock support.</p> </dd> 
<dt><b>-L</b></dt> 
<dd><b>gencancel</b> outputs by default a Cancel-Key header field to authenticate the cancel control message. If <b>-L</b> is used, no Cancel-Key header field is output. <p>This flag is only available if INN was built with Cancel-Lock support.</p> </dd> 
<dt><b>-m</b></dt> 
<dd><b>gencancel</b> generates by default a random Message-ID and uses it as unique identifier of the cancel control message. If <b>-m</b> is used, no Message-ID header field is output.</dd> 
<dt><b>-n</b> <i>newsgroups</i></dt> 
<dd><b>gencancel</b> generates by default the same Newsgroups header field as the one present in the original article to cancel. This is done to best ensure that the cancel control message will be relayed to the same news servers as the original message. <p>In case your news server does not (or no longer) locally carry the original article, you will have to give an explicit newsgroup or list of comma-separated newsgroups with this flag, that will be used as the Newsgroups header field of the cancel.</p> </dd> 
<dt><b>-s</b> <i>subject</i></dt> 
<dd><b>gencancel</b> uses by default &quot;cmsg cancel &lt;message-id&gt;&quot; as the subject of cancel control messages. Using this argument permits setting a different value for the Subject header field. Make sure it is properly MIME-encoded.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To only retrieve the admin Cancel-Key hashes associated to the given Message-ID:</p>

<pre>    gencancel -k '&lt;mid@news&gt;'
</pre>
<p>If you're using non-ASCII characters in headers, make sure you properly MIME-encode them. For instance, use the &quot;Encode&quot; Perl module:</p>

<pre>    FROM=$(perl -e 'use Encode;
                    print encode(&quot;MIME-Q&quot;,
                                 decode(&quot;UTF-8&quot;, &quot;Julien ÉLIE&quot;));')
    gencancel -f &quot;$FROM &lt;admin@news.server.com&gt;&quot; '&lt;mid@news&gt;'
</pre>
<p>You'll then see in the output a properly MIME-encoded header field:</p>

<pre>    From: =?UTF-8?Q?Julien_=C3=89LIE?= &lt;admin@news.server.com&gt;
</pre>
<p>An example of call with a custom multi-line body:</p>

<pre>    gencancel -b &quot;$(echo -e &quot;Multi\nLine\nBody.&quot;)&quot; '&lt;mid@news&gt;'
</pre>
<p>(Use <b>-c</b> to change the default Content-Type charset for the body.)</p>
<p>You can then pipe the result into &quot;inews -h -P -D&quot; (meaning <b>inews</b> expects an article with headers, does not add a Sender header field, and writes the result to standard output instead of actually injecting it):</p>

<pre>    gencancel '&lt;mid@news&gt;' | inews -h -P -D
</pre>
<p>If it all looks good, then inject it into the news system (without giving &quot;-D&quot; to <b>inews</b>):</p>

<pre>    gencancel '&lt;mid@news&gt;' | inews -h -P
</pre>
<p>Note that <b>inews</b> sends the message to the server specified in the <i>server</i> parameter in <i>inn.conf</i>.</p> <h2>HISTORY</h2>
<p>Written by Julien Élie for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-inews/">inews</a>(1), inn-secrets.conf(5).</p>
