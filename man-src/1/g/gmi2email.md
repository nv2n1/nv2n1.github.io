---
title: "gmi2email(1)"
name: "gmi2email"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmi2email/"
description: "gmi2email – subscribe to gemlogs and read individual Gemini pages by e-mail"
---

<p>gmi2email – subscribe to gemlogs and read individual Gemini pages by e-mail</p> <h2>SYNOPSIS</h2>
<pre><code>gmi2email [OPTIONS] [URI or FILE] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>gmi2email</b> fetches pages served using the Gemini protocol, converts them to e-mail messages, and then sends those messages. It is mainly useful for subscribing to Gemini logs (&quot;gemlogs&quot;) by e-mail, like <b>rss2email</b>(1). <b>gmi2email</b> fetches, converts and sends all URIs and files containing text/gemini content specified on the command line.</p> <h3>TYPICAL USAGE</h3>
<p>1. Ensure you have a working MTA: <b>gmi2email</b> will use the <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) command to send mail.</p>
<p>2. Create <b>~/.config/mailscripts/gmi2email.config</b> with content like this:</p>

<pre>    from = rss@example.com
    to = your_email@example.com
    inline_images = 1
</pre>
<p>3. Create <b>~/.config/mailscripts/gmi2email.subscriptions</b> with some feed URIs, e.g.</p>

<pre>    gemini://example.com/my_cool_gemlog/
    gemini://example.com/other_cool_gemlog/feed.xml
</pre>
<p>4. Just once, execute</p>

<pre>    % gmi2email --subscriptions --no-send
</pre>
<p>5. Periodically, execute</p>

<pre>    % gmi2email --subscriptions
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--subscriptions</b>[=<i>FILE</i>]</dt> 
<dd>In addition to mailing any URIs/files specified on the command line, check subscribed gemlogs for new posts and send those too. Useful in a crontab. <p>We support the subscription mechanism described at &lt;gemini://gemini.circumlunar.space/docs/companion/subscription.gmi&gt; as well as Atom feeds.</p> <p><b>gmi2email</b> looks for a file with a list of gemini:// URIs to check for new posts, one per line, in <i>FILE</i>, or if that is not set, in <b>$XDG_CONFIG_HOME</b><b>/mailscripts/gmi2email.subscriptions</b>, or if XDG_CONFIG_HOME is not set, it falls back to trying to read <b>~/.config/mailscripts/gmi2email.subscriptions</b>. Lines beginning with '#' are treated as comments and ignored.</p> </dd> 
<dt><b>--inline-images</b></dt> 
<dd>Download and inline any images included in the post.</dd> 
<dt><b>--no-send</b></dt> 
<dd>Don't actually send any mail. Intended when you just added some new subscriptions and want to avoid receiving all the old posts you've already read.</dd> 
<dt><b>--from=</b><i>ADDRESS</i></dt> 
<dd>Set the From: address, overriding the configuration file.</dd> 
<dt><b>--to=</b><i>ADDRESS</i></dt> 
<dd>Set the To: address, overriding the configuration file.</dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>gmi2email</b> tries to read configuration from the file <b>$XDG_CONFIG_HOME</b><b>/mailscripts/gmi2email.config</b>, or if XDG_CONFIG_HOME is not set, it falls back to trying to read <b>~/.config/mailscripts/gmi2email.config</b>.</p>
<p>The format is <i>key = value</i>, one per line. The following configuration keys are supported:</p>
<dl> 
<dt><b>from</b></dt> 
<dd>Set the From: address.</dd> 
<dt><b>to</b></dt> 
<dd>Set the To: address.</dd> 
<dt>inline_images</dt> 
<dd>Set to 1 to implicitly pass <b>--inline-images</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;https://gemini.circumlunar.space/&gt;</p> <h2>AUTHOR</h2>
<p><b>gmi2email</b> was written by Sean Whitton &lt;spwhitton@spwhitton.name&gt;.</p>
