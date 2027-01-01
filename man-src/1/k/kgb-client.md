---

title: "kgb-client(1)"
name: "kgb-client"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kgb-client/"
description: "kgb-client – relay commits to KGB servers"
---

<p>kgb-client – relay commits to KGB servers</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>kgb-client</b> --conf <i>/path/to/config</i> [<i>other-option</i> ...]</dt> 
 
<dt><b>kgb-client</b> --uri <i>http://some.server:port/service</i> --password <i>password</i> --repo-id <i>repository</i> --repository <i>svn|git|cvs</i> --timeout <i>timeout-in-seconds</i> --single-line-commits <i>off|forced|auto</i> --use-irc-notices --web-link <i>template</i> --short-url-service <i>service</i> --status-dir <i>directory</i> --[no]-use-color --message-template <i>template</i> --batch-messages --dry-run</dt> 
 
<dt><b>kgb-client</b> <i>option</i>... <i>/svn/repo</i> <i>revision</i></dt> 
 
<dt><b>kgb-client</b> <i>option</i>... <i>old-rev</i> <i>new-rev</i> <i>ref-name</i></dt> 
 
<dt><b>kgb-client</b> <i>option</i>... $CVSROOT &quot;%p&quot;</dt> 
 
<dt><b>kgb-client</b> <i>option</i>... --fake</dt> 
 
<dt><b>kgb-client</b> <i>option</i>... --relay-msg <i>message</i>...</dt> 
 
<dt><b>kgb-client</b> --help</dt> 
 
<dt><b>kgb-client</b> --man</dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>kgb-client</b> is the client counterpart of <b><a href="/docs/linux/man/1-kgb-bot/">kgb-bot</a></b>(1). It is intended to be used as a hook in your version control system, executed after the repository gets updated. It analyzes the commit(s) and then relays the information to the KGB server, which will show it on IRC.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt><b>--conf</b> <i>configuration file</i></dt> 
<dd>Specifies the path to kgb-client configuration file.</dd>
</dl>
<p>Configuration options (except <b>--conf</b>, <b>--fake</b> and <b>--relay-msg</b>) may be specified both in the configuration file and on the command line. Usually you want to have all the options in a configuration file, because having passwords on the command line is insecure. The configuration file also gives more control, for example it supports multiple servers and multiple ways of detection of branch and module names.</p>
<p>See <b><a href="/docs/linux/man/5-kgb-client-conf/">kgb-client.conf</a></b>(5) for available configuration options. Unless noted otherwise, all the options in the configuration file can also be used on command line, prefixing them with two dashes. E.g. &quot;repo-id&quot; becomes &quot;--repo-id&quot;.</p>
<p>Options given on the command line take precedence over configuration file.</p> <h2>FAKE COMMIT MODE</h2>
<p>If invoked with the <b>--fake</b> option, <b>kgb-client</b> will send a fake commit to the servers. This is useful for testing client-server communication independently from VCS setup.</p> <h2>MESSAGE RELAY MODE</h2>
<p>When the <b>--relay-msg</b> option is given, there is no repository to be inspected. Instead, the non-option command line arguments are passed verbatim to the bot to display on IRC. This can be used for real-time notification about other events like bug submissions etc.</p> <h2>SUPPORTED VERSION CONTROL SYSTEMS</h2> <h3>Subversion</h3>
<p>Installation requires calling <b>kgb-client</b> with two command line arguments, like this:</p>

<pre>    /path/to/kgb-client &quot;$REPOS&quot; &quot;$REV&quot;
</pre>
<dl> 
<dt><i>path to the subversion repository</i></dt> 
<dd>This is the physical path to the Subversion repository. Something like <i>/srv/svn/my-repo</i></dd> 
<dt><i>revision</i></dt> 
<dd>This is the revision number of the commit, that has triggered the hook.</dd>
</dl>
<p>Both these arguments are supplied to the standard Subversion post-commit hooks.</p> <h3>Git</h3>
<p><b>kgb-client</b> shall be installed as a <b>post-receive</b> hook. Something along the following shall do:</p>

<pre>    #!/bin/sh
    exec /path/to/kgb-client --conf /path/to.conf ...
</pre>
<p>By default, <b>kgb-client</b> will read the reflog information from standard input as any standard Git post-receive hook. See <b>--git-reflog</b> option if something else is wanted.</p>
<p>There are other ways to give kgb-client information about Git reflog, mostly useful when debugging on in unusual situations. See App::KGB::Client::Git.</p>
<p>The following settings can be configured via <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1):</p>
<dl> 
<dt>conf</dt> 
 
<dt>web-link</dt> 

</dl> <h3>CVS</h3>
<p><b>kgb-client</b> shall be installed in the <i>loginfo</i> file in the &quot;CVSROOT&quot; module of the CVS repository. It shall be given two arguments -- the repository root, and the directory in which the changes are being made.</p>
<p>For example:</p>

<pre>    ALL /path/to/kgb-client --conf /path/to.conf ... &quot;$CVSROOT&quot; &quot;%p&quot;
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/5-kgb-client-conf/">kgb-client.conf</a></b>(5)</dt> 
 
<dt>App::KGB::Client</dt> 
 
<dt>App::KGB::Client::Subversion</dt> 
 
<dt>App::KGB::Client::Git</dt> 
 
<dt>App::KGB::Client::CVS</dt> 

</dl>
