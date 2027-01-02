---
title: "oidc-gen(1)"
name: "oidc-gen"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oidc-gen/"
description: "oidc-gen – generates account configurations for oidc-agent"
---

<p>oidc-gen – generates account configurations for oidc-agent</p> <h2>SYNOPSIS</h2>
<pre><code>oidc-gen [OPTION...] [ACCOUNT_SHORTNAME]</code></pre><h2>DESCRIPTION</h2>
<p>oidc-gen <b>--</b> A tool for generating oidc account configurations which can be used by oidc-add</p>
<dl> 
 
<dd>Managing account configurations</dd>
</dl>
<dl> 
<dt><b>-d</b>, <b>--delete</b></dt> 
<dd>Delete configuration for the given account</dd> 
<dt><b>-l</b>, <b>--accounts</b></dt> 
<dd>Prints a list of all configured account configurations. Same as oidc-add <b>-l</b></dd> 
<dt><b>-p</b>, <b>--print</b>=<i>FILE</i></dt> 
<dd>Prints the decrypted content of FILE. FILE can be an absolute path or the name of a file placed in oidc-dir (e.g. an account configuration short name)</dd> 
<dt><b>--reauthenticate</b></dt> 
<dd>Used to update an existing account configuration file with a new refresh token. Can be used if no other metadata should be changed.</dd> 
<dt><b>--rename</b>=<i>NEW_SHORTNAME</i> Used to rename an existing account configuration</dt> 
<dd>file.</dd> 
<dt><b>-u</b>, <b>--update</b>=<i>FILE</i></dt> 
<dd>Decrypts and reencrypts the content for FILE. This might update the file format and encryption. FILE can be an absolute path or the name of a file placed in oidc-dir (e.g. an account configuration short name).</dd>
<dd>Generating a new account configuration:</dd></dl>
<dl> 
<dt><b>--client-id</b>=<i>CLIENT_ID</i></dt> 
<dd>Use CLIENT_ID as client id. Requires an already registered client. Implicitly sets '-m'.</dd> 
<dt><b>--client-secret</b>=<i>CLIENT_SECRET</i></dt> 
<dd>Use CLIENT_SECRET as client secret. Requires an already registered client.</dd> 
<dt><b>-f</b>, <b>--file</b>=<i>FILE</i></dt> 
<dd>Reads the client configuration from FILE. Implicitly sets <b>-m</b></dd> 
<dt><b>--iss</b>=<i>ISSUER_URL</i>, <b>--issuer</b>=<i>ISSUER_URL</i></dt> 
<dd>Set ISSUER_URL as the issuer url to be used.</dd> 
<dt><b>-m</b>, <b>--manual</b></dt> 
<dd>Does not use Dynamic Client Registration. Client has to be manually registered beforehand</dd> 
<dt><b>--no-save</b></dt> 
<dd>Do not save any configuration files (meaning as soon as the agent stops, nothing will be saved)</dd> 
<dt><b>--port</b>=<i>PORT</i></dt> 
<dd>Use this port in the local redirect uri. Shorter way to pass redirect uris compared to '--redirect-uri'. Option can be used multiple times to provide additional backup ports.</dd> 
<dt><b>--pub</b></dt> 
<dd>Uses a public client defined in the publicclient.conf file.</dd> 
<dt><b>--redirect-uri</b>=<i>URI</i>, <b>--redirect-url</b>=<i>URI</i></dt> 
<dd>Use URI as redirect URI. Can be a space separated list. The redirect uri must follow the format http://localhost:&lt;port&gt;[/*] or edu.kit.data.oidc-agent:/&lt;anything&gt;</dd> 
<dt><b>--scope</b>=<i>SCOPE</i></dt> 
<dd>Set SCOPE as the scope to be used. Multiple scopes can be provided as a space separated list or by using the option multiple times. Use 'max' to use all available scopes for this provider.</dd> 
<dt><b>--scope-all</b>, <b>--scope-max</b></dt> 
<dd>Use all available scopes for this provider. Same as using '--scope=max'</dd>
<dd>Generating a new account configuration - Advanced:</dd></dl>
<dl> 
<dt><b>--at</b>=<i>ACCESS_TOKEN</i>, <b>--access-token</b>=<i>ACCESS_TOKEN</i></dt> 
<dd>Use ACCESS_TOKEN for authorization for authorization at the registration endpoint.</dd> 
<dt><b>--aud</b>=<i>AUDIENCE</i>, <b>--audience</b>=<i>AUDIENCE</i></dt> 
<dd>Limit issued tokens to the specified AUDIENCE. Multiple audiences can be specified separated by space.</dd> 
<dt><b>--cnid</b>=<i>IDENTIFIER</i>, <b>--client-name-identifier</b>=<i>IDENTIFIER</i></dt> 
<dd>Additional identifier used in the client name to distinguish clients on different machines with the same short name, e.g. the host name</dd> 
<dt><b>--cp</b>=<i>FILE</i>, <b>--cert-path</b>=<i>FILE</i>, <b>--cert-file</b>=<i>FILE</i></dt> 
<dd>FILE is the path to a CA bundle file that will be used with TLS communication</dd> 
<dt><b>--dae</b>=<i>ENDPOINT_URI</i>, <b>--device-authorization-endpoint</b>=<i>ENDPOINT_URI</i></dt> 
<dd>Use this uri as device authorization endpoint</dd> 
<dt><b>--only-at</b></dt> 
<dd>When using this option, oidc-gen will print an access token instead of creating a new account configuration. No account configuration file is created. This option does not work with dynamic client registration, but it does work with preregistered public clients.</dd> 
<dt><b>--op-password</b>=<i>PASSWORD</i> Use PASSWORD in the password flow. Requires</dt> 
<dd>'--flow=password' to be set.</dd> 
<dt><b>--op-username</b>=<i>USERNAME</i> Use USERNAME in the password flow. Requires</dt> 
<dd>'--flow=password' to be set.</dd> 
<dt><b>--rt</b>=<i>REFRESH_TOKEN</i>, <b>--refresh-token</b>=<i>REFRESH_TOKEN</i></dt> 
<dd>Use REFRESH_TOKEN as the refresh token in the refresh flow instead of using another flow. Implicitly sets <b>--flow</b>=<i>refresh</i></dd> 
<dt><b>--rt-env</b>[=<i>OIDC_REFRESH_TOKEN</i>], <b>--refresh-token-env</b>[=<i>OIDC_REFRESH_TOKEN</i>]</dt> 
<dd>Like <b>--rt</b> but reads the REFRESH_TOKEN from the passed environment variable (default: OIDC_REFRESH_TOKEN)</dd> 
<dt><b>-w</b>, <b>--flow</b>=<i>code</i>|device|password|refresh</dt> 
<dd>Specifies the OIDC flow to be used. Option can be used multiple times to allow different flows and express priority.</dd>
<dd>Advanced:</dd></dl>
<dl> 
<dt><b>--codeExchange</b>=<i>URI</i></dt> 
<dd>Uses URI to complete the account configuration generation process. URI must be a full url to which you were redirected after the authorization code flow.</dd> 
<dt><b>--confirm-default</b></dt> 
<dd>Confirms all confirmation prompts with the default value.</dd> 
<dt><b>--confirm-no</b></dt> 
<dd>Confirms all confirmation prompts with no.</dd> 
<dt><b>--confirm-yes</b></dt> 
<dd>Confirms all confirmation prompts with yes.</dd> 
<dt><b>--no-scheme</b></dt> 
<dd>This option applies only when the authorization code flow is used. oidc-agent will not use a custom uri scheme redirect.</dd> 
<dt><b>--no-url-call</b></dt> 
<dd>Does not automatically open the authorization url in a browser.</dd> 
<dt><b>--no-webserver</b></dt> 
<dd>This option applies only when the authorization code flow is used. oidc-agent will not start a webserver. Redirection to oidc-gen through a custom uri scheme redirect uri and 'manual' redirect is possible.</dd> 
<dt><b>--prompt</b>=<i>cli</i>|gui|none</dt> 
<dd>Change the mode how oidc-gen should prompt for information. The default is 'cli'.</dd> 
<dt><b>--pw-cmd</b>=<i>CMD</i></dt> 
<dd>Command from which oidc-gen can read the encryption password, instead of prompting the user</dd> 
<dt><b>--pw-env</b>[=<i>OIDC_ENCRYPTION_PW</i>]</dt> 
<dd>Reads the encryption password from the passed environment variable (default: OIDC_ENCRYPTION_PW), instead of prompting the user</dd> 
<dt><b>--pw-file</b>=<i>FILE</i></dt> 
<dd>Uses the first line of FILE as the encryption password.</dd> 
<dt><b>--pw-gpg</b>=<i>KEY_ID</i>, <b>--pw-pgp</b>=<i>KEY_ID</i>, <b>--gpg</b>=<i>KEY_ID</i>, <b>--pgp</b>=<i>KEY_ID</i></dt> 
<dd>Uses the passed GPG KEY for encryption</dd> 
<dt><b>--pw-prompt</b>=<i>cli</i>|gui</dt> 
<dd>Change the mode how oidc-gen should prompt for passwords. The default is 'cli'.</dd> 
<dt><b>--seccomp</b></dt> 
<dd>Enables seccomp system call filtering; allowing only predefined system calls.</dd>
<dd>Internal options:</dd></dl>
<dl> 
<dt><b>--state</b>=<i>STATE</i></dt> 
<dd>Only for internal usage. Uses STATE to get the associated account config</dd>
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
<p>~/.config/oidc-agent or ~/.oidc-agent</p>
<p>oidc-gen reads and writes account and client configurations in this directory.</p>
<p>/etc/oidc-agent/issuer.config</p>
<p>This file is used by oidc-gen to give a list of possible issuer urls. The user should not edit this file. It might be overwritten when updating oidc-agent. To specify additional issuer urls the user can use the issuer.config located in the oidc-directory.</p>
<p>~/.config/oidc-agent/issuer.config or ~/.oidc-agent/issuer.config</p>
<p>This file (combined with /etc/oidc-agent/issuer.config) is used by oidc-gen to give a list of possible issuer urls. The user can add additional issuer urls to this list (one url per line).</p> <h2>EXAMPLES</h2>
<pre>oidc-gen example</pre>
<p>Generates new account configuration with name 'example' using dynamic client registration.</p>

<pre>oidc-gen example -m</pre>
<p>Generates new account configuration with name 'example' NOT using dynamic client registration.</p>

<pre>oidc-gen example -f ~/.config/oidc-agent/example.com_2018-01-31_f34a.clientconfig</pre>
<p>Generates new account configuration using the client configuration stored in ~/.config/oidc-agent/example.com_2018-01-31_f34a.clientconfig</p>

<pre>oidc-gen example --at=token1234</pre>
<p>Generates new account configuration with name 'example' using dynamic client registration. The access token 'token1234' is used for authorization at the (protected) registration endpoint.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;https://github.com/indigo-dc/oidc-agent/issues&gt; <br/> Subscribe to our mailing list to receive important updates about oidc-agent: &lt;https://www.lists.kit.edu/sympa/subscribe/oidc-agent-user&gt;.</p> <h2>SEE ALSO</h2>
<p>oidc-agent(1), oidc-add(1), oidc-token(1)</p>
<p>Low-traffic mailing list with updates such as critical security incidents and new releases: https://www.lists.kit.edu/sympa/subscribe/oidc-agent-user</p>
<p>Full documentation can be found at https://indigo-dc.gitbooks.io/oidc-agent/user/oidc-gen</p>
