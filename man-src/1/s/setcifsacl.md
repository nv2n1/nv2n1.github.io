---

title: "setcifsacl(1)"
name: "setcifsacl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setcifsacl/"
description: "setcifsacl – Userspace helper to alter components of a security descriptor for Common Internet File System (CIFS)"
---

<p>setcifsacl - Userspace helper to alter components of a security descriptor for Common Internet File System (CIFS)</p> <h2>SYNOPSIS</h2>
<pre><code>setcifsacl [-v|-U|-a|-A|-D|-M|-S|-o|-g] "{one or
  more ACEs or a SID}" {file system object}</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the cifs-utils suite.</p>
<p><b>setcifsacl</b> is a userspace helper program for the Linux CIFS client file system. It is intended to alter an ACL or set owner/group SID of a security descriptor for a file system object. Whether a security descriptor to be set is applied or not is determined by the CIFS/SMB server.</p>
<p>This program uses a plugin to handle the mapping of user and group names to SIDs. <i>/etc/cifs-utils/idmap-plugin</i> should be a symlink that points to the correct plugin to use.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h</b></dt> 
<dd>Print usage message and exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Print version number and exit.</dd> 
<dt><b>-U</b></dt> 
<dd>Apply ACE editing actions (-a, -D, -M, -S) to SACL (aUdit ACL). The actions are appliend to DACL if -U is not specified.</dd> 
<dt><b>-a</b></dt> 
<dd>Add one or more ACEs to an ACL of a security descriptor. An ACE is added even if the same ACE exists in the ACL.</dd> 
<dt><b>-A</b></dt> 
<dd>Add one or more ACEs to the ACL of a security descriptor, while maintaining the preferred order of the ACEs. The preferred order of ACEs are described in the following documentation: &lt;https://docs.microsoft.com/en-us/windows/win32/secauthz/order-of-aces-in-a-dacl&gt;</dd> 
<dt><b>-D</b></dt> 
<dd>Delete one or more ACEs from an ACL of a security descriptor. Entire ACE has to match in an existing ACL for the listed ACEs to be deleted.</dd> 
<dt><b>-M</b></dt> 
<dd>Modify one or more ACEs from an ACL of a security descriptor. SID and type are used to match for existing ACEs to be modified with the list of ACEs specified.</dd> 
<dt><b>-S</b></dt> 
<dd>Set an ACL of security descriptor with the list of ACEs Existing ACL is replaced entirely with the specified ACEs.</dd> 
<dt><b>-o</b></dt> 
<dd>Set owner SID to one specified as a command line argument.</dd> 
<dt><b>-g</b></dt> 
<dd>Set group SID to one specified as a command line argument. <p>The owner/group SID can be specified as a name or a raw SID value. Every ACE entry starts with &quot;ACL:&quot; One or more ACEs are specified within double quotes. Multiple ACEs are separated by a comma.</p> <p>Following fields of a DACL ACE can be modified with possible values:</p> </dd>
</dl> <ul> <li><b>SID</b> - Either a name or a raw SID value.</li> <li><b>type</b> - ALLOWED (0x0), DENIED (0x1), OBJECT_ALLOWED (0x5), OBJECT_DENIED (0x6)</li> <li><b>flags</b> - OBJECT_INHERIT_FLAG (OI or 0x1), CONTAINER_INHERIT_FLAG (CI or 0x2), NO_PROPAGATE_INHERIT_FLAG (NI or 0x4), INHERIT_ONLY_FLAG (IO or 0x8), INHERITED_ACE_FLAG (IA or 0x10) or a combination/OR of these values.</li> <li><b>mask</b> - Either one of FULL, CHANGE, READ, a combination of R W X D P O, or a hex value.</li>
</ul>
<p>Following fields of a SACL ACE can be modified with possible values:</p> <ul> <li><b>SID</b> - Either a name or a raw SID value.</li> <li><b>type</b> - AUDIT (0x2), AUDIT_OBJECT (0x7), AUDIT_CALLBACK (0xD), AUDIT_CALLBACK_OBJECT (0xF), MANDATORY_LABEL (0x11), RESOURCE_ATTRIBUTE (0x12), SCOPED_POLICY_ID (0x13)</li> <li><b>flags</b> - SUCCESSFULL_ACCESS (SA or 0x40), FAILED_ACCESS (FA or 0x80)</li> <li><b>mask</b> - Either one of FULL, CHANGE, READ, a combination of R W X D P O, or a hex value.</li>
</ul>
<h2>EXAMPLES</h2> <h3>Add an ACE</h3> <p>setcifsacl -a &quot;ACL:CIFSTESTDOM\user2:DENIED/0x1/D&quot; &lt;file_name&gt;</p><p>setcifsacl -a &quot;ACL:CIFSTESTDOM\user1:ALLOWED/OI|CI|NI/D&quot; &lt;file_name&gt;</p>
<p>setcifsacl -U -a &quot;ACL:CIFSTESTDOM\user1:AUDIT/SA/D&quot; &lt;file_name&gt;</p>
<h3>Add an ACE and reorder ACL</h3> <p>setcifsacl -A &quot;ACL:CIFSTESTDOMuser3:ALLOWED/OI/FULL&quot; &lt;file_name&gt; setcifsacl -A &quot;ACL:CIFSTESTDOMuser2:DENIED/0x1/D&quot; &lt;file_name&gt; setcifsacl -A &quot;ACL:CIFSTESTDOMuser1:ALLOWED/OI|CI|NI/D&quot; &lt;file_name&gt;</p><p>After setting above mentioned ACEs, below is output of getcifsacl: ACL:CIFSTESTDOMuser2:DENIED/0x1/D ACL:CIFSTESTDOMuser3:ALLOWED/OI/FULL ACL:CIFSTESTDOMuser1:ALLOWED/OI|CI|NI/D</p>
<h3>Delete an ACE</h3> <p>setcifsacl -D &quot;ACL:S-1-1-0:0x1/OI/0x1201ff&quot; &lt;file_name&gt;</p><p>setcifsacl -U -D &quot;ACL:S-1-1-0:0x2/FA/0xf01ff&quot; &lt;file_name&gt;</p>
<h3>Modify an ACE</h3> <p>setcifsacl -M &quot;ACL:CIFSTESTDOM\user1:ALLOWED/0x1f/CHANGE&quot; &lt;file_name&gt;</p><p>setcifsacl -U -M &quot;ACL:CIFSTESTDOM\user1:AUDIT_OBJECT/SA/CHANGE&quot; &lt;file_name&gt;</p>
<h3>Set an ACL</h3> <p>setcifsacl -S &quot;ACL:CIFSTESTDOM\Administrator:0x0/0x0/FULL,ACL:CIFSTESTDOM\user2:0x0/0x0/FULL&quot; &lt;file_name&gt;</p><p>setcifsacl -U -S &quot;ACL:CIFSTESTDOM\Administrator:AUDIT/SA/FULL,ACL:CIFSTESTDOM\user2:0x7/0x80/FULL&quot; &lt;file_name&gt;</p>
<h3>Set owner SID</h3> <p>setcifsacl -o &quot;S-1-5-21-3338130290-3403600371-1423429424-2102&quot; &lt;file_name&gt;</p><h3>Set group SID</h3> <p>setcifsacl -g &quot;&lt;Administrators@BUILTIN&gt;&quot; &lt;file_name&gt;</p><h2>NOTES</h2>
<p>Kernel support for getcifsacl/setcifsacl utilities was initially introduced in the 2.6.37 kernel.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mount-cifs/">mount.cifs</a>(8), <a href="/docs/linux/man/1-getcifsacl/">getcifsacl</a>(1)</p> <h2>AUTHOR</h2>
<p>Shirish Pargaonkar wrote the setcifsacl program.</p>
<p>The Linux CIFS Mailing list is the preferred place to ask questions regarding these programs.</p>
