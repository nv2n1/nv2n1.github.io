---
title: "rlm_passwd(5)"
name: "rlm_passwd"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rlm_passwd/"
description: "rlm_passwd – FreeRADIUS Module"
---

<p>rlm_passwd – FreeRADIUS Module</p> <h2>DESCRIPTION</h2>
<p>The <i>rlm_passwd</i> module provides authorization via files similar in format to /etc/passwd.</p>
<p>This module allows you to retrieve any account information from any files with passwd-like format (/etc/passwd, /etc/group, smbpasswd, .htpasswd, etc). Every field of the file may be mapped to a RADIUS attribute, with one of the fields used as a key.</p>
<p>The module reads the file when it initializes, and caches the data in memory. This makes it very fast, even for files with thousands of lines. To re-read the file the module will need to be reloaded with <i><a href="/docs/linux/man/8-radmin/">radmin</a>(8)</i>, or the server will need to be sent a SIGHUP, as dynamic updates are not supported.</p> <h2>CONFIGURATION</h2>
<p>The configuration item(s):</p>
<dl> 
<dt>allow_multiple_keys</dt> 
<dd>If set to 'yes', and more than one record in file matches the request, then the attributes from all records will be used. If set to 'no' (the default) the module will warn about duplicated records.</dd> 
<dt>delimiter = &quot;:&quot;</dt> 
<dd>The character to use as a delimiter between fields. The default is &quot;:&quot;</dd> 
<dt>filename</dt> 
<dd>The path to the file.</dd> 
<dt>format</dt> 
<dd>The format of the fields in the file, given as an example line from the file, with the content of the fields as the RADIUS attributes which the fields map to. The fields are separated by the ':' character in the configuration (no matter what is configured for the 'delimiter' option).</dd> 
<dt>hash_size</dt> 
<dd>The size of the hash table. A larger value means less probability of a collision so records will be found faster, at the expense of greater memory usage. Having a hash_size in the range of 30-100% of the number of passwd file records is reasonable.</dd> 
<dt>ignore_empty</dt> 
<dd>When set to &quot;yes&quot;, the default, empty fields in the input will be skipped and the RADIUS attribute will not be added. By setting this value to &quot;no&quot;, all attributes in the format list will always be added, even if they have no value.</dd> 
<dt>ignore_nislike</dt> 
<dd>If set to 'yes', then all records from the file beginning with the '+' sign will be ignored. The default is 'no'.</dd>
</dl> <h2>FORMAT</h2>
<p>The <i>format</i> option controls how lines are read from the file, and which fields are mapped to which RADIUS attributes.</p>
<p>The key field is the field being searched for within the file. It is normally signified by being preceded with a '*' character, which indicates that the field has only one key, like the /etc/passwd file. The key field may instead be preceded with '*,', which indicates that the field has multiple possible comma-separated keys, such as when searching the /etc/group file.</p>
<p>The other fields signify RADIUS attributes. By default they will be added as a control attribute list.</p>
<p>To add an attribute to the RADIUS request (as though it had been sent by the NAS), prefix the attribute name in the &quot;format&quot; string with the '~' character.</p>
<p>To add an attribute to the RADIUS reply (to be sent back to the NAS), prefix the attribute name in the &quot;format&quot; string with the '=' character.</p> <h2>EXAMPLES</h2> <pre>format = &quot;*User-Name:Crypt-Password:&quot;</pre> 
<dl> 
 
<dd>For a file the looks similar to /etc/passwd. The first field, User-Name, is the key to look up in the file. When the record is found, a control attribute, 'Crypt-Password', will be added with the contents of the second field. (Note this will not work with shadow passwords.)</dd>
</dl>
 <pre>format = &quot;My-Group:::*,User-Name&quot;</pre> 
<dl> 
 
<dd>Parse a file similar to the /etc/group file. An entry matches a request when the name in a User-Name attribute exists in the comma-separated list of a line in the file. When an entry matches, a &quot;My-Group&quot; attribute will be created and added to the control items for the request. The value of that attribute will be taken from the first field of the matching line in the file.</dd> 
 
<dd>The &quot;:::&quot; in the format string means that there are extra two fields in the line, in between the group name and list of user names. Those fields do not map to any RADIUS attribute, and are therefore ignored.</dd> 
 
<dd>For this example to work in practice, you will have to add the My-Group attribute to the dictionary file. See <i><a href="/docs/linux/man/5-dictionary/">dictionary</a>(5)</i> for details on how this may be done.</dd>
</dl>
 <pre>format = &quot;~My-Group:::*,User-Name&quot;</pre> 
<dl> 
 
<dd>Similar to the previous entry, except the My-Group attribute is added to the request, as though it was sent by the NAS.</dd>
</dl> <h2>SECTIONS</h2>
<p><b>authorize</b></p> <h2>FILES</h2>
<p><i>/etc/freeradius/3.0/mods-available/passwd</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-radiusd/">radiusd</a></b>(8), <b><a href="/docs/linux/man/5-radiusd-conf/">radiusd.conf</a></b>(5), <b><a href="/docs/linux/man/8-radmin/">radmin</a></b>(8), <b><a href="/docs/linux/man/5-dictionary/">dictionary</a></b>(5), <b><a href="/docs/linux/man/5-rlm_unix/">rlm_unix</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Alan DeKok &lt;aland@freeradius.org&gt;, Matthew Newton &lt;matthew@newtoncomputing.co.uk&gt;.</p>
