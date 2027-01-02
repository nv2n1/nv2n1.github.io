---
title: "gotd.conf(5)"
name: "gotd-conf"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gotd-conf/"
description: "gotd.conf – gotd configuration file"
---

<p><code>gotd.conf</code> – gotd configuration file</p> <h2>DESCRIPTION</h2>
<p><code>gotd.conf</code> is the run-time configuration file for gotd(8).</p>
<p>The file format is line-based, with one configuration directive per line. Comments can be put anywhere in the file using a hash mark (‘#’), and extend to the end of the current line. Arguments names not beginning with a letter, digit or underscore, as well as reserved words (such as <code>listen</code>, <code>repository</code> or <code>user</code>), must be quoted. Arguments containing whitespace should be surrounded by double quotes (&quot;).</p>
<p>Macros can be defined that are later expanded in context. Macro names must start with a letter, digit, or underscore, and may contain any of those characters, but may not be reserved words. Macros are not expanded inside quotes. For example:</p> <pre>path = &quot;/var/run/gotd.sock&quot;
listen on $path</pre> <h2>GLOBAL CONFIGURATION</h2>
<p>The available global configuration directives are as follows:</p>
<dl> 
<dt><code>connection</code> <var>option</var></dt> 
<dd>Set the specified options and limits for connections to the gotd(8) unix socket. <p>The <code>connection</code> directive may be specified multiple times, and multiple <var>option</var> arguments may be specified within curly braces:</p> <p><code>connection</code> {<var>...</var>}</p> <p>Each option should only be specified once. If a given option is listed multiple times, the last line which sets this option wins.</p> <p>Valid connection options are:</p> <dl> 
<dt><code>request timeout</code> <var>seconds</var></dt> 
<dd>Specify the inactivity timeout for operations between client and server. If this timeout is exceeded while a Git protocol request is being processed, the request will be aborted and the connection will be terminated. <p>The timeout value may also have a suffix indicating its unit of measure. Supported suffixes are:</p>  <dl> 
<dt><var>s</var> or <var>S</var></dt> 
<dd>seconds</dd> 
<dt><var>m</var> or <var>M</var></dt> 
<dd>minutes</dd> 
<dt><var>h</var> or <var>H</var></dt> 
<dd>hours</dd> </dl> <p>The default timeout is 1h (3600 seconds, one hour). This should only be changed if legitimate requests are exceeding the default timeout for some reason, such as the server spending an extraordinary amount of time generating a pack file.</p> </dd> 
<dt><code>limit</code> <code>user</code> <var>identity</var> <var>number</var></dt> 
<dd>Limit the maximum amount of concurrent connections by the user with the username <var>identity</var> to <var>number</var>. Numeric user IDs are also accepted. <p>The default per-user limit is 4. This should only be changed if concurrent connections from a given user are expected to exceed the default limit, for example if an anonymous user is granted read access and many concurrent connections will share this anonymous user identity.</p> </dd> </dl> </dd> 
<dt><code>listen on</code> <var>path</var></dt> 
<dd>Set the path to the unix socket which gotd(8) should listen on. If not specified, the path /var/run/gotd.sock will be used.</dd> 
<dt><code>user</code> <var>user</var></dt> 
<dd>Set the <var>user</var> which will run gotd(8). Initially, gotd(8) requires root privileges in order to create its unix socket. Afterwards, gotd(8) drops privileges to the specified <var>user</var>. If not specified, the user _gotd will be used. Numeric user IDs are also accepted.</dd>
</dl> <h2>REPOSITORY CONFIGURATION</h2>
<p>At least one repository context must exist for gotd(8) to function. For each repository, access rules must be configured using the <code>permit</code> and <code>deny</code> configuration directives. Multiple access rules can be specified, and the last matching rule determines the action taken. If no rule matches, access to the repository is denied.</p>
<p>A repository context is declared with a unique <var>name</var>, followed by repository-specific configuration directives inside curly braces:</p>
<p><code>repository</code> <var>name</var> {...}</p>
<p>got(1) and <a href="/docs/linux/man/1-git/">git</a>(1) clients can connect to a repository by including the repository's unique <var>name</var> in the request URL. Clients appending the string “.git” to the <var>name</var> will also be accepted.</p>
<p>If desired, the <var>name</var> may contain path-separators, “/”, to expose repositories as part of a virtual client-visible directory hierarchy.</p>
<p>The available repository configuration directives are as follows:</p>
<dl> 
<dt><code>deny</code> <var>identity</var></dt> 
<dd>Deny repository access to users with the username <var>identity</var>. Group names may be matched by prepending a colon (‘:’) to <var>identity</var>. Numeric IDs are also accepted.</dd> 
<dt><code>path</code> <var>path</var></dt> 
<dd>Set the path to the Git repository. Must be specified.</dd> 
<dt><code>permit</code> <var>mode</var> <var>identity</var></dt> 
<dd>Permit repository access to users with the username <var>identity</var>. The <var>mode</var> argument must be set to either <code>ro</code> for read-only access, or <code>rw</code> for read-write access. Group names may be matched by prepending a colon (‘:’) to <var>identity</var>. Numeric IDs are also accepted.</dd> 
<dt><code>protect</code> {<var>...</var>}</dt> 
<dd>The <code>protect</code> directive may be used to protect branches and tags in a repository from being overwritten by potentially destructive client-side commands, such as when <code>got send -f</code> and <code>git push -f</code> are used to change the history of a branch. <p>To build a set of protected branches and tags, multiple <code>protect</code> directives may be specified per repository and multiple <code>protect</code> directive parameters may be specified within curly braces.</p> <p>The available <code>protect</code> parameters are as follows:</p> <dl> 
<dt><code>branch</code> <var>name</var></dt> 
<dd>Protect the named branch. The branch may be created if it does not exist yet. Attempts to delete the branch or change its history will be denied. <p>If the <var>name</var> does not already begin with “refs/heads/” it will be looked up in the “refs/heads/” reference namespace.</p> </dd> 
<dt><code>branch</code> <code>namespace</code> <var>namespace</var></dt> 
<dd>Protect the given reference namespace, assuming that references in this namespace represent branches. New branches may be created in the namespace. Attempts to change the history of branches or delete them will be denied. <p>The <var>namespace</var> argument must be absolute, starting with “refs/”.</p> </dd> 
<dt><code>tag</code> <code>namespace</code> <var>namespace</var></dt> 
<dd>Protect the given reference namespace, assuming that references in this namespace represent tags. New tags may be created in the namespace. Attempts to change or delete existing tags will be denied. <p>The <var>namespace</var> argument must be absolute, starting with “refs/”.</p> </dd> </dl> <p>The special reference namespaces “refs/got/” and “refs/remotes/” do not need to be listed in <code>gotd.conf</code>. These namespaces are always protected and even attempts to create new references in these namespaces will always be denied.</p> </dd> 
<dt><code>notify</code> {<var>...</var>}</dt> 
<dd>The <code>notify</code> directive enables notifications about new commits or tags added to the repository. <p>Notifications via email require an SMTP daemon which accepts mail for forwarding without requiring client authentication or encryption. On OpenBSD the <a href="/docs/linux/man/8-smtpd/">smtpd</a>(8) daemon can be used for this purpose. The default content of email notifications looks similar to the output of the <code>got log -d</code> command.</p> <p>Notifications via HTTP require a HTTP or HTTPS server which is accepting POST requests with or without HTTP Basic authentication. Depending on the use case a custom server-side CGI script may be required for the processing of notifications. HTTP notifications can achieve functionality similar to Git's server-side post-receive hook script with gotd(8) by triggering arbitrary post-commit actions via the HTTP server.</p> <p>The <code>notify</code> directive expects parameters which must be enclosed in curly braces. The available parameters are as follows:</p> <dl> 
<dt><code>branch</code> <var>name</var></dt> 
<dd>Send notifications about commits to the named branch. The <var>name</var> will be looked up in the “refs/heads/” reference namespace. This directive may be specified multiple times to build a list of branches to send notifications for. If neither a <code>branch</code> nor a <code>reference namespace</code> are specified then changes to any reference will trigger notifications.</dd> 
<dt><code>reference</code> <code>namespace</code> <var>namespace</var></dt> 
<dd>Send notifications about commits or tags within a reference namespace. This directive may be specified multiple times to build a list of namespaces to send notifications for. If neither a <code>branch</code> nor a <code>reference namespace</code> are specified then changes to any reference will trigger notifications.</dd> 
<dt><code>email</code> [<code>from</code> <var>sender</var>] <code>to</code> <var>recipient</var> [<code>reply to</code> <var>responder</var>] [<code>relay</code> <var>hostname</var> [<code>port</code> <var>port</var>]]</dt> 
<dd>Send notifications via email to the specified <var>recipient</var>. This directive may be specified multiple times to build a list of recipients to send notifications to. <p>The <var>recipient</var> must be an email addresses that accepts mail. The <var>sender</var> will be used as the From address. If not specified, the sender defaults to an email address composed of the user account running gotd(8) and the local hostname.</p> <p>If a <var>responder</var> is specified via the <code>reply to</code> directive, the <var>responder</var> will be used as the Reply-to address. Setting the Reply-to header can be useful if replies should go to a mailing list instead of the <var>sender</var>, for example.</p> <p>By default, mail will be sent to the SMTP server listening on the loopback address 127.0.0.1 on port 25. The <code>relay</code> and <code>port</code> directives can be used to specify a different SMTP server address and port.</p> </dd> 
<dt><code>url</code> <var>URL</var> [<code>auth</code> <var>label</var> [<code>insecure</code>]] [<code>hmac</code> <var>label</var>]</dt> 
<dd>Send notifications via HTTP. This directive may be specified multiple times to build a list of HTTP servers to send notifications to. <p>The notification will be sent as a POST request to the given <var>URL</var>, which must be a valid HTTP URL and begin with either “http://” or “https://”. If HTTPS is used, sending of notifications will only succeed if no TLS errors occur.</p> <p>The optional <code>auth</code> directive enables HTTP Basic authentication. Authentication credentials must be specified in the separate gotd-secrets.conf(5) file, using the <var>label</var> as identifier. Unless the <code>insecure</code> option is specified the notification target <var>URL</var> must be a “https://” URL to avoid leaking of authentication credentials.</p> <p>If a <code>hmac</code> secret is provided, the request body will be signed using HMAC, allowing the receiver to verify the notification message's authenticity and integrity. The HMAC secret to use must be specified in the separate gotd-secrets.conf(5) file, using the <var>label</var> as identifier. The signature uses HMAC-SHA256 and will be sent in the HTTP header “X-Gotd-Signature”.</p> <p>The request body contains a JSON object with a “notifications” property containing an array of notification objects. The following notification object properties are always present:</p> <dl> 
<dt><code>repo</code></dt> 
<dd>The repository name as a string.</dd> 
<dt><code>authenticated_user</code></dt> 
<dd>The committer's user account as authenticated by gotd(8) as a string.</dd> 
<dt><code>type</code></dt> 
<dd>The notification object type as a string.</dd> </dl> <p>Each notification object carries additional type-specific properties. The types and their type-specific properties are:</p> <dl> 
<dt><code>commit</code></dt> 
<dd>The commit notification object has the following fields. Except where noted, all are optional. <dl> 
<dt><code>short</code></dt> 
<dd>Boolean, indicates whether the object has all the fields set. When several commits are batched in a single send operation, not all of the fields are available for each commit object.</dd> 
<dt><code>id</code></dt> 
<dd>The commit ID as string, may be abbreviated.</dd> 
<dt><code>committer</code></dt> 
<dd>An object with the committer information with the following fields:  <dl> 
<dt><code>full</code></dt> 
<dd>Committer's full name.</dd> 
<dt><code>name</code></dt> 
<dd>Committer's name.</dd> 
<dt><code>mail</code></dt> 
<dd>Committer's mail address.</dd> 
<dt><code>user</code></dt> 
<dd>Committer's username. This is the only field guaranteed to be set.</dd> </dl> </dd> 
<dt><code>author</code></dt> 
<dd>An object with the author information. Has the same fields as the ‘committer’ but may be unset.</dd> 
<dt><code>date</code></dt> 
<dd>Number, representing the number of seconds since the Epoch in UTC.</dd> 
<dt><code>short_message</code></dt> 
<dd>The first line of the commit message. This field is always set.</dd> 
<dt><code>message</code></dt> 
<dd>The complete commit message, may be unset.</dd> 
<dt><code>diffstat</code></dt> 
<dd>An object with the summarized changes, may be unset. Contains a ‘files’ field with an array of objects describing the changes per-file and a ‘total’ field with the cumulative changes. The changes per-file contains the following fields:  <dl> 
<dt><code>action</code></dt> 
<dd>A string describing the action, can be “added”, “deleted”, “modified”, “mode changed”, or “unknown”.</dd> 
<dt><code>file</code></dt> 
<dd>The file path.</dd> 
<dt><code>added</code></dt> 
<dd>The number of lines added.</dd> 
<dt><code>removed</code></dt> 
<dd>The number of lines removed.</dd> </dl> <p>The ‘total’ object contains two fields: ‘added’ and ‘removed’ which are the number of added and removed lines respectively.</p> </dd> </dl> </dd> 
<dt><code>branch-deleted</code></dt> 
<dd>The branch deleted notifications has the following fields, all guaranteed to be set: <dl> 
<dt><code>ref</code></dt> 
<dd>The removed branch reference.</dd> 
<dt><code>id</code></dt> 
<dd>The hash of the commit pointed by the deleted branch.</dd> </dl> </dd> 
<dt><code>tag</code></dt> 
<dd>The tag notification has the following fields, all guaranteed to be set: <dl> 
<dt>tag</dt> 
<dd>The tag reference.</dd> 
<dt>tagger</dt> 
<dd>The user information, with the same format of the ‘committer’ field for the ‘commit’ notification but with all the field guaranteed to be set.</dd> 
<dt><code>date</code></dt> 
<dd>Number, representing the number of seconds since the Epoch in UTC.</dd> 
<dt><code>object</code></dt> 
<dd>The object being tagged. It contains the fields ‘type’ with the object type and ‘id’ with the object id being tagged.</dd> 
<dt><code>message</code></dt> 
<dd>The tag message.</dd> </dl> </dd> </dl> </dd> </dl> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/gotd.conf</dt> 
<dd>Location of the <code>gotd.conf</code> configuration file.</dd>
</dl> <h2>EXAMPLES</h2> <pre># Run as the default user:
user _gotd

# Listen on the default socket:
listen on &quot;/var/run/gotd.sock&quot;

# This repository can be accessed via ssh://user@example.com/src
repository &quot;src&quot; {
	path &quot;/var/git/src.git&quot;
	permit rw flan_hacker
	permit rw :developers
	permit ro anonymous

	protect branch &quot;main&quot;
	protect tag namespace &quot;refs/tags/&quot;
}

# This repository can be accessed via
# ssh://user@example.com/openbsd/ports
repository &quot;openbsd/ports&quot; {
	path &quot;/var/git/ports.git&quot;
	permit rw :porters
	permit ro anonymous
	deny flan_hacker

	protect {
		branch &quot;main&quot;
		tag namespace &quot;refs/tags/&quot;
	}

	notify {
		branch &quot;main&quot;
		reference namespace &quot;refs/tags/&quot;
		email to openbsd-ports-changes@example.com
	}
}

# Use a larger request timeout value:
connection request timeout 2h

# Some users are granted a higher concurrent connection limit:
connection {
	limit user flan_hacker 16
	limit user anonymous 32
}</pre> <h2>SEE ALSO</h2>
<p>got(1), gotsh(1), gotd-secrets.conf(5), gotd(8)</p>
