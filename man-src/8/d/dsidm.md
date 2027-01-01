---
title: "dsidm(8)"
name: "dsidm"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dsidm/"
description: "dsidm"
---

<p>dsidm</p> <h2>SYNOPSIS</h2>
<pre><code>dsidm [-h] [-v] [-j] [-b BASEDN] [-D BINDDN] [-w BINDPW] [-W] [-y PWDFILE] [-Z] instance {account,group,initialise,init,organizationalunit,ou,posixgroup,user,client_config,role,service,uniquegroup} ...</code></pre><h2>POSITIONAL ARGUMENTS</h2>
<dl> 
<dt><b>dsidm</b> <i>account</i></dt> 
<dd>Manage generic accounts, with tasks like modify, locking and unlocking. To create an account, see &quot;user&quot; subcommand instead.</dd> 
<dt><b>dsidm</b> <i>group</i></dt> 
<dd>Manage groups. The organizationalUnit (by default &quot;ou=groups&quot;) needs to exist prior to managing groups. Groups uses the objectclass &quot;groupOfNames&quot; and the grouping attribute &quot;member&quot;</dd> 
<dt><b>dsidm</b> <i>initialise</i></dt> 
<dd>Initialise a backend with domain information and sample entries</dd> 
<dt><b>dsidm</b> <i>organizationalunit</i></dt> 
<dd>Manage organizational units</dd> 
<dt><b>dsidm</b> <i>posixgroup</i></dt> 
<dd>Manage posix groups The organizationalUnit (by default ou=groups&quot;) needs to exist prior to managing posix groups.</dd> 
<dt><b>dsidm</b> <i>user</i></dt> 
<dd>Manage posix users. The organizationalUnit (by default &quot;ou=people&quot;) needs to exist prior to managing users.</dd> 
<dt><b>dsidm</b> <i>client_config</i></dt> 
<dd>Display and generate client example configs for this LDAP server</dd> 
<dt><b>dsidm</b> <i>role</i></dt> 
<dd>Manage roles.</dd> 
<dt><b>dsidm</b> <i>service</i></dt> 
<dd>Manage service accounts. The organizationalUnit (by default &quot;ou=Services&quot;) needs to exist prior to managing service accounts.</dd> 
<dt><b>dsidm</b> <i>uniquegroup</i></dt> 
<dd>Manage groups. The organizationalUnit (by default &quot;ou=groups&quot;) needs to exist prior to managing groups. Unique groups uses the objectclass &quot;groupOfUniqueNames&quot; and the grouping attribute &quot;uniquemember&quot;  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>account'</i></h2>
<p>usage: dsidm instance account [-h] <br/> {list,get-by-dn,modify-by-dn,rename-by-dn,delete,lock,unlock,entry-status,subtree-status,reset_password,change_password,bulk_update} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsidm account'</i></h2>
<dl> 
<dt><b>dsidm account</b> <i>list</i></dt> 
<dd>list accounts that could login to the directory (returns the full DN of the entry)</dd> 
<dt><b>dsidm account</b> <i>get-by-dn</i></dt> 
<dd>get-by-dn &lt;dn&gt;</dd> 
<dt><b>dsidm account</b> <i>modify-by-dn</i></dt> 
<dd>modify-by-dn &lt;dn&gt; &lt;add|delete|replace&gt;:&lt;attribute&gt;:&lt;value&gt; ...</dd> 
<dt><b>dsidm account</b> <i>rename-by-dn</i></dt> 
<dd>rename the object</dd> 
<dt><b>dsidm account</b> <i>delete</i></dt> 
<dd>deletes the account</dd> 
<dt><b>dsidm account</b> <i>lock</i></dt> 
<dd>lock</dd> 
<dt><b>dsidm account</b> <i>unlock</i></dt> 
<dd>unlock</dd> 
<dt><b>dsidm account</b> <i>entry-status</i></dt> 
<dd>status of a single entry</dd> 
<dt><b>dsidm account</b> <i>subtree-status</i></dt> 
<dd>status of a subtree</dd> 
<dt><b>dsidm account</b> <i>reset_password</i></dt> 
<dd>Reset the password of an account. This should be performed by a directory admin.</dd> 
<dt><b>dsidm account</b> <i>change_password</i></dt> 
<dd>Change the password of an account. This can be performed by any user (with correct rights)</dd> 
<dt><b>dsidm account</b> <i>bulk_update</i></dt> 
<dd>Perform a common operation to a set of entries  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>account</i> <i>list'</i></h2>
<p>usage: dsidm [-v] [-j] instance account list [-h]</p>
 <h2>COMMAND <i>'dsidm</i> <i>account</i> <i>get-by-dn'</i></h2>
