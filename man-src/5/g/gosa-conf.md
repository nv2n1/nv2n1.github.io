---
title: "gosa.conf(5)"
name: "gosa-conf"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gosa-conf/"
description: "gosa.conf – GOsa configuration file"
---

<p>gosa.conf – GOsa configuration file</p> <h2>DESCRIPTION</h2>
<p>The gosa.conf file contains configuration information for <i>GOsa,</i> a powerful GPL'ed framework for managing accounts and systems in LDAP databases.</p>
<p>The gosa.conf file is a XML style configuration file. It is parsed by the GOsa web application during log in. The file may contain extra tabs and newlines for formatting purposes. Tag keywords in the file are case-insensitive. Comments should be placed outside of XML tags and should be encapsulated inside of &lt;!-- --&gt; tags.</p>
<p>The gosa.conf file can be used to configure the look and feel, behaviour and access control of the GOsa webinterface.</p> <h2>Configuration layout</h2>
<p>The configuration has to be specified inside of the &lt;conf&gt; tags. It basically consists of three main parts: menu definition, definition of subdialogs (tabbed dialogs) and the main configuration - including information about several locations.</p>
<p><b>Layout example:</b></p>

<pre>  &lt;?xml version=&quot;1.0&quot;?&gt;
  
  &lt;conf configVersion=&quot;....&quot; &gt;
    &lt;!-- Menu definition --&gt;
    &lt;menu&gt;
    ...
    &lt;/menu&gt;
  
    &lt;!-- Tabbed dialog definitions --&gt;
    ...
  
    &lt;!-- Global setup --&gt;
    &lt;main&gt;
  
       &lt;!-- Location specific setups --&gt;
       &lt;location name=&quot;&quot;&gt;
         ...
       &lt;/location&gt;
  
    &lt;/main&gt;
  
  &lt;/conf&gt;</pre>
 <h2>Menu definition</h2>
<p>This tag defines the side and icon menu inside the interface. Defining an entry here is no guarantie to get it shown, though. Only entries with matching ACL's get shown.</p>
<p>There are two types of entries inside of the menu: section and plugin</p>
<p><b>Defining a section</b></p>
<p>Open a <i>&lt;section&gt;</i> tag including a <i>name</i> attribute. This will show up in the menu as a new section later on. Own entries are not handled via I18N by default. Close the <i>&lt;/section&gt;</i> tag after your plugin definitions.</p>
<p><b>Defining a plugin</b></p>
<p>Open a <i>&lt;plugin&gt;</i> tag including a <i>class</i> attribute. The <i>class</i> should be present inside your GOsa setup - the entry will be ignored if it is not.</p>
<p>Plugins should have an <i>acl</i> entry, that allows GOsa to decide whether a user is allowed to see a plugin or not. The <i>acl</i> string matches with an ACL definition done inside of GOsa.</p>
<p>You can override an icon by specifying the <i>icon</i> attribute.</p>
<p>For every plugin, you can provide at least seven additional hooks: <i>precreate,</i> <i>preremove,</i> <i>premodify</i> <i>postcreate,</i> <i>postremove,</i> <i>postmodify</i> and <i>check.</i></p>
<p>These can be used to perform special actions when a plugins gets a create, delete, modify or check request. As a parameter, these keywords get a shell script or program to the task.</p>
<p>NOTE: Any hook call using data input from users (ie: passwords) should take measures to prevent shell injection attacks that could lead to RCE. Specifically with Passwords, Gosa has been updated to base64 encode new_password and current_password used for all hook calls to mitigate this risk. All other values get escapeShellArg() escaped only, which can be exploited in certain conditions. Any hook using a password value needs to base64 decode the value before using it.</p>
<p><b>Example password hook:</b> to run a single command, like gam, to update passwords, in User Password premodify:</p>

<p>/usr/local/bin/gam update user %uid password $(echo %new_password|base64 -d)</p>
<p><i>The</i> <b>create / delete / modify</b> <i>keywords</i></p>
<p>These keywords take a full executable path of a script. You can provide certain parameters in form of LDAP attributes. '%uid' will pass the current user id, '%dn' the current object dn, etc.</p>
<p>The script gets executed before(pre) and after(post) create, delete or modify tasks.</p>
<p><i>The</i> <b>check</b> <i>keyword</i></p>
<p>This keyword takes a full executable path of a script. Check is triggered after you press the -I &quot;Apply&quot; or -I &quot;OK&quot; button. The complete LDAP entry as it will be written to the LDAP is passed to your script. If parts of the entry do not match some logic of your script, just print an error message to STDOUT. GOsa will show this message and abort the current process of saving the entry to the LDAP.</p>
<p><b>Example menu definition:</b></p>

