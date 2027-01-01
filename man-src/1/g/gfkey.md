---
title: "gfkey(1)"
name: "gfkey"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfkey/"
description: "gfkey – management of Gfarm session keys"
---

<p>gfkey – management of Gfarm session keys</p> <h2>SYNOPSIS</h2>
<pre><code>gfkey [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>gfkey</b> manages the session key file, $HOME/.gfarm_shared_key, that is used for user authentication by a shared secret key in a trusted environment when connecting to gfsd and/or gfmd. The location of the seesion key file can be specified by shared_key_file in gfarm2.conf.</p>
<p>When the home directory is shared among filesystem nodes, it is not necessary to use this command. If not, it is necessary to distribute a session key created with the -c or -f option to every filesystem node, in advance.</p> <h2>OPTIONS</h2>
<p><b>-c</b></p>
<p>Creates a new session key when there is no valid session key. If a valid session key already exists, no operation is performed.</p>
<p><b>-f</b></p>
<p>Forces the creation of a new session key, even if a valid session key already exists.</p>
<p><b>-p</b> <i>period</i></p>
<p>Specifies the term of validity in seconds. This option has to be used with the -c or -f option. Default is 86400 seconds (1 day).</p>
<p><b>-l</b></p>
<p>Displays the current key.</p>
<p><b>-e</b></p>
<p>Displays the expiration date of the current key.</p>
<p><b>-L</b> <i>message-priority-level</i></p>
<p>Specifies a level of the log priority. The log messages that have higher or the same priority than the specified priority are displayed to the standard error. The default priority is info. Refer to the log_level directive described in the manual page of gfarm2.conf(5) for the priority level which can be specified by this option.</p>
<p><b>-V</b></p>
<p>Displays the version information.</p>
<p><b>-?</b></p>
<p>Displays a list of command options.</p> <h2>FILES</h2>
<p>$HOME/.gfarm_shared_key</p>
<p>a file for a session key</p>
