---
title: "cpu.conf(5)"
name: "cpu-conf"
section: "5"
letter: "c"
url: "/docs/linux/man/5-cpu-conf/"
description: "cpu.conf – cpu configuration file"
---

<p>cpu.conf – cpu configuration file</p>
 <h2>DESCRIPTION</h2>
<p>This file stores all configurable options for CPU and CPU modules. You can specify the location of the configuration file at runtime by specifying the <i>--config</i> or <i>-C</i> command line switches (see <b>cpu(8)</b>). Each CPU module has its own configuration section, but they are all documented here. It is recommended that the config file have strict permissions such as 600. Please note that configuration options take the following format: option = value and section headers are of the format [HEADER]</p>
 <h2>GLOBAL OPTIONS</h2>
<p>Global options should be under the section marked [GLOBAL]. All options under this section impact all operations.</p>
<dl> 
<dt><b>DEFAULT_METHOD</b> = <i>method</i></dt> 
<dd>Specifies what the default administration method is. This value should be a string of either ldap or passwd.</dd> 
<dt><b>CRACKLIB_DICTIONARY</b> = <i>file</i></dt> 
<dd>If CPU was compiled --with-libcrack <i>file</i> should be the location of cracklib_dict.  </dd>
</dl> <h2>LDAP OPTIONS</h2>
<p>LDAP options should be under the section marked [LDAP]. These options are only useful when <b>DEFAULT_METHOD</b> is set to ldap or when ldap was specified at the command line with the <b>-M</b> switch. These options are only used by the LDAP module.</p>
<dl> 
<dt><b>LDAP_HOST</b> = <i>hostname</i></dt> 
<dd><i>hostname</i> should be either the IP address or the hostname of the server running the LDAP directory that you wish to administer users on. This can be overridden with the <b>-N</b> command line switch.</dd> 
<dt><b>LDAP_PORT</b> = <i>port</i></dt> 
<dd><i>port</i> is the port that the LDAP server specified by <b>LDAP_HOST</b> is listening on. This value must be non negative. This can be overridden by the <b>-P</b> command line switch.</dd> 
<dt><b>BIND_DN</b> = <i>dn</i></dt> 
<dd><i>dn</i> should be the fully qualified DN of an LDAP entity with appropriate rights to perform any actions that you wish. This value can be overridden by the <b>-D</b> command line switch.</dd> 
<dt><b>BIND_PASS</b> = <i>password</i></dt> 
<dd><i>password</i> is the password of the entity specified by <b>BIND_DN</b>. This value is passed directly to the server, so it may be stored encrypted if your server supports this. This value can be overridden by the <b>-w</b> command line switch.</dd> 
<dt><b>USER_BASE</b> = <i>base_dn</i></dt> 
<dd><i>base_dn</i> is the base dn that users should be added to, search for, deleted from, or modified from. In general if you wish to add a user to the following dn: ou=users,o=company,c=us <i>base_dn</i> should be set to ou=users,o=company,c=us. If you set this value to o=company,c=us users will be added to that dn, although for searching purposes the scope is more broad. This value can be overridden at the command line with the <b>-U</b> switch.</dd> 
<dt><b>GROUP_BASE</b> = <i>base_dn</i></dt> 
<dd><i>base_dn</i> is the base dn that groups should be added to, search for, deleted from, or modified from. In general if you wish to add a group to the following dn: ou=group,o=company,c=us <i>base_dn</i> should be set to ou=group,o=company,c=us. If you set this value to o=company,c=us groups will be added to that dn, although for searching purposes the scope is more broad. This value can be overridden at the command line with the <b>-B</b> switch.</dd> 
<dt><b>USER_OBJECT_CLASS</b> = <i>object_class</i></dt> 
 
<dt><b>GROUP_OBJECT_CLASS</b> = <i>object_class</i></dt> 
<dd><i>object_class</i> is a comma separated list of object classes that are required by your LDAP directories schema in order to add or modify users and groups. The default should be fine, consult your vendors documentation or contact <i>cpu-users@lists.sourceforge.net</i> if you have problems.</dd> 
<dt><b>USER_FILTER</b> = <i>filter</i></dt> 
 
