---
title: "x2goserver.conf(5)"
name: "x2goserver-conf"
section: "5"
letter: "x"
url: "/docs/linux/man/5-x2goserver-conf/"
description: "x2goserver.conf – X2Go Server Main Configuration File"
---

<p>x2goserver.conf – X2Go Server Main Configuration File</p> <h2>SYNOPSIS</h2>
<pre><code>x2goserver.conf</code></pre><h2>DESCRIPTION</h2>
<p><b>x2goserver.conf</b> is the main configuration file for X2Go Server and the <b>X2Go::Server</b> Perl API.</p> <h2>SECTIONS</h2>
<p>The <b>x2goserver.conf</b>'s configuration file format is an INI-based configuration format. It falls apart into sections and options with their values.</p>
<p> <br/> [section1] <br/> sec1option1 = valueA <br/> sec1option2 = valueB <br/> ...</p>
<p> <br/> [section2] <br/> sec2option1 = valueC <br/> sec2option2 = valueD <br/> ...</p>
 <h2>SECTION [limit users]</h2>
<p>In this section you can list up Posix users known to the system and specify the max. number of allowed simultaneous X2Go sessions in an X2Go Server farm.</p> <h2>SECTION [limit groups]</h2>
<p>In this section you can list up Posix group names known to the system and specify the max. number of allowed simultaneous X2Go sessions in an X2Go Server farm. The session limitation applies to all users in the specified groups.</p>
<p>If individual users are listed in section <i>[limit users]</i> and some of their groups are listed in section <i>[limit groups]</i>, then the maximum value of allowed sessions will be chosen.</p>
<p>If a user is a member of several of the specified groups under section <i>[limit groups]</i>, then the number of allowed simultaneous X2Go sessions for a certain user will be derived from the group with the most allowed sessions found under this section.</p> <h2>SECTION [log]</h2>
<p>The <i>[log]</i>'s section only option is the <i>loglevel</i> option. Allowed values are:</p>
<dl> 
<dt> <br/> emerg, alert, crit, err, warning, notice, info, debug.</dt> 

</dl>
<p>The <i>loglevel</i> option controls the verbosity of the X2Go::Server Perl functions. The log output appears via LOCAL7 (normally: /var/log/syslog).</p> <h2>EXAMPLE</h2>
<p>The below configuration file is the default after installation of X2Go Server:</p>
<p> <br/> [limit users] <br/> #user-foo=1</p>
<p> <br/> [limit groups] <br/> #bar-group=1</p>
<p> <br/> [log] <br/> # possible levels are: <br/> # emerg, alert, crit, err, warning, notice, info, debug <br/> loglevel=notice</p>
 <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
