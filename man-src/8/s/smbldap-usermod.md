---
title: "smbldap-usermod(8)"
name: "smbldap-usermod"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smbldap-usermod/"
description: "smbldap-usermod - Modify a user account"
---

smbldap-usermod - Modify a user account

<h2>Synopsis</h2>

smbldap-usermod [-c gecos] [-d home_dir] [-r login_name] [-u uid] [-g gid] [-o] [-G group[,...]] [-s shell] [-N first_name] [-S surname] [-P] [-M mail[,...]] [-T mail,[..]] [--shadowExpire date/n] [--shadowMax n] [--shadowMin n] [--shadowInactive n] [--shadowWarning n] [-L] [-U] [-a] [-e expiration_date/n] [--sambaExpire date/n] [-A canchange] [-B mustchange] [-C smbhome] [-D homedrive] [-E scriptpath] [-F profilepath] [-H acctflags] [-I] [-J] [-h] login

<h2>Description</h2>

The smbldap-usermod command modifies the system account files to reflect the changes that are specified on the command line.

<h3>UNIX options</h3>

-c, --gecos gecos 
&nbsp;The new value of the user's comment field&nbsp;(gecos).&nbsp;(Don't use this to modify displayName or cn. Use -N and -S options combined instead). 

 -d, --homedir home_dir 
&nbsp;The user's new login directory. 

 -r, --rename new_user 
&nbsp;Allow to rename a user. This option will update the dn attribute for the user. You can also update others attributes using the corresponding script options. 

 -u, --uid uid 
&nbsp;The numerical&nbsp;&nbsp;value&nbsp;&nbsp;of&nbsp;&nbsp;the&nbsp;&nbsp;user's&nbsp;&nbsp;ID.&nbsp;&nbsp;&nbsp;This value must be unique, unless the -o option is used.&nbsp;&nbsp;The value must&nbsp;&nbsp;be&nbsp;&nbsp;non negative.&nbsp;&nbsp;Any files which the user owns&nbsp;&nbsp;and&nbsp;&nbsp;which&nbsp;&nbsp;are located&nbsp;&nbsp;in&nbsp;&nbsp;the directory tree rooted at the user's home directory will have the file user&nbsp;ID&nbsp;&nbsp;changed&nbsp;&nbsp;automatically.&nbsp;&nbsp;&nbsp;Files outside of the user's home directory must be altered manually. 

 -o, --canBeNotUnique 
&nbsp;uidNumber can be non unique 

 -g, --gid initial_group 
&nbsp;The group name or number of the user's new initial login&nbsp;&nbsp;group. The&nbsp;&nbsp;group&nbsp;&nbsp;name&nbsp;&nbsp;must&nbsp;&nbsp;exist. A group number must refer to an already existing group.&nbsp;&nbsp;The default group number is 1. 

 -G, --group [+-]group,[...] 
&nbsp;A list of supplementary groups which the user is also&nbsp;&nbsp;a&nbsp;&nbsp;member of.&nbsp;&nbsp;&nbsp;Each&nbsp;&nbsp;group is separated from the next by a comma, with no intervening whitespace.&nbsp;&nbsp;The groups&nbsp;&nbsp;are&nbsp;&nbsp;subject&nbsp;&nbsp;to&nbsp;&nbsp;the&nbsp;&nbsp;same restrictions as the group given with the -g option.&nbsp;&nbsp;If the user is currently a member of a group which is not listed, the user will be removed from the group, unless the&nbsp;'+'&nbsp;or&nbsp;'-'&nbsp;caracter is used to add or remove groups to inital ones. 

 -s, --shel shell 
&nbsp;The name of the user's new login shell.&nbsp;&nbsp;Setting this&nbsp;&nbsp;field&nbsp;&nbsp;to blank causes the system to select the default 
&nbsp;login shell. 

 -N, --givenName 
&nbsp;set the user's given name&nbsp;(attribute givenName). Additionally used to set the first name in displayName and cn. 

 -S, --surname 
&nbsp;Set the user's surname&nbsp;(attribute sn). Additionally used to set the last name in displayName and cn. 

 -P 
&nbsp;End by invoking smbldap-passwd to change the user password&nbsp;(both unix and samba passwords) 

 -M, --mailAddresses mail,[...] 
&nbsp;mailAddresses&nbsp;(comma seperated) 

 -T, --mailToAddress mail,[...] 
