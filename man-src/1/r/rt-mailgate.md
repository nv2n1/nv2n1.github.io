---
title: "rt-mailgate(1)"
name: "rt-mailgate"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rt-mailgate/"
description: "rt-mailgate – Mail gateway for Request Tracker"
---

<p>rt-mailgate – Mail gateway for Request Tracker</p> <h2>SYNOPSIS</h2>
<pre><code>    rt-mailgate --help : this text</code></pre><p>Usual invocation (from MTA):</p><pre><code>    rt-mailgate --action (correspond|comment|...) --queue queuename
                --url http://your.rt.server
                [ --debug ]
                [ --extension (queue|action|ticket) ]
                [ --timeout seconds ]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>&quot;--action&quot;</dt> 
<dd>Specifies what happens to email sent to this alias. The available basic actions are: &quot;correspond&quot;, &quot;comment&quot;. Additional actions, such as &quot;take&quot; or &quot;resolve&quot;, may be available depending on your local @MailPlugins configuration. <p>You can execute two or more actions on a single message using a &quot;-&quot; separated list. RT will execute the actions in the listed order. For example you can use &quot;take-comment&quot;, &quot;correspond-resolve&quot; or &quot;take-comment-resolve&quot; as actions.</p> <p>Note that &quot;take&quot; and &quot;resolve&quot; actions ignore message text if used alone. Include a &quot;comment&quot; or &quot;correspond&quot; action if you want RT to record the incoming message.</p> <p>The default action is &quot;correspond&quot;.</p> </dd> 
<dt>&quot;--queue&quot;</dt> 
<dd>This flag determines which queue this alias should create a ticket in if no ticket identifier is found.</dd> 
<dt>&quot;--url&quot;</dt> 
<dd>This flag tells the mail gateway where it can find your RT server. You should probably use the same URL that users use to log into RT. <p>If you have a self-signed SSL certificate, you may also need to pass &quot;--ca-file&quot; or &quot;--no-verify-ssl&quot;, below.</p> </dd> 
<dt>&quot;--ca-file&quot; <i>path</i></dt> 
<dd>Specifies the path to the public SSL certificate for the certificate authority that should be used to verify the website's SSL certificate. If your webserver uses a self-signed certificate, you should preferentially use this option over &quot;--no-verify-ssl&quot;, as it will ensure that the self-signed certificate that the mailgate is seeing the <i>right</i> self-signed certificate.</dd> 
<dt>&quot;--no-verify-ssl&quot;</dt> 
<dd>This flag tells the mail gateway to trust all SSL certificates, regardless of if their hostname matches the certificate, and regardless of CA. This is required if you have a self-signed certificate, or some other certificate which is not traceable back to an certificate your system ultimately trusts.</dd> 
<dt>&quot;--extension&quot; OPTIONAL</dt> 
<dd>Some MTAs will route mail sent to user-foo@host or user+foo@host to user@host and present &quot;foo&quot; in the environment variable $EXTENSION. By specifying the value &quot;queue&quot; for this parameter, the queue this message should be submitted to will be set to the value of $EXTENSION. By specifying &quot;ticket&quot;, $EXTENSION will be interpreted as the id of the ticket this message is related to. &quot;action&quot; will allow the user to specify either &quot;comment&quot; or &quot;correspond&quot; in the address extension.</dd> 
<dt>&quot;--debug&quot; OPTIONAL</dt> 
<dd>Print debugging output to standard error</dd> 
<dt>&quot;--timeout&quot; OPTIONAL</dt> 
<dd>Configure the timeout for posting the message to the web server. The default timeout is 3 minutes (180 seconds).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The RT mail gateway is the primary mechanism for communicating with RT via email. This program simply directs the email to the RT web server, which handles filing correspondence and sending out any required mail. It is designed to be run as part of the mail delivery process, either called directly by the MTA or &quot;procmail&quot;, or in a <i>.forward</i> or equivalent.</p> <h2>SETUP</h2>
<p>Much of the set up of the mail gateway depends on your MTA and mail routing configuration.</p>
<p>You need to route mail to &quot;rt-mailgate&quot; for the queues you're monitoring. For instance, if you're using <i>/etc/aliases</i> and you have a &quot;bugs&quot; queue, you will want something like this:</p>

<pre>    bugs:         &quot;|/usr/bin/rt-mailgate --queue bugs --action correspond
              --url http://rt.mycorp.com&quot;
    bugs-comment: &quot;|/usr/bin/rt-mailgate --queue bugs --action comment
              --url http://rt.mycorp.com&quot;
</pre>
<p>Note that you don't have to run your RT server on your mail server, as the mail gateway will happily relay to a different machine.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>EXTENSION</dt> 
<dd>Some MTAs will route mail sent to user-foo@host or user+foo@host to user@host and present &quot;foo&quot; in the environment variable &quot;EXTENSION&quot;. Mailgate adds value of this variable to message in the &quot;X-RT-Mail-Extension&quot; field of the message header. <p>See also &quot;--extension&quot; option. Note that value of the environment variable is always added to the message header when it's not empty even if &quot;--extension&quot; option is not provided.</p> </dd>
</dl>