<pre>  &lt;menu&gt;
    &lt;section name=&quot;My account&quot;&gt;
      &lt;plugin acl=&quot;users/user:self&quot; class=&quot;user&quot; check=&quot;/usr/local/bin/test_user.sh&quot; /&gt;
      &lt;plugin acl=&quot;users/samba:self&quot; class=&quot;sambaAccount&quot; postcreate=&quot;/usr/local/bin/create_share '%uid'&quot; /&gt;
    &lt;/section&gt;
  &lt;/menu&gt;</pre>
 <h2>Tabbed dialog definitions</h2>
<p>Tab definitions define the sub plugins which get included for certain tabbed dialogs. If you change something here, never (!) remove the primary (the first) &quot;tab&quot; tag which is defined. Most tabbed dialogs need a primary plugin.</p>
<p><i>*tab</i> should be looked for by a defined plugin. This one will take every <i>tab</i> defined <i>class</i> and will show it inside of a tabbed dialog with the header defined in <i>name .</i></p>
<p><b>Example tabbed dialog definition:</b></p>

<pre>  &lt;grouptabs&gt;
    &lt;tab class=&quot;group&quot; name=&quot;Generic&quot; /&gt;
    &lt;tab class=&quot;environment&quot; name=&quot;Environment&quot; /&gt;
    &lt;tab class=&quot;appgroup&quot; name=&quot;Applications&quot; /&gt;
    &lt;tab class=&quot;mailgroup&quot; name=&quot;Mail&quot; /&gt;
  &lt;/grouptabs&gt;</pre>
 <h2>Main section</h2>
<p>The main section defines global settings, which might be overridden by each location definition inside of this global definition.</p>
<p><b>Example layout:</b></p>

<pre>  &lt;main default=&quot;Example Net&quot;
        listSummary=&quot;false&quot;
        ... &gt;
        &lt;location name=&quot;Example Net&quot;
                  hash=&quot;md5&quot;
                  accountPrimaryAttribute=&quot;cn&quot;
                  ...
                  &lt;referral uri=&quot;ldaps://ldap.example.net:636/dc=example,dc=net&quot;
                            admin=&quot;cn=gosa-admin,dc=example,dc=net&quot;
                            password=&quot;secret&quot; /&gt;
        &lt;/location&gt;
  &lt;/main&gt;
</pre>

<p><b>Generic options</b></p>

