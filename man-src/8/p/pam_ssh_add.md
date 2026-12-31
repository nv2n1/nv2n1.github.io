---
title: "pam_ssh_add(8)"
name: "pam_ssh_add"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_ssh_add/"
description: "pam_ssh_add – PAM module to auto load ssh keys into an agent"
---

<p>pam_ssh_add – PAM module to auto load ssh keys into an agent</p> <h2>DESCRIPTION</h2>
<p><b>pam_ssh_add</b> provides authentication and session modules that allow users to start their session with a running ssh-agent with as many ssh keys loaded as possible.</p>
<p>If used, the authentication module simply stores the authentication token for later use by the session module. Because this module performs no actual authentication it returns PAM_CRED_INSUFFICIENT on success and should always be accompanied by an actual authentication module in your pam configuration.</p>
<p>By default the session module will start a new ssh-agent and run ssh-add, loading any keys that exist in the default path for the newly logged in user. If any keys prompt for a password, and a authentication token was successfully stored, that token will be provided as the password.</p> <h2>OPTIONS</h2>
<p><b>debug</b></p>
<p>This option will turn on debug logging to syslog.</p> <h2>EXAMPLES</h2> <pre>        auth     required  pam_unix.so
        auth     optional  pam_ssh_add.so
        session  optional  pam_ssh_add.so</pre> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution bug tracker or the <i>upstream bug tracker</i> &lt;https://github.com/cockpit-project/cockpit/issues/new&gt;.</p> <h2>AUTHOR</h2>
<p>Cockpit has been written by many <i>contributors</i> &lt;https://github.com/cockpit-project/cockpit&gt;.</p>
