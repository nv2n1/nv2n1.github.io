---
title: "pkcstok_admin(1)"
name: "pkcstok_admin"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkcstok_admin/"
description: "pkcstok_admin – utility to administrate token directories of the Opencryptoki token repository."
---

<p>pkcstok_admin – utility to administrate token directories of the Opencryptoki token repository.</p> <h2>SYNOPSIS</h2>
<p>pkcstok_admin command [OPTIONS]</p><p>pkcstok_admin --help|-h pkcstok_admin --version|-v</p><h2>DESCRIPTION</h2>
<p>The <b>pkcstok_admin</b> utility can be used to administrate token directories of the Opencryptoki token repository with proper permissions and owners. By default token directories are owned by the <b>pkcs11</b> group, and every user that is a member of the <b>pkcs11</b> group has access to the token and its token objects (i.e. keys, certificates, etc.).</p>
<p>A token directory can alternatively be owned by a token specific group. Specify the group name with keyword <b>usergroup</b> in the slot definition in the <b>opencryptoki.conf</b> configuration file located in <b>/etc/opencryptoki/</b>. With that, only users that are members of the configured token specific group have access to the token and its token objects. Users that are only members of the <b>pkcs11</b> group, but are not also members of the token specific group do not have access to the token. Users of the token specific group must still also be members of the <b>pkcs11</b> group to be able to use Opencryptoki.</p>
<p>Token specific files are usually stored in <b>/var/lib/opencryptoki/&lt;token-name&gt;/</b>. Additionally token specific lock files are stored in <b>/var/lock/opencryptoki/&lt;token-name&gt;/</b>. Furthermore, a token specific POSIX shared memory segment exists under <b>/dev/shm/</b>. All files and directories within these token specific directories as well as the shared memory segment are owned by the token specific group, or by the <b>pkcs11</b> group if no token specific group has been configured.</p>
<p>The <b>pkcstok_admin</b> utility must be run as <b>root</b>, and the <b>pkcsslotd</b> must be stopped before running this utility.</p>
<p><b>Note:</b> Do not use the <b>pkcstok_admin</b> utility on a <b>TPM token</b>. The <b>TPM token</b> uses a different directory structure, and stores token objects on a per user basis. The <b>pkcstok_admin</b> utility is not capable of setting the owners correctly on such a directory structure. Furthermore, the <b>TPM token</b> is deprecated, because it supports only TPM version 1.2. It does not work with TPM version 2.0.</p> <h2>COMMANDS</h2>
<p>The <b>pkcstok_admin</b> tool supports various commands to administrate token directories.</p> <h3>Creating a new token and its directories</h3>
<p><b>pkcstok_admin</b> <b>create</b> <b>--token</b>|<b>-t</b> <i>TOKNAME</i> [<b>--group</b>|<b>-g</b> <i>GROUP</i>] [<b>--force</b>] [<b>--verbose</b>]</p>
<p>Use the <b>create</b> command to create a new token and its directories.</p>
<p>Use the <b>--token</b>|<b>-t</b> <i>TOKNAME</i> option to specify the name of the token to create. The token name must also be specified in the slot definition in the <b>opencryptoki.conf</b> configuration file located in <b>/etc/opencryptoki/</b> with keyword <b>tokname</b>.</p>
<p>Use the [<b>--group</b>|<b>-g</b> <i>GROUP</i>] option to specify the token specific user group used as group owner of the token directories. If no group is specified, the token directories will be owned by the <b>pkcs11</b> group. If a group is specified, then it must also be specified in the slot definition in the <b>opencryptoki.conf</b> configuration file located in <b>/etc/opencryptoki/</b> with keyword <b>usergroup</b>.</p>
<p>The <b>pkcstok_admin</b> tool prompts for a confirmation before the token directories are created. To omit the prompt, specify the <b>--force</b> option. Use this option with care!</p>
<p>Specify the <b>--verbose</b> option to see more detailed messages about the actions the tool is performing.</p> <h3>Changing the owner of an existing token and its directories</h3>
<p><b>pkcstok_admin</b> <b>chown</b> <b>--token</b>|<b>-t</b> <i>TOKNAME</i> [<b>--group</b>|<b>-g</b> <i>GROUP</i>] [<b>--force</b>] [<b>--verbose</b>]</p>
<p>Use the <b>chown</b> command to change the owner of an existing token and its directories.</p>
<p>Use the <b>--token</b>|<b>-t</b> <i>TOKNAME</i> option to specify the name of the token to change the owner for. The token name is usually specified in the slot definition in the <b>opencryptoki.conf</b> configuration file located in <b>/etc/opencryptoki/</b> with keyword <b>tokname</b>. If the slot definition does not specify a <b>tokname</b> keyword, then a default token name is used, dependent on the token model. The <b>ICA token</b> uses <b>lite</b> as default token name, the <b>CCA token</b> uses <b>ccatok</b>, the <b>Soft token</b> uses <b>swtok</b>, the <b>EP11 token</b> uses <b>ep11tok</b>, the <b>ICSF token</b> uses <b>icsf</b>, and the <b>TPM token</b> (deprecated) uses <b>tpm</b>.</p>
<p>Use the [<b>--group</b>|<b>-g</b> <i>GROUP</i>] option to specify the token specific user group to set as group owner of the token directories. If no group is specified, the token directories will be changed to be owned by the <b>pkcs11</b> group. If a group is specified, then it must also be specified in the slot definition in the <b>opencryptoki.conf</b> configuration file located in <b>/etc/opencryptoki/</b> with keyword <b>usergroup</b>. If no group is specified, then remove the <b>usergroup</b> keyword from the slot definition, or change its value to <b>pkcs11</b>.</p>
<p>The <b>pkcstok_admin</b> tool prompts for a confirmation before the owner of the token directories is changed. To omit the prompt, specify the <b>--force</b> option. Use this option with care!</p>
<p>Specify the <b>--verbose</b> option to see more detailed messages about the actions the tool is performing.</p> <h3>Removing an existing token and its directories</h3>
<p><b>pkcstok_admin</b> <b>remove</b> <b>--token</b>|<b>-t</b> <i>TOKNAME</i> [<b>--force</b>] [<b>--verbose</b>]</p>
<p>Use the <b>remove</b> command to remove an existing token and its directories. This also removes all token objects of that token. Use with care!</p>

