---
title: "vmm.cfg(5)"
name: "vmm-cfg"
section: "5"
letter: "v"
url: "/docs/linux/man/5-vmm-cfg/"
description: "vmm.cfg – configuration file for vmm"
---

<p>vmm.cfg – configuration file for vmm</p> <h2>SYNOPSIS</h2>
<pre><code>vmm.cfg</code></pre><h2>DESCRIPTION</h2>
<p><b>vmm</b>(1) reads its configuration data from <i>vmm.cfg</i>.</p>
<p>The configuration file is split into multiple sections. A section starts with the section name, enclosed in square brackets `<b>[</b>' and `<b>]</b>', followed by `<i>option</i> = <i>value</i>' pairs. <br/> Whitespace around the `=' and at the end of a value is ignored. Empty lines and lines starting with `#' or `;' will be ignored.</p>
<p>Each value uses one of the following data types:</p>
<dl> 
<dt><i>Boolean</i></dt> 
<dd>to indicate if something is enabled/activated (true) or disabled/deactivated (false). <br/> Accepted values for <i>true</i> are: <b>1</b>,<b> yes</b>,<b> true</b> and <b>on</b>. <br/> Accepted values for <i>false</i> are: <b>0</b>,<b> no</b>,<b> false</b> and <b>off</b>.</dd> 
<dt><i>Int</i></dt> 
<dd>an integer number, written without a fractional or decimal component. <br/> For example <b>1</b>,<b> 50</b> or <b>321</b> are integers.</dd> 
<dt><i>String</i></dt> 
<dd>a sequence of characters and/or numbers. <br/> For example `<b>word</b>', `<b>hello world</b>' or `<b>/usr/bin/strings</b>' are strings.</dd>
</dl>
<p>Most options have a default value, shown in parentheses after the option's name. In order to use a option's default setting, comment out the line, either with a <b>#</b> or <b>;</b> or simply remove the setting from <i>vmm.cfg</i>.</p>
<p>A minimal <i>vmm.cfg</i> would be:</p>

<pre>[database]
user = me
pass = xxxxxxxx
[misc]
dovecot_version = 2.2.11</pre> <h2>SEARCH ORDER</h2>
<p>By default <b>vmm</b>(1) looks for the <i>vmm.cfg</i> file in the following directories in the order listed:</p> <dl> 
<dt><i>/root</i></dt> 
 
<dt><i>/usr/local/etc</i></dt> 
 
<dt><i>/etc</i></dt> 

