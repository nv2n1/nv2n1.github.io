---
title: "smbldap-groupadd(8)"
name: "smbldap-groupadd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smbldap-groupadd/"
description: "smbldap-groupadd - Create a new group"
---

smbldap-groupadd - Create a new group

<h2>Synopsis</h2>

smbldap-groupadd [-g gid ] [-a] [-o] [-r rid] [-s sid] [-t group type] [-p] group

<h2>Description</h2>

The smbldap-groupadd command creates a new group account using the values specified on the command line and the default values from the configuration file. The new group will be entered into the system files as needed. Available options are : 

 -g gid 
The numerical value of the group's&nbsp;ID.&nbsp;This value must be 
unique, unless the -o option is used. The value must be non- 
negative. The default is to use the smallest&nbsp;ID&nbsp;value greater 
than 1000 and greater than every other group. 

 -a 
add an automatic Security&nbsp;ID&nbsp;for the group&nbsp;(SID). 

 -b 
the group is also a&nbsp;AIX&nbsp;group 

 -o 
gid is not unique 

 -p 
print the gidNumber to stdout 

 -s sid 
set the group&nbsp;SID. 
&nbsp;&nbsp;&nbsp;The&nbsp;SID&nbsp;must be unique and defined with the domain Security&nbsp;ID 
($SID)&nbsp;like sid=$SID-rid where rid is the group rid. 

 -r rid 
set the group rid. 
The&nbsp;SID&nbsp;is then calculated as sid=$SID-rid where&nbsp;<tt>$SID</tt>&nbsp;is the 
domain Security&nbsp;ID. 

 -t group type 
set the&nbsp;NT&nbsp;Group type for the new group. Available values are 
2&nbsp;(domain group), 4&nbsp;(local group)&nbsp;and 5&nbsp;(builtin group). 
The default group type is 2.

<h2>See Also</h2>

<i>groupadd</i>(1) 
