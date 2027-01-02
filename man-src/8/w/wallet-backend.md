---
title: "wallet-backend(8)"
name: "wallet-backend"
section: "8"
letter: "w"
url: "/docs/linux/man/8-wallet-backend/"
description: "wallet-backend – Wallet server for storing and retrieving secure data"
---

<p>wallet-backend – Wallet server for storing and retrieving secure data</p> <h2>SYNOPSIS</h2>
<pre><code>wallet-backend [-q] command [args ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>wallet-backend</b> implements the interface between <b>remctld</b> and the wallet system. It is written to run under <b>remctld</b> and expects the authenticated identity of the remote user in the REMOTE_USER environment variable. It uses REMOTE_HOST or REMOTE_ADDR if REMOTE_HOST isn't set for additional trace information. It accepts the command from <b>remctld</b> on the command line, creates a Wallet::Server object, and calls the appropriate methods.</p>
<p>This program is a fairly thin wrapper around Wallet::Server that translates command strings into method calls and returns the results. It does check all arguments except for the &lt;data&gt; argument to the store command and rejects any argument not matching &quot;^[\w_/.-]+\z&quot;; in other words, only alphanumerics, underscore (&quot;_&quot;), slash (&quot;/&quot;), period (&quot;.&quot;), and hyphen (&quot;-&quot;) are permitted in arguments. This provides some additional security over and above the checking already done by the rest of the wallet code.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--quiet</b>, <b>-q</b></dt> 
<dd>If this option is given, <b>wallet-backend</b> will not log its actions to syslog.</dd>
</dl> <h2>COMMANDS</h2>
<p>Most commands are only available to wallet administrators (users on the &quot;ADMIN&quot; ACL). The exceptions are &quot;acl check&quot;, &quot;check&quot;, &quot;get&quot;, &quot;store&quot;, &quot;show&quot;, &quot;destroy&quot;, &quot;flag clear&quot;, &quot;flag set&quot;, &quot;getattr&quot;, &quot;setattr&quot;, and &quot;history&quot;. &quot;acl check&quot; and &quot;check&quot; can be run by anyone. All of the rest of those commands have their own ACLs except &quot;getattr&quot; and &quot;history&quot;, which use the &quot;show&quot; ACL, &quot;setattr&quot;, which uses the &quot;store&quot; ACL, and &quot;comment&quot;, which uses the owner or &quot;show&quot; ACL depending on whether one is setting or retrieving the comment. If the appropriate ACL is set, it alone is checked to see if the user has access. Otherwise, &quot;destroy&quot;, &quot;get&quot;, &quot;store&quot;, &quot;show&quot;, &quot;getattr&quot;, &quot;setattr&quot;, &quot;history&quot;, and &quot;comment&quot; access is permitted if the user is authorized by the owner ACL of the object.</p>
<p>Administrators can run any command on any object or ACL except for &quot;get&quot; and &quot;store&quot;. For &quot;get&quot; and &quot;store&quot;, they must still be authorized by either the appropriate specific ACL or the owner ACL.</p>
<p>If the locked flag is set on an object, no commands can be run on that object that change data except the &quot;flags&quot; commands, nor can the &quot;get&quot; command be used on that object. &quot;show&quot;, &quot;history&quot;, &quot;getacl&quot;, &quot;getattr&quot;, and &quot;owner&quot;, &quot;comment&quot;, or &quot;expires&quot; without an argument can still be used on that object.</p>
<p>For more information on attributes, see ATTRIBUTES.</p>
<dl> 
<dt>acl add &lt;id&gt; &lt;scheme&gt; &lt;identifier&gt;</dt> 
<dd>Add an entry with &lt;scheme&gt; and &lt;identifier&gt; to the ACL &lt;id&gt;. &lt;id&gt; may be either the name of an ACL or its numeric identifier.</dd> 
<dt>acl check &lt;id&gt;</dt> 
<dd>Check whether an ACL with the ID &lt;id&gt; already exists. If it does, prints &quot;yes&quot;; if not, prints &quot;no&quot;.</dd> 
<dt>acl create &lt;name&gt;</dt> 
<dd>Create a new, empty ACL with name &lt;name&gt;. When setting an ACL on an object with a set of entries that don't match an existing ACL, first create a new ACL with &quot;acl create&quot;, add the appropriate entries to it with &quot;acl add&quot;, and then set the ACL on an object with the &quot;owner&quot; or &quot;setacl&quot; commands.</dd> 
<dt>acl destroy &lt;id&gt;</dt> 
<dd>Destroy the ACL &lt;id&gt;. This ACL must no longer be referenced by any object or the ACL destruction will fail. The special ACL named &quot;ADMIN&quot; cannot be destroyed.</dd> 
<dt>acl history &lt;id&gt;</dt> 
<dd>Display the history of the ACL &lt;id&gt;. Each change to the ACL (not including changes to the name of the ACL) will be represented by two lines. The first line will have a timestamp of the change followed by a description of the change, and the second line will give the user who made the change and the host from which the change was made.</dd> 
<dt>acl remove &lt;id&gt; &lt;scheme&gt; &lt;identifier&gt;</dt> 
<dd>Remove the entry with &lt;scheme&gt; and &lt;identifier&gt; from the ACL &lt;id&gt;. &lt;id&gt; may be either the name of an ACL or its numeric identifier. The last entry in the special ACL &quot;ADMIN&quot; cannot be removed to protect against accidental lockout, but administrators can remove themselves from the &quot;ADMIN&quot; ACL and can leave only a non-functioning entry on the ACL. Use caution when removing entries from the &quot;ADMIN&quot; ACL.</dd> 
<dt>acl rename &lt;id&gt; &lt;name&gt;</dt> 
<dd>Renames the ACL identified by &lt;id&gt; to &lt;name&gt;. This changes the human-readable name, not the underlying numeric ID, so the ACL's associations with objects will be unchanged. The &quot;ADMIN&quot; ACL may not be renamed. &lt;id&gt; may be either the current name or the numeric ID. &lt;name&gt; must not be all-numeric. To rename an ACL, the current user must be authorized by the &quot;ADMIN&quot; ACL.</dd> 
<dt>acl replace &lt;id&gt; &lt;new-id&gt;</dt> 
<dd>Find any objects owned by &lt;id&gt;, and then change their ownership to &lt;new_id&gt; instead. &lt;new-id&gt; should already exist, and may already have some objects owned by it. &lt;id&gt; is not deleted afterwards, though in most cases that is probably your next step. The &quot;ADMIN&quot; ACL may not be replaced from. &lt;id&gt; and &lt;new-id&gt; may be either the current name or the numeric ID. To replace an ACL, the current user must be authorized by the &quot;ADMIN&quot; ACL.</dd> 
<dt>acl show &lt;id&gt;</dt> 
<dd>Display the name, numeric ID, and entries of the ACL &lt;id&gt;.</dd> 
<dt>autocreate &lt;type&gt; &lt;name&gt;</dt> 
<dd>Create a new object of type &lt;type&gt; with name &lt;name&gt;. The user must be listed in the default ACL for an object with that type and name, and the object will be created with that default ACL set as the object owner.</dd> 
<dt>check &lt;type&gt; &lt;name&gt;</dt> 
<dd>Check whether an object of type &lt;type&gt; and name &lt;name&gt; already exists. If it does, prints &quot;yes&quot;; if not, prints &quot;no&quot;.</dd> 
<dt>checksum file|password &lt;name&gt;</dt> 
<dd>Return the checksum for a file or password object. By default a file objects checksum some will be calculated using the perl function md5_hex of the Digest::MD5 module. This behavior can be overridden in the wallet configuration file. See perldoc Wallet::Config for complete details.</dd> 
<dt>comment &lt;type&gt; &lt;name&gt; [&lt;comment&gt;]</dt> 
<dd>If &lt;comment&gt; is not given, displays the current comment for the object identified by &lt;type&gt; and &lt;name&gt;, or &quot;No comment set&quot; if none is set. <p>If &lt;comment&gt; is given, sets the comment on the object identified by &lt;type&gt; and &lt;name&gt; to &lt;comment&gt;. If &lt;comment&gt; is the empty string, clears the comment.</p> </dd> 
<dt>create &lt;type&gt; &lt;name&gt;</dt> 
<dd>Create a new object of type &lt;type&gt; with name &lt;name&gt;. With some backends, this will trigger creation of an entry in an external system as well. The new object will have no ACLs and no owner set, so usually the administrator will want to then set an owner with &quot;owner&quot; so that the object will be usable.</dd> 
<dt>destroy &lt;type&gt; &lt;name&gt;</dt> 
<dd>Destroy the object identified by &lt;type&gt; and &lt;name&gt;. With some backends, this will trigger destruction of an object in an external system as well.</dd> 
<dt>expires &lt;type&gt; &lt;name&gt; [&lt;date&gt; [&lt;time&gt;]]</dt> 
<dd>If &lt;date&gt; is not given, displays the current expiration of the object identified by &lt;type&gt; and &lt;name&gt;, or &quot;No expiration set&quot; if none is set. The expiration will be displayed in seconds since epoch. <p>If &lt;date&gt; is given, sets the expiration on the object identified by &lt;type&gt; and &lt;name&gt; to &lt;date&gt; and (if given) &lt;time&gt;. &lt;date&gt; and &lt;time&gt; must be in some format that can be parsed by the Perl Date::Parse module. Most common formats are supported; if in doubt, use &quot;YYYY-MM-DD HH:MM:SS&quot;. If &lt;date&gt; is the empty string, clears the expiration of the object.</p> <p>Currently, the expiration of an object is not used.</p> </dd> 
<dt>flag clear &lt;type&gt; &lt;name&gt; &lt;flag&gt;</dt> 
<dd>Clears the flag &lt;flag&gt; on the object identified by &lt;type&gt; and &lt;name&gt;.</dd> 
<dt>flag set &lt;type&gt; &lt;name&gt; &lt;flag&gt;</dt> 
<dd>Sets the flag &lt;flag&gt; on the object identified by &lt;type&gt; and &lt;name&gt;. Recognized flags are &quot;locked&quot;, which prevents all further actions on that object until the flag is cleared, and &quot;unchanging&quot;, which tells the object backend to not generate new data on get but instead return the same data as previously returned. The &quot;unchanging&quot; flag is not meaningful for objects that do not generate new data on the fly.</dd> 
<dt>get &lt;type&gt; &lt;name&gt;</dt> 
<dd>Prints to standard output the data associated with the object identified by &lt;type&gt; and &lt;name&gt;. This may trigger generation of new data and invalidate old data for that object depending on the object type.</dd> 
<dt>getacl &lt;type&gt; &lt;name&gt; &lt;acl&gt;</dt> 
<dd>Prints the ACL &lt;acl&gt;, which must be one of &quot;get&quot;, &quot;store&quot;, &quot;show&quot;, &quot;destroy&quot;, or &quot;flags&quot;, for the object identified by &lt;type&gt; and &lt;name&gt;. Prints &quot;No ACL set&quot; if that ACL isn't set on that object. Remember that if the &quot;get&quot;, &quot;store&quot;, or &quot;show&quot; ACLs aren't set, authorization falls back to checking the owner ACL. See the &quot;owner&quot; command for displaying or setting it.</dd> 
<dt>getattr &lt;type&gt; &lt;name&gt; &lt;attr&gt;</dt> 
<dd>Prints the object attribute &lt;attr&gt; for the object identified by &lt;type&gt; and &lt;name&gt;. Attributes are used to store backend-specific information for a particular object type, and &lt;attr&gt; must be an attribute type known to the underlying object implementation. The attribute values, if any, are printed one per line. If the attribute is not set on this object, nothing is printed.</dd> 
<dt>history &lt;type&gt; &lt;name&gt;</dt> 
<dd>Displays the history for the object identified by &lt;type&gt; and &lt;name&gt;. This human-readable output will have two lines for each action that changes the object, plus for any get action. The first line has the timestamp of the action and the action, and the second line gives the user who performed the action and the host from which they performed it.</dd> 
<dt>owner &lt;type&gt; &lt;name&gt; [&lt;owner&gt;]</dt> 
<dd>If &lt;owner&gt; is not given, displays the current owner ACL of the object identified by &lt;type&gt; and &lt;name&gt;, or &quot;No owner set&quot; if none is set. The result will be the name of an ACL. <p>If &lt;owner&gt; is given, sets the owner of the object identified by &lt;type&gt; and &lt;name&gt; to &lt;owner&gt;. If &lt;owner&gt; is the empty string, clears the owner of the object.</p> </dd> 
<dt>rename &lt;type&gt; &lt;name&gt; &lt;new-name&gt;</dt> 
<dd>Renames an existing object. This currently only supports file objects, where it renames the object itself, then the name and location of the object in the file store.</dd> 
<dt>setacl &lt;type&gt; &lt;name&gt; &lt;acl&gt; &lt;id&gt;</dt> 
<dd>Sets the ACL &lt;acl&gt;, which must be one of &quot;get&quot;, &quot;store&quot;, &quot;show&quot;, &quot;destroy&quot;, or &quot;flags&quot;, to &lt;id&gt; on the object identified by &lt;type&gt; and &lt;name&gt;. If &lt;id&gt; is the empty string, clears that ACL on the object.</dd> 
<dt>setattr &lt;type&gt; &lt;name&gt; &lt;attr&gt; &lt;value&gt; [&lt;value&gt; ...]</dt> 
<dd>Sets the object attribute &lt;attr&gt; for the object identified by &lt;type&gt; and &lt;name&gt;. Attributes are used to store backend-specific information for a particular object type, and &lt;attr&gt; must be an attribute type known to the underlying object implementation. To clear the attribute for this object, pass in a &lt;value&gt; of the empty string ('').</dd> 
<dt>show &lt;type&gt; &lt;name&gt;</dt> 
<dd>Displays the current object metadata for the object identified by &lt;type&gt; and &lt;name&gt;. This human-readable output will show the object type and name, the owner, any specific ACLs set on the object, the expiration if any, and the user, remote host, and time when the object was created, last stored, and last downloaded.</dd> 
<dt>store &lt;type&gt; &lt;name&gt; [&lt;data&gt;]</dt> 
<dd>Stores &lt;data&gt; for the object identified by &lt;type&gt; and &lt;name&gt; for later retrieval with &quot;get&quot;. Not all object types support this. If &lt;data&gt; is not given as an argument, it will be read from standard input.</dd> 
<dt>update &lt;type&gt; &lt;name&gt;</dt> 
<dd>Prints to standard output the data associated with the object identified by &lt;type&gt; and &lt;name&gt;. If the object is one that can have changing information, such as a keytab or password, then we generate new data for that object regardless of whether there is current data or the unchanging flag is set.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>Object attributes store additional properties and configuration information for objects stored in the wallet. They are displayed as part of the object data with &quot;show&quot;, retrieved with &quot;getattr&quot;, and set with &quot;setattr&quot;.</p> <h3>Keytab Attributes</h3>
<p>Keytab objects support the following attributes:</p>
<dl> 
<dt>enctypes</dt> 
<dd>Restricts the generated keytab to a specific set of encryption types. The values of this attribute must be enctype strings recognized by Kerberos (strings like &quot;aes256-cts-hmac-sha1-96&quot; or &quot;des-cbc-crc&quot;). Note that the salt should not be included; since the salt is irrelevant for keytab keys, it will always be set to &quot;normal&quot; by the wallet. <p>If this attribute is set, the specified enctype list will be passed to ktadd when <b>get()</b> is called for that keytab. If it is not set, the default set in the KDC will be used.</p> <p>This attribute is ignored if the &quot;unchanging&quot; flag is set on a keytab. Keytabs retrieved with &quot;unchanging&quot; set will contain all keys present in the KDC for that Kerberos principal and therefore may contain different enctypes than those requested by this attribute.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2019 Dropbox, Inc.</p>
<p>Copyright 2007-2008, 2010-2013 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
<p>SPDX-License-Identifier: MIT</p> <h2>SEE ALSO</h2>
<p><b>Wallet::Server</b>(3), <b><a href="/docs/linux/man/8-remctld/">remctld</a></b>(8)</p>
<p>This program is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p>
