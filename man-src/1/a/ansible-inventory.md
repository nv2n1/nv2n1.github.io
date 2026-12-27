---
title: "ansible-inventory(1)"
name: "ansible-inventory"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ansible-inventory/"
description: "ansible-inventory – Show Ansible inventory information, by default it uses the inventory script JSON format"
---

<p>ansible-inventory - Show Ansible inventory information, by default it uses the inventory script JSON format</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>usage: ansible-inventory [-h] [--version] [-v] [-i INVENTORY] [-l SUBSET]</b></dt> 
<dd>[--flush-cache] [--vault-id VAULT_IDS] [-J | --vault-password-file VAULT_PASSWORD_FILES] [--playbook-dir BASEDIR] [-e EXTRA_VARS] [--list] [--host HOST] [--graph] [-y] [--toml] [--vars] [--export] [--output OUTPUT_FILE] [group]</dd>
</dl><h2>DESCRIPTION</h2>
<p>used to display or dump the configured inventory as Ansible sees it</p> <h2>COMMON OPTIONS</h2> <p>The name of a group in the inventory, relevant when using --graph</p><p><b>--export</b></p> <p>When doing --list, represent in a way that is optimized for export,not as an accurate representation of how Ansible has processed it</p><p><b>--flush-cache</b></p> <p>clear the fact cache for every host in inventory</p><p><b>--graph</b></p> <p>create inventory graph, if supplying pattern it must be a valid group name. It will ignore limit</p><p><b>--host</b> 'HOST'</p> <p>Output specific host info, works as inventory script. It will ignore limit</p><p><b>--list</b></p> <p>Output all hosts info, works as inventory script</p><p><b>--output</b> 'OUTPUT_FILE'</p> <p>When doing --list, send the inventory to a file instead of to the screen</p><p><b>--playbook-dir</b> 'BASEDIR'</p> <p>Since this tool does not use playbooks, use this as a substitute playbook directory. This sets the relative path for many features including roles/ group_vars/ etc.</p><p><b>--toml</b></p> <p>Use TOML format instead of default JSON, ignored for --graph</p><p><b>--vars</b></p> <p>Add vars to graph display, ignored unless used with --graph</p><p><b>--vault-id</b></p> <p>the vault identity to use. This argument may be specified multiple times.</p><p><b>--vault-password-file</b>, <b>--vault-pass-file</b></p> <p>vault password file</p><p><b>--version</b></p> <p>show program's version number, config file location, configured module search path, module location, executable location and exit</p><p><b>-J</b>, <b>--ask-vault-password</b>, <b>--ask-vault-pass</b></p> <p>ask for vault password</p><p><b>-e</b>, <b>--extra-vars</b></p> <p>set additional variables as key=value or YAML/JSON, if filename prepend with @. This argument may be specified multiple times.</p><p><b>-h</b>, <b>--help</b></p> <p>show this help message and exit</p><p><b>-i</b>, <b>--inventory</b>, <b>--inventory-file</b></p> <p>specify inventory host path or comma separated host list. This argument may be specified multiple times.</p><p><b>-l</b> 'SUBSET', <b>--limit</b> 'SUBSET'</p> <p>further limit selected hosts to an additional pattern</p><p><b>-v</b>, <b>--verbose</b></p> <p>Causes Ansible to print more debug messages. Adding multiple -v will increase the verbosity, the builtin plugins currently evaluate up to -vvvvvv. A reasonable level to start is -vvv, connection debugging might require -vvvv. This argument may be specified multiple times.</p><p><b>-y</b>, <b>--yaml</b></p> <p>Use YAML format instead of default JSON, ignored for --graph</p><h2>ARGUMENTS</h2>
<p>group</p>
<p>The name of a group in the inventory, relevant when using --graph</p> <h2>INVENTORY</h2>
<p>Ansible stores the hosts it can potentially operate on in an inventory. This can be an YAML file, ini-like file, a script, directory, list, etc. For additional options, see the documentation on &lt;https://docs.ansible.com/&gt;.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables may be specified.</p>
<p>ANSIBLE_INVENTORY -- Override the default ansible inventory sources</p>
<p>ANSIBLE_CONFIG -- Specify override location for the ansible config file</p>
<p>Many more are available for most options in ansible.cfg</p>
<p>For a full list check &lt;https://docs.ansible.com/&gt;. or use the <i>ansible-config</i> command.</p> <h2>FILES</h2>
<p>/etc/ansible/hosts -- Default inventory file</p>
<p>/etc/ansible/ansible.cfg -- Config file, used if present</p>
<p>~/.ansible.cfg -- User config file, overrides the default config if present</p>
<p>./ansible.cfg -- Local config file (in current working directory) assumed to be 'project specific' and overrides the rest if present.</p>
<p>As mentioned above, the ANSIBLE_CONFIG environment variable will override all others.</p> <h2>AUTHOR</h2>
<p>Ansible was originally written by Michael DeHaan.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018 Red Hat, Inc | Ansible. Ansible is released under the terms of the GPLv3 license.</p> <h2>SEE ALSO</h2>
<p><b>ansible</b> (1), <b>ansible-config</b> (1), <b>ansible-console</b> (1), <b>ansible-doc</b> (1), <b>ansible-galaxy</b> (1), <b>ansible-playbook</b> (1), <b>ansible-pull</b> (1), <b>ansible-vault</b> (1)</p>
<p>Extensive documentation is available in the documentation site: &lt;&lt;https://docs.ansible.com&gt;&gt;. IRC and mailing list info can be found in file CONTRIBUTING.md, available in: &lt;&lt;https://github.com/ansible/ansible&gt;&gt;</p>