<p><b>forceGlobals</b> <i>bool</i></p>
<p>The <i>forceGlobals</i> statement enables PHP security checks to force register_global settings to be switched off.</p>
<p><b>forceSSL</b> <i>bool</i></p>
<p>The <i>forceSSL</i> statement enables PHP security checks to force encrypted access to the web interface. GOsa will try to redirect to the same URL - just with https://.</p>
<p><b>warnSSL</b> <i>bool</i></p>
<p>The <i>warnSSL</i> statement enables PHP security checks to detect non encrypted access to the web interface. GOsa will display a warning in this case.</p>
<p><b>modificationDetectionAttribute</b> <i>string</i></p>
<p>The <i>modificationDetectionAttribute</i> statement enables GOsa to check if a entry currently being edited has been modified from someone else outside GOsa in the meantime. It will display an informative dialog then. It can be set to <i>entryCSN</i> for OpenLDAP based systems or <i>contextCSN</i> for Sun DS based systems.</p>
<p><b>logging</b> <i>string</i></p>
<p>The <i>logging</i> statement enables event logging on GOsa side. Setting it to <i>true,</i> GOsa will log every action a user performs via syslog. If you use rsyslog and configure it to mysql logging, you can browse all events within GOsa.</p>
<p>GOsa will not log anything, if the logging value is empty or set to false.</p>
<p><b>loginAttribute</b> <i>string</i></p>
<p>The <i>loginAttribute</i> statement tells GOsa which LDAP attribute is used as the login name during login. It can be set to <i>uid, mail</i> or <i>both.</i></p>
<p><b>copyPaste</b> <i>bool</i></p>
<p>The <i>copyPaste</i> statement enables copy and paste for LDAP entries managed with GOsa.</p>
<p><b>enableSnapshots</b> <i>bool</i></p>
<p>The <i>enableSnapshots</i> statement enables a snapshot mechaism in GOsa. This enables you to save certain states of entries and restore them later on.</p>
<p><b>snapshotBase</b> <i>dn</i></p>
<p>The <i>snapshotBase</i> statement defines the base where snapshots should be stored inside of the LDAP.</p>
<p><b>snapshotURI</b> <i>uri</i></p>
<p>The <i>snapshotURI</i> variable defines the LDAP URI for the server which is used to do object snapshots.</p>
<p><b>snapshotAdminDn</b> <i>dn</i></p>
<p>The <i>snapshotAdminDn</i> variable defines the user which is used to authenticate when connecting to <i>snapshotURI.</i></p>
<p><b>snapshotAdminPassword</b> <i>string</i></p>
<p>The <i>snapshotAdminPassword</i> variable defines the credentials which are used in combination with <i>snapshotAdminDn</i> and <i>snapshotURI</i> in order to authenticate.</p>
<p><b>config</b> <i>dn</i></p>
<p>The <i>config</i> statement defines the LDAP base, where GOsa stores management information, such as site wide locking and user notifications.</p>
<p><b>templateCompileDirectory</b> <i>path</i></p>
<p>The <i>templateCompileDirectory</i> statements defines the path, where the PHP templating engins <i>smarty</i> should store its compiled GOsa templates for improved speed. This path needs to be writeable by the user your webserver is running with.</p>
<p><b>timezone</b> <i>string</i></p>
<p>The <i>timezone</i> statements defines the timezone used inside of GOsa to handle date related tasks, such as password expiery, vacation messages, etc. The <i>timezone</i> value should be a unix conform timezone value like in /etc/timezone.</p>
<p><b>honourIvbbAttributes</b> <i>bool</i></p>
<p>The <i>honourIvbbAttributes</i> statement enables the IVBB mode inside of GOsa. You need the ivbb.schema file from used by german authorities.</p>
<p><b>strictNamingRules</b> <i>bool</i></p>
<p>The <i>strictNamingRules</i> statement enables strict checking of uids and group names. If you need characters like . or - inside of your accounts, set this to <i>false.</i></p>
<p><b>allowUidProposalModification</b> <i>bool</i></p>
<p>The <i>allowUidProposalModification</i> statement enables the abilitiy to modify uid proposals when creating a new user from a template.</p>
<p><b>honourUnitTags</b> <i>bool</i></p>
<p>The <i>honourUnitTags</i> statement enables checking of <i>unitTag</i> attributes when using administrative units. If this is set to <i>true</i> GOsa can only see objects inside the administrative unit a user is logged into.</p>
<p><b>rfc2307bis</b> <i>bool</i></p>
<p>The <i>rfc2307bis</i> statement enables rfc2307bis style groups in GOsa. You can use <i>member</i> attributes instead of memberUid in this case. To make it work on unix systems, you've to adjust your NSS configuration to use rfc2307bis style groups, too.</p>
<p><b>ppdPath</b> <i>path</i></p>
<p>The <i>ppdPath</i> variable defines where to store PPD files for the GOto environment plugins.</p>
<p><b>ppdGzip</b> <i>bool</i></p>
<p>The <i>ppdGzip</i> variable enables PPD file compression.</p>
<p><b>resolutions</b> <i>path</i></p>
<p>The <i>resolutions</i> variable defines a plain text file which contains additional resolutions to be shown in the environment and system plugins.</p>
<p><b>htaccessAuthentication</b> <i>bool</i></p>
<p>The <i>htaccessAuthentication</i> variable tells GOsa to use either htaccess authentication or LDAP authentication. This can be used if you want to use i.e. kerberos to authenticate the users.</p>
<p><b>gosaSupportURI</b> <i>URI</i></p>
<p>The <i>gosaSupportURI</i> defines the major gosa-si server host and the password for GOsa to connect to it. can be used if you want to use i.e. kerberos to authenticate the users.</p>
<p>The format is:</p>

<pre>credentials@host:port</pre>
<p><b>gosaSupportTimeout</b> <i>integer</i></p>
<p>The <i>gosaSupportTimeout</i> sets a connection timeout for all gosa-si actions. See <i>gosaSupportURI</i> for details.</p>
<p><b>Browser and display options</b></p>
<p><b>listSummary</b> <i>true/false</i></p>
<p>The <i>listSummary</i> statement determines whether a status bar will be shown on the bottom of GOsa generated lists, displaying a short summary of type and number of elements in the list.</p>
<p><b>sendCompressedOutput</b> <i>true/false</i></p>
<p>The <i>sendCompressedOutput</i> statement determines whether PHP should send compressed HTML pages to browsers or not. This may increase or decrease the performance, depending on your network.</p>
<p><b>storeFilterSettings</b> <i>true/false</i></p>
<p>The <i>storeFilterSettings</i> statement determines whether GOsa should store filter and plugin settings inside of a cookie.</p>
<p><b>language</b> <i>string</i></p>
<p>The <i>language</i> statement defines the default language used by GOsa. Normally GOsa autodetects the language from the browser settings. If this is not working or you want to force the language, just add the language code (i.e. de for german) here.</p>
<p><b>theme</b> <i>string</i></p>
<p>The <i>theme</i> statement defines what theme is used to display GOsa pages. You can install some corporate identity like theme and/or modify certain templates to fit your needs within themes. Take a look at the GOsa <i>FAQ</i> for more information.</p>
<p><b>sessionLifetime</b> <i>int</i></p>
<p>The <i>sessionLifetime</i> value defines when a session will expire in seconds. For Debian systems, this will not work because the sessions will be removed by a cron job instead. Please modify the value inside of your php.ini instead.</p>
<p><b>Password options</b></p>
<p><b>passwordMinLength</b> <i>integer</i></p>
<p>The <i>passwordMinLength</i> statement determines whether a newly entered password has to be of a minimum length.</p>
<p><b>passwordMinDiffer</b> <i>integer</i></p>
<p>The <i>passwordMinDiffer</i> statement determines whether a newly entered password has to be checked to have at least n different characters.</p>
<p><b>passwordProposalHook</b> <i>command</i></p>
<p>The <i>passwordProposalHook</i> can be used to let GOsa generate password proposals for you. Whenever you change a password, you can then decide whether to use the proposal or to manually specify a password.</p>

