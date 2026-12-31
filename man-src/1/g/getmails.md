---

title: "getmails(1)"
name: "getmails"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getmails/"
description: "getmails – wrapper for getmail to access multiple mailboxes"
---

<p>getmails – wrapper for getmail to access multiple mailboxes</p> <h2>SYNOPSIS</h2>
<pre><code>getmails [-p] [OPTION] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>getmails</b> is a wrapper script for <b>getmail</b> to retrieve messages with multiple independent configuration files <i>$XDG_CONFIG_HOME/getmail/*</i> or for backward compatibility <i>~/.getmail/config/*</i> instead of a single <i>~/.getmailrc</i> file.</p>
<p>The configuration file name can be any arbitrary names. It's a good idea to use the corresponding email address as its name since it is the most intuitive choice. For example <i>$XDG_CONFIG_HOME/getmail/foo@example.org .</i></p>
<p>To disable operation for an email account temporary, rename its configuration file to the hidden file such as <i>$XDG_CONFIG_HOME/getmail/.foo@example.org .</i> Then, it is ignored as configuration file.</p>
<p>For the robust operation, the editor generated files such as <i>$XDG_CONFIG_HOME/getmail/foo~</i> , <i>$XDG_CONFIG_HOME/getmail/#foo#</i> , <i>$XDG_CONFIG_HOME/getmail/foo.swp</i> , and <i>$XDG_CONFIG_HOME/getmail/foo.bak</i> are also ignored as configuration file.</p>
<p>When there are multiple email configuration files, <b>getmails</b> retrieves mails sequentially. But adding an optional option <b>-p</b> before other options makes <b>getmails</b> invoke <b>getmail</b> with each configuration file in parallel to retrieve mails.</p>
<p>The option provided as <i>OPTION</i> is passed to <b>getmail</b> as is. The use of the <b>-r</b> option is not a good idea.</p>
<p>The existence of <i>$XDG_CONFIG_HOME/getmail/stop</i> can prevent this wrapper script to execute <b>getmail</b>.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;https://github.com/getmail6/getmail6/issues&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2017 Osamu Aoki <br/> Copyright 2026 Roland Puntaier <br/> This is free software; see the file COPYING for copying conditions. <br/> There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
