---
title: "x2gobroker-testagent(8)"
name: "x2gobroker-testagent"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2gobroker-testagent/"
description: "x2gobroker-testagent – Session Broker for X2Go (Agent Test Utility)"
---

<p>x2gobroker-testagent – Session Broker for X2Go (Agent Test Utility)</p> <h2>SYNOPSIS</h2>
<pre><code>x2gobroker-testagent
[ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>x2gobroker-testagent</b> is a test utility for local/remote X2Go Session Broker Agents. The <b>x2gobroker-testagent</b> has to run as super-user root.</p>
<p>The <b>x2gobroker-testagent</b> tool is normally run on the machine that acts as the X2Go Session Broker.</p>
<p>The <b>x2gobroker-testagent</b> tries to connect to a local or remote X2Go Session Broker Agent. X2Go Broker Agents are co-installed on X2Go Server hosts and support the broker in controlling that X2Go Server.</p>
<p>The <b>x2gobroker-testagent</b> executes a test task on the broker agent. The broker agent tries to switch to the given user's context and runs the given task on behalf of that user.</p> <h2>COMMON OPTIONS</h2>
<p><b>x2gobroker-testagent</b> provides help on command line options:</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display a help with all available command line options and exit.</dd>
</dl> <h2>REQUIRED OPTIONS</h2>
<p>You can either list the broker agent's tasks that are available for testing:</p>
<dl> 
<dt><b>--list-tasks</b></dt> 
<dd>Render a list of available broker agent tasks. This list shows what can be tested. The capabilities of the remote agent and the broker server's test code are compared and displayed.</dd>
</dl>
<p>Or run a given task on behalf of an X2Go user on a local or remote broker agent:</p>
<dl> 
<dt><b>-u, --user, --username</b></dt> 
<dd>Instruct the broker agent to switch to this user's context when running the given task on the local/remote host.</dd> 
<dt><b>-t TASK, --task TASK</b></dt> 
<dd>The task that shall be test-executed on the remote broker agent.</dd>
</dl> <h2>REMOTE BROKER OPTIONS</h2>
<p>The default mode for calling the X2Go Session Broker Agent is &quot;LOCAL&quot;. Alternatively, remote broker agents can be called via mode &quot;SSH&quot;. For this, you additionally need to specify the below options:</p>
<dl> 
<dt><b>-H HOSTNAME, --host HOSTNAME</b></dt> 
<dd>Hostname to connect to via SSH for running remote broker agent test commands.</dd> 
<dt><b>-p PORT, --port PORT</b></dt> 
<dd>The TCP/IP port that the remote system's SSH daemon listens on (default: 22).</dd>
</dl> <h2>SUPPLIMENTARY OPTIONS</h2>
<p>For some tasks, you have to provide additional parameters.</p>
<dl> 
<dt><b>-A, --add-to-known-hosts</b></dt> 
<dd>When connecting to a remote broker agent via SSH, add the broker agent machine's SSH host key to the list of known hosts (normally <i>/var/lib/x2gobroker/.ssh/known_hosts</i>). <p>This has to be done once per broker agent machine, that the X2Go Session Broker is supposed to connect to.</p> </dd> 
<dt><b>--session-id SESSION_ID</b></dt> 
<dd>When testing the 'suspendsession' or the 'terminatesession' task, you have to additionally give a session ID to test those tasks on.</dd> 
<dt><b>--pubkey PUBKEY_AS_STRING</b></dt> 
<dd>Use your own provided SSH public key when testing the 'addauthkey' and the 'delauthkey' tasks.  </dd>
</dl> <h2>MISC OPTIONS</h2>
<p><b>x2gobroker-testagent</b> also accepts the following miscellaneous options:</p>
<dl> 
<dt><b>-d, --debug</b></dt> 
<dd>Enable debugging code.</dd> 
<dt><b>-C, --config FILENAME</b></dt> 
<dd>Specify an alternative configuration file name, default is: <i>/etc/x2go/x2gobroker.conf</i>.</dd>
</dl> <h2>FILES</h2>
<p>/etc/x2go/x2gobroker.conf, /etc/x2go/broker/* (configuration files)</p>
<p>/etc/x2go/broker/defaults.conf (environment for X2Go Session Broker)</p>
<p>/var/log/x2gobroker/* (log files of X2Go Session Broker)</p> <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/x2gobroker</b></p> <h2>AUTHOR</h2>
<p>This manual has been written for the X2Go project by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt;.</p>
