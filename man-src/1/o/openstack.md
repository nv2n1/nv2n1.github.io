---

title: "openstack(1)"
name: "openstack"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openstack/"
description: "openstack – OpenStack Command Line Client"
---

<p>openstack – OpenStack Command Line Client</p>
<p>OpenStack Command Line</p> <h2>SYNOPSIS</h2>
<p>openstack [&lt;global-options&gt;] &lt;command&gt; [&lt;command-arguments&gt;]</p><p>openstack help &lt;command&gt;</p><p>openstack --help</p><h2>DESCRIPTION</h2>
<p><b>openstack</b> provides a common command-line interface to OpenStack APIs. It is generally equivalent to the CLIs provided by the OpenStack project client libraries, but with a distinct and consistent command structure.</p> <h2>AUTHENTICATION METHODS</h2>
<p><b>openstack</b> uses a similar authentication scheme as the OpenStack project CLIs, with the credential information supplied either as environment variables or as options on the command line. The primary difference is the use of 'project' in the name of the options <b>OS_PROJECT_NAME</b>/<b>OS_PROJECT_ID</b> over the old tenant-based names.</p> 
<pre>export OS_AUTH_URL=&lt;url-to-openstack-identity&gt;
export OS_PROJECT_NAME=&lt;project-name&gt;
export OS_USERNAME=&lt;user-name&gt;
export OS_PASSWORD=&lt;password&gt;  # (optional)
</pre>
<p><b>openstack</b> can use different types of authentication plugins provided by the keystoneclient library. The following default plugins are available:</p> <ul> <li><b>token</b>: Authentication with a token</li> <li><b>password</b>: Authentication with a username and a password</li> <li><b>openid</b> : Authentication using the protocol OpenID Connect</li>
</ul><p>Refer to the keystoneclient library documentation for more details about these plugins and their options, and for a complete list of available plugins. Please bear in mind that some plugins might not support all of the functionalities of <b>openstack</b>; for example the v3unscopedsaml plugin can deliver only unscoped tokens, some commands might not be available through this authentication method.</p>
<p>Additionally, it is possible to use Keystone's service token to authenticate, by setting the options <b>--os-token</b> and <b>--os-endpoint</b> (or the environment variables <b>OS_TOKEN</b> and <b>OS_ENDPOINT</b> respectively). This method takes precedence over authentication plugins.</p>
<p><b>Note:</b></p> <p>To use the <b>v3unscopedsaml</b> method, the lxml package will need to be installed.</p><h3>AUTHENTICATION USING FEDERATION</h3>
<p>To use federated authentication, your configuration file needs the following:</p> 
<pre>export OS_PROJECT_NAME=&lt;project-name&gt;
export OS_PROJECT_DOMAIN_NAME=&lt;project-domain-name&gt;
export OS_AUTH_URL=&lt;url-to-openstack-identity&gt;
export OS_IDENTITY_API_VERSION=3
export OS_AUTH_PLUGIN=openid
export OS_AUTH_TYPE=v3oidcpassword
export OS_USERNAME=&lt;username-in-idp&gt;
export OS_PASSWORD=&lt;password-in-idp&gt;
export OS_IDENTITY_PROVIDER=&lt;the-desired-idp&gt;
export OS_CLIENT_ID=&lt;the-client-id-configured-in-the-idp&gt;
export OS_CLIENT_SECRET=&lt;the-client-secred-configured-in-the-idp&gt;
export OS_OPENID_SCOPE=&lt;the-scopes-of-desired-attributes-to-claim-from-idp&gt;
export OS_PROTOCOL=&lt;the-protocol-used-in-the-apache2-oidc-proxy&gt;
export OS_ACCESS_TOKEN_TYPE=&lt;the-access-token-type-used-by-your-idp&gt;
export OS_DISCOVERY_ENDPOINT=&lt;the-well-known-endpoint-of-the-idp&gt;
export OS_ACCESS_TOKEN_ENDPOINT=&lt;the-idp-access-token-url&gt;
</pre>
<h2>OPTIONS</h2>
<p><b>openstack</b> takes global options that control overall behaviour and command-specific options that control the command operation. Most global options have a corresponding environment variable that may also be used to set the value. If both are present, the command-line option takes priority. The environment variable names are derived from the option name by dropping the leading dashes ('--'), converting each embedded dash ('-') to an underscore ('_'), and converting to upper case.</p>
<p><b>openstack</b> recognizes the following global options:</p> <dl> 
<dt><b>--os-cloud &lt;cloud-name&gt;</b></dt> 
<dd><b>openstack</b> will look for a <b>clouds.yaml</b> file that contains a cloud configuration to use for authentication. See CLOUD CONFIGURATION below for more information.</dd>
</dl><dl> 
<dt><b>--os-auth-type &lt;auth-type&gt;</b></dt> 
<dd>The authentication plugin type to use when connecting to the Identity service. <p>If this option is not set, <b>openstack</b> will attempt to guess the authentication method to use based on the other options.</p> <p>If this option is set, its version must match <b>--os-identity-api-version</b></p> </dd>
</dl><dl> 
<dt><b>--os-auth-url &lt;auth-url&gt;</b></dt> 
<dd>Authentication URL</dd>
</dl><dl> 
<dt><b>--os-endpoint &lt;service-url&gt;</b></dt> 
<dd>Service ENDPOINT, when using a service token for authentication</dd>
</dl><dl> 
<dt><b>--os-domain-name &lt;auth-domain-name&gt;</b></dt> 
<dd>Domain-level authorization scope (by name)</dd>
</dl><dl> 
<dt><b>--os-domain-id &lt;auth-domain-id&gt;</b></dt> 
<dd>Domain-level authorization scope (by ID)</dd>
</dl><dl> 
<dt><b>--os-project-name &lt;auth-project-name&gt;</b></dt> 
<dd>Project-level authentication scope (by name)</dd>
</dl><dl> 
<dt><b>--os-project-id &lt;auth-project-id&gt;</b></dt> 
<dd>Project-level authentication scope (by ID)</dd>
</dl><dl> 
<dt><b>--os-project-domain-name &lt;auth-project-domain-name&gt;</b></dt> 
<dd>Domain name containing project</dd>
</dl><dl> 
<dt><b>--os-project-domain-id &lt;auth-project-domain-id&gt;</b></dt> 
<dd>Domain ID containing project</dd>
</dl><dl> 
<dt><b>--os-username &lt;auth-username&gt;</b></dt> 
<dd>Authentication username</dd>
</dl><dl> 
<dt><b>--os-password &lt;auth-password&gt;</b></dt> 
<dd>Authentication password</dd>
</dl><dl> 
<dt><b>--os-token &lt;token&gt;</b></dt> 
<dd>Authenticated token or service token</dd>
</dl><dl> 
<dt><b>--os-user-domain-name &lt;auth-user-domain-name&gt;</b></dt> 
<dd>Domain name containing user</dd>
</dl><dl> 
<dt><b>--os-user-domain-id &lt;auth-user-domain-id&gt;</b></dt> 
<dd>Domain ID containing user</dd>
</dl><dl> 
<dt><b>--os-trust-id &lt;trust-id&gt;</b></dt> 
<dd>ID of the trust to use as a trustee user</dd>
</dl><dl> 
<dt><b>--os-default-domain &lt;auth-domain&gt;</b></dt> 
<dd>Default domain ID (Default: 'default')</dd>
</dl><dl> 
<dt><b>--os-region-name &lt;auth-region-name&gt;</b></dt> 
<dd>Authentication region name</dd>
</dl><dl> 
<dt><b>--os-cacert &lt;ca-bundle-file&gt;</b></dt> 
<dd>CA certificate bundle file</dd>
</dl><dl> 
<dt><b>--verify` | :option:`--insecure</b></dt> 
<dd>Verify or ignore server certificate (default: verify)</dd>
</dl><dl> 
<dt><b>--os-cert &lt;certificate-file&gt;</b></dt> 
<dd>Client certificate bundle file</dd>
</dl><dl> 
<dt><b>--os-key &lt;key-file&gt;</b></dt> 
<dd>Client certificate key file</dd>
</dl><dl> 
<dt><b>--os-identity-api-version &lt;identity-api-version&gt;</b></dt> 
<dd>Identity API version (Default: 2.0)</dd>
</dl><dl> 
<dt><b>--os-XXXX-api-version &lt;XXXX-api-version&gt;</b></dt> 
<dd>Additional API version options will be available depending on the installed API libraries.</dd>
</dl><dl> 
<dt><b>--os-interface &lt;interface&gt;</b></dt> 
<dd>Interface type. Valid options are <i>public</i>, <i>admin</i> and <i>internal</i>.</dd>
</dl><p><b>Note:</b></p> <p>If you switch to openstackclient from project specified clients, like: novaclient, neutronclient and so on, please use <i>--os-interface</i> instead of <i>--os-endpoint-type</i>.</p><dl> 
<dt><b>--os-profile &lt;hmac-key&gt;</b></dt> 
<dd>Performance profiling HMAC key for encrypting context data <p>This key should be the value of one of the HMAC keys defined in the configuration files of OpenStack services to be traced.</p> </dd>
</dl><dl> 
<dt><b>--os-beta-command</b></dt> 
<dd>Enable beta commands which are subject to change</dd>
</dl><dl> 
<dt><b>--log-file &lt;LOGFILE&gt;</b></dt> 
<dd>Specify a file to log output. Disabled by default.</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Increase verbosity of output. Can be repeated.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress output except warnings and errors</dd>
</dl><dl> 
<dt><b>--debug</b></dt> 
<dd>Show tracebacks on errors and set verbosity to debug</dd>
</dl><dl> 
<dt><b>--help</b></dt> 
<dd>Show help message and exit</dd>
</dl><dl> 
<dt><b>--timing</b></dt> 
<dd>Print API call timing information</dd>
</dl><h2>COMMANDS</h2>
<p>To get a list of the available commands:</p> 
<pre>openstack --help
</pre>
<p>To get a description of a specific command:</p> 
<pre>openstack help &lt;command&gt;
</pre>
<p>Note that the set of commands shown will vary depending on the API versions that are in effect at that time. For example, to force the display of the Identity v3 commands:</p> 
<pre>openstack --os-identity-api-version 3 --help
</pre>
<dl> 
<dt><b>complete</b></dt> 
<dd>Print the bash completion functions for the current command set.</dd>
</dl><dl> 
<dt><b>help &lt;command&gt;</b></dt> 
<dd>Print help for an individual command</dd>
</dl><p>Additional information on the OpenStackClient command structure and arguments is available in the OpenStackClient Commands &lt;https://wiki.openstack.org/wiki/OpenStackClient/Commands&gt; wiki page.</p> <h3>Command Objects</h3>
<p>The list of command objects is growing longer with the addition of OpenStack project support. The object names may consist of multiple words to compose a unique name. Occasionally when multiple APIs have a common name with common overlapping purposes there will be options to select which object to use, or the API resources will be merged, as in the <b>quota</b> object that has options referring to both Compute and Block Storage quotas.</p> <h3>Command Actions</h3>
<p>The actions used by OpenStackClient are defined with specific meaning to provide a consistent behavior for each object. Some actions have logical opposite actions, and those pairs will always match for any object that uses them.</p> <h2>CLOUD CONFIGURATION</h2>
<p>Working with multiple clouds can be simplified by keeping the configuration information for those clouds in a local file. <b>openstack</b> supports using a <b>clouds.yaml</b> configuration file.</p> <h3>Config Files</h3>
<p><b>openstack</b> will look for a file called clouds.yaml in the following locations:</p> <ul> <li>Current Directory</li> <li>~/.config/openstack</li> <li>/etc/openstack</li>
</ul><p>The first file found wins.</p>
<p>The keys match the <b>openstack</b> global options but without the <b>--os-</b> prefix:</p> 
<pre>clouds:
  devstack:
    auth:
      auth_url: http://192.168.122.10:5000/
      project_name: demo
      username: demo
      password: 0penstack
    region_name: RegionOne
  ds-admin:
    auth:
      auth_url: http://192.168.122.10:5000/
      project_name: admin
      username: admin
      password: 0penstack
    region_name: RegionOne
  infra:
    cloud: rackspace
    auth:
      project_id: 275610
      username: openstack
      password: xyzpdq!lazydog
    region_name: DFW,ORD,IAD
