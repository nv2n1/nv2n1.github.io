---
title: "oidc-add(1)"
name: "oidc-add"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oidc-add/"
description: "oidc-add – adds account configurations to oidc-agent"
---

<p>oidc-add – adds account configurations to oidc-agent</p> <h2>SYNOPSIS</h2>
<pre><code>oidc-add [OPTION...] ACCOUNT_SHORTNAME | -a | -l | -x | -X | -R</code></pre><h2>DESCRIPTION</h2>
<p>oidc-add <b>--</b> A client for adding and removing accounts to the oidc-agent</p>
<dl> 
 
<dd>General:</dd>
</dl>
<dl> 
<dt><b>--always-allow-idtoken</b> Always allow id-token requests without manual</dt> 
<dd>approval by the user for this account configuration.</dd> 
<dt><b>-a</b>, <b>--loaded</b></dt> 
<dd>Lists the currently loaded account configurations</dd> 
<dt><b>-c</b>, <b>--confirm</b></dt> 
<dd>Require user confirmation when an application requests an access token for this configuration</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>Lists all configured account configurations</dd> 
<dt><b>--pw-cmd</b>=<i>CMD</i></dt> 
<dd>Command from which the agent can read the encryption password</dd> 
<dt><b>--pw-env</b>[=<i>OIDC_ENCRYPTION_PW</i>]</dt> 
<dd>Reads the encryption password from the passed environment variable (default: OIDC_ENCRYPTION_PW), instead of prompting the user</dd> 
<dt><b>--pw-file</b>=<i>FILE</i></dt> 
<dd>Uses the first line of FILE as the encryption password.</dd> 
<dt><b>--pw-gpg</b>=<i>KEY_ID</i>, <b>--pw-pgp</b>=<i>KEY_ID</i>, <b>--gpg</b>=<i>KEY_ID</i>, <b>--pgp</b>=<i>KEY_ID</i></dt> 
<dd>Uses the passed GPG KEY for encryption</dd> 
<dt><b>--pw-keyring</b></dt> 
<dd>Stores the used encryption password in the systems' keyring</dd> 
<dt><b>--pw-prompt</b>=<i>cli</i>|gui</dt> 
<dd>Change the mode how oidc-add should prompt for passwords. The default is 'cli'.</dd> 
<dt><b>--pw-store</b>[=<i>TIME</i>]</dt> 
<dd>Keeps the encryption password encrypted in memory for TIME seconds. Default value for TIME: Forever</dd> 
<dt><b>-p</b>, <b>--print</b></dt> 
<dd>Prints the encrypted account configuration and exits</dd> 
<dt><b>--remote</b></dt> 
<dd>Use a remote central oidc-agent, instead of a local one.</dd> 
<dt><b>-r</b>, <b>--remove</b></dt> 
<dd>The account configuration is removed, not added</dd> 
<dt><b>-R</b>, <b>--remove-all</b></dt> 
<dd>Removes all account configurations currently loaded</dd> 
<dt><b>--seccomp</b></dt> 
<dd>Enables seccomp system call filtering; allowing only predefined system calls.</dd> 
<dt><b>-t</b>, <b>--lifetime</b>=<i>TIME</i></dt> 
<dd>Set a maximum lifetime in seconds when adding the account configuration</dd> 
<dt><b>-x</b>, <b>--lock</b></dt> 
<dd>Lock agent</dd> 
<dt><b>-X</b>, <b>--unlock</b></dt> 
<dd>Unlock agent</dd>
<dd>Verbosity:</dd></dl>
<dl> 
<dt><b>-g</b>, <b>--debug</b></dt> 
<dd>Sets the log level to DEBUG</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enables verbose mode</dd>
<dd>Help:</dd></dl>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p> <h2>FILES</h2>
<p>~/.config/oidc-agent/ or ~/.oidc-agent/</p>
<p>oidc-add reads account and client configurations in this directory.</p> <h2>EXAMPLES</h2>
<pre>oidc-add example</pre>
<p>Adds the 'example' account configuration to oidc-agent.</p>

<pre>oidc-add example -r</pre>
<p>Removes the 'example' account configuration from oidc-agent.</p>

<pre>oidc-add example -t 300</pre>
<p>Adds the 'example' account configuration to oidc-agent. It will be automatically removed after 5 minutes (300s).</p>

<pre>oidc-add -R</pre>
<p>Removes all loaded account configurations from oidc-agent.</p>
<pre>oidc-add -x</pre>
<p>Locks the agent. Use <b>-X</b> to unlock.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;https://github.com/indigo-dc/oidc-agent/issues&gt; <br/> Subscribe to our mailing list to receive important updates about oidc-agent: &lt;https://www.lists.kit.edu/sympa/subscribe/oidc-agent-user&gt;.</p> <h2>SEE ALSO</h2>
<p>oidc-agent(1), oidc-gen(1), oidc-token(1)</p>
<p>Low-traffic mailing list with updates such as critical security incidents and new releases: https://www.lists.kit.edu/sympa/subscribe/oidc-agent-user</p>
<p>Full documentation can be found at https://indigo-dc.gitbooks.io/oidc-agent/user/oidc-add</p>