<pre>/usr/bin/apg -n1</pre>
<p><b>strictPasswordRules</b> <i>bool</i></p>
<p>The <i>strictPasswordRules</i> tells GOsa to check for UTF-8 characters in the supplied password. These Characters can lead to non working authentications if UTF-8 and none UTF-8 systems locales get mixed. The default is &quot;true&quot;.</p>
<p><b>handleExpiredAccounts</b> <i>bool</i></p>
<p>The <i>handleExpiredAccounts</i> statement enables shadow attribute tests during the login to the GOsa web interface and forces password renewal or account lockout.</p>
<p><b>useSaslForKerberos</b> <i>bool</i></p>
<p>The <i>useSaslForKerberos</i> statement defines the way the kerberos realm is stored in the <i>userPassword</i> attribute. Set it to <i>true</i> in order to get {sasl}user@REALM.NET, or to <i>false</i> to get {kerberos}user@REALM.NET. The latter is outdated, but may be needed from time to time.</p>

<p><b>LDAP options</b></p>
<p><b>ldapMaxQueryTime</b> <i>integer</i></p>
<p>The <i>ldapMaxQueryTime</i> statement tells GOsa to stop LDAP actions if there is no answer within the specified number of seconds.</p>
<p><b>schemaCheck</b> <i>bool</i></p>
<p>The <i>schemaCheck</i> statement enables or disables schema checking during login. It is recommended to switch this on in order to let GOsa handle object creation more efficient.</p>
<p><b>ldapTLS</b> <i>bool</i></p>
<p>The <i>ldapTLS</i> statement enables or disables TLS operating on LDAP connections.</p>
<p><b>accountPrimaryAttribute</b> <i>cn/uid</i></p>
<p>The <i>accountPrimaryAttribute</i> option tells GOsa how to create new accounts. Possible values are <i>uid</i> and <i>cn.</i> In the first case GOsa creates uid style DN entries:</p>
<pre>uid=superuser,ou=staff,dc=example,dc=net</pre><p>In the second case, GOsa creates cn style DN entries:</p><pre>cn=Foo Bar,ou=staff,dc=example,dc=net</pre><p>If you choose &quot;cn&quot; to be your <i>accountPrimaryAttribute</i> you can decide whether to include the personal title in your dn by selecting <i>personalTitleInDN.</i></p><p><b>accountRDN</b> <i>pattern</i></p>
<p>The <i>accountRDN</i> option tells GOsa to use a placeholder pattern for generating account RDNs. A pattern can include attribute names prefaced by a % and normal text:</p>
<pre>accountRDN=&quot;cn=%sn %givenName&quot;</pre><p>This will generate a RDN consisting of cn=.... filled with surname and given name of the edited account. This option disables the use of <i>accountPrimaryAttribute</i> and <i>personalTitleInDn</i> in your config. The latter attributes are maintained for compatibility.</p>
<p><b>personalTitleInDN</b> <i>bool</i></p>
<p>The <i>personalTitleInDN</i> option tells GOsa to include the personal title in user DNs when <i>accountPrimaryAttribute</i> is set to &quot;cn&quot;.</p>
<p><b>userRDN</b> <i>string</i></p>
<p>The <i>userRDN</i> statement defines the location where new accounts will be created inside of defined departments. The default is <i>ou=people.</i></p>
<p><b>groupsRDN</b> <i>string</i></p>
<p>The <i>groupsRDN</i> statement defines the location where new groups will be created inside of defined departments. The default is <i>ou=groups.</i></p>
<p><b>sudoRDN</b> <i>string</i></p>
<p>The <i>sudoRDN</i> statement defines the location where new groups will be created inside of defined departments. The default is <i>ou=groups.</i></p>
<p><b>sambaMachineAccountRDN</b> <i>string</i></p>
<p>This statement defines the location where GOsa looks for new samba workstations.</p>
<p><b>ogroupRDN</b> <i>string</i></p>
<p>This statement defines the location where GOsa creates new object groups inside of defined departments. Default is <i>ou=groups.</i></p>
<p><b>serverRDN</b> <i>string</i></p>
<p>This statement defines the location where GOsa creates new servers inside of defined departments. Default is <i>ou=servers.</i></p>
<p><b>terminalRDN</b> <i>string</i></p>
<p>This statement defines the location where GOsa creates new terminals inside of defined departments. Default is <i>ou=terminals.</i></p>
<p><b>workstationRDN</b> <i>string</i></p>
<p>This statement defines the location where GOsa creates new workstations inside of defined departments. Default is <i>ou=workstations.</i></p>
<p><b>printerRDN</b> <i>string</i></p>
<p>This statement defines the location where GOsa creates new printers inside of defined departments. Default is <i>ou=printers.</i></p>
<p><b>componentRDN</b> <i>string</i></p>
<p>This statement defines the location where GOsa creates new network components inside of defined departments. Default is <i>ou=components.</i></p>
<p><b>phoneRDN</b> <i>string</i></p>
<p>This statement defines the location where GOsa creates new phones inside of defined departments. Default is <i>ou=phones.</i></p>
<p><b>phoneConferenceRDN</b> <i>string</i></p>
<p>This statement defines the location where GOsa creates new phone conferences inside of defined departments. Default is <i>ou=conferences.</i></p>
<p><b>faxBlocklistRDN</b> <i>string</i></p>
<p>This statement defines the location where GOsa creates new fax blocklists inside of defined departments. Default is <i>ou=blocklists.</i></p>
<p><b>systemIncomingRDN</b> <i>string</i></p>
<p>This statement defines the location where GOsa looks for new systems to be joined to the LDAP. Default is <i>ou=incoming.</i></p>
<p><b>systemRDN</b> <i>string</i></p>
<p>This statement defines the base location for servers, workstations, terminals, phones and components. Default is <i>ou=systems.</i></p>
<p><b>ogroupRDN</b> <i>string</i></p>
<p>This statement defines the location where GOsa looks for object groups. Default is <i>ou=groups.</i></p>
<p><b>aclRoleRDN</b> <i>string</i></p>
<p>This statement defines the location where GOsa stores ACL role definitions. Default is <i>ou=aclroles.</i></p>
<p><b>phoneMacroRDN</b> <i>string</i></p>
<p>This statement defines the location where GOsa stores phone macros for use with the Asterisk phone server. Default is <i>ou=macros,ou=asterisk,ou=configs,ou=systems.</i></p>
<p><b>faiBaseRDN</b> <i>string</i></p>
<p>This statement defines the location where GOsa looks for FAI settings. Default is <i>ou=fai,ou=configs,ou=systems.</i></p>
<p><b>faiScriptRDN, faiHookRDN, faiTemplateRDN, faiVariableRDN, faiProfileRDN, faiPackageRDN, faiPartitionRDN</b> <i>string</i></p>
<p>These statement define the location where GOsa stores FAI classes. The complete base for the corresponding class is an additive of <b>faiBaseRDN</b> an and this value.</p>
<p><b>deviceRDN</b> <i>string</i></p>
<p>This statement defines the location where GOsa looks for devices. Default is <i>ou=devices.</i></p>
<p><b>mimetypeRDN</b> <i>string</i></p>
<p>This statement defines the location where GOsa stores mime type definitions. Default is <i>ou=mimetypes.</i></p>
<p><b>applicationRDN</b> <i>string</i></p>
<p>This statement defines the location where GOsa stores application definitions. Default is <i>ou=apps.</i></p>
<p><b>ldapFilterNestingLimit</b> <i>integer</i></p>
<p>The <i>ldapFilterNestingLimit</i> statement can be used to speed up group handling for groups with several hundreds of members. The default behaviour is, that GOsa will resolv the memberUid values in a group to real names. To achieve this, it writes a single filter to minimize searches. Some LDAP servers (namely Sun DS) simply crash when the filter gets too big. You can set a member limit, where GOsa will stop to do these lookups.</p>
<p><b>ldapSizelimit</b> <i>integer</i></p>
<p>The <i>ldapSizelimit</i> statement tells GOsa to retrieve the specified maximum number of results. The user will get a warning, that not all entries were shown.</p>
<p><b>ldapFollowReferrals</b> <i>bool</i></p>
<p>The <i>ldapFollowReferrals</i> statement tells GOsa to follow LDAP referrals.</p>