</dl> <p>The first configuration file found will be used.</p> <h2>SECTION ACCOUNT</h2>
<p>The options in the section <b>account</b> are used to specify user account related settings.</p> <h3>account.delete_directory</h3>
<p><b>delete_directory</b> (default: false) : <i>Boolean</i></p>
<p>Determines the behavior of <b>vmm</b>(1) when an account is deleted (userdelete). If this option is set to <i>true</i> the user's home directory will be deleted recursively.</p> <h3>account.directory_mode</h3>
<p><b>directory_mode</b> (default: 448) : <i>Int</i></p>
<p>Access mode for a user's home directory and all directories inside. The value has to be specified in decimal (base 10) notation. <br/> For example: `drwx------' → octal 0700 → decimal 448</p> <h3>account.disk_usage</h3>
<p><b>disk_usage</b> (default: false) : <i>Boolean</i></p>
<p>Determines whether the disk usage of a user's mail directory always should be summarized, using <b><a href="/docs/linux/man/1-du/">du</a></b>(1), and displayed with the account information (userinfo).</p>
<p>This could be slow on large Maildirs. When you have enabled quotas, <b>vmm</b>'s userinfo subcommand will also display the current quota usage of the account. You may also use userinfo's optional details-argument <b>du</b> or <b>full</b>, in order to display the current disk usage of an account's mail directory.</p> <h3>account.password_length</h3>
<p><b>password_length</b> (default: 8) : <i>Int</i></p>
<p>Determines how many characters and/or numbers should be used for randomly generated passwords. Any value less than 8 will be increased to 8.</p> <h3>account.random_password</h3>
<p><b>random_password</b> (default: false) : <i>Boolean</i></p>
<p>Determines whether <b>vmm</b>(1) should generate a random password when no password was given for the useradd subcommand. If this option is set to <i>false</i> <b>vmm</b> will prompt you to enter a password for the new account.</p>
<p>You can specify the password length of generated passwords with the <i>account.password_length</i> option.</p> <h2>SECTION BIN</h2>
<p>The <b>bin</b> section is used to specify some paths to some binaries required by <b>vmm</b>(1).</p> <h3>bin.doveadm</h3>
<p><b>doveadm</b> (default: /usr/bin/doveadm) : <i>String</i></p>
<p>The absolute path to the <b><a href="/docs/linux/man/1-doveadm/">doveadm</a></b>(1) binary.</p>
<p>This binary is used to generate a password hash, if <i>misc.password_scheme</i> is set to one of `CRAM-MD5', `HMAC-MD5', `LANMAN', `OTP', `RPA', `SCRAM-SHA-1' or `SKEY'. This binary will be also required if your Python installation doesn't support the md4 hash algorithm (hashlib + OpenSSL) used for the password schemes `PLAIN-MD4' and `NTLM'.</p>
<p>The <b><a href="/docs/linux/man/1-doveadm/">doveadm</a></b>(1) binary is also used to create a user's INBOX and additional mailboxes (<i>mailbox.folders</i>), when the <i>mailbox.format</i> is set to <b>mdbox</b> or <b>sdbox</b>.</p> <h3>bin.du</h3>
<p><b>du</b> (default: /usr/bin/du) : <i>String</i></p>
<p>The absolute path to <b><a href="/docs/linux/man/1-du/">du</a></b>(1). This binary is used to summarize the disk usage of a user's mail directory.</p> <h3>bin.postconf</h3>
<p><b>postconf</b> (default: /usr/sbin/postconf) : <i>String</i></p>
<p>The absolute path to Postfix' <b><a href="/docs/linux/man/1-postconf/">postconf</a></b>(1). This binary is required when <b>vmm</b>(1) has to check for some Postfix settings, e.g. the <i>virtual_alias_expansion_limit</i>.</p> <h2>SECTION DATABASE</h2>
<p>The <b>database</b> section is used to specify some options required to connect to the database.</p> <h3>database.host</h3>
<p><b>host</b> (default: localhost) : <i>String</i></p>
<p>Hostname or IP address of the database server.</p> <h3>database.name</h3>
<p><b>name</b> (default: mailsys) : <i>String</i></p>
<p>Name of the database.</p> <h3>database.pass</h3>
<p><b>pass</b> (default: <b>None</b>) : <i>String</i></p>
<p>Database password.</p> <h3>database.port</h3>
<p><b>port</b> (default: 5432) : <i>Int</i></p>
<p>The TCP port, on which the database server is listening for connections.</p> <h3>database.sslmode</h3>
<p><b>sslmode</b> (default: prefer) : <i>String</i></p>
<p>Determines whether and with what priority an SSL connection will be negotiated with the database server. Possible values are: <b>disabled</b>, <b>allow</b>, <b>prefer</b>, <b>require</b>, <b>verify-ca</b> and <b>verify-full</b>. The modes <b>verify-ca</b> and <b>verify-full</b> are available since PostgreSQL 8.4</p> <h3>database.user</h3>
<p><b>user</b> (default: <b>None</b>) : <i>String</i></p>
<p>Name of the database user.</p> <h2>SECTION DOMAIN</h2>
<p>The <b>domain</b> section specifies some domain related settings.</p>
<p>The quota limit (quota_bytes and quota_messages), service settings (imap, pop3, sieve and smtp) and the transport setting will be applied when a domain is created. In order to modify those settings for an existing domain, use one of the following <b>vmm</b>(1) subcommands:</p>
<dl> 
<dt><b>domainquota</b></dt> 
<dd>in order to update a domain's quota limit</dd> 
<dt><b>domainservices</b></dt> 
<dd>in order to assign a different service set to a domain</dd> 
<dt><b>domaintransport</b></dt> 
<dd>in order to set a new default domain transport</dd>
</dl>
<p>When an account is created, it inherits all the settings of the domain to which it is added. Different settings for an existing account can be set using the subcommands <b>userquota</b>, <b>userservices</b> and <b>usertransport</b>.</p> <h3>domain.auto_postmaster</h3>
<p><b>auto_postmaster</b> (default: true) : <i>Boolean</i></p>
<p>Determines if <b>vmm</b>(1) should create also a postmaster account when a new domain is created (domainadd).</p> <h3>domain.delete_directory</h3>
<p><b>delete_directory</b> (default: false) : <i>Boolean</i></p>
<p>Specifies whether the domain directory and all user directories inside should be deleted when a domain is deleted (domaindelete).</p> <h3>domain.directory_mode</h3>
<p><b>directory_mode</b> (default: 504) : <i>Int</i></p>
<p>Access mode for the domain directory in decimal (base 10) notation. <br/> For example: `drwxrwx---' → octal 0770 → decimal 504</p> <h3>domain.force_deletion</h3>
<p><b>force_deletion</b> (default: false) : <i>Boolean</i></p>
<p>Force the deletion of accounts and aliases when a domain is deleted (domaindelete).</p> <h3>domain.imap</h3>
<p><b>imap</b> (default: true) : <i>Boolean</i></p>
<p>Determines whether newly created users can log in via IMAP.</p> <h3>domain.pop3</h3>
<p><b>pop3</b> (default: true) : <i>Boolean</i></p>
<p>Determines whether newly created users can log in via POP3.</p> <h3>domain.quota_bytes</h3>
<p><b>quota_bytes</b> (default: 0) : <i>String</i></p>
<p>Quota limit in bytes. 0 means unlimited. This limit will be applied to all newly created domains.</p>
<p>The option's value can be written as an integer value, e.g.: <b>20480</b>. It's also possible to append one of the following prefixes to the limit: <b>b</b> (bytes), <b>k</b> (kilobytes), <b>M</b> (megabytes) or <b>G</b> (gigabytes). <br/> 1024 is the same as 1024b or 1k.</p> <h3>domain.quota_messages</h3>
<p><b>quota_messages</b> (default: 0) : <i>Int</i></p>
<p>Quota limit in number of messages. 0 means unlimited. This limit will be applied to all newly created domains.</p> <h3>domain.sieve</h3>
<p><b>sieve</b> (default: true) : <i>Boolean</i></p>
<p>Determines whether newly created users can log in via SIEVE (ManageSieve).</p> <h3>domain.smtp</h3>
<p><b>smtp</b> (default: true) : <i>Boolean</i></p>
<p>Determines whether newly created users can log in via SMTP (SMTP AUTH).</p> <h3>domain.transport</h3>
<p><b>transport</b> (default: lmtp:unix:private/dovecot-lmtp) : <i>String</i></p>
<p>Default transport for new domains. For details see <b><a href="/docs/linux/man/5-transport/">transport</a></b>(5).</p> <h2>SECTION MAILBOX</h2>
<p>The <b>mailbox</b> section is used to specify some options for new created mailboxes in the users home directories. The INBOX will be created always.</p> <h3>mailbox.folders</h3>
<p><b>folders</b> (default: Drafts:Sent:Templates:Trash) : <i>String</i></p>
<p>A colon separated list of mailboxes that should be created. If no additionally mailboxes should be created, set the value of this option to a single colon (`<b>:</b>').</p>
<p>If you want to create folders containing one or more subfolders, separate them with a single dot (`<b>.</b>').</p>
<p>If you want to use internationalized mailbox names (e.g. `Wysłane' or `Gelöschte Objekte'), write their names UTF-8 encoded. <b>vmm</b>(1) will convert internationalized mailbox names to a modified version of the UTF-7 encoding (see also: RFC 3501, section 5.1.3).</p> <h3>mailbox.format</h3>
<p><b>format</b> (default: maildir) : <i>String</i></p>
<p>The mailbox format to be used for a user's mailbox. Depending on the used Dovecot version (<i>misc.dovecot_version</i>) <b>vmm</b>(1) supports up to three formats:</p>
<dl> 
<dt><b>maildir</b></dt> 
<dd>Dovecot ≥ v1.0.0</dd> 
<dt><b>mdbox</b></dt> 
<dd>Dovecot ≥ v2.0.beta5</dd> 
<dt><b>sdbox</b></dt> 
<dd>Dovecot ≥ v2.0.rc3</dd>
</dl> <h3>mailbox.root</h3>
<p><b>root</b> (default: Maildir) : <i>String</i></p>
<p>Name of the mailbox root directory in a user's home directory. Commonly used names, depending on the used <i>mailbox.format</i>, are <b>Maildir</b>, <b>mdbox</b> or <b>sdbox</b>.</p> <h3>mailbox.subscribe</h3>
<p><b>subscribe</b> (default: true) : <i>Boolean</i></p>
<p>When this option is set to <b>true</b>, the mailboxes from the <i>mailbox.folders</i> option will be listed in the user's subscriptions file. If you don't want to subscribe the created mailboxes, set this option to <b>false</b>.</p> <h2>SECTION MISC</h2>
<p>The <i>misc</i> section is used to define miscellaneous settings.</p> <h3>misc.base_directory</h3>
<p><b>base_directory</b> (default: /srv/mail) : <i>String</i></p>
<p>All domain directories will be created inside this directory.</p> <h3>misc.crypt_blowfish_rounds</h3>
<p><b>crypt_blowfish_rounds</b> (default: 5) : <i>Int</i></p>
<p>Number of encryption rounds for the <i>password_scheme</i> <b>BLF-CRYPT</b>.</p>
<p>The value must be in range <b>4</b> - <b>31</b>.</p> <h3>misc.crypt_sha256_rounds</h3>
<p><b>crypt_sha256_rounds</b> (default: 5000) : <i>Int</i></p>
<p>Number of encryption rounds for the <i>password_scheme</i> <b>SHA256-CRYPT</b>.</p>
<p>The value must be in range <b>1000</b> - <b>999999999</b>.</p> <h3>misc.crypt_sha512_rounds</h3>
<p><b>crypt_sha512_rounds</b> (default: 5000) : <i>Int</i></p>
<p>Number of encryption rounds for the <i>password_scheme</i> <b>SHA512-CRYPT</b>.</p>
<p>The value must be in range <b>1000</b> - <b>999999999</b>.</p> <h3>misc.dovecot_version</h3>
<p><b>dovecot_version</b> (default: <b>None</b>) : <i>String</i></p>
<p>The version number of the currently used Dovecot version. (see: <b>dovecot --version</b>) <br/> When, for example, the command <b>dovecot --version</b> prints <i>2.0.beta4 (8818db00d347)</i>, set the value of this option to <b>2.0.beta4</b>.</p> <h3>misc.password_scheme</h3>
<p><b>password_scheme</b> (default: CRAM-MD5) : <i>String</i></p>
<p>Password scheme to use. To get a list of all usable password schemes execute the command <b>vmm lp</b>.</p>
<p>With Dovecot ≥ v1.1.alpha1 it is also possible to append an encoding suffix to the password_scheme. Supported encoding suffixes are: <b>.b64</b>, <b>.base64</b> and <b>.hex</b>. For example: PLAIN.BASE64</p>
<dl> 
<dt>Note:</dt> 
<dd>When setting another password scheme than <b>PLAIN</b> or <b>CRAM-MD5</b>, you have to remove <b>cram-md5</b> from the <i>auth_mechanisms</i> setting in your <i>dovecot/conf.d/10-auth.conf</i>.</dd>
</dl> <h2>EXAMPLE</h2>
<p>An example configuration. All options that are not listed in the configuration file will have their default values.</p>

<pre>[account]
password_length = 10
random_password = true
[database]
host = dbsrv8.example.net
pass = PY_SRJ}L/0p-oOk
port = 5433
sslmode = require
user = vmm
[domain]
quota_bytes = 500M
quota_messages = 10000
[mailbox]
folders = Drafts:Sent:Templates:Trash:Lists.Dovecot:Lists.Postfix
[misc]
crypt_sha512_rounds = 10000
dovecot_version = 2.2.11
password_scheme = SHA512-CRYPT.hex</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-postconf/">postconf</a></b>(1), <b>vmm</b>(1), <b><a href="/docs/linux/man/5-transport/">transport</a></b>(5)</p> <h2>INTERNET RESOURCES</h2>
<dl> 
<dt>Homepage</dt> 
<dd>http://vmm.localdomain.org/</dd> 
<dt>Project site</dt> 
<dd>http://sf.net/projects/vmm/</dd> 
<dt>Bug tracker</dt> 
<dd>https://bitbucket.org/pvo/vmm/issues</dd>
</dl> <h2>COPYING</h2>
<p>vmm and its manual pages were written by Pascal Volk &lt;user+vmm AT localhost.localdomain.org&gt; and are licensed under the terms of the BSD License.</p>
