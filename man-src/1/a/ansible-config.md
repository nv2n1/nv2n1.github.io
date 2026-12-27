---
title: "ansible-config(1)"
name: "ansible-config"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ansible-config/"
description: "ansible-config – View ansible configuration."
---

<p>ansible-config - View ansible configuration.</p> <h2>SYNOPSIS</h2>
<pre><code>usage: ansible-config [-h] [--version] [-v] {list,dump,view,init,validate} ...</code></pre><h2>DESCRIPTION</h2>
<p>Config command line class</p> <h2>COMMON OPTIONS</h2>
<p><b>--version</b></p> <p>show program's version number, config file location, configured module search path, module location, executable location and exit</p><p><b>-h</b>, <b>--help</b></p> <p>show this help message and exit</p><p><b>-v</b>, <b>--verbose</b></p> <p>Causes Ansible to print more debug messages. Adding multiple -v will increase the verbosity, the builtin plugins currently evaluate up to -vvvvvv. A reasonable level to start is -vvv, connection debugging might require -vvvv. This argument may be specified multiple times.</p><h2>ACTIONS</h2> <dl> 
<dt><b><b>list</b></b></dt> 
<dd>list and output available configs <p><b>--format</b> 'FORMAT', <b>-f</b> 'FORMAT'</p> </dd>
</dl> <p>Output format for list</p><p><b>-c</b> 'CONFIG_FILE', <b>--config</b> 'CONFIG_FILE'</p> <p>path to configuration file, defaults to first file found in precedence.</p><p><b>-t</b> 'TYPE', <b>--type</b> 'TYPE'</p> <p>Filter down to a specific plugin type. Defaults to 'all'; use 'base' for the previous behavior.</p><dl> 
<dt><b><b>dump</b></b></dt> 
<dd>Shows the current settings, merges ansible.cfg if specified <p><b>--format</b> 'FORMAT', <b>-f</b> 'FORMAT'</p> </dd>
</dl> <p>Output format for dump</p><p><b>--only-changed</b>, <b>--changed-only</b></p> <p>Only show configurations that have changed from the default</p><p><b>-c</b> 'CONFIG_FILE', <b>--config</b> 'CONFIG_FILE'</p> <p>path to configuration file, defaults to first file found in precedence.</p><p><b>-t</b> 'TYPE', <b>--type</b> 'TYPE'</p> <p>Filter down to a specific plugin type. Defaults to 'all'; use 'base' for the previous behavior.</p><dl> 
<dt><b><b>view</b></b></dt> 
<dd>Displays the current config file <p><b>-c</b> 'CONFIG_FILE', <b>--config</b> 'CONFIG_FILE'</p> </dd>
</dl> <p>path to configuration file, defaults to first file found in precedence.</p><p><b>-t</b> 'TYPE', <b>--type</b> 'TYPE'</p> <p>Filter down to a specific plugin type. Defaults to 'all'; use 'base' for the previous behavior.</p><dl> 
<dt><b><b>init</b></b></dt> 
<dd>Create initial configuration <p><b>--disabled</b></p> </dd>
</dl> <p>Prefixes all entries with a comment character to disable them</p><p><b>--format</b> 'FORMAT', <b>-f</b> 'FORMAT'</p> <p>Output format for init</p><p><b>-c</b> 'CONFIG_FILE', <b>--config</b> 'CONFIG_FILE'</p> <p>path to configuration file, defaults to first file found in precedence.</p><p><b>-t</b> 'TYPE', <b>--type</b> 'TYPE'</p> <p>Filter down to a specific plugin type. Defaults to 'all'; use 'base' for the previous behavior.</p><p><b>validate</b></p> <p><b>--format</b> 'FORMAT', <b>-f</b> 'FORMAT'</p>
<p>Output format for init</p><p><b>-c</b> 'CONFIG_FILE', <b>--config</b> 'CONFIG_FILE'</p> <p>path to configuration file, defaults to first file found in precedence.</p><p><b>-t</b> 'TYPE', <b>--type</b> 'TYPE'</p> <p>Filter down to a specific plugin type. Defaults to 'all'; use 'base' for the previous behavior.</p><h2>ENVIRONMENT</h2>
<p>The following environment variables may be specified.</p>
<p>ANSIBLE_CONFIG -- Specify override location for the ansible config file</p>
<p>Many more are available for most options in ansible.cfg</p>
<p>For a full list check &lt;https://docs.ansible.com/&gt;. or use the <i>ansible-config</i> command.</p> <h2>FILES</h2>
<p>/etc/ansible/ansible.cfg -- Config file, used if present</p>
<p>~/.ansible.cfg -- User config file, overrides the default config if present</p>
<p>./ansible.cfg -- Local config file (in current working directory) assumed to be 'project specific' and overrides the rest if present.</p>
<p>As mentioned above, the ANSIBLE_CONFIG environment variable will override all others.</p> <h2>AUTHOR</h2>
<p>Ansible was originally written by Michael DeHaan.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018 Red Hat, Inc | Ansible. Ansible is released under the terms of the GPLv3 license.</p> <h2>SEE ALSO</h2>
<p><b>ansible</b> (1), <b>ansible-console</b> (1), <b>ansible-doc</b> (1), <b>ansible-galaxy</b> (1), <b>ansible-inventory</b> (1), <b>ansible-playbook</b> (1), <b>ansible-pull</b> (1), <b>ansible-vault</b> (1)</p>
<p>Extensive documentation is available in the documentation site: &lt;&lt;https://docs.ansible.com&gt;&gt;. IRC and mailing list info can be found in file CONTRIBUTING.md, available in: &lt;&lt;https://github.com/ansible/ansible&gt;&gt;</p>
