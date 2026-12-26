---

title: "git-imap-send(1)"
name: "git-imap-send"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-imap-send/"
description: "git-imap-send – Send a collection of patches from stdin to an IMAP folder"
---

<p>git-imap-send – Send a collection of patches from stdin to an IMAP folder</p> <h2>SYNOPSIS</h2>
<pre><code>git imap-send [-v] [-q] [--[no-]curl] [(--folder|-f) &lt;folder&gt;]
git imap-send --list</code></pre><h2>DESCRIPTION</h2>
<p>This command uploads a mailbox generated with <b>git</b> <b>format-patch</b> into an IMAP drafts folder. This allows patches to be sent as other email is when using mail clients that cannot read mailbox files directly. The command also works with any general mailbox in which emails have the fields <b>From</b>, <b>Date</b>, and <b>Subject</b> in that order.</p>
<p>Typical usage is something like:</p>
 <pre>$ git format-patch --signoff --stdout --attach origin | git imap-send</pre>  <h2>OPTIONS</h2>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Be verbose.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Be quiet.</p>
<p><b>-f</b> <i>&lt;folder&gt;</i>, <b>--folder=</b><i>&lt;folder&gt;</i></p>
<p>Specify the folder in which the emails have to saved. For example: <b>--folder=</b>[<b>Gmail</b>]<b>/Drafts</b> or <b>-f</b> <b>INBOX/Drafts</b>.</p>
<p><b>--curl</b></p>
<p>Use libcurl to communicate with the IMAP server, unless tunneling into it. Ignored if Git was built without the USE_CURL_FOR_IMAP_SEND option set.</p>
<p><b>--no-curl</b></p>
<p>Talk to the IMAP server using git’s own IMAP routines instead of using libcurl. Ignored if Git was built with the NO_OPENSSL option set.</p>
<p><b>--list</b></p>
<p>Run the IMAP LIST command to output a list of all the folders present.</p> <h2>CONFIGURATION</h2>
<p>To use the tool, <b>imap.folder</b> and either <b>imap.tunnel</b> or <b>imap.host</b> must be set to appropriate values.</p>
<p>Everything above this line in this section isn’t included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content that follows is the same as what’s found there:</p>
<p><b>imap.folder</b></p>
<p>The folder to drop the mails into, which is typically the Drafts folder. For example: <b>INBOX.Drafts</b>, <b>INBOX/Drafts</b> or [<b>Gmail</b>]<b>/Drafts</b>. The IMAP folder to interact with MUST be specified; the value of this configuration variable is used as the fallback default value when the <b>--folder</b> option is not given.</p>
<p><b>imap.tunnel</b></p>
<p>Command used to set up a tunnel to the IMAP server through which commands will be piped instead of using a direct network connection to the server. Required when <b>imap.host</b> is not set.</p>
<p><b>imap.host</b></p>
<p>A URL identifying the server. Use an <b>imap://</b> prefix for non-secure connections and an <b>imaps://</b> prefix for secure connections. Ignored when <b>imap.tunnel</b> is set, but required otherwise.</p>
<p><b>imap.user</b></p>
<p>The username to use when logging in to the server.</p>
<p><b>imap.pass</b></p>
<p>The password to use when logging in to the server.</p>
<p><b>imap.port</b></p>
<p>An integer port number to connect to on the server. Defaults to 143 for <b>imap://</b> hosts and 993 for <b>imaps://</b> hosts. Ignored when <b>imap.tunnel</b> is set.</p>
<p><b>imap.sslverify</b></p>
<p>A boolean to enable/disable verification of the server certificate used by the SSL/TLS connection. Default is <b>true</b>. Ignored when <b>imap.tunnel</b> is set.</p>
<p><b>imap.preformattedHTML</b></p>
<p>A boolean to enable/disable the use of html encoding when sending a patch. An html encoded patch will be bracketed with <i>&lt;pre&gt;</i> and have a content type of text/html. Ironically, enabling this option causes Thunderbird to send the patch as a plain/text, format=fixed email. Default is <b>false</b>.</p>
<p><b>imap.authMethod</b></p>
<p>Specify the authentication method for authenticating with the IMAP server. If Git was built with the NO_CURL option, or if your curl version is older than 7.34.0, or if you’re running git-imap-send with the <b>--no-curl</b> option, the only supported methods are <b>PLAIN</b>, <b>CRAM-MD5</b>, <b>OAUTHBEARER</b> and <b>XOAUTH2</b>. If this is not set then <b>git</b> <b>imap-send</b> uses the basic IMAP plaintext <b>LOGIN</b> command.</p> <h2>GETTING A LIST OF AVAILABLE FOLDERS</h2>
<p>In order to send an email to a specific folder, you need to know the correct name of intended folder in your mailbox. The names like &quot;Junk&quot;, &quot;Trash&quot; etc. displayed by various email clients need not be the actual names of the folders stored in the mail server of your email provider.</p>
<p>In order to get the correct folder name to be used with <b>git</b> <b>imap-send</b>, you can run <b>git</b> <b>imap-send</b> <b>--list</b>. This will display a list of valid folder names. An example of such an output when run on a Gmail account is:</p>
 <pre>* LIST (\HasNoChildren) &quot;/&quot; &quot;INBOX&quot;
