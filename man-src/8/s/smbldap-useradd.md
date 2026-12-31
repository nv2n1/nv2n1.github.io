---
title: "smbldap-useradd(8)"
name: "smbldap-useradd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smbldap-useradd/"
description: "smbldap-useradd – Create a new user"
---

<p>smbldap-useradd – Create a new user</p> <h2>SYNOPSIS</h2>
<pre><code>smbldap-useradd [-abinwPW] [-c comment] [-d home_dir] [-g initial_group] [-m [-k skeleton_dir]] [-o user_ou] [-s shell] [-t time] [-u uid] [-A canchange] [-B mustchange] [-C smbhome] [-D homedrive] [-E scriptpath] [-F profilepath] [-G group[,...]] [-H acctflags] [-M mailaddr[,...]] [-N givenname] [-O mailaddr[,...]] [-S surname] [-T mailaddr[,...]] [-X encoding] [-Z name=value[,...]] login</code></pre><h2>DESCRIPTION</h2>
<p>Creating New Users The smbldap-useradd command creates a new user account using the values specified on the command line and the default values from the system and from the configuration files (in the /etc/smbldap-tools directory).</p>
<p>Without any option, the account created will be a Unix (Posix) account. The following options may be used to add information:</p>
<p>-a <br/> The user will have a Samba account (and Unix).</p>
<p>-A <br/> Can change password? 0 if no, 1 if yes.</p>
<p>-b <br/> The user is an AIX account.</p>
<p>-B <br/> Must change password? 0 if no, 1 if yes.</p>
<p>-c &quot;comment&quot; <br/> The new user's comment field (gecos). This option is for gecos only! To set as user's full name use the -N and -S options.</p>
<p>-C sambaHomePath <br/> SMB home share, like '\\\\PDC-SRV\\homes'.</p>
<p>-d home_dir <br/> The new user will be created using home_dir for the user's login directory. The default is to append the login name to userHomePrefix (defined in the configuration file) and use that as the login directory name.</p>
<p>-D sambaHomeDrive <br/> Letter associated with home share, like 'H:'.</p>
<p>-E sambaLogonScript <br/> Relative to the [netlogon] share (DOS script to execute on login, like 'foo.bat'.</p>
<p>-F sambaProfilePath <br/> Profile directory, like '\\\\PDC-SRV\\profiles\\foo'.</p>
<p>-g initial_group <br/> The group name or number of the user's initial login group. The group name must exist. A group number must refer to an already existing group. The default group number is defined in the configuration file (defaultUserGid=&quot;513&quot;).</p>
<p>-G group,[...] <br/> A list of supplementary groups that the user is also a member of. Each group is separated from the next by a comma, with no intervening whitespace. The groups are subject to the same restrictions as the group given with the -g option. The default is for the user to belong only to the initial group.</p>
<p>-H sambaAcctFlags <br/> Spaces and trailing bracket are ignored (samba account control bits like '[NDHTUMWSLKI]').</p>
<p>-i <br/> Creates an interdomain trust account (machine Workstation). A password will be asked for the trust account.</p>
<p>-k skeletonDir <br/> When creating the user's home directory, copy files and directories from skeletonDir rather than /etc/skel. The -k option is only valid in conjunction with the -m option. The default is not to create the directory and not to copy any files.</p>
<p>-m <br/> The user's home directory will be created if it does not exist. The files contained in skeletonDir will be copied to the home directory if the -k option is used, otherwise the files contained in /etc/skel will be used instead. Any directories contained in skeletonDir or /etc/skel will be created in the user's home directory as well.</p>
<p>-M mail <br/> E-mail addresses (multiple addresses are separated by commas).</p>
<p>--non-unique <br/> Allow the creation of a user account with a duplicate (non-unique) UID.</p>
<p>-n <br/> Do not print banner message.</p>
<p>-N givenname <br/> Family name. Defaults to username.</p>
<p>-o node <br/> The user's account will be created in the specified organizational unit. It is relative to the user suffix dn ($usersdn) defined in the configuration file. Ex: 'ou=admin,ou=all'</p>
<p>-O localMailAddress <br/> localMailAddresses (multiple addresses are separated by commas).</p>
<p>-P <br/> Ends by invoking smbldap-passwd.</p>
<p>-p <br/> Read password from STDIN without verification.</p>
<p>-s shell <br/> The name of the user's login shell. The default is to leave this field blank, which causes the system to select the default login shell.</p>
<p>-S surname <br/> Defaults to username.</p>
<p>-t time <br/> Wait &lt;time&gt; seconds before exiting script when adding computer's account. This is useful when Master/PDC and Slaves/BDCs are connected through the Internet (replication is not real time).</p>
<p>-T mailToAddress <br/> Forward address (multiple addresses are separated by commas).</p>
<p>-u uid <br/> The numerical value of the user's ID. This value must be unique, unless the --non-unique option is used. The value must be non-negative. The default is to use the smallest ID value greater than 1000 and greater than every other user.</p>
<p>-w/-W <br/> Creates an account for a Samba machine (Workstation), so that it can join a sambaDomainName. Normally -w is used for adding machines through Samba but -W can be used for manual addition of samba attributes.</p>
<p>-X encoding <br/> Specify input encoding for givenname and surname (default UTF-8).</p>
<p>-Z name=value <br/> Specify custom LDAP attributes, using comma-separated name=value pairs.</p> <h2>SEE ALSO</h2>
<p><b>useradd</b>(1)</p>
