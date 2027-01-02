---
title: "vmm(1)"
name: "vmm"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vmm/"
description: "vmm – command line tool to manage email domains/accounts/aliases"
---

<p>vmm – command line tool to manage email domains/accounts/aliases</p> <h2>SYNOPSIS</h2>
<pre><code>vmm -h|-v|--help|--version
vmm subcommand -h|--help
vmm subcommand arguments [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>vmm</b> (a virtual mail manager) is the easy to use command line tool for administrators and postmasters to manage (alias) domains, accounts, aliases and relocated users. It allows you to simply and quickly administer your mail server. <br/> It's designed for Dovecot and Postfix with a PostgreSQL backend.</p>
<p>Each <i>subcommand</i> has both a long and a short form. The short form is shown enclosed in parentheses. Both forms are case sensitive.</p>
<p>Most of the <i>subcommand</i>s take one or more <i>argument</i>s.</p> <h2>OPTIONS</h2>
<p>The following options are recognized by <b>vmm</b>.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show a list of available subcommands and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show <b>vmm</b>'s version and copyright information and exit.</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>address</i></dt> 
<dd>The complete e-mail address (<i>local-part</i>@<i>fqdn</i>) of an user account, alias address or relocated user.</dd> 
<dt><i>destination</i></dt> 
<dd>Is either an e-mail <i>address</i> when used with <i>ALIAS SUBCOMMANDS</i>. Or a <i>fqdn</i> when used with <i>ALIASDOMAIN SUBCOMMANDS</i>.</dd> 
<dt><i>fqdn</i></dt> 
<dd>The fully qualified domain name - without the trailing dot - of a domain or alias domain.</dd> 
<dt><i>messages</i></dt> 
<dd>An integer value which specifies a quota limit in number of messages. <b>0</b> (zero) means unlimited - no quota limit for the number of messages.</dd> 
<dt><i>option</i></dt> 
<dd>is the name of a configuration option, prefixed with the section name and a dot. For example: <i>misc</i><b>.</b><i>transport</i> <br/> All configuration options are described in <b>vmm.cfg</b>(5).</dd> 
<dt><i>service</i></dt> 
<dd>The name of a service, commonly used with Dovecot. Supported services are: <b>imap</b>, <b>pop3</b>, <b>sieve</b> and <b>smtp</b>.</dd> 
<dt><i>storage</i></dt> 
<dd>Specifies a quota limit in bytes. One of the following prefixes can be appended to the integer value: <b>b</b> (bytes), <b>k</b> (kilobytes), <b>M</b> (megabytes) or <b>G</b> (gigabytes). <b>0</b> (zero) means unlimited - no quota limit in bytes.</dd> 
<dt><i>transport</i></dt> 
<dd>A transport for Postfix, written as: <i>transport</i><b>:</b> or <i>transport</i><b>:</b><i>nexthop</i>. See <b><a href="/docs/linux/man/5-transport/">transport</a></b>(5) for more details.</dd>
</dl> <h2>GENERAL SUBCOMMANDS</h2> <h3>configget (cg)</h3>
<p><b>vmm configget</b><i> option</i></p>
<p>This subcommand is used to display the actual value of the given configuration <i>option</i>.</p>
<p>Example:</p>

<pre><b>vmm configget misc.crypt_sha512_rounds</b>
misc.crypt_sha512_rounds = 5000</pre> <h3>configset (cs)</h3>
<p><b>vmm configset</b> <i>option value</i></p>
<p>Use this subcommand to set or update a single configuration option's value. <i>option</i> is the configuration option, <i>value</i> is the <i>option</i>'s new value.</p>
<dl> 
<dt>Note:</dt> 
<dd>This subcommand will create a new <i>vmm.cfg</i> without any comments. Your current configuration file will be backed as <i>vmm.cfg.bak</i>.</dd>
</dl>
<p>Example:</p>

<pre><b>vmm configget domain.transport</b>
domain.transport = dovecot:
<b>vmm configset domain.transport lmtp:unix:private/dovecot-lmtp</b>
<b>vmm cg domain.transport</b>
domain.transport = lmtp:unix:private/dovecot-lmtp</pre> <h3>configure (cf)</h3>
<p><b>vmm configure</b> [<b>-s</b> <i>section</i>]</p>
<p>Starts the interactive configuration for all configuration sections.</p>
<p>In this process the currently set value of each option will be displayed in square brackets. If no value is configured, the default value of each option will be displayed in square brackets. Press the return key, to accept the displayed value.</p>
<p>If the optional argument <i>section</i> is given, only the configuration options from the given section will be displayed and will be configurable. The following sections are available:</p> <dl> 
<dt><b>account</b></dt> 
<dd>Account settings</dd> 
<dt><b>bin</b></dt> 
<dd>Paths to external binaries</dd> 
<dt><b>database</b></dt> 
<dd>Database settings</dd> 
<dt><b>domain</b></dt> 
<dd>Domain settings</dd> 
<dt><b>mailbox</b></dt> 
<dd>Mailbox settings</dd> 
<dt><b>misc</b></dt> 
<dd>Miscellaneous settings</dd>
</dl> <p>All configuration options are described in <b>vmm.cfg</b>(5).</p>
<dl> 
<dt>Note:</dt> 
<dd>This subcommand will create a new <i>vmm.cfg</i> without any comments. Your current configuration file will be backed as <i>vmm.cfg.bak</i>.</dd>
</dl>
<p>Example:</p>

<pre><b>vmm configure -s mailbox</b>
Using configuration file: /usr/local/etc/vmm.cfg
* Configuration section: `mailbox'
Enter new value for option folders [Drafts:Sent:Templates:Trash]:
Enter new value for option format [maildir]: mdbox
Enter new value for option subscribe [True]:
Enter new value for option root [Maildir]: mdbox</pre> <h3>getuser (gu)</h3>
<p><b>vmm getuser</b><i> uid</i></p>
<p>If only the <i>uid</i> is available, for example from process list, the subcommand <b>getuser</b> will show the user's address.</p>
<p>Example:</p>

<pre><b>vmm getuser 79876</b>
Account information
-------------------
        UID............: 79876
        GID............: 70704
        Address........: a.user@example.com</pre> <h3>listdomains (ld)</h3>
<p><b>vmm listdomains</b> [<b>-p</b> <i>pattern</i>]</p>
<p>This subcommand lists all available domains. All domain names will be prefixed either with `[+]', if the domain is a primary domain, or with `[-]', if it is an alias domain name. The output can be limited with an optional <i>pattern</i>.</p>
<p>To perform a wild card search, the % character can be used at the start and/or the end of the <i>pattern</i>.</p>
<p>Example:</p>

<pre><b>vmm listdomains -p %example%</b>
Matching domains
----------------
        [+] example.com
        [-]     e.g.example.com
        [-]     example.name
        [+] example.net
        [+] example.org</pre> <h3>listaddresses (ll)</h3>
<p><b>vmm listaddresses</b> [<b>-p</b> <i>pattern</i>]</p>
<p>This command lists all defined addresses. Addresses belonging to alias-domains are prefixed with a '-', addresses of regular domains with a '+'. Additionally, the letters 'u', 'a', and 'r' indicate the type of each address: user, alias and relocated respectively. The output can be limited with an optional <i>pattern</i>.</p>
<p>To perform a wild card search, the % character can be used at the start and/or the end of the <i>pattern</i>.</p>
<p>If you do not include an '@'-character in your pattern, the command will only match your pattern agains the <i>fqdn</i> of the addresses. A pattern like %user%@%example% will match against any address that contains the term 'user' in its <i>local-part</i> AND 'example' in its <i>fqdn.</i></p>
<p>Example:</p>

<pre><b>vmm listaddresses -p example.com</b>
<b>vmm listaddresses -p %master@%</b></pre> <h3>listaliases (la)</h3>
<p><b>vmm listaliases</b> [<b>-p</b> <i>pattern</i>]</p>
<p>This command lists all defined aliases. Aliases belonging to alias-domains are prefixed with a '-', addresses of regular domains with a '+'. The output can be limited with an optional <i>pattern</i>.</p>
<p>To perform a wild card search, the % character can be used at the start and/or the end of the <i>pattern</i>.</p>
<p>If you do not include an '@'-character in your pattern, the command will only match your pattern agains the <i>fqdn</i> of the addresses. A pattern like %user%@%example% will match against any address that contains the term 'user' in its <i>local-part</i> AND 'example' in its <i>fqdn.</i></p>
<p>Example:</p>

<pre><b>vmm listaliases -p example.com</b>
<b>vmm listaliases -p %master@%</b></pre> <h3>listrelocated (lr)</h3>
<p><b>vmm listrelocated</b> [<b>-p</b> <i>pattern</i>]</p>
<p>This command lists all defined relocated addresses. Relocated entries belonging to alias-domains are prefixed with a '-', addresses of regular domains with a '+'. The output can be limited with an optional <i>pattern</i>.</p>
<p>To perform a wild card search, the % character can be used at the start and/or the end of the <i>pattern</i>.</p>
<p>If you do not include an '@'-character in your pattern, the command will only match your pattern agains the <i>fqdn</i> of the addresses. A pattern like %user%@%example% will match against any address that contains the term 'user' in its <i>local-part</i> AND 'example' in its <i>fqdn.</i></p>
<p>Example:</p>

<pre><b>vmm listrelocated -p example.com</b>
<b>vmm listrelocated -p %master@%</b></pre> <h3>listusers (lu)</h3>
<p><b>vmm listusers</b> [<b>-p</b> <i>pattern</i>]</p>
<p>This command lists all user accounts. User accounts belonging to alias-domains are prefixed with a '-', addresses of regular domains with a '+'. The output can be limited with an optional <i>pattern</i>.</p>
<p>To perform a wild card search, the % character can be used at the start and/or the end of the <i>pattern</i>.</p>
<p>If you do not include an '@'-character in your pattern, the command will only match your pattern agains the <i>fqdn</i> of the addresses. A pattern like %user%@%example% will match against any address that contains the term 'user' in its <i>local-part</i> AND 'example' in its <i>fqdn.</i></p>
<p>Example:</p>

<pre><b>vmm listusers -p example.com</b>
<b>vmm listusers -p %master@%</b></pre> <h3>listpwschemes (lp)</h3>
<p><b>vmm listpwschemes</b></p>
<p>This subcommand lists all password schemes which could be used in the <i>vmm.cfg</i> as value of the <i>misc.password_scheme</i> option. The output varies, depending on the used Dovecot version and the system's libc. <br/> Additionally a few usable encoding suffixes will be displayed. One of them can be appended to the password scheme.</p>
<p>Example:</p>

<pre><b>vmm listpwschemes</b>
Usable password schemes
-----------------------
        CLEARTEXT CRAM-MD5 CRYPT DIGEST-MD5 HMAC-MD5 LANMAN LDAP-MD5 MD5
        MD5-CRYPT NTLM OTP PLAIN PLAIN-MD4 PLAIN-MD5 RPA SHA SHA1 SHA256
        SHA256-CRYPT SHA512 SHA512-CRYPT SKEY SMD5 SSHA SSHA256 SSHA512
Usable encoding suffixes
------------------------
        .B64 .BASE64 .HEX</pre> <h2>DOMAIN SUBCOMMANDS</h2> <h3>domainadd (da)</h3>
<p><b>vmm domainadd</b> <i>fqdn</i> [<b>-n</b> <i>note</i>] [<b>-t</b> <i>transport</i>]</p>
<dl> 
<dt><b>-n </b><i>note</i></dt> 
<dd>the note that should be set.</dd> 
<dt><b>-t </b><i>transport</i></dt> 
<dd>a Postfix transport (transport: or transport:nexthop).</dd>
</dl>
<p>Adds the new domain into the database and creates the domain directory.</p>
<p>If the optional argument <i>transport</i> is given, it will override the default transport (<i>domain.transport</i>) from <i>vmm.cfg</i>. The specified <i>transport</i> will be the default transport for all new accounts in this domain.</p>
<p>Configuration-related behavior:</p> <dl> 
<dt><i>domain.auto_postmaster</i></dt> 
<dd>When that option is set to <b>true</b> (default) <b>vmm</b> will automatically create the postmaster account for the new domain and prompt for <b>postmaster@</b><i>fqdn</i>'s password.</dd> 
<dt><i>account.random_password</i></dt> 
<dd>When the value of that option is also set to <b>true</b>, <b>vmm</b> will automatically create the postmaster account for the new domain and print the generated postmaster password to stdout.</dd>
</dl> <p>Examples:</p>

<pre><b>vmm domainadd support.example.com -t smtp:[mx1.example.com]:2025</b>
Creating account for postmaster@support.example.com
Enter new password:
Retype new password:
<b>vmm cs account.random_password true</b>
<b>vmm domainadd sales.example.com</b>
Creating account for postmaster@sales.example.com
Generated password: pLJUQ6Xg_z</pre> <h3>domaindelete (dd)</h3>
<p><b>vmm domaindelete </b><i>fqdn</i> [<b>--delete-directory</b>] [<b>--force</b>]</p>
<dl> 
<dt><b>--delete-directory</b></dt> 
<dd>When this option is given, <b>vmm</b> will delete the directory of the given domain. This overrides the <i>domain.delete_directory</i> setting of <i>vmm.cfg</i>.</dd> 
<dt><b>--force</b></dt> 
<dd>Use this option in oder to force the deletion of the domain, even if there are accounts, aliases, catch-all accounts and/or relocated users.</dd>
</dl>
<p>This subcommand deletes the domain specified by <i>fqdn</i>.</p>
<p>If there are accounts, aliases and/or relocated users assigned to the given domain, <b>vmm</b> will abort the requested operation and show an error message. If you know, what you are doing, you can specify the optional argument <b>--force</b>.</p>
<p>If you really always know what you are doing, edit your <i>vmm.cfg</i> and set the option <i>domain.force_deletion</i> to <b>true</b>.</p> <h3>domaininfo (di)</h3>
<p><b>vmm domaininfo</b> <i>fqdn</i> [<b>-d</b> <i>details</i>]</p>
<p>This subcommand shows some information about the given domain.</p>
<p>For a more detailed information about the domain the optional argument <i>details</i> can be specified. A possible <i>details</i> value can be one of the following six keywords:</p> <dl> 
<dt><b>accounts</b></dt> 
<dd>to list the e-mail addresses of all existing user accounts</dd> 
<dt><b>aliasdomains</b></dt> 
<dd>to list all assigned alias domain names</dd> 
<dt><b>aliases</b></dt> 
<dd>to list all available alias e-mail addresses</dd> 
<dt><b>catchall</b></dt> 
<dd>to list all catch-all destinations</dd> 
<dt><b>relocated</b></dt> 
<dd>to list the e-mail addresses of all relocated users</dd> 
<dt><b>full</b></dt> 
<dd>to list all information mentioned above</dd>
</dl> <p>Example:</p>

<pre><b>vmm domaininfo sales.example.com</b>
Domain information
------------------
        Domain Name......: sales.example.com
        GID..............: 70708
        Domain Directory.: /srv/mail/c/70708
        Quota Limit/User.: Storage: 500.00 MiB; Messages: 10,000
        Active Services..: IMAP SIEVE
        Transport........: lmtp:unix:private/dovecot-lmtp
        Alias Domains....: 0
        Accounts.........: 1
        Aliases..........: 0
        Relocated........: 0
        Catch-All Dests..: 1</pre> <h3>domainquota (dq)</h3>
<p><b>vmm domainquota</b> <i>fqdn storage</i> [<b>-m</b> <i>messages</i>] [<b>--force</b>]</p>
<p>This subcommand is used to configure a new quota limit for the accounts of the domain - not for the domain itself.</p>
<p>The default quota limit for accounts is defined in the <i>vmm.cfg</i> (<i>domain.quota_bytes</i> and <i>domain.quota_messages</i>).</p>
<p>The new quota limit will affect only those accounts for which the limit has not been overridden. If you want to restore the default to all accounts, you may pass the optional argument <b>--force</b>. <br/> When the argument <i>messages</i> was omitted the default number of messages <b>0</b> (zero) will be applied.</p>
<p>Example:</p>

<pre><b>vmm domainquota example.com 1g --force</b></pre> <h3>domainservices (ds)</h3>
<p><b>vmm domainservices</b> <i>fqdn</i> (<b>-e</b> <i>service ...</i>| -d <i>service ...</i>) [<b>--force</b>]</p>
<p>To define which services could be used by the users of the domain — with the given <i>fqdn</i> — use this subcommand.</p>
<p>If you pass them after -e, each supplied <i>service</i> will be enabled/usable. If you pass them after -d, they will become deactivated/unusable. Possible service names are: <b>imap</b>, <b>pop3</b>, <b>sieve</b> and <b>smtp</b>. <br/> The new service set will affect only those accounts for which the set has not been overridden. If you want to restore the default to all accounts, you may pass the option <b>--force</b>.</p> <h3>domaintransport (dt)</h3>
<p><b>vmm domaintransport</b><i> fqdn transport</i> [<b>--force</b>]</p>
<p>A new transport for the indicated domain can be set with this subcommand.</p>
<p>The new transport will affect only those accounts for which the transport has not been overridden. If you want to restore the default to all accounts, you may give the option <b>--force</b>.</p>
<p>Example:</p>

<pre><b>vmm domaintransport support.example.com dovecot:</b></pre> <h3>domainnote (do)</h3>
<p><b>vmm domainnote</b><i> fqdn</i> <b>-d</b>|<b>-n</b> <i>note</i></p>
<dl> 
<dt><b>-d</b></dt> 
<dd>delete the domain's note.</dd> 
<dt><b>-n </b><i>note</i></dt> 
<dd>the note that should be set.</dd>
</dl>
<p>With this subcommand, it is possible to attach a note to the specified domain. In order to delete an existing note, pass the <b>-d</b> option.</p>
<p>Example:</p>

<pre><b>vmm do example.com -n `Belongs to Robert'</b></pre> <h2>ALIAS DOMAIN SUBCOMMANDS</h2>
<p>An alias domain is an alias for a domain that was previously added with the subcommand <b>domainadd</b>. All accounts, aliases and relocated users from the domain will be also available in the alias domain. <br/> In the following is to be assumed that example.net is an alias for example.com.</p>
<p>Postfix will not accept erroneously e-mails for unknown.user@example.net and bounce them back later to the mostly faked sender. Postfix will immediately reject all e-mails addressed to nonexistent users. <br/> This behavior is ensured as long as you use the recommended database queries in your <i>$config_directory/pgsql-*.cf</i> configuration files.</p> <h3>aliasdomainadd (ada)</h3>
<p><b>vmm aliasdomainadd</b><i> fqdn destination</i></p>
<p>This subcommand adds the new alias domain (<i>fqdn</i>) to the <i>destination</i> domain that should be aliased.</p>
<p>Example:</p>

<pre><b>vmm aliasdomainadd example.net example.com</b></pre> <h3>aliasdomaindelete (add)</h3>
<p><b>vmm aliasdomaindelete</b><i> fqdn</i></p>
<p>Use this subcommand if the alias domain <i>fqdn</i> should be removed.</p>
<p>Example:</p>

<pre><b>vmm aliasdomaindelete e.g.example.com</b></pre> <h3>aliasdomaininfo (adi)</h3>
<p><b>vmm aliasdomaininfo</b><i> fqdn</i></p>
<p>This subcommand shows to which domain the alias domain <i>fqdn</i> is assigned to.</p>
<p>Example:</p>

<pre><b>vmm adi example.net</b>
Alias domain information
------------------------
        The alias domain example.net belongs to:
            * example.com</pre> <h3>aliasdomainswitch (ads)</h3>
<p><b>vmm aliasdomainswitch</b><i> fqdn destination</i></p>
<p>If the destination of the existing alias domain <i>fqdn</i> should be switched to another <i>destination</i> use this subcommand.</p>
<pre>Example:</pre>
<pre><b>vmm aliasdomainswitch example.name example.org</b></pre> <h2>ACCOUNT SUBCOMMANDS</h2> <h3>useradd (ua)</h3>
<p><b>vmm useradd</b> <i>address</i> [<b>-n</b> <i>note</i>] [<b>-p</b> <i>password</i>]</p>
<dl> 
<dt><b>-n </b><i>note</i></dt> 
<dd>the note that should be set.</dd> 
<dt><b>-p </b><i>password</i></dt> 
<dd>the new user's password.</dd>
</dl>
<p>Use this subcommand to create a new e-mail account for the given <i>address</i>.</p>
<p>If the <i>password</i> is not provided, <b>vmm</b> will prompt for it interactively. When no <i>password</i> is provided and <i>account.random_password</i> is set to <b>true</b>, <b>vmm</b> will generate a random password and print it to stdout after the account has been created.</p>
<p>Examples:</p>

<pre><b>vmm ua d.user@example.com -p &quot;A 5ecR3t P4s5\/\/0rd&quot;</b>
<b>vmm useradd e.user@example.com</b>
Enter new password:
Retype new password:</pre> <h3>userdelete (ud)</h3>
<p><b>vmm userdelete</b><i> address</i> [<b>--delete-directory</b>] [<b>--force</b>]</p>
<dl> 
<dt><b>--delete-directory</b></dt> 
<dd>When this option is present, <b>vmm</b> will also delete the account's home directory. This overrides the <i>account.delete_directory</i> setting of <i>vmm.cfg</i>.</dd> 
<dt><b>--force</b></dt> 
<dd>When this option is given, <b>vmm</b> will delete the account, even if there are aliases with the account's address as their destination. Those aliases will be deleted too.</dd>
</dl>
<p>Use this subcommand to delete the account with the given <i>address</i>.</p>
<p>If there are one or more aliases with an identical destination address, <b>vmm</b> will abort the requested operation and show an error message. To prevent this, give the optional argument <b>--force</b>.</p> <h3>userinfo (ui)</h3>
<p><b>vmm userinfo</b> <i>address</i> [<b>-d</b> <i>details</i>]</p>
<p>This subcommand displays some information about the account specified by <i>address</i>.</p>
<p>If the optional argument <i>details</i> is given some more information will be displayed. Possible values for <i>details</i> are:</p> <dl> 
<dt><b>aliases</b></dt> 
<dd>to list all alias addresses with the destination <i>address</i></dd> 
<dt><b>du</b></dt> 
<dd>to display the disk usage of the user's mail directory. In order to summarize the disk usage each time this subcommand is executed automatically, set <i>account.disk_usage</i> in your <i>vmm.cfg</i> to <b>true</b>.</dd> 
<dt><b>full</b></dt> 
<dd>to list all information mentioned above</dd>
</dl> <p>Example:</p>

<pre><b>vmm ui d.user@example.com</b>
Account information
-------------------
        Address..........: d.user@example.com
        Name.............: None
        UID..............: 79881
        GID..............: 70704
        Home.............: /srv/mail/2/70704/79881
        Mail_Location....: mdbox:~/mdbox
        Quota Storage....: [  0.00%] 0/500.00 MiB
        Quota Messages...: [  0.00%] 0/10,000
        Transport........: lmtp:unix:private/dovecot-lmtp
        SMTP.............: disabled
        POP3.............: disabled
        IMAP.............: enabled
        SIEVE............: enabled</pre> <h3>username (un)</h3>
<p><b>vmm username</b><i> address</i> <b>-d</b>|<b>-n</b> <i>name</i></p>
<dl> 
<dt><b>-d</b></dt> 
<dd>delete the user's name.</dd> 
<dt><b>-n </b><i>name</i></dt> 
<dd>a user's real name.</dd>
</dl>
<p>The user's real <i>name</i> can be set/updated with this subcommand.</p>
<p>In order to delete the value stored for the account, pass the <b>-d</b> option.</p>
<p>Example:</p>

<pre><b>vmm un d.user@example.com -n &quot;John Doe&quot;</b></pre> <h3>userpassword (up)</h3>
<p><b>vmm userpassword</b><i> address</i> ([<b>-p</b> <i>password</i>] [<b>-s</b> <i>scheme</i>] | <b>--hash</b> <i>pwhash</i>])</p>
<dl> 
<dt><b>-p </b><i>password</i></dt> 
<dd>The user's new password.</dd> 
<dt><b>-s </b><i>scheme</i></dt> 
<dd>When a <i>scheme</i> was specified, it overrides the <i>misc.password_scheme</i> setting, configured in the <i>vmm.cfg</i> file.</dd> 
<dt><b>--hash </b><i>pwhash</i></dt> 
<dd>A hashed password, prefixed with <b>{</b><i>SCHEME</i><b>};</b> as generated by <b>doveadm pw</b>. You should enclose the hashed password in single quotes, if it contains one ore more dollar signs (<b>$</b>).</dd>
</dl>
<p>The password of an account can be updated with this subcommand.</p>
<p>If no <i>password</i> or <i>pwhash</i> was provided, <b>vmm</b> will prompt for a password interactively.</p>
<dl> 
<dt>Note:</dt> 
<dd>When passing a hashed password, <b>vmm</b> checks only if the included <i>SCHEME</i> is supported by your Dovecot installation. No further checks are done.</dd>
</dl>
<p>Example:</p>

<pre><b>vmm up d.user@example.com -p &quot;A |\/|0r3 5ecur3 P4s5\/\/0rd?&quot;</b></pre> <h3>usernote (uo)</h3>
<p><b>vmm usernote</b><i> address</i> <b>-d</b>|<b>-n</b> <i>note</i></p>
<dl> 
<dt><b>-d</b></dt> 
<dd>delete the user's note.</dd> 
<dt><b>-n </b><i>note</i></dt> 
<dd>the note that should be set.</dd>
</dl>
<p>With this subcommand, it is possible to attach a note to the specified account. In order to delete an existing note, pass the <b>-d</b> option.</p>
<p>Example:</p>

<pre><b>vmm uo d.user@example.com -n `Only needed until end of May 2013'</b></pre> <h3>userquota (uq)</h3>
<p><b>vmm userquota</b><i> address storage</i> [<b>-m</b> <i>messages</i>]</p>
<p>This subcommand is used to set a new quota limit for the given account.</p>
<p>When the argument <i>messages</i> was omitted the default number of messages <b>0</b> (zero) will be applied.</p>
<p>Instead of <i>storage</i> limit pass the keyword <b>domain</b> to remove the account-specific override, causing the domain's value to be in effect.</p>
<p>Example:</p>

<pre><b>vmm userquota d.user@example.com 750m</b></pre> <h3>userservices (us)</h3>
<p><b>vmm userservices</b> <i>address</i> (<b>-e</b> <i>service ...</i>| -d <i>service ...</i>| -r<b>)</b></p>
<p>To grant a user access to the specified services, use this command.</p>
<p>If you pass services after -e, each service will be enabled/usable. If you pass them after -d they will be disabled/unusable. in order to restore the domain defaults on the <i>address</i>, pass -r without any more parameters.</p>
<p>Example:</p>

<pre><b>vmm userservices d.user@example.com -d smtp imap</b></pre> <h3>usertransport (ut)</h3>
<p><b>vmm usertransport</b><i> address transport</i></p>
<p>A different <i>transport</i> for an account can be specified with this subcommand.</p>
<p>Instead of <i>transport</i> pass 'domain' to remove the account-specific override, causing the domain's value to be in effect.</p>
<p>Example: <br/> Assumed you want to use Dovecot's <b><a href="/docs/linux/man/1-dsync/">dsync</a></b>(1) to convert a user's mailbox from Maildir format to mdbox format, you can tell Postfix to retry later.</p>

<pre><b>vmm ut d.user@example.com &quot;retry:4.0.0 Mailbox being migrated&quot;</b>
# convert the mailbox ... then set the transport to Dovecot's lmtp
<b>vmm ut d.user@example.com lmtp:unix:private/dovecot-lmtp</b></pre> <h2>ALIAS SUBCOMMANDS</h2> <h3>aliasadd (aa)</h3>
<p><b>vmm aliasadd</b><i> address destination ...</i></p>
<p>This subcommand is used to create a new alias <i>address</i> with one or more <i>destination</i> addresses.</p>
<p>Within the destination address, the placeholders <i>%n</i>, <i>%d</i>, and <i>%=</i> will be replaced by the local part, the domain, or the email address with '@' replaced by '=' respectively. In combination with alias domains, this enables domain-specific destinations.</p>
<p>Examples:</p>

<pre><b>vmm aliasadd john.doe@example.com d.user@example.com</b>
<b>vmm aa support@example.com d.user@example.com e.user@example.com</b>
<b>vmm aa postmaster@example.com postmaster+%d@example.org</b></pre> <h3>aliasdelete (ad)</h3>
<p><b>vmm aliasdelete</b><i> address</i> [<i>destination</i> ...]</p>
<p>This subcommand is used to delete one or multiple <i>destination</i>s from the alias with the given <i>address</i>.</p>
<p>When no <i>destination</i> address was specified the alias with all its destinations will be deleted.</p>
<p>Example:</p>

<pre><b>vmm ad support@example.com d.user@example.com</b></pre> <h3>aliasinfo (ai)</h3>
<p><b>vmm aliasinfo</b><i> address</i></p>
<p>Information about the alias with the given <i>address</i> can be displayed with this subcommand.</p>
<p>Example:</p>

<pre><b>vmm aliasinfo support@example.com</b>
Alias information
-----------------
        Mail for support@example.com will be redirected to:
             * e.user@example.com</pre> <h2>RELOCATED SUBCOMMANDS</h2> <h3>relocatedadd (ra)</h3>
<p><b>vmm relocatedadd</b><i> address newaddress</i></p>
<p>A new relocated user can be created with this subcommand.</p>
<p><i>address</i> is the user's ex-email address, for example b.user@example.com, and <i>newaddress</i> points to the new email address where the user can be reached.</p>
<p>Example:</p>

<pre><b>vmm relocatedadd b.user@example.com b-user@company.tld</b></pre> <h3>relocatedinfo (ri)</h3>
<p><b>vmm relocatedinfo </b><i>address</i></p>
<p>This subcommand shows the new address of the relocated user with the given <i>address</i>.</p>
<p>Example:</p>

<pre><b>vmm relocatedinfo b.user@example.com</b>
Relocated information
---------------------
        User `b.user@example.com' has moved to `b-user@company.tld'</pre> <h3>relocateddelete (rd)</h3>
<p><b>vmm relocateddelete </b><i>address</i></p>
<p>Use this subcommand in order to delete the relocated user with the given <i>address</i>.</p>
<p>Example:</p>

<pre><b>vmm relocateddelete b.user@example.com</b></pre> <h2>CATCH-ALL SUBCOMMANDS</h2> <h3>catchalladd (caa)</h3>
<p><b>vmm catchalladd</b><i> fqdn destination ...</i></p>
<p>This subcommand allows to specify destination addresses for a domain, which shall receive mail addressed to unknown local parts within that domain. Those catch-all aliases hence &quot;catch all&quot; mail to any address in the domain (unless a more specific alias, mailbox or relocated entry exists).</p>
<p>WARNING: Catch-all addresses can cause mail server flooding because spammers like to deliver mail to all possible combinations of names, e.g. to all addresses between abba@example.org and zztop@example.org.</p>
<p>Example:</p>

<pre><b>vmm catchalladd example.com user@example.org</b></pre> <h3>catchallinfo (cai)</h3>
<p><b>vmm catchallinfo </b><i>fqdn</i></p>
<p>This subcommand displays information about catch-all aliases defined for a domain.</p>
<p>Example:</p>

<pre><b>vmm catchallinfo example.com</b>
Catch-all information
---------------------
  Mail to unknown local-parts in domain example.com will be sent to:
         * user@example.org</pre> <h3>catchalldelete (cad)</h3>
<p><b>vmm catchalldelete </b><i>fqdn</i> [<i>destination</i> ...]</p>
<p>With this subcommand, catch-all aliases defined for a domain can be removed, either all of them, or those <i>destination</i>s which were specified explicitly.</p>
<p>Example:</p>

<pre><b>vmm catchalldelete example.com user@example.com</b></pre> <h2>FILES</h2>
<dl> 
<dt><i>/root/vmm.cfg</i></dt> 
<dd>will be used when found.</dd> 
<dt><i>/usr/local/etc/vmm.cfg</i></dt> 
<dd>will be used when the above file doesn't exist.</dd> 
<dt><i>/etc/vmm.cfg</i></dt> 
<dd>will be used when none of the both above mentioned files exists.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-doveadm-pw/">doveadm-pw</a></b>(1), <b><a href="/docs/linux/man/1-dsync/">dsync</a></b>(1), <b><a href="/docs/linux/man/5-transport/">transport</a></b>(5), <b>vmm.cfg</b>(5)</p> <h2>INTERNET RESOURCES</h2>
<dl> 
<dt>Homepage</dt> 
<dd>http://vmm.localdomain.org/</dd> 
<dt>Project site</dt> 
<dd>http://sf.net/projects/vmm/</dd> 
<dt>Bug tracker</dt> 
<dd>https://bitbucket.org/pvo/vmm/issues</dd>
</dl> <h2>COPYING</h2>
<p>vmm and its manual pages were written by Pascal Volk &lt;user+vmm AT localhost.localdomain.org&gt; and are licensed under the terms of the BSD License.</p>