* LIST (\HasChildren \Noselect) &quot;/&quot; &quot;[Gmail]&quot;
* LIST (\All \HasNoChildren) &quot;/&quot; &quot;[Gmail]/All Mail&quot;
* LIST (\Drafts \HasNoChildren) &quot;/&quot; &quot;[Gmail]/Drafts&quot;
* LIST (\HasNoChildren \Important) &quot;/&quot; &quot;[Gmail]/Important&quot;
* LIST (\HasNoChildren \Sent) &quot;/&quot; &quot;[Gmail]/Sent Mail&quot;
* LIST (\HasNoChildren \Junk) &quot;/&quot; &quot;[Gmail]/Spam&quot;
* LIST (\Flagged \HasNoChildren) &quot;/&quot; &quot;[Gmail]/Starred&quot;
* LIST (\HasNoChildren \Trash) &quot;/&quot; &quot;[Gmail]/Trash&quot;</pre> <p>Here, you can observe that the correct name for the &quot;Junk&quot; folder is [<b>Gmail</b>]<b>/Spam</b> and for the &quot;Trash&quot; folder is [<b>Gmail</b>]<b>/Trash</b>. Similar logic can be used to determine other folders as well.</p> <h2>EXAMPLES</h2>
<p>Using tunnel mode:</p>
 <pre>[imap]
    folder = &quot;INBOX.Drafts&quot;
    tunnel = &quot;ssh -q -C user@example.com /usr/bin/imapd ./Maildir 2&gt; /dev/null&quot;</pre> <p>Using direct mode:</p>
 <pre>[imap]
    folder = &quot;INBOX.Drafts&quot;
    host = imap://imap.example.com
    user = bob
    pass = p4ssw0rd</pre> <p>Using direct mode with SSL:</p>
 <pre>[imap]
    folder = &quot;INBOX.Drafts&quot;
    host = imaps://imap.example.com
    user = bob
    pass = p4ssw0rd
    port = 123
    ; sslVerify = false</pre> 

<p><br/>
<b>Note</b></p><p>You may want to use <b>sslVerify=false</b> while troubleshooting, if you suspect that the reason you are having trouble connecting is because the certificate you use at the private server <b>example.com</b> you are trying to set up (or have set up) may not be verified correctly.</p>
 <p>Using Gmail’s IMAP interface:</p>
 <pre>[imap]
    folder = &quot;[Gmail]/Drafts&quot;
    host = imaps://imap.gmail.com
    user = user@gmail.com
    port = 993</pre> 
<p>Gmail does not allow using your regular password for <b>git</b> <b>imap-send</b>. If you have multi-factor authentication set up on your Gmail account, you can generate an app-specific password for use with <b>git</b> <b>imap-send</b>. Visit <b>https://security.google.com/settings/security/apppasswords</b> to create it. Alternatively, use OAuth2.0 authentication as described below.</p>

<p><br/>
<b>Note</b></p><p>You might need to instead use: <b>folder</b> <b>=</b> &quot;[<b>Google</b> <b>Mail</b>]<b>/Drafts</b>&quot; if you get an error that the &quot;Folder doesn’t exist&quot;. You can also run <b>git</b> <b>imap-send</b> <b>--list</b> to get a list of available folders.</p>
 
<p><br/>
<b>Note</b></p><p>If your Gmail account is set to another language than English, the name of the &quot;Drafts&quot; folder will be localized.</p>
 <p>If you want to use OAuth2.0 based authentication, you can specify <b>OAUTHBEARER</b> or <b>XOAUTH2</b> mechanism in your config. It is more secure than using app-specific passwords, and also does not enforce the need of having multi-factor authentication. You will have to use an OAuth2.0 access token in place of your password when using this authentication.</p>
 <pre>[imap]
    folder = &quot;[Gmail]/Drafts&quot;
    host = imaps://imap.gmail.com
    user = user@gmail.com
    port = 993
    authmethod = OAUTHBEARER</pre> 
<p>Using Outlook’s IMAP interface:</p>
<p>Unlike Gmail, Outlook only supports OAuth2.0 based authentication. Also, it supports only <b>XOAUTH2</b> as the mechanism.</p>
 <pre>[imap]
    folder = &quot;Drafts&quot;
    host = imaps://outlook.office365.com
    user = user@outlook.com
    port = 993
    authmethod = XOAUTH2</pre> 
<p>Once the commits are ready to be sent, run the following command:</p>
 <pre>$ git format-patch --cover-letter -M --stdout origin/master | git imap-send</pre> <p>Just make sure to disable line wrapping in the email client (Gmail’s web interface will wrap lines no matter what, so you need to use a real IMAP client).</p>
<p>In case you are using OAuth2.0 authentication, it is easier to use credential helpers to generate tokens. Credential helpers suggested in <b><a href="/docs/linux/man/1-git-send-email/">git-send-email</a></b>(1) can be used for <b>git</b> <b>imap-send</b> as well.</p> <h2>CAUTION</h2>
<p>It is still your responsibility to make sure that the email message sent by your email program meets the standards of your project. Many projects do not like patches to be attached. Some mail agents will transform patches (e.g. wrap lines, send them as format=flowed) in ways that make them fail. You will get angry flames ridiculing you if you don’t check this.</p>
<p>Thunderbird in particular is known to be problematic. Thunderbird users may wish to visit this web page for more information: <b>https://kb.mozillazine.org/Plain_text_e-mail_-_Thunderbird#Completely_plain_email</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1), <b><a href="/docs/linux/man/1-git-send-email/">git-send-email</a></b>(1), <a href="/docs/linux/man/5-mbox/">mbox</a>(5)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
