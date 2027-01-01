---

title: "kgb-bot(1)"
name: "kgb-bot"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kgb-bot/"
description: "kgb-bot – an IRC bot helping collaborative work"
---

<p>kgb-bot – an IRC bot helping collaborative work</p> <h2>SYNOPSIS</h2>
<pre><code>kgb-bot [--config file] [--foreground] [--simulate file]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>--config <i>file</i></dt> 
<dd>Specify configuration file to load. Default is <i>/etc/kgb-bot/kgb.conf</i>.</dd> 
<dt>--config-dir <i>directory</i></dt> 
<dd>Specify directory with configuration files to load. All files like <i>*.conf</i> are loaded, in alphabetical order. Default is <i>/etc/kgb-bot/kgb.conf.d</i>.</dd> 
<dt>--foreground</dt> 
<dd>Do not detach from console, print log messages to STDERR and do not become a daemon, useful for debugging.</dd> 
<dt>--simulate <i>file</i></dt> 
<dd>Do not connect to IRC. Instead, output each notification line to the given <i>file</i>, like:  <pre>    #chan repo user branch revision module changed-paths
    #chan repo commit message line 1
    #chan repo commit message line 2
    </pre> <p>There are no colour codes in the output, unless <b>--simulate-color</b> is also given.</p> </dd> 
<dt>--simulate-color</dt> 
<dd>Include color codes in the file used by <b>--simulate</b>.</dd> 
<dt>--debug</dt> 
<dd>Log additional debugging information</dd>
</dl> <h3>webhook_request <i>request</i> <i>response</i> <i>dirmatch</i></h3>
<p>Handler for webhook HTTP request.</p>
<p>This handler only processes the HTTP part, parsing URI parameters and POST contents.</p>
<p>The actual processing and IRC notification is done via an appropriate &quot;gitlab_webhook_*&quot; event, asynchronously.</p> <h3>gitlab_webhook_push</h3>
<p>Handle a gitlab webhook call for the &quot;push&quot; event (branch update).</p>
<p>Expects the body of the POST request (decoded, as a hash reference) in <i>ARG0</i> and all the request parameters in <i>ARG1</i>.</p>
<p>The request is expected to conform to the GitLab webhook documentation at &lt;https://salsa.debian.org/help/user/project/integrations/webhooks.md#push-events&gt;.</p>
<p>The request parameters should look like the result of the CGI's <b>param()</b> method.</p>
<p>Supported parameters (?param=value&amp;param=value2...)</p>
<dl> 
<dt>channel</dt> 
<dd>The name of the channel to post notifications to. Leading hash sign is optional and should be URL-encoded if present (%23).</dd> 
<dt>network</dt> 
<dd>The name of the IRC network, servicing the channel. Supported networks are configured by the bot's admin.</dd> 
<dt>private</dt> 
<dd>A boolean flag, indicating that the notifications shouldn't also be posted to the &quot;#commits&quot; channel on Freenode.</dd> 
<dt>use_color</dt> 
<dd>A boolean flag enabling colors. Defaults to true.</dd> 
<dt>rev_prefix</dt> 
<dd>Optional text to prepend to the commit ID.</dd> 
<dt>use_irc_notices</dt> 
<dd>If true, IRC notification uses &quot;notice&quot; messages, instead of &quot;privmsg&quot;. Defaults to 1. <p>&quot;notice&quot; messages are usually less intrusive.</p> </dd> 
<dt>squash_threshold <i>number</i></dt> 
<dd>For <i>push</i> events, limit the commit notifications to the given <i>number</i>. If a branch update contains more commits, the usual notifications are replaced by a single notification about the number of the pushed commits. <p><b>Default</b>: 20</p> </dd>
</dl>