</pre>
<p>In the above example, the <b>auth_url</b> for the <b>rackspace</b> cloud is taken from <b>clouds-public.yaml</b>:</p> 
<pre>public-clouds:
  rackspace:
    auth:
      auth_url: 'https://identity.api.rackspacecloud.com/v2.0/'
</pre>
<h3>Authentication Settings</h3>
<p>OpenStackClient uses the Keystone authentication plugins so the required auth settings are not always known until the authentication type is selected. <b>openstack</b> will attempt to detect a couple of common auth types based on the arguments passed in or found in the configuration file, but if those are incomplete it may be impossible to know which auth type is intended. The <b>--os-auth-type</b> option can always be used to force a specific type.</p>
<p>When <b>--os-token</b> and <b>--os-endpoint</b> are both present the <b>token_endpoint</b> auth type is selected automatically. If <b>--os-auth-url</b> and <b>--os-username</b> are present <b>password</b> auth type is selected.</p> <h3>Logging Settings</h3>
<p><b>openstack</b> can record the operation history by logging settings in configuration file. Recording the user operation, it can identify the change of the resource and it becomes useful information for troubleshooting.</p>
<p>See Configuration about Logging Settings for more details.</p> <h2>NOTES</h2>
<p>The command list displayed in help output reflects the API versions selected. For example, to see Identity v3 commands <b>OS_IDENTITY_API_VERSION</b> must be set to <b>3</b>.</p> <h2>EXAMPLES</h2>
<p>Show the detailed information for server <b>appweb01</b>:</p> 
<pre>openstack \
    --os-project-name ExampleCo \
    --os-username demo --os-password secret \
    --os-auth-url http://localhost:5000:/v2.0 \
    server show appweb01