<dt><b>GROUP_FILTER</b> = <i>filter</i></dt> 
<dd><i>filter</i> is a filter that adhears to the following BNF: <pre>        &lt;filter&gt; ::= '(' &lt;filtercomp&gt; ')'
        &lt;filtercomp&gt; ::= &lt;and&gt; | &lt;or&gt; | &lt;not&gt; | &lt;simple&gt;
        &lt;and&gt; ::= '&amp;' &lt;filterlist&gt;
        &lt;or&gt; ::= '|' &lt;filterlist&gt;
        &lt;not&gt; ::= '!' &lt;filter&gt;
        &lt;filterlist&gt; ::= &lt;filter&gt; | &lt;filter&gt; &lt;filterlist&gt;
        &lt;simple&gt; ::= &lt;attributetype&gt; &lt;filtertype&gt; &lt;attributevalue&gt;
        &lt;filtertype&gt; ::= '=' | '~=' | '&lt;=' | '&gt;='</pre> These filters are utilized to locate users and groups, as well as to aid in finding new uid's and gid's.</dd> 
<dt><b>USER_CN_STRING</b> = <i>string</i></dt> 
<dd><i>string</i> is used during user creation. It allows you to specify the dn of the user. The dn becomes string=login,...</dd> 
<dt><b>GROUP_CN_STRING</b> = <i>string</i></dt> 
<dd><i>string</i> is used during group creation. It allows you to specify the dn of the group. The dn becomes string=groupname,...</dd> 
<dt><b>TIMEOUT</b> = <i>timeout</i></dt> 
<dd><i>timeout</i> should be a value in seconds and greater than 0. If unspecified the default is 60. This value determines the duration after which an operation should be aborted.  </dd>
</dl>
<p>The following options are still used by the [LDAP] section, but are more user centric and less ldap centric.</p>
<dl> 
<dt><b>SKEL_DIR</b> = <i>dir</i></dt> 
<dd><i>dir</i> should be the path for a directory that files are to be copied from when <b>-m</b> is given at the command line. This value can be overridden by the <b>-k</b> command line switch.</dd> 
<dt><b>DEFAULT_SHELL</b> = <i>shell</i></dt> 
<dd>The default name of the user's login shell. This value can be overridden by the <b>-s</b> command line switch.</dd> 
<dt><b>HOME_DIRECTORY</b> = <i>directory</i></dt> 
<dd>New users will be created using <i>directory</i> prepended to the users login name. If this variable is undefined, it must be specified at the command line with the <b>-d</b> switch. When specified at the command line that value is used for the users home directory.</dd> 
<dt><b>MAX_UIDNUMBER</b> = <i>integer</i></dt> 
 
<dt><b>MIN_UIDNUMBER</b> = <i>integer</i></dt> 
 
<dt><b>MAX_GIDNUMBER</b> = <i>integer</i></dt> 
 
<dt><b>MIN_GIDNUMBER</b> = <i>integer</i></dt> 
 