<p>usage: dsidm [-v] [-j] instance account get-by-dn [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to get and display  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>account</i> <i>modify-by-dn'</i></h2>
<p>usage: dsidm [-v] [-j] instance account modify-by-dn [-h] dn changes [changes ...]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to get and display  </dd> 
<dt><b>changes</b></dt> 
<dd>A list of changes to apply in format: &lt;add|delete|replace&gt;:&lt;attribute&gt;:&lt;value&gt;  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>account</i> <i>rename-by-dn'</i></h2>
<p>usage: dsidm [-v] [-j] instance account rename-by-dn [-h] [--keep-old-rdn] dn new_dn</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to rename  </dd> 
<dt><b>new_dn</b></dt> 
<dd>A new role dn  </dd>
</dl> <h2>OPTIONS <i>'dsidm</i> <i>account</i> <i>rename-by-dn'</i></h2>
<dl> 
<dt><b>--keep-old-rdn</b></dt> 
<dd>Specify whether the old RDN (i.e. 'cn: old_role') should be kept as an attribute of the entry or not  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>account</i> <i>delete'</i></h2>
<p>usage: dsidm [-v] [-j] instance account delete [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn of the account to delete  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>account</i> <i>lock'</i></h2>
<p>usage: dsidm [-v] [-j] instance account lock [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to lock  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>account</i> <i>unlock'</i></h2>
<p>usage: dsidm [-v] [-j] instance account unlock [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to unlock  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>account</i> <i>entry-status'</i></h2>
<p>usage: dsidm [-v] [-j] instance account entry-status [-h] [-V] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The single entry dn to check  </dd>
</dl> <h2>OPTIONS <i>'dsidm</i> <i>account</i> <i>entry-status'</i></h2>
<dl> 
<dt><b>-V</b>, <b>--details</b></dt> 
<dd>Print more account policy details about the entry  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>account</i> <i>subtree-status'</i></h2>
<p>usage: dsidm [-v] [-j] instance account subtree-status [-h] [-V] [-f FILTER] <br/> [-s {one,sub}] [-i] <br/> [-o BECOME_INACTIVE_ON] <br/> basedn</p>

<dl> 
<dt><b>basedn</b></dt> 
<dd>Search base for finding entries  </dd>
</dl> <h2>OPTIONS <i>'dsidm</i> <i>account</i> <i>subtree-status'</i></h2>
<dl> 
<dt><b>-V</b>, <b>--details</b></dt> 
<dd>Print more account policy details about the entries  </dd> 
<dt><b>-f</b> <i>FILTER</i>, <b>--filter</b> <i>FILTER</i></dt> 
<dd>Search filter for finding entries  </dd> 
<dt><b>-s</b> <i>{one,sub}</i>, <b>--scope</b> <i>{one,sub}</i></dt> 
<dd>Search scope (one, sub - default is sub  </dd> 
<dt><b>-i</b>, <b>--inactive-only</b></dt> 
<dd>Only display inactivated entries  </dd> 
<dt><b>-o</b> <i>BECOME_INACTIVE_ON</i>, <b>--become-inactive-on</b> <i>BECOME_INACTIVE_ON</i></dt> 
<dd>Only display entries that will become inactive before specified date (in a format 2007-04-25T14:30)  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>account</i> <i>reset_password'</i></h2>
<p>usage: dsidm [-v] [-j] instance account reset_password [-h] [dn] [new_password]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to reset the password for  </dd> 
<dt><b>new_password</b></dt> 
<dd>The new password to set  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>account</i> <i>change_password'</i></h2>
<p>usage: dsidm [-v] [-j] instance account change_password [-h] <br/> [dn] [new_password] <br/> [current_password]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to change the password for  </dd> 
<dt><b>new_password</b></dt> 
<dd>The new password to set  </dd> 
<dt><b>current_password</b></dt> 
<dd>The accounts current password  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>account</i> <i>bulk_update'</i></h2>
<p>usage: dsidm [-v] [-j] instance account bulk_update [-h] [-f FILTER] [-s {one,sub}] [-x] <br/> basedn changes [changes ...]</p>

<dl> 
<dt><b>basedn</b></dt> 
<dd>Search base for finding entries, only the children of this DN are processed  </dd> 
<dt><b>changes</b></dt> 
<dd>A list of changes to apply in format: &lt;add|delete|replace&gt;:&lt;attribute&gt;:&lt;value&gt;  </dd>
</dl> <h2>OPTIONS <i>'dsidm</i> <i>account</i> <i>bulk_update'</i></h2>
<dl> 
<dt><b>-f</b> <i>FILTER</i>, <b>--filter</b> <i>FILTER</i></dt> 
<dd>Search filter for finding entries, default is '(objectclass=*)'  </dd> 
<dt><b>-s</b> <i>{one,sub}</i>, <b>--scope</b> <i>{one,sub}</i></dt> 
<dd>Search scope (one, sub - default is sub  </dd> 
<dt><b>-x</b>, <b>--stop</b></dt> 
<dd>Stop processing updates when an error occurs. Default is False  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>group'</i></h2>
<p>usage: dsidm instance group [-h] <br/> {list,get,get_dn,create,delete,modify,rename,members,add_member,remove_member} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsidm group'</i></h2>
<dl> 
<dt><b>dsidm group</b> <i>list</i></dt> 
<dd>list</dd> 
<dt><b>dsidm group</b> <i>get</i></dt> 
<dd>get</dd> 
<dt><b>dsidm group</b> <i>get_dn</i></dt> 
<dd>get_dn</dd> 
<dt><b>dsidm group</b> <i>create</i></dt> 
<dd>create</dd> 
<dt><b>dsidm group</b> <i>delete</i></dt> 
<dd>deletes the object</dd> 
<dt><b>dsidm group</b> <i>modify</i></dt> 
<dd>modify &lt;add|delete|replace&gt;:&lt;attribute&gt;:&lt;value&gt; ...</dd> 
<dt><b>dsidm group</b> <i>rename</i></dt> 
<dd>rename the object</dd> 
<dt><b>dsidm group</b> <i>members</i></dt> 
<dd>List member dns of a group</dd> 
<dt><b>dsidm group</b> <i>add_member</i></dt> 
<dd>Add a member to a group</dd> 
<dt><b>dsidm group</b> <i>remove_member</i></dt> 
<dd>Remove a member from a group  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>group</i> <i>list'</i></h2>
<p>usage: dsidm [-v] [-j] instance group list [-h] [--full-dn]</p>
 <h2>OPTIONS <i>'dsidm</i> <i>group</i> <i>list'</i></h2>
<dl> 
<dt><b>--full-dn</b></dt> 
<dd>Return the full DN of the entry instead of the RDN value  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>group</i> <i>get'</i></h2>
<p>usage: dsidm [-v] [-j] instance group get [-h] [selector]</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The term to search for  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>group</i> <i>get_dn'</i></h2>
<p>usage: dsidm [-v] [-j] instance group get_dn [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to get  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>group</i> <i>create'</i></h2>
<p>usage: dsidm [-v] [-j] instance group create [-h] [--cn [CN]] <br/> [--description [DESCRIPTION]]</p>
 <h2>OPTIONS <i>'dsidm</i> <i>group</i> <i>create'</i></h2>
<dl> 
<dt><b>--cn</b> <i>[CN]</i></dt> 
<dd>Value of cn  </dd> 
<dt><b>--description</b> <i>[DESCRIPTION]</i></dt> 
<dd>Value of description  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>group</i> <i>delete'</i></h2>
<p>usage: dsidm [-v] [-j] instance group delete [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to delete  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>group</i> <i>modify'</i></h2>
<p>usage: dsidm [-v] [-j] instance group modify [-h] selector changes [changes ...]</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The cn to modify  </dd> 
<dt><b>changes</b></dt> 
<dd>A list of changes to apply in format: &lt;add|delete|replace&gt;:&lt;attribute&gt;:&lt;value&gt;  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>group</i> <i>rename'</i></h2>
<p>usage: dsidm [-v] [-j] instance group rename [-h] [--keep-old-rdn] selector new_name</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The cn to rename  </dd> 
<dt><b>new_name</b></dt> 
<dd>A new group name  </dd>
</dl> <h2>OPTIONS <i>'dsidm</i> <i>group</i> <i>rename'</i></h2>
<dl> 
<dt><b>--keep-old-rdn</b></dt> 
<dd>Specify whether the old RDN (i.e. 'cn: old_group') should be kept as an attribute of the entry or not  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>group</i> <i>members'</i></h2>
<p>usage: dsidm [-v] [-j] instance group members [-h] [cn]</p>

<dl> 
<dt><b>cn</b></dt> 
<dd>cn of group to list members of  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>group</i> <i>add_member'</i></h2>
<p>usage: dsidm [-v] [-j] instance group add_member [-h] [cn] [dn]</p>

<dl> 
<dt><b>cn</b></dt> 
<dd>cn of group to add member to  </dd> 
<dt><b>dn</b></dt> 
<dd>dn of object to add to group as member  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>group</i> <i>remove_member'</i></h2>
<p>usage: dsidm [-v] [-j] instance group remove_member [-h] [cn] [dn]</p>

<dl> 
<dt><b>cn</b></dt> 
<dd>cn of group to remove member from  </dd> 
<dt><b>dn</b></dt> 
<dd>dn of object to remove from group as member  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>initialise'</i></h2>
<p>usage: dsidm [-v] [-j] instance initialise [-h] [--version VERSION]</p>
 <h2>OPTIONS <i>'dsidm</i> <i>initialise'</i></h2>
<dl> 
<dt><b>--version</b> <i>VERSION</i></dt> 
<dd>The version of entries to create.  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>organizationalunit'</i></h2>
<p>usage: dsidm [-v] [-j] instance organizationalunit [-h] <br/> {list,get,get_dn,create,delete,modify,rename} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsidm organizationalunit'</i></h2>
<dl> 
<dt><b>dsidm organizationalunit</b> <i>list</i></dt> 
<dd>list</dd> 
<dt><b>dsidm organizationalunit</b> <i>get</i></dt> 
<dd>get</dd> 
<dt><b>dsidm organizationalunit</b> <i>get_dn</i></dt> 
<dd>get_dn</dd> 
<dt><b>dsidm organizationalunit</b> <i>create</i></dt> 
<dd>create</dd> 
<dt><b>dsidm organizationalunit</b> <i>delete</i></dt> 
<dd>deletes the object</dd> 
<dt><b>dsidm organizationalunit</b> <i>modify</i></dt> 
<dd>modify &lt;add|delete|replace&gt;:&lt;attribute&gt;:&lt;value&gt; ...</dd> 
<dt><b>dsidm organizationalunit</b> <i>rename</i></dt> 
<dd>rename the object  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>organizationalunit</i> <i>list'</i></h2>
<p>usage: dsidm [-v] [-j] instance organizationalunit list [-h] [--full-dn]</p>
 <h2>OPTIONS <i>'dsidm</i> <i>organizationalunit</i> <i>list'</i></h2>
<dl> 
<dt><b>--full-dn</b></dt> 
<dd>Return the full DN of the entry instead of the RDN value  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>organizationalunit</i> <i>get'</i></h2>
<p>usage: dsidm [-v] [-j] instance organizationalunit get [-h] [selector]</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The term to search for  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>organizationalunit</i> <i>get_dn'</i></h2>
<p>usage: dsidm [-v] [-j] instance organizationalunit get_dn [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to get  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>organizationalunit</i> <i>create'</i></h2>
<p>usage: dsidm [-v] [-j] instance organizationalunit create [-h] [--ou [OU]]</p>
 <h2>OPTIONS <i>'dsidm</i> <i>organizationalunit</i> <i>create'</i></h2>
<dl> 
<dt><b>--ou</b> <i>[OU]</i></dt> 
<dd>Value of ou  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>organizationalunit</i> <i>delete'</i></h2>
<p>usage: dsidm [-v] [-j] instance organizationalunit delete [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to delete  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>organizationalunit</i> <i>modify'</i></h2>
<p>usage: dsidm [-v] [-j] instance organizationalunit modify [-h] <br/> selector <br/> changes [changes ...]</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The ou to modify  </dd> 
<dt><b>changes</b></dt> 
<dd>A list of changes to apply in format: &lt;add|delete|replace&gt;:&lt;attribute&gt;:&lt;value&gt;  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>organizationalunit</i> <i>rename'</i></h2>
<p>usage: dsidm [-v] [-j] instance organizationalunit rename [-h] <br/> [--keep-old-rdn] <br/> selector new_name</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The ou to rename  </dd> 
<dt><b>new_name</b></dt> 
<dd>A new organizational unit name  </dd>
</dl> <h2>OPTIONS <i>'dsidm</i> <i>organizationalunit</i> <i>rename'</i></h2>
<dl> 
<dt><b>--keep-old-rdn</b></dt> 
<dd>Specify whether the old RDN (i.e. 'ou: old_ou') should be kept as an attribute of the entry or not  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>posixgroup'</i></h2>
<p>usage: dsidm instance posixgroup [-h] <br/> {list,get,get_dn,create,delete,modify,rename} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsidm posixgroup'</i></h2>
<dl> 
<dt><b>dsidm posixgroup</b> <i>list</i></dt> 
<dd>list</dd> 
<dt><b>dsidm posixgroup</b> <i>get</i></dt> 
<dd>get</dd> 
<dt><b>dsidm posixgroup</b> <i>get_dn</i></dt> 
<dd>get_dn</dd> 
<dt><b>dsidm posixgroup</b> <i>create</i></dt> 
<dd>create</dd> 
<dt><b>dsidm posixgroup</b> <i>delete</i></dt> 
<dd>deletes the object</dd> 
<dt><b>dsidm posixgroup</b> <i>modify</i></dt> 
<dd>modify &lt;add|delete|replace&gt;:&lt;attribute&gt;:&lt;value&gt; ...</dd> 
<dt><b>dsidm posixgroup</b> <i>rename</i></dt> 
<dd>rename the object  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>posixgroup</i> <i>list'</i></h2>
<p>usage: dsidm [-v] [-j] instance posixgroup list [-h] [--full-dn]</p>
 <h2>OPTIONS <i>'dsidm</i> <i>posixgroup</i> <i>list'</i></h2>
<dl> 
<dt><b>--full-dn</b></dt> 
<dd>Return the full DN of the entry instead of the RDN value  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>posixgroup</i> <i>get'</i></h2>
<p>usage: dsidm [-v] [-j] instance posixgroup get [-h] [selector]</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The term to search for  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>posixgroup</i> <i>get_dn'</i></h2>
<p>usage: dsidm [-v] [-j] instance posixgroup get_dn [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to get  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>posixgroup</i> <i>create'</i></h2>
<p>usage: dsidm [-v] [-j] instance posixgroup create [-h] [--cn [CN]] <br/> [--gidNumber [GIDNUMBER]]</p>
 <h2>OPTIONS <i>'dsidm</i> <i>posixgroup</i> <i>create'</i></h2>
<dl> 
<dt><b>--cn</b> <i>[CN]</i></dt> 
<dd>Value of cn  </dd> 
<dt><b>--gidNumber</b> <i>[GIDNUMBER]</i></dt> 
<dd>Value of gidNumber  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>posixgroup</i> <i>delete'</i></h2>
<p>usage: dsidm [-v] [-j] instance posixgroup delete [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to delete  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>posixgroup</i> <i>modify'</i></h2>
<p>usage: dsidm [-v] [-j] instance posixgroup modify [-h] selector changes [changes ...]</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The cn to modify  </dd> 
<dt><b>changes</b></dt> 
<dd>A list of changes to apply in format: &lt;add|delete|replace&gt;:&lt;attribute&gt;:&lt;value&gt;  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>posixgroup</i> <i>rename'</i></h2>
<p>usage: dsidm [-v] [-j] instance posixgroup rename [-h] [--keep-old-rdn] <br/> selector new_name</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The cn to rename  </dd> 
<dt><b>new_name</b></dt> 
<dd>A new posix group name  </dd>
</dl> <h2>OPTIONS <i>'dsidm</i> <i>posixgroup</i> <i>rename'</i></h2>
<dl> 
<dt><b>--keep-old-rdn</b></dt> 
<dd>Specify whether the old RDN (i.e. 'cn: old_group') should be kept as an attribute of the entry or not  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>user'</i></h2>
<p>usage: dsidm instance user [-h] <br/> [--user-type {basic,posix,service,traditional}] <br/> {list,get,get-pwp,get_dn,create,modify,rename,delete} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsidm user'</i></h2>
<dl> 
<dt><b>dsidm user</b> <i>list</i></dt> 
<dd>list</dd> 
<dt><b>dsidm user</b> <i>get</i></dt> 
<dd>get</dd> 
<dt><b>dsidm user</b> <i>get-pwp</i></dt> 
<dd>Show the effective password policy for a user</dd> 
<dt><b>dsidm user</b> <i>get_dn</i></dt> 
<dd>get_dn</dd> 
<dt><b>dsidm user</b> <i>create</i></dt> 
<dd>create</dd> 
<dt><b>dsidm user</b> <i>modify</i></dt> 
<dd>modify &lt;add|delete|replace&gt;:&lt;attribute&gt;:&lt;value&gt; ...</dd> 
<dt><b>dsidm user</b> <i>rename</i></dt> 
<dd>rename the object</dd> 
<dt><b>dsidm user</b> <i>delete</i></dt> 
<dd>deletes the object  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>user</i> <i>list'</i></h2>
<p>usage: dsidm [-v] [-j] instance user list [-h] [--full-dn]</p>
 <h2>OPTIONS <i>'dsidm</i> <i>user</i> <i>list'</i></h2>
<dl> 
<dt><b>--full-dn</b></dt> 
<dd>Return the full DN of the entry instead of the RDN value  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>user</i> <i>get'</i></h2>
<p>usage: dsidm [-v] [-j] instance user get [-h] [selector]</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The term to search for  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>user</i> <i>get-pwp'</i></h2>
<p>usage: dsidm [-v] [-j] instance user get-pwp [-h] [--parent-dn PARENT_DN] [selector]</p>
<p>Resolve and display the password policy (global, user local, or subtree local) that applies to the user, including all effective settings.</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The user identifier to look up (same as user get, typically uid)  </dd>
</dl> <h2>OPTIONS <i>'dsidm</i> <i>user</i> <i>get-pwp'</i></h2>
<dl> 
<dt><b>--parent-dn</b> <i>PARENT_DN</i></dt> 
<dd>A base DN to use for user lookups. Default is &quot;ou=people,$SUFFIX&quot; for users, or &quot;ou=services,$SUFFIX&quot; for service accounts  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>user</i> <i>get_dn'</i></h2>
<p>usage: dsidm [-v] [-j] instance user get_dn [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to get  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>user</i> <i>create'</i></h2>
<p>usage: dsidm [-v] [-j] instance user create [-h] [--uid [UID]] [--cn [CN]] <br/> [--displayName [DISPLAYNAME]] <br/> [--uidNumber [UIDNUMBER]] <br/> [--gidNumber [GIDNUMBER]] <br/> [--homeDirectory [HOMEDIRECTORY]]</p>
 <h2>OPTIONS <i>'dsidm</i> <i>user</i> <i>create'</i></h2>
<dl> 
<dt><b>--uid</b> <i>[UID]</i></dt> 
<dd>Value of uid  </dd> 
<dt><b>--cn</b> <i>[CN]</i></dt> 
<dd>Value of cn  </dd> 
<dt><b>--displayName</b> <i>[DISPLAYNAME]</i></dt> 
<dd>Value of displayName  </dd> 
<dt><b>--uidNumber</b> <i>[UIDNUMBER]</i></dt> 
<dd>Value of uidNumber  </dd> 
<dt><b>--gidNumber</b> <i>[GIDNUMBER]</i></dt> 
<dd>Value of gidNumber  </dd> 
<dt><b>--homeDirectory</b> <i>[HOMEDIRECTORY]</i></dt> 
<dd>Value of homeDirectory  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>user</i> <i>modify'</i></h2>
<p>usage: dsidm [-v] [-j] instance user modify [-h] selector changes [changes ...]</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The uid to modify  </dd> 
<dt><b>changes</b></dt> 
<dd>A list of changes to apply in format: &lt;add|delete|replace&gt;:&lt;attribute&gt;:&lt;value&gt;  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>user</i> <i>rename'</i></h2>
<p>usage: dsidm [-v] [-j] instance user rename [-h] [--keep-old-rdn] selector new_name</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The uid to modify  </dd> 
<dt><b>new_name</b></dt> 
<dd>A new user name  </dd>
</dl> <h2>OPTIONS <i>'dsidm</i> <i>user</i> <i>rename'</i></h2>
<dl> 
<dt><b>--keep-old-rdn</b></dt> 
<dd>Specify whether the old RDN (i.e. 'cn: old_user') should be kept as an attribute of the entry or not  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>user</i> <i>delete'</i></h2>
<p>usage: dsidm [-v] [-j] instance user delete [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to delete  </dd>
</dl> <h2>OPTIONS <i>'dsidm</i> <i>user'</i></h2>
<dl> 
<dt><b>--user-type</b> <i>{basic,posix,service,traditional}</i></dt> 
<dd>The type of user to manage. &quot;basic&quot; is an entry based off of objectclasses: nsPerson, nsAccount, and nsOrgPerson. &quot;posix&quot; is based off of objectclasses: nsPerson, nsAccount, nsOrgPerson, and posixAccount. &quot;service&quot; is based off of objectclasses: nsAccount and applicationProcess. &quot;traditional&quot;, aka legacy, is based off of objectclasses: person, organizationalPerson, and inetOrgPerson. The default user type is &quot;posix&quot;  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>client_config'</i></h2>
<p>usage: dsidm instance client_config [-h] {sssd.conf,ldap.conf,display} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsidm client_config'</i></h2>
<dl> 
<dt><b>dsidm client_config</b> <i>sssd.conf</i></dt> 
<dd>Generate a SSSD configuration for this LDAP server</dd> 
<dt><b>dsidm client_config</b> <i>ldap.conf</i></dt> 
<dd>Generate an OpenLDAP ldap.conf configuration for this LDAP server</dd> 
<dt><b>dsidm client_config</b> <i>display</i></dt> 
<dd>Display generic application parameters for LDAP connection  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>client_config</i> <i>sssd.conf'</i></h2>
<p>usage: dsidm instance client_config sssd.conf [-h] [allowed_group]</p>

<dl> 
<dt><b>allowed_group</b></dt> 
<dd>The name of the group allowed access to this system  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>client_config</i> <i>ldap.conf'</i></h2>
<p>usage: dsidm instance client_config ldap.conf [-h]</p>
 <h2>COMMAND <i>'dsidm</i> <i>client_config</i> <i>display'</i></h2>
<p>usage: dsidm instance client_config display [-h]</p>
 <h2>COMMAND <i>'dsidm</i> <i>role'</i></h2>
<p>usage: dsidm [-v] [-j] instance role [-h] <br/> {list,get,get-by-dn,create-managed,create-filtered,create-nested,modify-by-dn,rename-by-dn,delete,lock,unlock,entry-status,subtree-status} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsidm role'</i></h2>
<dl> 
<dt><b>dsidm role</b> <i>list</i></dt> 
<dd>list roles that could login to the directory</dd> 
<dt><b>dsidm role</b> <i>get</i></dt> 
<dd>get</dd> 
<dt><b>dsidm role</b> <i>get-by-dn</i></dt> 
<dd>get-by-dn &lt;dn&gt;</dd> 
<dt><b>dsidm role</b> <i>create-managed</i></dt> 
<dd>create</dd> 
<dt><b>dsidm role</b> <i>create-filtered</i></dt> 
<dd>create</dd> 
<dt><b>dsidm role</b> <i>create-nested</i></dt> 
<dd>create</dd> 
<dt><b>dsidm role</b> <i>modify-by-dn</i></dt> 
<dd>modify-by-dn &lt;dn&gt; &lt;add|delete|replace&gt;:&lt;attribute&gt;:&lt;value&gt; ...</dd> 
<dt><b>dsidm role</b> <i>rename-by-dn</i></dt> 
<dd>rename the object</dd> 
<dt><b>dsidm role</b> <i>delete</i></dt> 
<dd>deletes the role</dd> 
<dt><b>dsidm role</b> <i>lock</i></dt> 
<dd>lock</dd> 
<dt><b>dsidm role</b> <i>unlock</i></dt> 
<dd>unlock</dd> 
<dt><b>dsidm role</b> <i>entry-status</i></dt> 
<dd>status of a single entry</dd> 
<dt><b>dsidm role</b> <i>subtree-status</i></dt> 
<dd>status of a subtree  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>role</i> <i>list'</i></h2>
<p>usage: dsidm [-v] [-j] instance role list [-h] [--full-dn]</p>
 <h2>OPTIONS <i>'dsidm</i> <i>role</i> <i>list'</i></h2>
<dl> 
<dt><b>--full-dn</b></dt> 
<dd>Return the full DN of the entry instead of the RDN value  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>role</i> <i>get'</i></h2>
<p>usage: dsidm [-v] [-j] instance role get [-h] [selector]</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The term to search for  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>role</i> <i>get-by-dn'</i></h2>
<p>usage: dsidm [-v] [-j] instance role get-by-dn [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to get and display  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>role</i> <i>create-managed'</i></h2>
<p>usage: dsidm [-v] [-j] instance role create-managed [-h] [--cn [CN]]</p>
 <h2>OPTIONS <i>'dsidm</i> <i>role</i> <i>create-managed'</i></h2>
<dl> 
<dt><b>--cn</b> <i>[CN]</i></dt> 
<dd>Value of cn  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>role</i> <i>create-filtered'</i></h2>
<p>usage: dsidm [-v] [-j] instance role create-filtered [-h] [--cn [CN]]</p>
 <h2>OPTIONS <i>'dsidm</i> <i>role</i> <i>create-filtered'</i></h2>
<dl> 
<dt><b>--cn</b> <i>[CN]</i></dt> 
<dd>Value of cn  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>role</i> <i>create-nested'</i></h2>
<p>usage: dsidm [-v] [-j] instance role create-nested [-h] [--cn [CN]] <br/> [--nsroledn [NSROLEDN]]</p>
 <h2>OPTIONS <i>'dsidm</i> <i>role</i> <i>create-nested'</i></h2>
<dl> 
<dt><b>--cn</b> <i>[CN]</i></dt> 
<dd>Value of cn  </dd> 
<dt><b>--nsroledn</b> <i>[NSROLEDN]</i></dt> 
<dd>Value of nsroledn  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>role</i> <i>modify-by-dn'</i></h2>
<p>usage: dsidm [-v] [-j] instance role modify-by-dn [-h] <br/> dn changes [changes ...]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to modify  </dd> 
<dt><b>changes</b></dt> 
<dd>A list of changes to apply in format: &lt;add|delete|replace&gt;:&lt;attribute&gt;:&lt;value&gt;  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>role</i> <i>rename-by-dn'</i></h2>
<p>usage: dsidm [-v] [-j] instance role rename-by-dn [-h] [--keep-old-rdn] <br/> dn new_dn</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to rename  </dd> 
<dt><b>new_dn</b></dt> 
<dd>A new account dn  </dd>
</dl> <h2>OPTIONS <i>'dsidm</i> <i>role</i> <i>rename-by-dn'</i></h2>
<dl> 
<dt><b>--keep-old-rdn</b></dt> 
<dd>Specify whether the old RDN (i.e. 'cn: old_account') should be kept as an attribute of the entry or not  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>role</i> <i>delete'</i></h2>
<p>usage: dsidm [-v] [-j] instance role delete [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn of the role to delete  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>role</i> <i>lock'</i></h2>
<p>usage: dsidm [-v] [-j] instance role lock [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to lock  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>role</i> <i>unlock'</i></h2>
<p>usage: dsidm [-v] [-j] instance role unlock [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to unlock  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>role</i> <i>entry-status'</i></h2>
<p>usage: dsidm [-v] [-j] instance role entry-status [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The single entry dn to check  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>role</i> <i>subtree-status'</i></h2>
<p>usage: dsidm [-v] [-j] instance role subtree-status [-h] [-f FILTER] <br/> [-s {base,one,sub}] <br/> basedn</p>

<dl> 
<dt><b>basedn</b></dt> 
<dd>Search base for finding entries  </dd>
</dl> <h2>OPTIONS <i>'dsidm</i> <i>role</i> <i>subtree-status'</i></h2>
<dl> 
<dt><b>-f</b> <i>FILTER</i>, <b>--filter</b> <i>FILTER</i></dt> 
<dd>Search filter for finding entries  </dd> 
<dt><b>-s</b> <i>{base,one,sub}</i>, <b>--scope</b> <i>{base,one,sub}</i></dt> 
<dd>Search scope (base, one, sub - default is sub  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>service'</i></h2>
<p>usage: dsidm [-v] [-j] instance service [-h] <br/> {list,get,get_dn,create,modify,rename,delete} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsidm service'</i></h2>
<dl> 
<dt><b>dsidm service</b> <i>list</i></dt> 
<dd>list</dd> 
<dt><b>dsidm service</b> <i>get</i></dt> 
<dd>get</dd> 
<dt><b>dsidm service</b> <i>get_dn</i></dt> 
<dd>get_dn</dd> 
<dt><b>dsidm service</b> <i>create</i></dt> 
<dd>create</dd> 
<dt><b>dsidm service</b> <i>modify</i></dt> 
<dd>modify &lt;add|delete|replace&gt;:&lt;attribute&gt;:&lt;value&gt; ...</dd> 
<dt><b>dsidm service</b> <i>rename</i></dt> 
<dd>rename the object</dd> 
<dt><b>dsidm service</b> <i>delete</i></dt> 
<dd>deletes the object  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>service</i> <i>list'</i></h2>
<p>usage: dsidm [-v] [-j] instance service list [-h] [--full-dn]</p>
 <h2>OPTIONS <i>'dsidm</i> <i>service</i> <i>list'</i></h2>
<dl> 
<dt><b>--full-dn</b></dt> 
<dd>Return the full DN of the entry instead of the RDN value  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>service</i> <i>get'</i></h2>
<p>usage: dsidm [-v] [-j] instance service get [-h] [selector]</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The term to search for  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>service</i> <i>get_dn'</i></h2>
<p>usage: dsidm [-v] [-j] instance service get_dn [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to get  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>service</i> <i>create'</i></h2>
<p>usage: dsidm [-v] [-j] instance service create [-h] [--cn [CN]] <br/> [--description [DESCRIPTION]]</p>
 <h2>OPTIONS <i>'dsidm</i> <i>service</i> <i>create'</i></h2>
<dl> 
<dt><b>--cn</b> <i>[CN]</i></dt> 
<dd>Value of cn  </dd> 
<dt><b>--description</b> <i>[DESCRIPTION]</i></dt> 
<dd>Value of description  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>service</i> <i>modify'</i></h2>
<p>usage: dsidm [-v] [-j] instance service modify [-h] <br/> selector changes [changes ...]</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The cn to modify  </dd> 
<dt><b>changes</b></dt> 
<dd>A list of changes to apply in format: &lt;add|delete|replace&gt;:&lt;attribute&gt;:&lt;value&gt;  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>service</i> <i>rename'</i></h2>
<p>usage: dsidm [-v] [-j] instance service rename [-h] [--keep-old-rdn] <br/> selector new_name</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The cn to modify  </dd> 
<dt><b>new_name</b></dt> 
<dd>A new service name  </dd>
</dl> <h2>OPTIONS <i>'dsidm</i> <i>service</i> <i>rename'</i></h2>
<dl> 
<dt><b>--keep-old-rdn</b></dt> 
<dd>Specify whether the old RDN (i.e. 'cn: old_service') should be kept as an attribute of the entry or not  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>service</i> <i>delete'</i></h2>
<p>usage: dsidm [-v] [-j] instance service delete [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to delete  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>uniquegroup'</i></h2>
<p>usage: dsidm instance uniquegroup [-h] <br/> {list,get,get_dn,create,delete,modify,rename,members,add_member,remove_member} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsidm uniquegroup'</i></h2>
<dl> 
<dt><b>dsidm uniquegroup</b> <i>list</i></dt> 
<dd>list</dd> 
<dt><b>dsidm uniquegroup</b> <i>get</i></dt> 
<dd>get</dd> 
<dt><b>dsidm uniquegroup</b> <i>get_dn</i></dt> 
<dd>get_dn</dd> 
<dt><b>dsidm uniquegroup</b> <i>create</i></dt> 
<dd>create</dd> 
<dt><b>dsidm uniquegroup</b> <i>delete</i></dt> 
<dd>deletes the object</dd> 
<dt><b>dsidm uniquegroup</b> <i>modify</i></dt> 
<dd>modify &lt;add|delete|replace&gt;:&lt;attribute&gt;:&lt;value&gt; ...</dd> 
<dt><b>dsidm uniquegroup</b> <i>rename</i></dt> 
<dd>rename the object</dd> 
<dt><b>dsidm uniquegroup</b> <i>members</i></dt> 
<dd>List member dns of a group</dd> 
<dt><b>dsidm uniquegroup</b> <i>add_member</i></dt> 
<dd>Add a member to a group</dd> 
<dt><b>dsidm uniquegroup</b> <i>remove_member</i></dt> 
<dd>Remove a member from a group  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>uniquegroup</i> <i>list'</i></h2>
<p>usage: dsidm [-v] [-j] instance uniquegroup list [-h] [--full-dn]</p>
 <h2>OPTIONS <i>'dsidm</i> <i>uniquegroup</i> <i>list'</i></h2>
<dl> 
<dt><b>--full-dn</b></dt> 
<dd>Return the full DN of the entry instead of the RDN value  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>uniquegroup</i> <i>get'</i></h2>
<p>usage: dsidm [-v] [-j] instance uniquegroup get [-h] [selector]</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The term to search for  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>uniquegroup</i> <i>get_dn'</i></h2>
<p>usage: dsidm [-v] [-j] instance uniquegroup get_dn [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to get  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>uniquegroup</i> <i>create'</i></h2>
<p>usage: dsidm [-v] [-j] instance uniquegroup create [-h] [--cn [CN]]</p>
 <h2>OPTIONS <i>'dsidm</i> <i>uniquegroup</i> <i>create'</i></h2>
<dl> 
<dt><b>--cn</b> <i>[CN]</i></dt> 
<dd>Value of cn  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>uniquegroup</i> <i>delete'</i></h2>
<p>usage: dsidm [-v] [-j] instance uniquegroup delete [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The dn to delete  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>uniquegroup</i> <i>modify'</i></h2>
<p>usage: dsidm [-v] [-j] instance uniquegroup modify [-h] selector changes [changes ...]</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The cn to modify  </dd> 
<dt><b>changes</b></dt> 
<dd>A list of changes to apply in format: &lt;add|delete|replace&gt;:&lt;attribute&gt;:&lt;value&gt;  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>uniquegroup</i> <i>rename'</i></h2>
<p>usage: dsidm [-v] [-j] instance uniquegroup rename [-h] [--keep-old-rdn] <br/> selector new_name</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The cn to rename  </dd> 
<dt><b>new_name</b></dt> 
<dd>A new group name  </dd>
</dl> <h2>OPTIONS <i>'dsidm</i> <i>uniquegroup</i> <i>rename'</i></h2>
<dl> 
<dt><b>--keep-old-rdn</b></dt> 
<dd>Specify whether the old RDN (i.e. 'cn: old_group') should be kept as an attribute of the entry or not  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>uniquegroup</i> <i>members'</i></h2>
<p>usage: dsidm [-v] [-j] instance uniquegroup members [-h] [cn]</p>

<dl> 
<dt><b>cn</b></dt> 
<dd>cn of group to list members of  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>uniquegroup</i> <i>add_member'</i></h2>
<p>usage: dsidm [-v] [-j] instance uniquegroup add_member [-h] [cn] [dn]</p>

<dl> 
<dt><b>cn</b></dt> 
<dd>cn of group to add member to  </dd> 
<dt><b>dn</b></dt> 
<dd>dn of object to add to group as member  </dd>
</dl> <h2>COMMAND <i>'dsidm</i> <i>uniquegroup</i> <i>remove_member'</i></h2>
<p>usage: dsidm [-v] [-j] instance uniquegroup remove_member [-h] [cn] [dn]</p>

<dl> 
<dt><b>cn</b></dt> 
<dd>cn of group to remove member from  </dd> 
<dt><b>dn</b></dt> 
<dd>dn of object to remove from group as member  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display verbose operation tracing during command execution  </dd> 
<dt><b>-j</b>, <b>--json</b></dt> 
<dd>Return result in JSON object  </dd> 
<dt><b>-b</b> <i>BASEDN</i>, <b>--basedn</b> <i>BASEDN</i></dt> 
<dd>Base DN (root naming context) of the instance to manage  </dd> 
<dt><b>-D</b> <i>BINDDN</i>, <b>--binddn</b> <i>BINDDN</i></dt> 
<dd>The account to bind as for executing operations  </dd> 
<dt><b>-w</b> <i>BINDPW</i>, <b>--bindpw</b> <i>BINDPW</i></dt> 
<dd>Password for the bind DN  </dd> 
<dt><b>-W</b>, <b>--prompt</b></dt> 
<dd>Prompt for password of the bind DN  </dd> 
<dt><b>-y</b> <i>PWDFILE</i>, <b>--pwdfile</b> <i>PWDFILE</i></dt> 
<dd>Specifies a file containing the password of the bind DN  </dd> 
<dt><b>-Z</b>, <b>--starttls</b></dt> 
<dd>Connect with StartTLS  </dd>
</dl> <h2>AUTHOR</h2>
<pre>&quot;Red Hat, Inc., and William Brown&quot; &lt;389-devel@lists.fedoraproject.org&gt;</pre>
