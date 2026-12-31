---

title: "rmm(1)"
name: "rmm"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rmm/"
description: "rmm – remove nmh messages"
---

<p>rmm – remove nmh messages</p> <h2>SYNOPSIS</h2>
<pre><code>rmm [-help] [-version] [+folder] [msgs] [-unlink | -nounlink] [-rmmproc program] [-normmproc]</code></pre><h2>DESCRIPTION</h2>
<p>By default, <b>rmm</b> will remove the specified messages by renaming each of the message files with a site-dependent prefix (usually a comma). Such files will then need to be removed in some manner after a period of time. Many sites arrange for <b>cron</b> to remove these files once a day, so check with your system administrator.</p>
<p>Alternately, if you wish for <b>rmm</b> to really remove the files representing these messages, you can use the <b>-unlink</b> switch. But messages removed by this method cannot be later recovered.</p>
<p>If you prefer a more sophisticated method of `removing' messages, you can define the <i>rmmproc</i> profile component. For example, you can add a profile component such as</p>

<p>rmmproc: /home/foouser/bin/rmm_msgs</p>
<p>Then instead of simply renaming the message file, <b>rmm</b> will call the named program or script to handle the files that represent the messages to be deleted. The <b>-rmmproc</b> switch may be used to override this profile component. The <b>-normmproc</b> switch disables the use of any <i>rmmproc</i> profile component and negates all prior <b>-rmmproc</b> switches.</p>
<p>An example of a <i>rmmproc</i> script that saves a message based in its Message-ID is provided in /usr/share/doc/nmh/examples/rmmproc.messageid. To enable it, simply add an <i>rmmproc</i> component that names it, to your profile.</p>
<p>Some users of <b>csh</b> prefer the following:</p>

<p>alias rmm 'refile +d'</p>
<p>where folder `+d' is a folder for deleted messages, and</p>

<p>alias mexp 'rm `mhpath +d all`'</p>
<p>is used to “expunge” deleted messages.</p>
<p>The current message is not changed by <b>rmm</b>, so a <b>next</b> will advance to the next message in the folder as expected.</p> <h2>FILES</h2>
<pre>^$HOME/.mh_profile~^The user profile</pre> <h2>PROFILE COMPONENTS</h2>
<pre>^Path:~^To determine the user's nmh directory
^Current-Folder:~^To find the default current folder
^rmmproc:~^Program to delete the message</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-rmf/">rmf</a></i>(1)</p> <h2>DEFAULTS</h2>
<pre>`<b>+folder</b>' defaults to the current folder
`<b>msgs</b>' defaults to cur
`<b>-nounlink</b>'</pre> <h2>CONTEXT</h2>
<p>If a folder is given, it will become the current folder.</p> <h2>BUGS</h2>
<p>Since <b>rmm</b> and <b>refile</b> use your <i>rmmproc</i> to delete the message, the <i>rmmproc</i> must <i>not</i> call <b>rmm</b> or <b>refile</b> without specifying <b>-normmproc</b>, or you will create an infinite loop.</p>