<dt><b>ID_MAX_PASSES</b> = <i>integer</i></dt> 
<dd>These values control gid and uid generation. When a uid is not specified at the command line (for a useradd) these values are used for finding the next unused uid (random or linear). Similar for groupadd. These are pretty self evident. <b>ID_MAX_PASSES</b> is the number of times that a search should be performed before giving up.</dd> 
<dt><b>RANDOM</b> = <b>true or false</b></dt> 
<dd>If <b>RANDOM</b> is <i>true</i>, then a random number will be generated and searched for (this number, if unused in the directory, will be the users uid or a groups gid). If a user or group with that ID exists, the process will continue for <b>ID_MAX_PASSES</b>. If <i>true</i>, a linear scan will be done starting at <b>MIN_UIDNUMBER</b> (or GIDNUMBER) and will not stop until an unused ID is found or the number of scans is equal to <b>ID_MAX_PASSES</b>. If random is false, only one query is done on the directory, but it may still be a bit slower then setting random to true in some cases.</dd> 
<dt><b>USERGROUPS</b> = <b> yes or no</b></dt> 
<dd>The <b>USERGROUPS</b> can be either yes or no. If yes, each created user will be given their own group to use as a default. If no, each created user will be placed in the group whose gid is USER_GID.</dd> 
<dt><b>USERS_GID</b> = <b> integer</b></dt> 
<dd>If <b>USERGROUPS</b> is no, then <b>USERS_GID</b> should be the GID of the group ´users´ (or the equivalent group) on your system. If this is unspecified, the default is 100.</dd> 
<dt><b>GECOS</b> = <b>string</b></dt> 
<dd>The default value for a user's gecos field. This can be overridden at the command line with the <b>-c</b> switch.</dd> 
<dt><b>PASSWORD_FILE</b> = <b>file</b></dt> 
<dd>The value should be a Unix style, passwd formatted file. In order to use this value the <b>-F</b> switch must be used at the command line. This value can be empty if a file is provided with the <b>-F</b> switch. In this case, the users attributes are taken from the file (if the user is found) and used in the LDAP entry.</dd> 
<dt><b>SHADOW_FILE</b> = <b>file</b></dt> 
<dd>The value should be a Unix style, shadow formatted file. In order to use this value the <b>-S</b> switch must be used at the command line. This value can be empty if a file is provided with the <b>-S</b> switch. In this case, the users attributes are taken from the file (if the user is found) and used in the LDAP entry (including the password).</dd> 
<dt><b>HASH</b> = <b>hash</b></dt> 
<dd><i>hash</i> is a hash of either clear, md5crypt, crypt, sha1, ssha1, md5, or smd5 to be used when hashing user passwords. This is largely implementation dependent but all are supported. If you are taking passwords from a standard password file, this should be clear (I think, need to check...). This can be overridden at the command line with the <b>-H</b> switch.</dd> 
<dt><b>SHADOWLASTCHANGE</b> = <i>integer</i></dt> 
 
<dt><b>SHADOWMAX</b> = <i>integer</i></dt> 
 
<dt><b>SHADOWWARING</b> = <i>integer</i></dt> 
 
<dt><b>SHADOWEXPIRE</b> = <i>integer</i></dt> 
 
<dt><b>SHADOWFLAG</b> = <i>integer</i></dt> 
 
<dt><b>SHADOWMIN</b> = <i>integer</i></dt> 
 
<dt><b>SHADOWINACTIVE</b> = <i>integer</i></dt> 
<dd>These values are better documented in <b><a href="/docs/linux/man/3-shadow/">shadow</a>(3)</b> and in <b><a href="/docs/linux/man/5-shadow/">shadow</a>(5)</b>. These are not required by RFC2307 but are by some ldap authentication implementations. These values can only be specified here, or taken from an existing shadow file for the user.</dd> 
<dt><b>ADD_SCRIPT</b> = <b>executable</b></dt> 
 
<dt><b>DEL_SCRIPT</b> = <b>executable</b></dt> 
<dd>ADD_SCRIPT and DEL_SCRIPT work the same, however ADD_SCRIPT is used only for a useradd operation and DEL_SCRIPT is used only for a userdel operation. These can be overridden via the command line switch -X. If specified in the configuration file or at the command line, the script is executed after a successful useradd or userdel. The first argument to the script is the login name as specified at the command line.  </dd>
</dl> <h2>PASSWD OPTIONS</h2>
<p>Password options should be under the section marked [PASSWD]. These options are only useful when <b>DEFAULT_METHOD</b> is set to passwd or when passwd was specified at the command line with the <b>-M</b> switch. These options are only used by the passwd module. This module is not yet functional, so I won't document the options.</p>
 <h2>SEE ALSO</h2>
<p><b>cpu-ldap(8) cpu(8)</b></p>
 <h2>AUTHORS</h2>
<p>Blake Matheny &lt;bmatheny@purdue.edu&gt;</p>
<p>The current version of this software is always available at <i>http://cpu.sourceforge.net</i></p> <h2>BUGS</h2>
<p>To report a bug or problem, please e-mail:</p>
<p>cpu-users@lists.sourceforge.net</p>
 <h2>TODO</h2>
<p>See TODO file that accompanied software. Please e-mail us with any additional suggestions.</p>
