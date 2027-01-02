---
title: "sinntp(1)"
name: "sinntp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sinntp/"
description: "sinntp – tiny non-interactive NNTP client"
---

<p>sinntp – tiny non-interactive NNTP client</p> <h2>SYNOPSIS</h2>
<pre><code>sinntp command [options...] [args...]</code></pre><h2>DESCRIPTION</h2>
<p><b>sinntp</b> is a tiny NNTP client originally designed to work in non-interactive mode. Following operations are supported:</p>

<p>•sending articles to the server,</p>

<p>•fetching new articles to the mbox file,</p>

<p>•downloading individual messages in RFC822 format,</p>

<p>•listing available newsgroups.</p> <h2>COMMANDS</h2>
<p><b>sinntp</b> provides following commands:</p>

<p>•get,</p>

<p>•list,</p>

<p>•pull,</p>

<p>•push.</p>
<p>Above commands may also be invoked via convenience wrappers named in <b>nntp-</b><b></b><i>command</i> scheme (e.g. <b>nntp-get</b>). See wrappers' manual pages for command synopsis and description.</p> <h2>GLOBAL OPTIONS</h2>
<p><b>--version</b></p>
<p>Show program's version number and exit.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show short help message end exit.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Be more verbose (use multiple times to increase verbosity).</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Be less verbose (use multiple times to decrease verbosity).</p>
<p><b>-p</b>, <b>--plugin=</b><b></b><i>plugin</i></p>
<p>Load and use <i>plugin</i>.</p>
<p><b>-S</b>, <b>--server=</b><b></b><i>host</i>, <b>--server=</b><b></b><i>host</i><b>:</b><b></b><i>port</i></p>
<p>Connect to the specified <i>host</i> and <i>port</i>. If omitted <b>sinntp</b> will use address stored in /etc/nntp/server file or in <i>NNTPSERVER</i> variable (the latter takes precedence over the former).</p>
<p><b>-U</b>, <b>--username=</b><b></b><i>username</i></p>
<p>Use specified <i>username</i> for authentication.</p>
<p><b>-P</b>, <b>--password=</b><b></b><i>password</i></p>
<p>Use specified <i>password</i> for authentication.</p><p>Use with caution! The password may be visible to other users of the system.</p> <p><b>--no-netrc</b></p>
<p>Do not attempt to read authentication credentials (username, password) from the ~/.netrc file.</p>
<p><b>-t</b>, <b>--timeout=</b><b></b><i>timeout</i></p>
<p>Wait maximum <i>timeout</i> seconds during communication with the server.</p>
<p>Also, a particular command can support additional options.</p> <h2>PLUGINS</h2>
<p>Pulled and pushed messages can be altered by the plugin mechanism. Currently <b>sinntp</b> package includes following plugins:</p>

<p>•<b>mimify</b> - add default charset to the message when it is not present,</p>

<p>•<b>strip_headers</b> - strip specified headers from message.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>NNTPSERVER</p>
<p>Address of the default NNTP server. It can be overridden by <b>--server</b> option.</p>
<p>XDG_DATA_HOME</p>
<p>Location of sinntp data directory. See <b>XDG Base Directory Specification</b>[1] for details.</p> <h2>FILES</h2>
<p>/etc/news/server</p>
<p>A file with NNTP server address. Can be overridden by <i>NNTPSERVER</i> environment variable or <b>--server</b> option.</p>
<p><i>$XDG_DATA_HOME</i>/sinntp/</p>
<p>Location of sinntp data files.</p> <h2>SEE ALSO</h2>
<p><b>nntp-get</b>(1), <b>nntp-list</b>(1), <b>nntp-push</b>(1), <b>nntp-pull</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009, 2010, 2011, 2012 Piotr Lewandowski, Jakub Wilk</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>XDG Base Directory Specification</dd>
</dl>
<p>https://specifications.freedesktop.org/basedir-spec/latest/</p>