<p><b>Account creation options</b></p>
<p><b>uidNumberBase</b> <i>integer</i></p>
<p>The <i>uidNumberBase</i> statement defines where to start looking for a new free user id. This should be synced with your <i>adduser.conf</i> to avoid overlapping uidNumber values between local and LDAP based lookups. The uidNumberBase can even be dynamic. Take a look at the <i>baseIdHook</i> definition below.</p>
<p><b>gidNumberBase</b> <i>integer</i></p>
<p>The <i>gidNumberBase</i> statement defines where to start looking for a new free group id. This should be synced with your <i>adduser.conf</i> to avoid overlapping gidNumber values between local and LDAP based lookups. The gidNumberBase can even be dynamic. Take a look at the <i>nextIdHook</i> definition below.</p>
<p><b>idAllocationMethod</b> <i>traditional/pool</i></p>
<p>The <i>idAllocationMethod</i> statement defines how GOsa generates numeric user and group id values. If it is set to <i>traditional</i> GOsa will do create a lock and perform a search for the next free ID. The lock will be removed after the procedure completes. <i>pool</i> will use the sambaUnixIdPool objectclass settings inside your LDAP. This one is unsafe, because it does not check for concurrent LDAP access and already used IDs in this range. On the other hand it is much faster.</p>
<p><b>minId</b> <i>integer</i></p>
<p>The <i>minId</i> statement defines the minimum assignable user or group id to avoid security leaks with uid 0 accounts. This is used for the <i>traditional</i> method</p>
<p><b>uidNumberPoolMin/gidNumberPoolMin</b> <i>integer</i></p>
<p>The <i>uidNumberPoolMin/gidNumberPoolMin</i> statement defines the minimum assignable user/group id for use with the <i>pool</i> method.</p>
<p><b>uidNumberPoolMax/gidNumberPoolMax</b> <i>integer</i></p>
<p>The <i>uidNumberPoolMax/gidNumberPoolMax</i> statement defines the highest assignable user/group id for use with the <i>pool</i> method.</p>
<p><b>nextIdHook</b> <i>path</i></p>
<p>The <i>nextIdHook</i> statement defines a script to be called for finding the next free id for users or groups externaly. It gets called with the current entry &quot;dn&quot; and the attribute to be ID'd. It should return an integer value.</p>
<p><b>useAutoComplete</b> <i>bool</i></p>
<p>The <i>useAutoComplete</i> statement allows you to enable/disable the auto-completion mode when searching for LDAP objects in a given container. Enable it, if you encounter long typing delays in GOsa²'s search field.</p>
<p><b>passwordDefaultHash</b> <i>string</i></p>
<p>The <i>passwordDefaultHash</i> statement defines the default password hash to choose for new accounts. Valid values are <i>crypt/standard-des, crypt/md5, crypt/enhanced-des, crypt/blowfish, crypt/sha256, crypt/sha512,</i> <i>md5, sha, ssha, smd5, clear</i> and <i>sasl.</i> The complete list is displayed in the &quot;Password storage&quot; pull-down menu in each user's &quot;Generic/Personal Information&quot; view. These values will be overridden when using templates.</p>
<p><b>idGenerator</b> <i>string</i></p>
<p>The <i>idGenerator</i> statement describes an automatic way to generate new user ids. There are two basic functions supported - which can be combined:</p>
<p> <br/> a) using attributes</p>
<p> <br/> You can specify LDAP attributes (currently only sn and givenName) in <br/> braces {} and add a percent sign before it. Optionally you can strip it <br/> down to a number of characters, specified in []. I.e.</p>

