---
title: "kw-send-patch(1)"
name: "kw-send-patch"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-send-patch/"
description: "kw-send-patch – Send patches through mail -"
---

<p>kw-send-patch - Send patches through mail -</p> <h2>SYNOPSIS</h2>
<pre><code>kw send-patch (-s | --send) [--simulate] [--private] [--rfc] [--to='&lt;recipient&gt;,...'] [--cc='&lt;recipient&gt;,...'] [&lt;rev-range&gt;...] [-v&lt;version&gt;] [-- &lt;extra-args&gt;...]
kw send-patch (-t | --setup) [--local | --global] [-f | --force] (&lt;config&gt; &lt;value&gt;)...
kw send-patch (-i | --interactive) [--local | --global]
kw send-patch (-l | --list)
kw send-patch --verify [--local | --global]
kw send-patch --template[=&lt;template&gt;] [-n | --no-interactive] [--local | --global] [-f | --force] [(&lt;config&gt; &lt;value&gt;)...]
kw send-patch --verbose</code></pre><h2>DESCRIPTION</h2>
<p>It is common to deal with patch submissions to a mailing list, and <b>git send-email</b> is one of the most famous tools for handling that. The <b>send-patch</b> functionality aims to wrap this tool to simplify its usage and integrate it with other <b>kw</b> functionalities. If used inside of a linux kernel tree the send feature will auto populate the <i>to</i> and <i>cc</i> fields of each patch file with the appropriate maintainers and mailing lists fetched with the <i>get_maintainer.pl</i> script. It will also use the union of the recipients of each patch as the recipients of the cover-letter.</p>
<p><b>Note:</b></p> <p>You can block certain e-mail addresses from being automatically added to the recipients list of the patches using the <i>blocked_emails</i> option in the <b>send_patch.config</b> file.</p><p><b>Note:</b></p> <p>You can add To: and CC: recipients to be included by default using the <i>default_to_recipients</i> and <i>default_cc_recipients</i> configurations, respectively, in the <b>send_patch.config</b> file.</p><p><b>Note:</b></p> <p>Any option recognized by <b>git send-email</b> can be passed directly to it if placed after the double dash (<b>--</b>) argument.</p><h2>OPTIONS</h2> <dl> 
<dt><b>-s, --send:</b></dt> 
<dd>Send a patch by email using <b>git send-email</b> to the email addresses specified with <b>--to</b> and <b>--cc</b>. You can provide <i>&lt;extra-args&gt;</i> to be passed directly to <b>git send-email</b>, they should be placed after the double dash (<b>--</b>) argument. By default this function assumes these arguments to <b>git send-email</b>:</dd>
</dl> 
<pre>--annotate --cover-letter --no-chain-reply-to --thread
</pre>
<p><b>Note:</b></p> <p>You can change the default arguments used to send emails in the <b>send_patch.config</b> file.</p><dl> 
<dt><b>--to='&lt;recipient&gt;,...':</b></dt> 
<dd>Specify the recipients that will receive the patch via e-mail. The <i>&lt;recipient&gt;</i> list can be in any format accepted by <b>git send-email</b>, e.g.: <b>some@email.com</b> or <b>Xpto Lala &lt;lala.xpto@mail.com&gt;</b>.</dd> 
<dt><b>--cc='&lt;recipient&gt;,...':</b></dt> 
<dd>Specify the recipients that will receive a copy of the patch via e-mail.</dd> 
<dt><b>--simulate:</b></dt> 
<dd>Do everything without actually sending the e-mail. This is similar to <b>git send-email</b>'s <b>--dry-run</b> option.</dd> 
<dt><b>--private:</b></dt> 
<dd>Suppress auto generation of recipients.</dd> 
<dt><b>--rfc:</b></dt> 
<dd>Add a request for comment prefix to the e-mail's subject.</dd> 
<dt><b>&lt;rev-range&gt;...:</b></dt> 
<dd>Specify the <i>&lt;rev-range&gt;</i> to be sent. The last commit is taken as the default.</dd> 
<dt><b>-v&lt;version&gt;:</b></dt> 
<dd>Specify a number <i>&lt;version&gt;</i> for your patch.</dd> 
<dt><b>-t, --setup:</b></dt> 
<dd>Initialize and configure <b>mail</b> functionality. Each argument specifies a <i>&lt;config&gt;</i> to be set with the corresponding <i>&lt;value&gt;</i>, multiple <i>&lt;config&gt;</i> <i>&lt;value&gt;</i> pairs may be passed at once. Current accepted options are:</dd>
</dl> 
<pre>--name           &lt;name&gt;
--email          &lt;email&gt;
--smtpuser       &lt;email&gt;
--smtpserver     &lt;domain&gt;
--smtpserverport &lt;port&gt;
--smtpencryption &lt;encryption&gt;
--smtppass       &lt;password&gt;
</pre>
<dl> 
<dt><b>-i, --interactive:</b></dt> 
<dd>Interactively prompt the user for the values of the options. Recommended for inexperienced users.</dd> 
<dt><b>-n, --no-interactive:</b></dt> 
<dd>Inhibits interactive properties, particularly from the template option.</dd> 
<dt><b>--local:</b></dt> 
<dd>Forces the commands to be run at a local scope. If nothing is passed all changes will be applied locally, but the listing and verification will happen in all scopes.</dd> 
<dt><b>--global:</b></dt> 
<dd>Same as <b>--local</b> but in the global scope.</dd> 
<dt><b>-f, --force:</b></dt> 
<dd>Forces the configurations to be added, regardless of conflicts with the current values already set in the system. Implies <b>--no-interactive</b>.</dd> 
<dt><b>--verify:</b></dt> 
<dd>Verify that all the settings needed are set and valid.</dd> 
<dt><b>--template[=&lt;template&gt;]:</b></dt> 
<dd>This loads the default configuration values based on the given <i>&lt;template&gt;</i>. If no template is given the user will be shown the available templates to choose from.</dd> 
<dt><b>-l, --list:</b></dt> 
<dd>Lists the settings that mail uses.</dd> 
<dt><b>--verbose:</b></dt> 
<dd>Verbose mode is an option that causes the kw program to display debug messages to track its progress. This functionality is very useful during the debugging process, allowing you to identify possible errors more easily.</dd>
</dl><h2>EXAMPLES</h2>
<p>If you wish to use gmail you can run the following command to setup all the variables at once:</p> 
<pre>kw send-patch -t --name 'Xpto Lala' --email myemail@gmail.com --smtpencryption tls \
  --smtpserver smtp.gmail.com --smtpserverport 587 --smtpuser myemail@gmail.com
</pre>
<p>To simulate sending the last commit as a patch just write:</p> 
<pre>kw send-patch --send --simulate --to=some@email.com
</pre>
<p>Then when you are sure the command executed as expected, drop the <b>--simulate</b> argument to actually send the patch:</p> 
<pre>kw send-patch --send --to=some@email.com
</pre>
<p>To send a range of commits the following can be used:</p> 
<pre>kw send-patch  -s &lt;SHA1&gt;..&lt;SHA2&gt;
</pre>
<p>Extra arguments can be passed directly to <b>git send-email</b> like this:</p> 
<pre>kw send-patch  -s --to='some@email.com' -- --thread
</pre>
<p>If you are inside of a linux kernel tree, you can send the last three commits as a patchset to the maintainers of the subsystems and with copies to the appropriate mailing lists using:</p> 
<pre>kw send-patch  -s -3
</pre>
