---

title: "sendxmpp(1)"
name: "sendxmpp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sendxmpp/"
description: "sendxmpp – send xmpp messages from the commandline."
---

<p>sendxmpp – send xmpp messages from the commandline.</p> <h2>SYNOPSIS</h2>
<p>sendxmpp [options] &lt;recipient1&gt; [&lt;recipient2&gt; ...]</p><p>sendxmpp --raw [options]</p><h2>DESCRIPTION</h2>
<p>sendxmpp is a program to send XMPP (Jabber) messages from the commandline, not unlike <b><a href="/docs/linux/man/1-mail/">mail</a></b>(1). Messages can be sent both to individual recipients and chatrooms.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>,<b>--file</b> <i>file</i></dt> 
<dd>Use <i>file</i> configuration file instead of <i>~/.sendxmpprc</i></dd> 
<dt><b>-u</b>,<b>--username</b> <i>user</i></dt> 
<dd>Use <i>user</i> instead of the one in the configuration file</dd> 
<dt><b>-p</b>,<b>--password</b> <i>password</i></dt> 
<dd>Use <i>password</i> instead of the one in the configuration file</dd> 
<dt><b>--sso</b></dt> 
<dd>Instead of specifying username or password, attempt to use system level SSO (e.g. kerberos) if supported.</dd> 
<dt><b>-j</b>,<b>--jserver</b> <i>server</i></dt> 
<dd>Use jabber <i>server</i> instead of the one in the configuration file.</dd> 
<dt><b>-o</b>,<b>--component</b> <i>componentname</i></dt> 
<dd>Use componentname in connect call. Seems needed for Google talk.</dd> 
<dt><b>-r</b>,<b>--resource</b> <i>res</i></dt> 
<dd>Use resource <i>res</i> for the sender [default: 'sendxmpp']; when sending to a chatroom, this determines the 'alias'</dd> 
<dt><b>-t</b>,<b>--tls</b></dt> 
<dd>Connect securely, using TLS</dd> 
<dt><b>-e</b>,<b>--ssl</b></dt> 
<dd>Connect securely, using SSL</dd> 
<dt><b>-n</b>,<b>--no-tls-verify</b></dt> 
<dd>Deactivate the verification of SSL certificates. Better way is to use parameter <b>--tls-ca-path</b> with the needed path to CA certificates.</dd> 
<dt><b>-a</b>,<b>--tls-ca-path</b></dt> 
<dd>Path to your custom CA certificates, so you can verificate SSL certificates during connecting.</dd> 
<dt><b>-l</b>,<b>--headline</b></dt> 
<dd>Backward compatibility option. You should use <b>--message-type=headline</b> instead. Send a headline type message (not stored in offline messages)</dd> 
<dt><b>--messages-type</b></dt> 
<dd>Set type of message. Supported types are: <b>message chat headline</b>. Default message type is <b>message</b>. Headline type message can be set also with <b>--headline</b> option, see <b>--headline</b></dd> 
<dt><b>-c</b>,<b>--chatroom</b></dt> 
<dd>Send the message to a chatroom</dd> 
<dt><b>-s</b>,<b>--subject</b> <i>subject</i></dt> 
<dd>Set the subject for the message to <i>subject</i> [default: '']; when sending to a chatroom, this will set the subject for the chatroom</dd> 
<dt><b>-m</b>,<b>--message</b> <i>message</i></dt> 
<dd>Read the message from <i>message</i> (a file) instead of stdin</dd> 
<dt><b>-i</b>,<b>--interactive</b></dt> 
<dd>Work in interactive mode, reading lines from stdin and sending the one-at-time</dd> 
<dt><b>-w</b>,<b>--raw</b></dt> 
<dd>Send raw XML message to jabber server</dd> 
<dt><b>-v</b>,<b>--verbose</b></dt> 
<dd>Give verbose output about what is happening</dd> 
<dt><b>-h</b>,<b>--help</b>,<b>--usage</b></dt> 
<dd>Show a 'Usage' message</dd> 
<dt><b>-d</b>,<b>--debug</b></dt> 
<dd>Show debugging info while running. <b>WARNING</b>: This will include passwords etc. so be careful with the output! Specify multiple times to increase debug level.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>You may define a '<i>~/.sendxmpprc</i>' file with the necessary data for your xmpp-account. Since version 1.24 the following format is supported:</p>

<pre>    username: I&lt;your_username&gt;
    jserver: I&lt;jabber_server&gt;
    port: I&lt;jabber_port&gt;
    password: I&lt;your_jabber_password&gt;
    component: I&lt;optional_component_name&gt;
</pre>
<p>Example for Google Talk servers:</p>

<pre>    username: I&lt;lubomir.host&gt;
    jserver: I&lt;talk.google.com&gt;
    password: I&lt;my-secure-password&gt;
    component: I&lt;gmail.com&gt;
</pre>
<p>With version 1.23 and older only one-line format is supported:</p>

<p><i>user</i>@<i>server</i> <i>password</i> <i>componentname</i></p>
<p>e.g.:</p>

<pre>    # my account
    alice@jabber.org  secret
</pre>
<p>('#' and newlines are allowed like in shellscripts). You can add a <i>host</i> (or IP address) if it is different from the <i>server</i> part of your JID:</p>

<pre>    # account with specific connection host
    alice@myjabberserver.com;foo.com secret
</pre>
<p>You can also add a <i>port</i> if it is not the standard XMPP port:</p>

<pre>    # account with weird port number
    alice@myjabberserver.com:1234 secret
</pre>
<p>Of course, you may also mix the two:</p>

<pre>    # account with a specific host and port
    alice@myjabberserver.com;foo.com:1234 secret
</pre>
<p><b>NOTE</b>: for your security, sendxmpp demands that the configuration file is owned by you and readable only to you (permissions 600).</p> <h2>EXAMPLE</h2>
<pre>   $ echo &quot;hello bob!&quot; | sendxmpp -s hello someone@jabber.org
     or to send to a chatroom:
   $ echo &quot;Dinner Time&quot; | sendxmpp -r TheCook --chatroom test2@conference.jabber.org
     or to send your system logs somewhere, as new lines appear:
   $ tail -f /var/log/syslog | sendxmpp -i sysadmin@myjabberserver.com
     NOTE: be careful not the overload public jabber services
</pre> <h2>SEE ALSO</h2>
<p>Documentation for the Net::XMPP module</p>
<p>The jabber homepage: &lt;http://www.jabber.org/&gt;</p>
<p>The sendxmpp homepage: &lt;http://sendxmpp.hostname.sk&gt;</p> <h2>AUTHOR</h2>
<p>sendxmpp has been written by Dirk-Jan C. Binnema &lt;djcb@djcbsoftware.nl&gt;, and uses the Net::XMPP modules written by Ryan Eatmon. Current maintainer is Lubomir Host &lt;lubomir.host@gmail.com&gt;, &lt;http://blog.hostname.sk&gt;</p>