<p>Use the <b>--token</b>|<b>-t</b> <i>TOKNAME</i> option to specify the name of the token to remove. You must also remove the corresponding slot definition from the <b>opencryptoki.conf</b> configuration file located in <b>/etc/opencryptoki/</b>. The token name is usually specified in the slot definition in the <b>opencryptoki.conf</b> configuration file. If the slot definition does not specify a <b>tokname</b> keyword, then a default token name is used, dependent on the token model. The <b>ICA token</b> uses <b>lite</b> as default token name, the <b>CCA token</b> uses <b>ccatok</b>, the <b>Soft token</b> uses <b>swtok</b>, the <b>EP11 token</b> uses <b>ep11tok</b>, the <b>ICSF token</b> uses <b>icsf</b>, and the <b>TPM token</b> (deprecated) uses <b>tpm</b>.</p>
<p>The <b>pkcstok_admin</b> tool prompts for a confirmation before the token directories are removed. To omit the prompt, specify the <b>--force</b> option. Use this option with care!</p>
<p>Specify the <b>--verbose</b> option to see more detailed messages about the actions the tool is performing.</p> <h3>Resetting a token to its initial state</h3>
<p><b>pkcstok_admin</b> <b>reset</b> <b>--token</b>|<b>-t</b> <i>TOKNAME</i> [<b>--force</b>] [<b>--verbose</b>]</p>
<p>Use the <b>reset</b> command to reset a token to its initial state. This also resets all PINs and removes all token objects. Use with care!</p>
<p>Resetting a token can be required if you forgot the SO pin, or the SO pin got locked due to too many login attempts using a wrong SO PIN.</p>
<p>Use the <b>--token</b>|<b>-t</b> <i>TOKNAME</i> option to specify the name of the token to reset. The token name is usually specified in the slot definition in the <b>opencryptoki.conf</b> configuration file located in <b>/etc/opencryptoki/</b> with keyword <b>tokname</b>. If the slot definition does not specify a <b>tokname</b> keyword, then a default token name is used, dependent on the token model. The <b>ICA token</b> uses <b>lite</b> as default token name, the <b>CCA token</b> uses <b>ccatok</b>, the <b>Soft token</b> uses <b>swtok</b>, the <b>EP11 token</b> uses <b>ep11tok</b>, the <b>ICSF token</b> uses <b>icsf</b>, and the <b>TPM token</b> (deprecated) uses <b>tpm</b>.</p>
<p>The <b>pkcstok_admin</b> tool prompts for a confirmation before the token is resetted. To omit the prompt, specify the <b>--force</b> option. Use this option with care!</p>
<p>Specify the <b>--verbose</b> option to see more detailed messages about the actions the tool is performing.</p>
<p>After resetting a token, it must be initialized freshly using <b>pkcsconf -I</b>, setting the SO pin using <b>pkcsconf -P</b> and then initializing the USER pin using <b>pkcsconf -uP.</b></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--token</b>|<b>-t <i>TOKNAME</i></b></dt> 
<dd>Specifies the name of the token to operate on. The token name must also be specified in the slot definition in the <b>opencryptoki.conf</b> configuration file located in <b>/etc/opencryptoki/</b> with keyword <b>tokname</b>. If the slot definition does not specify a <b>tokname</b> keyword, then a default token name is used, dependent on the token model. The <b>ICA token</b> uses <b>lite</b> as default token name, the <b>CCA token</b> uses <b>ccatok</b>, the <b>Soft token</b> uses <b>swtok</b>, the <b>EP11 token</b> uses <b>ep11tok</b>, the <b>ICSF token</b> uses <b>icsf</b>, and the <b>TPM token</b> (deprecated) uses <b>tpm</b>.</dd>
</dl><dl> 
<dt><b>--group</b>|<b>-g <i>GROUP</i></b></dt> 
<dd>Specifies the token specific user group used as group owner of the token directories. If this option is omitted, the token directories will be owned by the <b>pkcs11</b> group. If a group is specified, then it must also be specified in the slot definition in the <b>opencryptoki.conf</b> configuration file located in <b>/etc/opencryptoki/</b> with keyword <b>usergroup</b>.</dd>
</dl><dl> 
<dt><b>--force</b>|<b>-f</b></dt> 
<dd>The <b>pkcstok_admin</b> tool prompts for a confirmation before the token directories are created. To omit the prompt, specify this option. Use this with care!</dd>
</dl><dl> 
<dt><b>--verbose</b>|<b>-V</b></dt> 
<dd>Turn on verbose mode to see more detailed messages about the actions the tool is performing.</dd>
</dl><dl> 
<dt><b>--help</b>|<b>-h</b></dt> 
<dd>Prints help for the usage of the <b>pkcstok_admin</b> tool and then exits.</dd>
</dl><dl> 
<dt><b>--version</b>|<b>-v</b></dt> 
<dd>Prints the version of the <b>pkcstok_admin</b> tool and then exits.</dd>
</dl> <h2>FILES</h2> <h3>/var/lib/opencryptoki/&lt;token-name&gt;/</h3>
<p>Contains the token specific data, like the token's master key encrypted with the SO and USER PINs (<b>MK_SO</b> and <b>MK_USER</b>), as well as the non volatile token state data (<b>NVTOK.DAT</b>). Subdirectory <b>TOK_OBJ</b> contains the token objects and an index file (<b>OBJ.IDX</b>).</p> <h3>/var/lock/opencryptoki/&lt;token-name&gt;/</h3>
<p>Contains a token specific lock file (<b>LCK..&lt;tokname&gt;</b>) that is used to synchronize access to the token data across multiple processes.</p>
 <h3>Token specific POSIX shared memory segment under /dev/shm/</h3>
<p>Contains token specific shared state data for tracking updates to token objects done by processes. Its name is derived from the token specific directory under <b>/var/lib/opencryptoki/</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-opencryptoki-conf/">opencryptoki.conf</a></b>(5).</p>
