---
title: "smbldap-usermod(8)"
name: "smbldap-usermod"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smbldap-usermod/"
description: "smbldap-usermod – Modify a user account"
---

<p>smbldap-usermod – Modify a user account</p> <h2>SYNOPSIS</h2>
<pre><code>smbldap-usermod [-c gecos] [-d home_dir] [-r login_name] [-u uid] [-g gid] [-o] [-G group[,...]] [-s shell] [-N first_name] [-S surname] [-P] [-M mail[,...]] [-T mail,[..]] [--shadowExpire date/n] [--shadowMax n] [--shadowMin n] [--shadowInactive n] [--shadowWarning n] [-L] [-U] [-a] [-e expiration_date/n] [--sambaExpire date/n] [-A canchange] [-B mustchange] [-C smbhome] [-D homedrive] [-E scriptpath] [-F profilepath] [-H acctflags] [-I] [-J] [-h] login</code></pre><h2>DESCRIPTION</h2>
<p>The smbldap-usermod command modifies the system account files to reflect the changes that are specified on the command line.</p> <h3>UNIX options</h3>
<p>-c, --gecos gecos <br/> The new value of the user's comment field (gecos). (Don't use this to modify displayName or cn. Use -N and -S options combined instead).</p>
<p>-d, --homedir home_dir <br/> The user's new login directory.</p>
<p>-r, --rename new_user <br/> Allow one to rename a user. This option will update the dn attribute for the user. You can also update others attributes using the corresponding script options.</p>
<p>-u, --uid uid <br/> The numerical value of the user's ID. This value must be unique, unless the -o option is used. The value must be non negative. Any files which the user owns and which are located in the directory tree rooted at the user's home directory will have the file user ID changed automatically. Files outside of the user's home directory must be altered manually.</p>
<p>-o, --canBeNotUnique <br/> uidNumber can be non unique</p>
<p>-g, --gid initial_group <br/> The group name or number of the user's new initial login group. The group name must exist. A group number must refer to an already existing group. The default group number is 1.</p>
<p>-G, --group [+-]group,[...] <br/> A list of supplementary groups which the user is also a member of. Each group is separated from the next by a comma, with no intervening whitespace. The groups are subject to the same restrictions as the group given with the -g option. If the user is currently a member of a group which is not listed, the user will be removed from the group, unless the '+' or '-' caracter is used to add or remove groups to initial ones.</p>
<p>-s, --shel shell <br/> The name of the user's new login shell. Setting this field to blank causes the system to select the default <br/> login shell.</p>
<p>-N, --givenName <br/> set the user's given name (attribute givenName). Additionally used to set the first name in displayName and cn.</p>
<p>-S, --surname <br/> Set the user's surname (attribute sn). Additionally used to set the last name in displayName and cn.</p>
<p>-P <br/> End by invoking smbldap-passwd to change the user password (both unix and samba passwords)</p>
<p>-M, --mailAddresses mail,[...] <br/> mailAddresses (comma separated)</p>
<p>-T, --mailToAddress mail,[...] <br/> mailToAddress (forward address) (comma separated)</p>
<p>--shadowExpire &lt;YYYY-MM-DD/n&gt; <br/> Set the expiration date for the user password. This only affect unix account. The date may be specified as either YYYY-MM-DD or 'n' days from day. The 'n' syntax also supports the extended format (#y)(#m)(#d) for years, months, and days from today. One need not specify all three, so all of the following are examples of valid input: '5y4m2d' (5 years, 4 months, and 2 days), '5y' (5 years), '5y2d' (5 years and 2 days), and '3' (3 days). This option calls the internal 'timelocal' command to set calculate the number of seconds from Junary 1 1970 to the specified date.</p>
<p>--shadowMax &lt;n&gt; <br/> User must change the password, at least, every 'n' days</p>
<p>--shadowMin &lt;n&gt; <br/> User must wait 'n' days once the password has changed before changing it again</p>
<p>--shadowInactive &lt;n&gt; <br/> Number of days of inactivity allowed for the specified user</p>
<p>--shadowWarning &lt;n&gt; <br/> User is warned that the password must be changed four days before the password expires</p>
<p>-L, --shadowLock <br/> Lock unix user's password. This puts a '!' in front of the encrypted password, effectively disabling the password.</p>
<p>-U, --shadowUnlock <br/> Unlock unix user's password. This removes the '!' in front of the encrypted password.</p> <h3>SAMBA options</h3>
<p>-a, --addsambaSAMAccount <br/> Add the sambaSAMAccount objectclass to the specified user account. This allow the user to become a samba user.</p>
<p>-e, --expire &lt;YYYY-MM-DD(HH:MM:SS)/n&gt; <br/> Sets the expiration for both samba (--sambaExpire) and shadow (--shadowExpire).</p>
<p>--ou node <br/> The user's account will be moved to the specified organazional unit. It is relative to the user suffix dn ($usersdn) defined in the configuration file. <br/> Ex: 'ou=admin,ou=all'</p>
<p>--sambaExpire &lt;YYYY-MM-DD HH:MM:SS/n&gt; <br/> Set the expiration date for the user account. This only affects the samba account. The date must be in the following format: YYYY-MM-DD HH:MM:SS. The n-days format of shadowExpire is also supported. This option uses the internal 'timelocal' command to set calculate the number of seconds from Junary 1 1970 to the specified date.</p>
<p>-A, --sambaPwdCanChange <br/> can change password ? 0 if no, 1 if yes</p>
<p>-B, --sambaPwdMustChange <br/> must change password ? 0 if no, 1 if yes</p>
<p>-C, --sambaHomePath path <br/> sambaHomePath (SMB home share, like '\\\\PDC-SRV\\homes')</p>
<p>-D, --sambaHomeDrive drive <br/> sambaHomeDrive (letter associated with home share, like 'H:')</p>
<p>-E, --sambaLogonScript script <br/> sambaLogonScript, relative to the [netlogon] share (DOS script to execute on login, like 'foo.bat')</p>
<p>-F, --sambaProfilePath path <br/> sambaProfilePath (profile directory, like '\\\\PDC-SRV\\profiles\\foo')</p>
<p>-H, --sambaAcctFlags flags <br/> sambaAcctFlags, spaces and trailing bracket are ignored (samba account control bits like '[NDHTUMWSLKI]')</p>
<p>-I, --sambaDisable <br/> disable user. Can't be used with -H or -J</p>
<p>-J, --sambaEnable <br/> enable user. Can't be used with -H or -I</p>
<p>-h, --help <br/> print this help</p> <h2>SEE ALSO</h2>
<p><b>usermod</b>(1)</p>
