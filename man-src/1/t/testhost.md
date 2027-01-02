---
title: "testhost(1)"
name: "testhost"
section: "1"
letter: "t"
url: "/docs/linux/man/1-testhost/"
description: "testhost – test the status of an NNTP news server"
---

<p>testhost – test the status of an NNTP news server</p> <h2>SYNOPSIS</h2>
<pre><code>testhost hostname [ -a|-n date time |-o ] [ -M ] [ -s|-S filename ] [ -e|-E filename ] [ -N port_number ] [ -U userid ] [ -P password ] [ -Q ] [ -l phrase_file ] [ -T timeout ] [ -d ] [ -q ] [ -z ]</code></pre><h2>OPTIONS</h2>
<p>-a Get the active list from hostname</p>
<p>-d</p>
<p>This option tells testhost get the descriptions of the newsgroups on the remote server by sending the 'list newsgroups' command. The remote server may or may not support this command.</p>
<p>-e | -E filename</p>
<p>These options will send all error messages (normally displayed on stderr), to an alternate file. The lower case version, -e, will send the error messages to the compiled-in default defined in suck_config.h. The default is suck.errlog. The upper case version, -E, requires the filename parameter. All error messages will then be sent to this file.</p>
<p>-l phrase_file</p>
<p>This option tells testhost to load in an alternate phrase file, instead of using the built-in messages. This allows you to have testhost print phrases in another language, or to allow you to customize the messages without re-building. See the &quot;FOREIGN LANGUAGE PHRASES&quot; in suck.1 for more details.</p>
<p>-n date time</p>
<p>Get the newgroups created on the host since the date and time specified. The date must be in YYMMDD format and the time must be in HHMMSS format.</p>
<p>-N port_number</p>
<p>This option will tell testhost to use an alternate NNRP port number when connecting to the host, instead of the default, 119.</p>
<p>-q</p>
<p>This option tells testhost to not display the connection and announcement messages, rather only display the results of the actual command run.</p>
<p>-s | -S filename</p>
<p>These options will send all status messages (normally displayed on stdout), to an alternate file. The lower case version, -s, will send the status messages to the compiled-in default defined in suck_config.h. The default is /dev/null, so no status messages will be displayed. The upper case version, -S, requires the filename parameter. All status messages will then be sent to this file.</p>
<p>-T</p>
<p>This option overrides the compiled-in TIMEOUT value. This is how long testhost waits for data from the remote host before timing out and aborting.</p>
<p>-U userid</p>
<p>-P password</p>
<p>These two options let you specify a userid and password, if your NNTP server requires them.</p>
<p>-Q</p>
<p>This option tells testhost to use the environment variable NNTP_USER &amp; NNTP_PASS to specify a userid and password, if your NNTP server requires them. This option is provided so that the userid &amp; password can't be seen with the ps command, a potential security problem.</p>
<p>-z</p>
<p>This options tells testhost to use SSL to talk to the remote server, if testhost was compiled with SSL.</p>
 <h2>DESCRIPTION</h2>
<p><i>Testhost</i> will query a NNTP news server, specified by <i>hostname.</i></p>
<p>The hostname may optionally include the port number in the form <b>Host:Port.</b><i>If</i><b>the</b><i>port</i><b>number</b><i>is</i><b>included,</b><i>the</i><b>port</b><i>number</i><b>specified</b> by the -N option will be ignored.</p>
<p>The default action is to issue the <i>help</i> command to the server, to see what software it is running and what commands it accepts.</p>
<p>If the <i>-a</i> option is used, testhost will display the server's active history list. If the <i>-n date time</i> option is used, testhost will display all new groups created on the server since the date and time specified. If the <i>-o</i> option is used, then testhost will display the overview format, which is what the XOVER command returns.</p>
<p>If the <i>-M</i> option is used, the command will be preceded with the &quot;mode reader&quot; command, which might be needed by some servers.</p>
 <h2>EXIT VALUES</h2>
<p>0 on success, -1 on failure.</p> <h2>SEE ALSO</h2>
<p>suck(1), rpost(1), lpost(1).</p>
