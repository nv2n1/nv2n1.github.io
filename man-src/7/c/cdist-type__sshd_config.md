---
title: "cdist-type__sshd_config(7)"
name: "cdist-type__sshd_config"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__sshd_config/"
description: "cdist-type__sshd_config – Manage options in sshd_config"
---

<p>cdist-type__sshd_config – Manage options in sshd_config</p> <h2>DESCRIPTION</h2>
<p>This space intentionally left blank.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>file</b></dt> 
<dd>The path to the sshd_config file to edit. Defaults to <b>/etc/ssh/sshd_config</b>.</dd> 
<dt><b>match</b></dt> 
<dd>Restrict this option to apply only for certain connections. Allowed values are what would be allowed to be written after a <b>Match</b> keyword in <b>sshd_config</b>, e.g. <b>--match 'User anoncvs'</b>. <p>Can be used multiple times. All of the values are ANDed together.</p> </dd> 
<dt><b>option</b></dt> 
<dd>The name of the option to manipulate. Defaults to <b>__object_id</b>.</dd> 
<dt><b>state</b></dt> 
<dd>Can be:</dd>
</dl> <ul> <li><b>present</b>: ensure a matching config line is present (or the default value).</li> <li><b>absent</b>: ensure no matching config line is present.</li>
</ul>
<dl> 
<dt><b>value</b></dt> 
<dd>The option's value to be assigned to the option (if <b>--state present</b>) or removed (if <b>--state absent</b>). <p>This option is required if <b>--state present</b>. If not specified and <b>--state absent</b>, all values for the given option are removed.</p> </dd>
</dl><h2>BOOLEAN PARAMETERS</h2>
<p>None.</p> <h2>EXAMPLES</h2> 
<pre># Disallow root logins with password
__sshd_config PermitRootLogin --value without-password
# Disallow password-based authentication
__sshd_config PasswordAuthentication --value no
# Accept the EDITOR environment variable
__sshd_config AcceptEnv:EDITOR --option AcceptEnv --value EDITOR
# Force command for connections as git user
__sshd_config git@ForceCommand --match 'User git' --option ForceCommand \
    --value 'cd ~git &amp;&amp; exec git-shell ${SSH_ORIGINAL_COMMAND:+-c &quot;${SSH_ORIGINAL_COMMAND}&quot;}'
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-sshd_config/">sshd_config</a></b>(5)</p> <h2>BUGS</h2> <ul> <li>This type assumes a nicely formatted config file, i.e. no config options spanning multiple lines.</li> <li><b>Include</b> directives are ignored.</li> <li>Config options are not added/removed to/from the config file if their value is the default value.</li> <li> <pre>The explorer will incorrectly report <b>absent</b> if OpenSSH internally
transforms one value to another (e.g. <b>permitrootlogin prohibit-password</b>
is transformed to <b>permitrootlogin without-password</b>).
Workaround: Use the value that OpenSSH uses internally.</pre>  </li>
</ul><h2>AUTHORS</h2>
<p>Dennis Camera &lt;&lt;dennis.camera--@--ssrq-sds-fds.ch&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2020 Dennis Camera. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