</pre>
<p>The same but using openid to authenticate in keystone:</p> 
<pre>openstack \
    --os-project-name ExampleCo \
    --os-auth-url http://localhost:5000:/v2.0 \
    --os-auth-plugin openid \
    --os-auth-type v3oidcpassword \
    --os-username demo-idp \
    --os-password secret-idp \
    --os-identity-provider google \
    --os-client-id the-id-assigned-to-keystone-in-google \
    --os-client-secret 3315162f-2b28-4809-9369-cb54730ac837 \
    --os-openid-scope 'openid email profile'\
    --os-protocol openid \
    --os-access-token-type access_token \
    --os-discovery-endpoint https://accounts.google.com/.well-known/openid-configuration \
    server show appweb01
</pre>
<p>The same command if the auth environment variables (<b>OS_AUTH_URL</b>, <b>OS_PROJECT_NAME</b>, <b>OS_USERNAME</b>, <b>OS_PASSWORD</b>) are set:</p> 
<pre>openstack server show appweb01
</pre>
<p>Create a new image:</p> 
<pre>openstack image create \
    --disk-format=qcow2 \
    --container-format=bare \
    --public \
    --copy-from http://somewhere.net/foo.img \
    foo
</pre>
<h2>FILES</h2> <dl> 
<dt><b><b>~/.config/openstack/clouds.yaml</b></b></dt> 
<dd>Configuration file used by the <b>--os-cloud</b> global option.</dd> 
<dt><b><b>~/.config/openstack/clouds-public.yaml</b></b></dt> 
<dd>Configuration file containing public cloud provider information such as authentication URLs and service definitions. The contents of this file should be public and sharable. <b>clouds.yaml</b> may contain references to clouds defined here as shortcuts.</dd> 
<dt><b><b>~/.openstack</b></b></dt> 
<dd>Placeholder for future local state directory. This directory is intended to be shared among multiple OpenStack-related applications; contents are namespaced with an identifier for the app that owns it. Shared contents (such as <b>~/.openstack/cache</b>) have no prefix and the contents must be portable.</dd>
</dl><h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables can be set to alter the behaviour of <b>openstack</b>. Most of them have corresponding command-line options that take precedence if set.</p> <dl> 
<dt><b>OS_CLOUD</b></dt> 
<dd>The name of a cloud configuration in <b>clouds.yaml</b>.</dd>
</dl><dl> 
<dt><b>OS_AUTH_PLUGIN</b></dt> 
<dd>The authentication plugin to use when connecting to the Identity service, its version must match the Identity API version</dd>
</dl><dl> 
<dt><b>OS_AUTH_URL</b></dt> 
<dd>Authentication URL</dd>
</dl><dl> 
<dt><b>OS_AUTH_TYPE</b></dt> 
<dd>Define the authentication plugin that will be used to handle the authentication process. One of the following:</dd>
</dl> <ul> <li><b>v2password</b></li> <li><b>v2token</b></li> <li><b>v3password</b></li> <li><b>v3token</b></li> <li><b>v3oidcclientcredentials</b></li> <li><b>v3oidcpassword</b></li> <li><b>v3oidcauthorizationcode</b></li> <li><b>v3oidcaccesstoken</b></li> <li><b>v3totp</b></li> <li><b>v3tokenlessauth</b></li> <li><b>v3applicationcredential</b></li> <li><b>v3multifactor</b></li>
</ul>
<dl> 
<dt><b>OS_ENDPOINT</b></dt> 
<dd>Service ENDPOINT (when using the service token)</dd>
</dl><dl> 
<dt><b>OS_DOMAIN_NAME</b></dt> 
<dd>Domain-level authorization scope (name or ID)</dd>
</dl><dl> 
<dt><b>OS_PROJECT_NAME</b></dt> 
<dd>Project-level authentication scope (name or ID)</dd>
</dl><dl> 
<dt><b>OS_PROJECT_DOMAIN_NAME</b></dt> 
<dd>Domain name or ID containing project</dd>
</dl><dl> 
<dt><b>OS_USERNAME</b></dt> 
<dd>Authentication username</dd>
</dl><dl> 
<dt><b>OS_TOKEN</b></dt> 
<dd>Authenticated or service token</dd>
</dl><dl> 
<dt><b>OS_PASSWORD</b></dt> 
<dd>Authentication password</dd>
</dl><dl> 
<dt><b>OS_USER_DOMAIN_NAME</b></dt> 
<dd>Domain name or ID containing user</dd>
</dl><dl> 
<dt><b>OS_TRUST_ID</b></dt> 
<dd>ID of the trust to use as a trustee user</dd>
</dl><dl> 
<dt><b>OS_DEFAULT_DOMAIN</b></dt> 
<dd>Default domain ID (Default: 'default')</dd>
</dl><dl> 
<dt><b>OS_REGION_NAME</b></dt> 
<dd>Authentication region name</dd>
</dl><dl> 
<dt><b>OS_CACERT</b></dt> 
<dd>CA certificate bundle file</dd>
</dl><dl> 
<dt><b>OS_CERT</b></dt> 
<dd>Client certificate bundle file</dd>
</dl><dl> 
<dt><b>OS_KEY</b></dt> 
<dd>Client certificate key file</dd>
</dl><dl> 
<dt><b>OS_IDENTITY_API_VERSION</b></dt> 
<dd>Identity API version (Default: 2.0)</dd>
</dl><dl> 
<dt><b>OS_XXXX_API_VERSION</b></dt> 
<dd>Additional API version options will be available depending on the installed API libraries.</dd>
</dl><dl> 
<dt><b>OS_INTERFACE</b></dt> 
<dd>Interface type. Valid options are <i>public</i>, <i>admin</i> and <i>internal</i>.</dd>
</dl><dl> 
<dt><b>OS_PROTOCOL</b></dt> 
<dd>Define the protocol that is used to execute the federated authentication process. It is used in the Keystone authentication URL generation process.</dd>
</dl><dl> 
<dt><b>OS_IDENTITY_PROVIDER</b></dt> 
<dd>Define the identity provider of your federation that will be used. It is used by the Keystone authentication URL generation process. The available Identity Providers can be listed using the <b>openstack identity provider list</b> command</dd>
</dl><dl> 
<dt><b>OS_CLIENT_ID</b></dt> 
<dd>Configure the <b>CLIENT_ID</b> that the CLI will use to authenticate the application (OpenStack) in the Identity Provider. This value is defined on the identity provider side. Do not confuse with the user ID.</dd>
</dl><dl> 
<dt><b>OS_CLIENT_SECRET</b></dt> 
<dd>Configure the OS_CLIENT_SECRET that the CLI will use to authenticate the CLI (OpenStack secret in the identity provider).</dd>
</dl><dl> 
<dt><b>OS_OPENID_SCOPE</b></dt> 
<dd>Configure the attribute scopes that will be claimed by the Service Provider (SP), in this case OpenStack, from the identity provider. These scopes and which attributes each scope contains are defined in the identity provider side. This parameter can receive multiple values separated by space.</dd>
</dl><dl> 
<dt><b>OS_ACCESS_TOKEN_TYPE</b></dt> 
<dd>Define the type of access token that is used in the token introspection process. This variable can assume only one of the states (&quot;access_token&quot; or &quot;id_token&quot;).</dd>
</dl><dl> 
<dt><b>OS_DISCOVERY_ENDPOINT</b></dt> 
<dd>Configure the identity provider's discovery URL. This URL will provide a discover document that contains metadata describing the identity provider endpoints. This variable is optional if the variable <b>OS_ACCESS_TOKEN_ENDPOINT</b> is defined.</dd>
</dl><dl> 
<dt><b>OS_ACCESS_TOKEN_ENDPOINT</b></dt> 
<dd>Overrides the value presented in the discovery document retrieved from <b>OS_DISCOVERY_ENDPOINT</b> URL request. This variable is optional if the <b>OS_DISCOVERY_ENDPOINT</b> is configured.</dd>
</dl><p><b>Note:</b></p> <p>If you switch to openstackclient from project specified clients, like: novaclient, neutronclient and so on, please use <i>OS_INTERFACE</i> instead of <i>OS_ENDPOINT_TYPE</i>.</p><h2>BUGS</h2>
<p>Bug reports are accepted at the python-openstackclient Launchpad project &quot;&lt;https://bugs.launchpad.net/python-openstackclient&gt;&quot;.</p> <h2>AUTHORS</h2>
<p>Please refer to the AUTHORS file distributed with OpenStackClient.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2014 OpenStack Foundation and the authors listed in the AUTHORS file.</p> <h2>LICENSE</h2>
<p>&lt;http://www.apache.org/licenses/LICENSE-2.0&gt;</p> <h2>SEE ALSO</h2>
<p>The OpenStackClient page &lt;https://docs.openstack.org/python-openstackclient/latest/&gt; in the OpenStack Docs &lt;https://docs.openstack.org/&gt; contains further documentation.</p>
<p>The individual OpenStack project CLIs, the OpenStack API references.</p> <h2>Author</h2>
<p>OpenStack contributors</p> <h2>Copyright</h2>
<p>2012-2013 OpenStack Foundation</p>