&nbsp;mailToAddress&nbsp;(forward address)&nbsp;(comma seperated) 

 --shadowExpire &lt;YYYY-MM-DD/n&gt; 
&nbsp;Set the expiration date for the user password. This only affect unix account. The date may be specified as either YYYY-MM-DD or&nbsp;'n'&nbsp;days from day. The&nbsp;'n'&nbsp;syntax also supports the extended format&nbsp;(#y)(#m)(#d)&nbsp;for years, months, and days from today. One need not specify all three, so all of the following are examples of valid input:&nbsp;'5y4m2d'&nbsp;(5 years, 4 months, and 2 days),&nbsp;'5y'&nbsp;(5 years),&nbsp;'5y2d'&nbsp;(5 years and 2 days), and&nbsp;'3'&nbsp;(3 days). This option calls the internal&nbsp;'timelocal'&nbsp;command to set calculate the number of seconds from Junary 1 1970 to the specified date. 

 --shadowMax &lt;n&gt; 
&nbsp;User must change the password, at least, every&nbsp;'n'&nbsp;days 

 --shadowMin &lt;n&gt; 
&nbsp;User must wait&nbsp;'n'&nbsp;days once the password has changed before changing it again 

 --shadowInactive &lt;n&gt; 
&nbsp;Number of days of inactivity allowed for the specified user 

 --shadowWarning &lt;n&gt; 
&nbsp;User is warned that the password must be changed four days before the password expires 

 -L, --shadowLock 
&nbsp;Lock unix user's password. This puts a&nbsp;'!'&nbsp;in front of the encrypted password, effectively disabling the password. 

 -U, --shadowUnlock 
&nbsp;Unlock unix user's password. This removes the&nbsp;'!'&nbsp;in front of the encrypted password.

<h3>SAMBA options</h3>

-a, --addsambaSAMAccount 
&nbsp;Add the sambaSAMAccount objectclass to the specified user account. This allow the user to become a samba user. 

 -e, --expire &lt;YYYY-MM-DD(HH:MM:SS)/n&gt; 
&nbsp;Sets the expiration for both samba&nbsp;(--sambaExpire)&nbsp;and shadow&nbsp;(--shadowExpire). 

 --ou node 
&nbsp;The user's account will be moved to the specified organazional unit. It is relative to the user suffix dn&nbsp;($usersdn)&nbsp;defined in the configuration file. 
&nbsp;Ex:&nbsp;'ou=admin,ou=all' 

 --sambaExpire &lt;YYYY-MM-DD HH:MM:SS/n&gt; 
&nbsp;Set the expiration date for the user account. This only affects the samba account. The date must be in the following format: YYYY-MM-DD&nbsp;HH:MM:SS.&nbsp;The n-days format of shadowExpire is also supported. This option uses the internal&nbsp;'timelocal'&nbsp;command to set calculate the number of seconds from Junary 1 1970 to the specified date. 

 -A, --sambaPwdCanChange 
&nbsp;can change password&nbsp;?&nbsp;0 if no, 1 if yes 

 -B, --sambaPwdMustChange 
&nbsp;must change password&nbsp;?&nbsp;0 if no, 1 if yes 

 -C, --sambaHomePath path 
&nbsp;sambaHomePath&nbsp;(SMB&nbsp;home share, like&nbsp;'\\\\PDC-SRV\\homes') 

 -D, --sambaHomeDrive drive 
&nbsp;sambaHomeDrive&nbsp;(letter associated with home share, like&nbsp;'H:') 

 -E, --sambaLogonScript script 
&nbsp;sambaLogonScript, relative to the&nbsp;[netlogon]&nbsp;share&nbsp;(DOS&nbsp;script to execute on login, like&nbsp;'foo.bat') 

 -F, --sambaProfilePath path 
&nbsp;sambaProfilePath&nbsp;(profile directory, like&nbsp;'\\\\PDC-SRV\\profiles\\foo') 

 -H, --sambaAcctFlags flags 
&nbsp;sambaAcctFlags, spaces and trailing bracket are ignored&nbsp;(samba account control bits like&nbsp;'[NDHTUMWSLKI]') 

 -I, --sambaDisable 
&nbsp;disable user. Can't be used with -H or -J 

 -J, --sambaEnable 
&nbsp;enable user. Can't be used with -H or -I 

 -h, --help 
&nbsp;print this help

<h2>See Also</h2>

<i>usermod</i>(1) 