<pre>      idGenerator=&quot;{%sn}-{%givenName[2-4]}&quot;</pre>
<p> <br/> will generate an ID using the full surname, adding a dash, and adding at <br/> least the first two characters of givenName. If this ID is used, it'll <br/> use up to four characters. If no automatic generation is possible, a <br/> input box is shown.</p>
<p> <br/> b) using automatic id's</p>
<p> <br/> I.e. specifying</p>

<pre>      idGenerator=&quot;acct{id:3}&quot;</pre>
<p> <br/> will generate a three digits id with the next free entry appended to <br/> &quot;acct&quot;.</p>

<pre>      idGenerator=&quot;acct{id!1}&quot;</pre>
<p> <br/> will generate a one digit id with the next free entry appended to <br/> &quot;acct&quot; - if needed.</p>

<pre>      idGenerator=&quot;ext{id#3}&quot;</pre>
<p> <br/> will generate a three digits random number appended to &quot;ext&quot;.</p>

<p><b>Samba options</b></p>
<p><b>sambaSID</b> <i>string</i></p>
<p>The <i>sambaSID</i> statement defines a samba SID if not available inside of the LDAP. You can retrieve the current sid by <i>net getlocalsid.</i></p>
<p><b>sambaRidBase</b> <i>integer</i></p>
<p>The <i>sambaRidBase</i> statement defines the base id to add to ordinary sid calculations - if not available inside of the LDAP.</p>
<p><b>sambaHashHook</b> <i>string</i></p>
<p>The <i>sambaHashHook</i> Field, if blank, samba passwords are not generated or manipulated. If not blank, Gosa will generate an NTLM hash when a user's password is set, and will lock/unlock this when the account is locked/unlocked using internal functions. LM hashing is intentionally broken (sets the LM hash to a non-valid string) as the method is ancient, broken, and rainbow tables exist for all passwords to it. IFF it is needed, set this field to &quot;NTLM+LM&quot; and a valid LM hash will be set along side the NTLM one. Note that Gosa does not use this to specify an actual Hook command, it only cares if its empty, not empty, or contains &quot;NTLM+LM&quot;.</p>
<p>Safe default: &quot;NTLM&quot; or leave blank.</p>
<p><b>sambaIdmapping</b> <i>bool</i></p>
<p>The <i>sambaIdMapping</i> statement tells GOsa to maintain sambaIdmapEntry objects. Depending on your setup this can drastically improve the windows login performance.</p>
<p><b>Asterisk options</b></p>
<p><b>ctiHook</b> <i>path</i></p>
<p>The <i>ctiHook</i> statement defines a script to be executed if someone clicks on a phone number inside of the addressbook plugin. It gets called with two parameters:</p>

<pre>ctiHook $source_number $destination_number</pre>
<p>This script can be used to do automatted dialing from the addressbook.</p>
<p><b>Mail options</b></p>
<p><b>mailMethod</b> <i>Cyrus/SendmailCyrus/Kolab/Kolab22</i></p>
<p>The <i>mailMethod</i> statement tells GOsa which mail method the setup should use to communicate with a possible mail server. Leave this undefined if your mail method does not match the predefined ones.</p>
<p><i>Cyrus</i> maintains accounts and sieve scripts in cyrus servers. <i>Kolab/Kolab22</i> is like cyrus, but lets the kolab daemon maintain the accounts. <i>SendmailCyrus is based on sendmail LDAP attributes.</i></p>
<p><b>cyrusUseSlashes</b> <i>bool</i></p>
<p>The <i>cyrusUseSlashes</i> statement determines if GOsa should use &quot;foo/bar&quot; or &quot;foo.bar&quot; namespaces in IMAP. Unix style is with slashes.</p>
<p><b>cyrusDeleteMailbox</b> <i>bool</i></p>
<p>The <i>cyrusDeleteMailbox</i> statement determines if GOsa should remove the mailbox from your IMAP server or keep it after the account is deleted in LDAP.</p>
<p><b>cyrusAutocreateFolders</b> <i>string</i></p>
<p>The <i>cyrusAutocreateFolders</i> statement contains a comma separated list of personal IMAP folders that should be created along initial account creation.</p>
<p><b>postfixRestrictionFilters</b> <i>path</i></p>
<p>The <i>postfixRestrictionFilters</i> statement defines a file to include for the postfix module in order to display user defined restriction filters.</p>
<p><b>postfixProtocols</b> <i>path</i></p>
<p>The <i>postfixProtocols</i> statement defines a file to include for the postfix module in order to display user defined protocols.</p>
<p><b>mailAttribute</b> <i>mail/uid</i></p>
<p>The <i>mailAttribute</i> statement determines which attribute GOsa will use to create accounts. Valid values are <i>mail</i> and <i>uid.</i></p>
<p><b>imapTimeout</b> <i>Integer (default 10)</i></p>
<p>The <i>imapTimeout</i> statement sets the connection timeout for imap actions.</p>
<p><b>mailFolderCreation</b> Every mail method has its own way to create mail accounts like <i>share/development</i> or <i>shared.development@example.com</i> which is used to identify the accounts, set quotas or add acls.</p>
<p>To override the methods default account creation syntax, you can set the <i>mailFolderCreation</i> option.</p>
<p><i>Examples</i></p>

<pre> mailFolderCreation=&quot;%prefix%%cn%&quot;              =&gt; &quot;shared.development&quot;
 mailFolderCreation=&quot;my-prefix.%cn%%domain%&quot;    =&gt; &quot;my-prefix.development@example.com&quot;&gt;</pre>
<p><i>Placeholders</i></p>

<pre> %prefix%    The methods default prefix. (Depends on cyrusUseSlashes=FALSE/TRUE)
 %cn%        The groups/users cn.
 %uid%       The users uid.
 %mail%      The objects mail attribute.
 %domain%    The domain part of the objects mail attribute.
 %mailpart%  The user address part of the mail address.
 %uattrib%   Depends on mailAttribute=&quot;uid/mail&quot;.</pre>

<p><b>mailUserCreation</b> This attribute allows one to override the user account creation syntax, see the <i>mailFolderCreation</i> description for more details.</p>
<p><i>Examples</i></p>

<pre> mailUserCreation=&quot;%prefix%%uid%&quot;           =&gt; &quot;user.foobar&quot;
 mailUserCreation=my-prefix.%uid%%domain%&quot;  =&gt; &quot;my-prefix.foobar@example.com&quot;</pre>

<p><b>vacationTemplateDirectory</b> <i>path</i></p>
<p>The <i>vacationTemplateDirectory</i> statement sets the path where GOsa will look for vacation message templates. Default is /etc/gosa/vacation.</p>
<p>Example template /etc/gosa/vacation/business.txt:</p>

<pre>   DESC:Away from desk
   Hi, I'm currently away from my desk. You can contact me on
   my cell phone via %mobile.
   Greetings,
   %givenName %sn</pre>

<p><b>Debug options</b></p>
<p><b>displayErrors</b> <i>bool</i></p>
<p>The <i>displayErrors</i> statement tells GOsa to show PHP errors in the upper part of the screen. This should be disabled in productive deployments, because there might be some important passwords around.</p>
<p><b>ldapstats</b> <i>bool</i></p>
<p>The <i>ldapstats</i> statement tells GOsa to track LDAP timing statistics to the syslog. This may help to find indexing problems or bad search filters.</p>
<p><b>ignoreAcl</b> <i>dn</i></p>
<p>The <i>ignoreAcl</i> value tells GOsa to ignore complete ACL sets for the given DN. Add your DN here and you'll be able to restore accidentally dropped ACLs.</p>
<p><b>debugLevel</b> <i>integer</i></p>
<p>The <i>debugLevel</i> value tells GOsa to display certain information on each page load. Value is an AND combination of the following byte values:</p>
<p>DEBUG_TRACE = 1</p>
<p>DEBUG_LDAP = 2</p>
<p>DEBUG_MYSQL = 4</p>
<p>DEBUG_SHELL = 8</p>
<p>DEBUG_POST = 16</p>
<p>DEBUG_SESSION = 32</p>
<p>DEBUG_CONFIG = 64</p>
<p>DEBUG_ACL = 128</p>
<p>DEBUG_SI = 256</p>
<p>DEBUG_MAIL = 512</p>

 <h2>LDAP resource definition</h2>
<p>For every location you define inside your gosa.conf, you need at least one entry of the type <i>referral.</i> These entries define the way how to connect to some directory service.</p>
<p><b>Example:</b></p>

<pre>  &lt;referral uri=&quot;ldap://ldap.example.net/dc=example,dc=net&quot;
            admin=&quot;cn=gosa-admin,dc=example,dc=net&quot;
            password=&quot;secret&quot; /&gt;</pre>
<p><i>uri</i> is a valid LDAP uri extendet by the base this referral is responsible for. <i>admin</i> is the DN which has the permission to write LDAP entries. And <i>password</i> is the corresponding password for this DN.</p>
<p>You can define a set of referrals if you have several server to connect to.</p>
 <h2>Settings for the environment plugin</h2>
<p>In order to make full use of the environment plugin, you may want to define the location where kiosk profiles will be stored on the servers harddisk.</p>
<p>This is done by the <i>kioskPath</i> keyword defined within the <i>environment</i> class definition inside your gosa.conf.</p>
<p><b>Example:</b></p>

<pre>  &lt;plugin acl=&quot;users/environment&quot;
          class=&quot;environment&quot;
          kioskPath=&quot;/var/spool/kiosk&quot;/&gt;</pre>
<p>Make sure, that this path is writeable by GOsa.</p>
 <h2>Settings for the FAI plugin</h2>
<p>The FAI plugin can be used in a way that it generates branched or freezed releases inside your repository. Specifying the <i>postcreate</i> and <i>postmodify</i> keywords in the <i>servrepository</i> definition, calls the provided script as a hook when adding or removing branches. This script should do the rest inside of your repository.</p>
<p><b>Example:</b></p>

<pre>  &lt;tab class=&quot;servrepository&quot; 
          repositoryBranchHook=&quot;/opt/dak/bin/get_extra_repos&quot;
          postcreate=&quot;/opt/dak/bin/handle_repository '%lock_dn' '%lock_name' '%lock_type' /&gt;</pre>
<p><i>%lock_dn</i> keeps the base DN of the source branch, <i>%lock_name</i> the name of the new branch and <i>%lock_type</i> is either &quot;freeze&quot; or &quot;branch&quot;.</p>
<p>The <i>repositoryBranchHook</i> outputs additional releases, that are not retrieveable with the standard GOsa/FAI methods.</p>
<p>If you have only one release, or want to define a default release to be shown by GOsa, define the <i>defaultFaiRelease=&quot;ou=sarge,ou=fai,ou=configs,ou=syst...&quot;</i> within the <i>faiManagement</i> class definition</p>
 <h2>Settings for the addressbook plugin</h2>
<p>The addressbook plugin can be configured to store the addressbook data on a special location. Use the <i>addressbookBaseDN</i> keyword within the <i>addressbook</i> class definition inside your gosa.conf to configure this location.</p>
<p>Default: <i>ou=addressbook.</i></p>
 <h2>Settings for system plugins</h2>
<p>For the <i>workstationStartup</i> and <i>terminalStartup</i> classes, you can define the <i>systemKernelsHook</i> keyword. It can load additional kernels that are not retrieveable by standard GOsa/FAI mechanisms.</p>
<p>In order to make use of SNMP information, you can set the <i>snmpCommunity</i> in the <i>terminfo</i> class definition.</p>
<p>To enable the burn CD image function, you can specify the <i>systemIsoHook</i> in the <i>workgeneric</i> class. You will get a CD symbol in the systems list - which calls the hook if pressed.</p>
 <h2>AUTHOR</h2>
<p><b>gosa.conf(5)</b> was written by Cajus Pollmeier for the GOsa project ( <b>http://www.gosa-project.org</b> ).</p>
