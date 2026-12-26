---

title: "ansible-doc(1)"
name: "ansible-doc"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ansible-doc/"
description: "ansible-doc – plugin documentation tool"
---

<p>ansible-doc - plugin documentation tool</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>usage: ansible-doc [-h] [--version] [-v] [-M MODULE_PATH]</b></dt> 
<dd>[--playbook-dir BASEDIR] [-t {become,cache,callback,cliconf,connection,httpapi,inventory,lookup,netconf,shell,vars,module,strategy,test,filter,role,keyword}] [-j] [-r ROLES_PATH] [-e ENTRY_POINT | -s | -F | -l | --metadata-dump] [--no-fail-on-errors] [plugin ...]</dd>
</dl><h2>DESCRIPTION</h2>
<p>displays information on modules installed in Ansible libraries. It displays a terse listing of plugins and their short descriptions, provides a printout of their DOCUMENTATION strings, and it can create a short &quot;snippet&quot; which can be pasted into a playbook.</p> <h2>COMMON OPTIONS</h2> <p>Plugin</p><p><b>--metadata-dump</b></p> <p><b>For internal use only</b> Dump json metadata for all entries, ignores other options.</p><p><b>--no-fail-on-errors</b></p> <p><b>For internal use only</b> Only used for --metadata-dump. Do not fail on errors. Report the error message in the JSON instead.</p><p><b>--playbook-dir</b> 'BASEDIR'</p> <p>Since this tool does not use playbooks, use this as a substitute playbook directory. This sets the relative path for many features including roles/ group_vars/ etc.</p><p><b>--version</b></p> <p>show program's version number, config file location, configured module search path, module location, executable location and exit</p><p><b>-F</b>, <b>--list_files</b></p> <p>Show plugin names and their source files without summaries (implies --list). A supplied argument will be used for filtering, can be a namespace or full collection name.</p><p><b>-M</b>, <b>--module-path</b></p> <p>prepend colon-separated path(s) to module library (default={{ ANSIBLE_HOME ~ &quot;/plugins/modules:/usr/share/ansible/plugins/modules&quot; }}). This argument may be specified multiple times.</p><p><b>-e</b> 'ENTRY_POINT', <b>--entry-point</b> 'ENTRY_POINT'</p> <p>Select the entry point for role(s).</p><p><b>-h</b>, <b>--help</b></p> <p>show this help message and exit</p><p><b>-j</b>, <b>--json</b></p> <p>Change output into json format.</p><p><b>-l</b>, <b>--list</b></p> <p>List available plugins. A supplied argument will be used for filtering, can be a namespace or full collection name.</p><p><b>-r</b>, <b>--roles-path</b></p> <p>The path to the directory containing your roles. This argument may be specified multiple times.</p><p><b>-s</b>, <b>--snippet</b></p> <p>Show playbook snippet for these plugin types: inventory, lookup, module</p><p><b>-t</b> 'TYPE', <b>--type</b> 'TYPE'</p> <p>Choose which plugin type (defaults to &quot;module&quot;). Available plugin types are : ('become', 'cache', 'callback', 'cliconf', 'connection', 'httpapi', 'inventory', 'lookup', 'netconf', 'shell', 'vars', 'module', 'strategy', 'test', 'filter', 'role', 'keyword')</p><p><b>-v</b>, <b>--verbose</b></p> <p>Causes Ansible to print more debug messages. Adding multiple -v will increase the verbosity, the builtin plugins currently evaluate up to -vvvvvv. A reasonable level to start is -vvv, connection debugging might require -vvvv. This argument may be specified multiple times.</p><h2>ENVIRONMENT</h2>
<p>The following environment variables may be specified.</p>
<p>ANSIBLE_LIBRARY -- Override the default ansible module library path</p>
<p>ANSIBLE_CONFIG -- Specify override location for the ansible config file</p>
<p>Many more are available for most options in ansible.cfg</p>
<p>For a full list check &lt;https://docs.ansible.com/&gt;. or use the <i>ansible-config</i> command.</p> <h2>FILES</h2>
<p>/etc/ansible/ansible.cfg -- Config file, used if present</p>
<p>~/.ansible.cfg -- User config file, overrides the default config if present</p>
<p>./ansible.cfg -- Local config file (in current working directory) assumed to be 'project specific' and overrides the rest if present.</p>
<p>As mentioned above, the ANSIBLE_CONFIG environment variable will override all others.</p> <h2>AUTHOR</h2>
<p>Ansible was originally written by Michael DeHaan.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018 Red Hat, Inc | Ansible. Ansible is released under the terms of the GPLv3 license.</p> <h2>SEE ALSO</h2>
<p><b>ansible</b> (1), <b>ansible-config</b> (1), <b>ansible-console</b> (1), <b>ansible-galaxy</b> (1), <b>ansible-inventory</b> (1), <b>ansible-playbook</b> (1), <b>ansible-pull</b> (1), <b>ansible-vault</b> (1)</p>
<p>Extensive documentation is available in the documentation site: &lt;&lt;https://docs.ansible.com&gt;&gt;. IRC and mailing list info can be found in file CONTRIBUTING.md, available in: &lt;&lt;https://github.com/ansible/ansible&gt;&gt;</p>
