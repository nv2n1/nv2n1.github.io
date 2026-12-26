---

title: "ansible-vault(1)"
name: "ansible-vault"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ansible-vault/"
description: "ansible-vault – encryption/decryption utility for Ansible data files"
---

<p>ansible-vault - encryption/decryption utility for Ansible data files</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>usage: ansible-vault [-h] [--version] [-v]</b></dt> 
<dd>{create,decrypt,edit,view,encrypt,encrypt_string,rekey} ...</dd>
</dl><h2>DESCRIPTION</h2>
<p>can encrypt any structured data file used by Ansible. This can include <i>group_vars/</i> or <i>host_vars/</i> inventory variables, variables loaded by <i>include_vars</i> or <i>vars_files</i>, or variable files passed on the ansible-playbook command line with <i>-e @file.yml</i> or <i>-e</i> <i>@file.json</i>. Role variables and defaults are also included!</p>
<p>Because Ansible tasks, handlers, and other objects are data, these can also be encrypted with vault. If you'd like to not expose what variables you are using, you can keep an individual task file entirely encrypted.</p> <h2>COMMON OPTIONS</h2>
<p><b>--version</b></p> <p>show program's version number, config file location, configured module search path, module location, executable location and exit</p><p><b>-h</b>, <b>--help</b></p> <p>show this help message and exit</p><p><b>-v</b>, <b>--verbose</b></p> <p>Causes Ansible to print more debug messages. Adding multiple -v will increase the verbosity, the builtin plugins currently evaluate up to -vvvvvv. A reasonable level to start is -vvv, connection debugging might require -vvvv. This argument may be specified multiple times.</p><h2>ACTIONS</h2> <dl> 
<dt><b><b>create</b></b></dt> 
<dd>create and open a file in an editor that will be encrypted with the provided vault secret when closed <p><b>--encrypt-vault-id</b> 'ENCRYPT_VAULT_ID'</p> </dd>
</dl> <p>the vault id used to encrypt (required if more than one vault-id is provided)</p><p><b>--skip-tty-check</b></p> <p>allows editor to be opened when no tty attached</p><p><b>--vault-id</b></p> <p>the vault identity to use. This argument may be specified multiple times.</p><p><b>--vault-password-file</b>, <b>--vault-pass-file</b></p> <p>vault password file</p><p><b>-J</b>, <b>--ask-vault-password</b>, <b>--ask-vault-pass</b></p> <p>ask for vault password</p><dl> 
<dt><b><b>decrypt</b></b></dt> 
<dd>decrypt the supplied file using the provided vault secret <p><b>--output</b> 'OUTPUT_FILE'</p> </dd>
</dl> <p>output file name for encrypt or decrypt; use - for stdout</p><p><b>--vault-id</b></p> <p>the vault identity to use. This argument may be specified multiple times.</p><p><b>--vault-password-file</b>, <b>--vault-pass-file</b></p> <p>vault password file</p><p><b>-J</b>, <b>--ask-vault-password</b>, <b>--ask-vault-pass</b></p> <p>ask for vault password</p><dl> 
<dt><b><b>edit</b></b></dt> 
<dd>open and decrypt an existing vaulted file in an editor, that will be encrypted again when closed <p><b>--encrypt-vault-id</b> 'ENCRYPT_VAULT_ID'</p> </dd>
</dl> <p>the vault id used to encrypt (required if more than one vault-id is provided)</p><p><b>--vault-id</b></p> <p>the vault identity to use. This argument may be specified multiple times.</p><p><b>--vault-password-file</b>, <b>--vault-pass-file</b></p> <p>vault password file</p><p><b>-J</b>, <b>--ask-vault-password</b>, <b>--ask-vault-pass</b></p> <p>ask for vault password</p><dl> 
<dt><b><b>view</b></b></dt> 
<dd>open, decrypt and view an existing vaulted file using a pager using the supplied vault secret <p><b>--vault-id</b></p> </dd>
</dl> <p>the vault identity to use. This argument may be specified multiple times.</p><p><b>--vault-password-file</b>, <b>--vault-pass-file</b></p> <p>vault password file</p><p><b>-J</b>, <b>--ask-vault-password</b>, <b>--ask-vault-pass</b></p> <p>ask for vault password</p><dl> 
<dt><b><b>encrypt</b></b></dt> 
<dd>encrypt the supplied file using the provided vault secret <p><b>--encrypt-vault-id</b> 'ENCRYPT_VAULT_ID'</p> </dd>
</dl> <p>the vault id used to encrypt (required if more than one vault-id is provided)</p><p><b>--output</b> 'OUTPUT_FILE'</p> <p>output file name for encrypt or decrypt; use - for stdout</p><p><b>--vault-id</b></p> <p>the vault identity to use. This argument may be specified multiple times.</p><p><b>--vault-password-file</b>, <b>--vault-pass-file</b></p> <p>vault password file</p><p><b>-J</b>, <b>--ask-vault-password</b>, <b>--ask-vault-pass</b></p> <p>ask for vault password</p><dl> 
<dt><b><b>encrypt_string</b></b></dt> 
<dd>encrypt the supplied string using the provided vault secret <p><b>--encrypt-vault-id</b> 'ENCRYPT_VAULT_ID'</p> </dd>
</dl> <p>the vault id used to encrypt (required if more than one vault-id is provided)</p><p><b>--output</b> 'OUTPUT_FILE'</p> <p>output file name for encrypt or decrypt; use - for stdout</p><p><b>--show-input</b></p> <p>Do not hide input when prompted for the string to encrypt</p><p><b>--stdin-name</b> 'ENCRYPT_STRING_STDIN_NAME'</p> <p>Specify the variable name for stdin</p><p><b>--vault-id</b></p> <p>the vault identity to use. This argument may be specified multiple times.</p><p><b>--vault-password-file</b>, <b>--vault-pass-file</b></p> <p>vault password file</p><p><b>-J</b>, <b>--ask-vault-password</b>, <b>--ask-vault-pass</b></p> <p>ask for vault password</p><p><b>-n</b>, <b>--name</b></p> <p>Specify the variable name. This argument may be specified multiple times.</p><p><b>-p</b>, <b>--prompt</b></p> <p>Prompt for the string to encrypt</p><dl> 
<dt><b><b>rekey</b></b></dt> 
<dd>re-encrypt a vaulted file with a new secret, the previous secret is required <p><b>--encrypt-vault-id</b> 'ENCRYPT_VAULT_ID'</p> </dd>
</dl> <p>the vault id used to encrypt (required if more than one vault-id is provided)</p><p><b>--new-vault-id</b> 'NEW_VAULT_ID'</p> <p>the new vault identity to use for rekey</p><p><b>--new-vault-password-file</b> 'NEW_VAULT_PASSWORD_FILE'</p> <p>new vault password file for rekey</p><p><b>--vault-id</b></p> <p>the vault identity to use. This argument may be specified multiple times.</p><p><b>--vault-password-file</b>, <b>--vault-pass-file</b></p> <p>vault password file</p><p><b>-J</b>, <b>--ask-vault-password</b>, <b>--ask-vault-pass</b></p> <p>ask for vault password</p><h2>ENVIRONMENT</h2>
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
<p><b>ansible</b> (1), <b>ansible-config</b> (1), <b>ansible-console</b> (1), <b>ansible-doc</b> (1), <b>ansible-galaxy</b> (1), <b>ansible-inventory</b> (1), <b>ansible-playbook</b> (1), <b>ansible-pull</b> (1),</p>
<p>Extensive documentation is available in the documentation site: &lt;&lt;https://docs.ansible.com&gt;&gt;. IRC and mailing list info can be found in file CONTRIBUTING.md, available in: &lt;&lt;https://github.com/ansible/ansible&gt;&gt;</p>
