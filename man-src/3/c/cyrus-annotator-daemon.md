---
title: "Cyrus::Annotator::Daemon(3)"
name: "cyrus-annotator-daemon"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cyrus-annotator-daemon/"
description: "Cyrus::Annotator::Daemon – framework for writing annotator daemons for Cyrus"
---

<p>Cyrus::Annotator::Daemon – framework for writing annotator daemons for Cyrus</p> <h2>SYNOPSIS</h2>
<pre><code>  use warnings;
  use strict;
  package MyAnnotatorDaemon;
  use Cyrus::Annotator::Daemon;
  our @ISA = qw(Cyrus::Annotator::Daemon);
  sub annotate_message
  {
      my ($self, $message) = @_;
      $message-&gt;set_flag('\Flagged');
      $message-&gt;set_shared_annotation('/comment', 'Hello!!');
  }
  MyAnnotatorDaemon-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a framework for writing daemons which can be used to add annotations or flags to messages which are delivered into the Cyrus mail server.</p>
<p>To use Cyrus::Annotator::Daemon, write a Perl script which creates an object derived from it; see the Synopsis above. Run this script as root, and it will daemonize itself. Then add this line to the imapd.conf file</p>

<pre>  annotation_callout: /var/run/annotatord.socket
</pre>
<p>and restart Cyrus.</p> <h2>METHODS</h2>
<p>Cyrus::Annotator::Daemon has the following methods.</p>
<dl> 
<dt><i>run(...options...)</i></dt> 
<dd>This class method can be used to create an instance of Cyrus::Annotator::Daemon and to run it's main loop. Note that Cyrus::Annotator::Daemon derives from Net::Server, and any of that module's options can be used. <p>For example:</p>  <pre>  MyAnnotatorDaemon-&gt;run(personality =&gt; 'Fork');
    </pre> <p>Cyrus::Annotator::Daemon changes some of the Net::Server defaults, including:</p> </dd>
</dl> <ul> <li>Logging is to syslog using facility <i>local6</i>.</li> <li>The network socket is a <i>SOCK_STREAM</i> UNIX domain socket bound to <i>/var/run/annotatord.socket</i>.</li> <li>A PID file is written to <i>/var/run/annotatord.pid</i>.</li> <li>The daemon runs in the background, as user <i>cyrus</i> and group <i>mail</i>.</li>
</ul> 
<dl> 
<dt><i>annotate_message($message)</i></dt> 
<dd>You need to provide a method of this name. It will be called whenever Cyrus notifies the annotator daemon that a new message is available, and may set or clear any flags (system or user flags) or annotations. Note that to set any annotations which aren't builtin to Cyrus, you will first need to configure them using <i>annotation_definitions</i> option in the <i>imapd.conf</i> file. <p>The <i>$message</i><i></i> object is a Cyrus::Annotator::Message which can be examined, and on which flags and annotations can be set.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><i>Net::Server</i>, <b><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a></b>(5), <i>RFC3501</i>, <i>RFC5257</i>.</p> <h2>AUTHOR</h2>
<p>Greg Banks &lt;gnb@fastmail.fm&gt;.</p>
