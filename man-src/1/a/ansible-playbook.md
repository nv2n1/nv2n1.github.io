---

title: "ansible-playbook(1)"
name: "ansible-playbook"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ansible-playbook/"
description: "ansible-playbook – run an ansible playbook"
---

<p> ansible-playbook &#8211; run an ansible playbook </p>
<h2>SYNOPSIS</h2>
<p> ansible-playbook &lt;filename.yml&gt; &#8230; [options]</p>
<h2>DESCRIPTION</h2>
<p> <code>Ansible playbooks</code> are a configuration and multinode deployment system. Ansible-playbook is the tool used to run them. See the project home page (link below) for more information.</p>
<h2>ARGUMENTS</h2>
<p> <code>filename.yml</code></p>
<dl>
<dd> The names of one or more YAML format files to run as ansible playbooks.</dd></dl>
<h2>OPTIONS</h2>
<p> <code>-b</code>, <code>--become</code></p>
<dl>
<dd> Use privilege escalation (specific one depends on become_method), this does not imply prompting for passwords.</dd></dl>
<p> <code>-K</code>, <code>--ask-become-pass</code></p>
<dl>
<dd> Ask for privilege escalation password.</dd></dl>
<p> <code>-k</code>, <code>--ask-pass</code></p>
<dl>
<dd> Prompt for the connection password, if it is needed for the transport used. For example, using ssh and not having a key-based authentication with ssh-agent.</dd></dl>
<p> <code>--ask-su-pass</code></p>
<dl>
<dd> Prompt for su password, used with &#8211;su (deprecated, use become).</dd></dl>
<p> <code>--ask-sudo-pass</code></p>
<dl>
<dd> Prompt for the password to use with &#8211;sudo, if any (deprecated, use become).</dd></dl>
<p> <code>--ask-vault-pass</code></p>
<dl>
<dd> Prompt for vault password.</dd></dl>
<p> <code>-C</code>, <code>--check</code></p>
<dl>
<dd> Do not make any changes on the remote system, but test resources to see what might have changed. Note this can not scan all possible resource types and is only a simulation.</dd></dl>
<p> <code>-c</code> <i>CONNECTION</i>, <code>--connection=</code><i>CONNECTION</i></p>
<dl>
<dd> Connection type to use. Most common options are <i>paramiko</i> (SSH), <i>ssh</i>, <i>winrm</i> and <i>local</i>. <i>local</i> is mostly useful for crontab or kickstarts.</dd></dl>
<p> <code>-D</code>, <code>--diff</code></p>
<dl>
<dd> When changing any templated files, show the unified diffs of how they changed. When used with &#8211;check, shows how the files would have changed if &#8211;check were not used.</dd></dl>
<p> <code>-e</code> <i>EXTRA_VARS</i>, <code>--extra-vars=</code><i>EXTRA_VARS</i></p>
<dl>
<dd> Extra variables to inject into a playbook, in key=value key=value format or as quoted YAML/JSON (hashes and arrays). To load variables from a file, specify the file preceded by @ (e.g. @vars.yml).</dd></dl>
<p> <code>--flush-cache</code></p>
<dl>
<dd> Clear the fact cache.</dd></dl>
<p> <code>--force-handlers</code></p>
<dl>
<dd> Run handlers even if a task fails.</dd></dl>
<p> <code>-f</code> <i>NUM</i>, <code>--forks=</code><i>NUM</i></p>
<dl>
<dd> Level of parallelism. <i>NUM</i> is specified as an integer, the default is 5.</dd></dl>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show help page and exit.</dd></dl>
<p> <code>-i</code> <i>PATH</i>, <code>--inventory=</code><i>PATH</i></p>
<dl>
<dd> The <i>PATH</i> to the inventory, which defaults to <i>/etc/ansible/hosts</i>. Alternatively, you can use a comma-separated list of hosts or a single host with a trailing comma <i>host,</i>.</dd></dl>
<p> <code>-l</code> <i>SUBSET</i>, <code>--limit=</code><i>SUBSET</i></p>
<dl>
<dd> Further limits the selected host/group patterns. You can prefix it with <i>~</i> to indicate that the pattern is a regex.</dd></dl>
<p> <code>--list-hosts</code></p>
<dl>
<dd> Outputs a list of matching hosts; does not execute anything else.</dd></dl>
<p> <code>--list-tags</code></p>
<dl>
<dd> List all available tags; does not execute anything else.</dd></dl>
<p> <code>--list-tasks</code></p>
<dl>
<dd> List all tasks that would be executed; does not execute anything else.</dd></dl>
<p> <code>-M</code> <i>DIRECTORY</i>, <code>--module-path=</code><i>DIRECTORY</i></p>
<dl>
<dd> The <i>DIRECTORY</i> search path to load modules from. The default is <i>/usr/share/ansible</i>. This can also be set with the ANSIBLE_LIBRARY environment variable.</dd></dl>
<p> <code>--private-key=</code><i>PRIVATE_KEY_FILE</i></p>
<dl>
<dd> Use this file to authenticate the connection.</dd></dl>
<p> <code>--start-at-task=</code><i>START_AT</i></p>
<dl>
<dd> Start the playbook at the task matching this name.</dd></dl>
<p> <code>--step</code></p>
<dl>
<dd> One-step-at-a-time: confirm each task before running.</dd></dl>
<p> <code>-S</code>, &#8211;su*</p>
<dl>
<dd> Run operations with su (deprecated, use become).</dd></dl>
<p> <code>-R SU-USER</code>, <code>--su-user=</code><i>SU_USER</i></p>
<dl>
<dd> Run operations with su as this user (default=root) (deprecated, use become).</dd></dl>
<p> <code>-s</code>, <code>--sudo</code></p>
<dl>
<dd> Run the command as the user given by -u and sudo to root (deprecated, use become).</dd></dl>
<p> <code>--ssh-common-args=</code><i>&#8216;-o ProxyCommand=&quot;ssh -W %h:%p &#8230;&quot; &#8230;</i>&#8216;</p>
<dl>
<dd> Add the specified arguments to any sftp/scp/ssh command-line. Useful to set a ProxyCommand to use a jump host, but any arguments that are accepted by all three programs may be specified.</dd></dl>
<p> <code>--sftp-extra-args=</code><i>&#8216;-f &#8230;</i>&#8216;</p>
<dl>
<dd> Add the specified arguments to any sftp command-line.</dd></dl>
<p> <code>--scp-extra-args=</code><i>&#8216;-l &#8230;</i>&#8216;</p>
<dl>
<dd> Add the specified arguments to any scp command-line.</dd></dl>
<p> <code>--ssh-extra-args=</code><i>&#8216;-R &#8230;</i>&#8216;</p>
<dl>
<dd> Add the specified arguments to any ssh command-line.</dd></dl>
<p> <code>-U</code> <i>SUDO_USERNAME</i>, <code>--sudo-user=</code><i>SUDO_USERNAME</i></p>
<dl>
<dd> Sudo to <i>SUDO_USERNAME</i> default is root. (deprecated, use become).</dd></dl>
<p> <code>--skip-tags=</code><i>SKIP_TAGS</i></p>
<dl>
<dd> Only run plays and tasks whose tags do not match these values.</dd></dl>
<p> <code>--syntax-check</code></p>
<dl>
<dd> Look for syntax errors in the playbook, but don&#8217;t run anything.</dd></dl>
<p> <code>-t</code>, <i>TAGS</i>, <code>--tags=</code><i>TAGS</i></p>
<dl>
<dd> Only run plays and tasks tagged with these values.</dd></dl>
<p> <code>-T</code> <i>SECONDS</i>, <code>--timeout=</code><i>SECONDS</i></p>
<dl>
<dd> Connection timeout to use when trying to talk to hosts, in <i>SECONDS</i>.</dd></dl>
<p> <code>-u</code> <i>USERNAME</i>, <code>--user=</code><i>USERNAME</i></p>
<dl>
<dd> Use this <i>USERNAME</i> to login to the target host, instead of the current user.</dd></dl>
<p> <code>--vault-password-file=</code><i>VAULT_PASSWORD_FILE</i></p>
<dl>
<dd> Vault password file.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Verbose mode, more output from successful actions will be shown. Give up to three times for more output.</dd></dl>
<p> <code>--version</code></p>
<dl>
<dd> Show program&#8217;s version number and exit.</dd></dl>
<h2>EXIT STATUS</h2>
<p> <code>0</code> &#8212; OK or no hosts matched </p>
<p> <code>1</code> &#8212; Error </p>
<p> <code>2</code> &#8212; One or more hosts failed </p>
<p> <code>3</code> &#8212; One or more hosts were unreachable </p>
<p> <code>4</code> &#8212; Parser error </p>
<p> <code>5</code> &#8212; Bad or incomplete options </p>
<p> <code>99</code> &#8212; User interrupted execution </p>
<p> <code>250</code> &#8212; Unexpected error</p>
<h2>ENVIRONMENT</h2>
<p> The following environment variables may be specified: </p>
<p> ANSIBLE_INVENTORY &#8212; Override the default ansible inventory file </p>
<p> ANSIBLE_LIBRARY &#8212; Override the default ansible module library path </p>
<p> ANSIBLE_CONFIG &#8212; Override the default ansible config file </p>
<p> Many more are available for most options in ansible.cfg</p>
<h2>FILES</h2>
<p> /etc/ansible/hosts &#8212; Default inventory file </p>
<p> /usr/share/ansible/ &#8212; Default module library </p>
<p> /etc/ansible/ansible.cfg &#8212; Config file, used if present </p>
<p> ~/.ansible.cfg &#8212; User config file, overrides the default config if present</p>
<h2>AUTHOR</h2>
<p> Ansible was originally written by Michael DeHaan. See the AUTHORS file for a complete list of contributors.</p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2012, Michael DeHaan </p>
<p> Ansible is released under the terms of the GPLv3 License.</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-ansible/">ansible</a></code>(1), <code><a href="/docs/linux/man/1-ansible-pull/">ansible-pull</a></code>(1), <code><a href="/docs/linux/man/1-ansible-doc/">ansible-doc</a></code>(1), <code><a href="/docs/linux/man/1-ansible-vault/">ansible-vault</a></code>(1), <code><a href="/docs/linux/man/1-ansible-galaxy/">ansible-galaxy</a></code>(1) </p>
<p> Extensive documentation is available in the documentation site: <a rel="nofollow" href="http://docs.ansible.com.">http://docs.ansible.com.</a> IRC and mailing list info can be found in file CONTRIBUTING.md, available in: <a href="https://github.com/ansible/ansible">https://github.com/ansible/ansible</a> </p>
