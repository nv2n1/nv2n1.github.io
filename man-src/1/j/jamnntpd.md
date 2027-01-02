---
title: "jamnntpd(1)"
name: "jamnntpd"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jamnntpd/"
description: "jamnntpd – An NNTP server that allows newsreaders to access a JAM messagebase."
---

<p>jamnntpd – An NNTP server that allows newsreaders to access a JAM messagebase.</p> <h2>SYNOPSIS</h2>
<pre><code>jamnntpd [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>JamNNTPd</b> is an attempt to merge FTN/Fidonet technology with standard Usenet newsreaders. Basically, it is an NNTP server that allows newsreaders to access a JAM messagebase.</p>
<p>The behaviour of JamNNTPd can be configured using the configuration options specified below. These can be given to JamNNTPd in two ways:</p>
<p>1) As commandline arguments</p>
<p>2) In a configuration file (see -config command). The preceding dash (-) is optional when an option is given in a file, it will be added if missing. A configuration file with the default settings can be created with the -create option.</p>
<p>If JamNNTPd is run without any commandline arguments at all, it will attempt to read options from a file called &quot;jamnntpd.config&quot; if present. Under Linux, JamNNTPd will look for this file in the &quot;/etc&quot; directory and under Windows in the current directory.</p>
<p>It is not necessary to specify any configuration options at all unless when fine-tuning JamNNTPd, the default have been designed to be sensible.</p>
 <h2>OPTIONS</h2>
<p>General options:</p>
<dl> 
<dt><b>-port &lt;port&gt; or -p &lt;port&gt;</b></dt> 
<dd>Set the port where JamNNTPd listens for connections. The default is 5000.</dd> 
<dt><b>-max &lt;maxconn&gt; or -m &lt;maxconn&gt;</b></dt> 
<dd>The maximum allowed number of connections at one time. The default is 5.</dd> 
<dt><b>-groups &lt;groupsfile&gt; or -g &lt;groupsfile&gt;</b></dt> 
<dd><b>-allow &lt;allowfile&gt; or -a &lt;allowfile&gt;</b> <b>-users &lt;usersfile&gt; or -u &lt;usersfile&gt;</b> <b>-xlat &lt;xlatfile&gt; or -x &lt;xlatfile&gt;</b> Use those to override the default locations of the config files.</dd> 
<dt><b>-logfile &lt;logfile&gt; or -l &lt;logfile&gt;</b></dt> 
<dd>Use this to override the default location of the log file.</dd> 
<dt><b>-noecholog</b></dt> 
<dd>Disables echoing of log messages to the console window.</dd> 
<dt><b>-debug</b></dt> 
<dd>If this option is used, JamNNTPd will print all sent and received text to the console window. Useful for testing</dd> 
<dt>Options for displaying messages:</dt> 
 
<dt><b>-readorigin</b></dt> 
<dd>Get address from the Origin line instead of the OADDRESS field of the JAM message header. This option makes JamNNTPd slower, but may be useful if your tosser does not set the OADDRESS field.</dd> 
<dt><b>-noencode</b></dt> 
<dd>JamNNTPd by default MIME-encodes headers with non-ascii characters. If you use this option, JamNNTPd will instead send the headers as plain 8-bit text.</dd> 
<dt><b>-strictnetmail</b></dt> 
<dd>Makes JamNNTPd use strict article counters for netmail messages. Normally JamNNTPd uses article counters that include all messages, not only those that the user is allowed to read. That behaviour is much faster, but may cause your newsreader to indicate the presence of new messages in the netmail area even when there are only messages for other users. Using this option will make JamNNTPd slower, but speed seems to be acceptable for small netmail areas with up to 1000 messages. Users will never be allowed to actually read netmail messages of other users even when this option is not used.</dd> 
<dt><b>-def_flowed onoff</b></dt> 
<dd><b>-def_showto onoff</b> Sets the default of the flowed and showto settings (if no default is specified on the commandline, both will be on by default) <p>flowed: If flowed is on, JamNNTPd will use format=flowed (section 6.5), otherwise it will wrap long lines to a fixed width.</p> <p>showto: Since there is no receiver for news messages, JamNNTPd can display the receiver name as a part of the sender name. With this option, this behaviour can be turned on or off.</p> <p>These can be modified by the user by logging in with parameters (section 4.4)</p>  </dd> 
<dt>Options for posting messages:</dt> 
 
<dt><b>-nostripre</b></dt> 
<dd>JamNNTPd normally strips &quot;Re:&quot; from subject lines of followups. Use this option if you want to retain the &quot;Re:&quot;.</dd> 
<dt><b>-notearline</b></dt> 
<dd>JamNNTPd normally puts the information from the X-Newsreader or User-Agent header field in the tearline of posted messages. This option disables this behaviour and leaves the tearline blank.</dd> 
<dt><b>-noreplyaddr</b></dt> 
<dd>JamNNTPd normally adds a REPLYADDR kludge with the e-mail address of the sender in posted messages. Use this option if you don't want REPLYADDR kludges. See also see section 6.4 in ReadMe.txt.</dd> 
<dt><b>-notzutc</b></dt> 
<dd>JamNNTPd normally writes the timezone into a TZUTC kludge when a message is posted. You can use this option if you don't want to create TZUTC kludges.</dd> 
<dt><b>-nocancel</b></dt> 
<dd>Disallows the cancelling (deleting) of messages by the users. If allowed, users can only cancel messages from one of their &quot;realnames&quot; and only if the message has not yet been sent.</dd> 
<dt><b>-smartquote</b></dt> 
<dd>The quoting style of most newsreaders is different from traditional fidonet software. If you enable this option, JamNNTPd will try to change any quoted lines to fidonet style. This means that it will try to insert the initials of the person you reply to before the '&gt;' character and also that it will try to compound multiple generations of quotes, i.e. &quot;AA&gt; BB&gt;&quot; will be changed into &quot;BB&gt;&gt;&quot;. <p>Reformatting quotes in this way means that the user who posts a message will no longer have final say over the final content of the message since it will be changed after he or she sends it to JamNNTPd. Since this in principle is a bad thing even if quoted text will look a lot better after reformatting, this option is turned off by default.</p> </dd> 
<dt><b>-origin &lt;origin&gt;</b></dt> 
<dd>Normally JamNNTPd uses the text found in the Organization header line as the Origin line text in posted messages. You can use this switch to override the Organization line and set your own origin for all posted messages.</dd> 
<dt><b>-guestsuffix &lt;suffix&gt;</b></dt> 
<dd>If desired, JamNNTPd can add a suffix to posts from unauthenticated users. To activate that feature, specify the suffix here. <p>Example: -guestsuffix &quot; [GUEST]&quot;.</p> </dd> 
<dt><b>-echomailjam &lt;echomail.jam&gt;</b></dt> 
<dd>If you specify a filename here, JamNNTPd will write a line to this file with the messagebase and message number for each message that is posted. The file follows the ECHOMAIL.JAM format supported by some tossers.</dd> 
<dt>Options for configuration files:</dt> 
 
<dt><b>-config &lt;configfile&gt;</b></dt> 
<dd>Read options from the specified configuration file.</dd> 
<dt><b>-create &lt;configfile&gt;</b></dt> 
<dd>Create a configuration file with the default settings.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>The ReadMe.txt file and <b>makechs</b>(1).</p> <h2>AUTHOR</h2>
<p>jamnntpd was written by Johan Billing &lt;billing@df.lth.se&gt;.</p>
<p>This manual page was written by Robert James Clay &lt;jame@rocasa.us&gt;, for the Debian project (but may be used by others).</p>
