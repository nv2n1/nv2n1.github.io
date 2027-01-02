---
title: "wallet(1)"
name: "wallet"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wallet/"
description: "wallet – Client for retrieving secure data from a central server"
---

<p>wallet – Client for retrieving secure data from a central server</p> <h2>SYNOPSIS</h2>
<pre><code>wallet [-hv] [-c command] [-f file]
[-k principal] [-p port] [-s server]
[-S srvtab] [-u principal] command [arg ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>wallet</b> is a client for the wallet system, which stores or creates secure information such as Kerberos keytabs, associates them with ACLs and other metadata, and allows clients to view and download them. This client provides the user interface to the wallet system for both users and wallet administrators.</p>
<p>The <b>wallet</b> command-line client takes a command and optional arguments on the command line, authenticates to the wallet server using Kerberos, and sends that command and arguments to server. It then reads the results and displays them to the user or stores them in a file. The client itself does not know which commands are valid and which aren't; apart from some special handling of particular commands, it sends all commands to the server to respond to appropriately. This allows additional commands to be added to the wallet system without changing all of the clients.</p>
<p>The primary commands of the wallet system are &quot;get&quot;, which retrieves some secure data from the wallet, &quot;store&quot;, which stores some secure data in the wallet, and &quot;show&quot;, which stores the metadata about an object stored in the wallet. Each object in the wallet has a type, which determines what data the object represents and may determine special handling when downloading or storing that object, and a name. For example, a wallet object for the &quot;host/example.com&quot; Kerberos keytab would have a type of &quot;keytab&quot; and a name of &quot;host/example.com&quot;. The meaning of the name is specific to each type of object.</p>
<p>Most other wallet commands besides those three are only available to wallet administrators. The exception is attribute commands; see ATTRIBUTES. The other commands allow setting ownership and ACLs on objects, creating and destroying objects, creating and destroying ACLs, and adding and removing entries from ACLs. An ACL consists of one or more entries, each of which is a scheme and an identifier. A scheme specifies a way of checking whether a user is authorized. An identifier is some data specific to the scheme that specifies which users are authorized. For example, for the &quot;krb5&quot; scheme, the identifier is a principal name and only that principal is authorized by that ACL entry.</p>
<p>To run the wallet command-line client, you must either already have a Kerberos ticket or use the <b>-u</b> option. You can obtain a Kerberos ticket with <b>kinit</b> and see your current Kerberos tickets with <b>klist</b>. The wallet client uses the remctl protocol to talk to the wallet server.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>command</i></dt> 
<dd>The command prefix (remctl type) to use. Normally this is an internal implementation detail and the default (&quot;wallet&quot;) should be fine. It may sometimes be useful to use a different prefix for testing a different version of the wallet code on the server. This option can also be set in <i>krb5.conf</i>; see CONFIGURATION below.</dd> 
<dt><b>-f</b> <i>file</i></dt> 
<dd>This flag is only used in combination with the &quot;get&quot; and &quot;store&quot; commands. For &quot;get&quot;, rather than sending the secure data to standard output (the default), the secure data will be stored in <i>file</i>. For &quot;store&quot;, the data to be stored will be read from <i>file</i>. <p>With &quot;get&quot;, if the object being retrieved is not a keytab object, any current file named <i>output</i> is renamed to <i></i><i>outout</i><i>.bak</i> before the new file is created. <i></i><i>outout</i><i>.new</i> is used as a temporary file and any existing file with that name will be deleted.</p> <p>If the object being retrieved is a keytab object and the file <i>output</i> already exists, the downloaded keys will be added to the existing keytab file <i>output</i>. Old keys are not removed; you may wish to run &quot;kadmin ktremove&quot; or an equivalent later to clean up old keys. <i></i><i>output</i><i>.new</i> is still used as a temporary file and any existing file with that name will be deleted.</p> </dd> 
<dt><b>-k</b> <i>principal</i></dt> 
<dd>The service principal of the wallet server. The default is to use the &quot;host&quot; principal for the wallet server. The principal chosen must match one of the keys in the keytab used by <b>remctld</b> on the wallet server. This option can also be set in <i>krb5.conf</i>; see CONFIGURATION below.</dd> 
<dt><b>-h</b></dt> 
<dd>Display a brief summary of options and exit. All other valid options and commands are ignored.</dd> 
<dt><b>-p</b> <i>port</i></dt> 
<dd>The port to connect to on the wallet server. The default is the default remctl port. This option can also be set in <i>krb5.conf</i>; see CONFIGURATION below.</dd> 
<dt><b>-S</b> <i>srvtab</i></dt> 
<dd>This flag is only used in combination with the &quot;get&quot; command on a &quot;keytab&quot; object, and must be used in conjunction with the <b>-f</b> flag. After the keytab is saved to the file specified by <b>-f</b>, the DES key for that principal will be extracted and written as a Kerberos v4 srvtab to the file <i>srvtab</i>. Any existing contents of <i>srvtab</i> will be destroyed. <p>The Kerberos v4 principal name will be generated from the Kerberos v5 principal name using the <b>krb5_524_conv_principal()</b> function of the Kerberos libraries. See its documentation for more information, but briefly (and in the absence of special configuration), the Kerberos v4 principal name will be the same as the Kerberos v5 principal name except that the components are separated by &quot;.&quot; instead of &quot;/&quot;; the second component is truncated after the first &quot;.&quot; if the first component is one of the recognized host-based principals (generally &quot;host&quot;, &quot;imap&quot;, &quot;pop&quot;, or &quot;smtp&quot;); and the first component is &quot;rcmd&quot; if the Kerberos v5 principal component is &quot;host&quot;. The principal name must not contain more than two components.</p> </dd> 
<dt><b>-s</b> <i>server</i></dt> 
<dd>The wallet server to connect to. The default may be set when compiling the wallet client. If it isn't, either <b>-s</b> must be given or the server must be set in <i>krb5.conf</i>. See CONFIGURATION below.</dd> 
<dt><b>-u</b> <i>principal</i></dt> 
<dd>Rather than using the user's existing ticket cache for authentication, authenticate as <i>principal</i> first and use those credentials for authentication to the wallet server. <b>wallet</b> will prompt for the password for <i>principal</i>. Non-password authentication methods such as PKINIT aren't supported; to use those, run <b>kinit</b> first and use an existing ticket cache.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version of the <b>wallet</b> client and exit. All other valid options and commands are ignored.</dd>
</dl> <h2>COMMANDS</h2>
<p>As mentioned above, most commands are only available to wallet administrators. The exceptions are &quot;acl check&quot;, &quot;check&quot;, &quot;get&quot;, &quot;store&quot;, &quot;show&quot;, &quot;destroy&quot;, &quot;flag clear&quot;, &quot;flag set&quot;, &quot;getattr&quot;, &quot;setattr&quot;, and &quot;history&quot;. &quot;acl check&quot; and &quot;check&quot; can be run by anyone. All of the rest of those commands have their own ACLs except &quot;getattr&quot; and &quot;history&quot;, which use the &quot;show&quot; ACL, &quot;setattr&quot;, which uses the &quot;store&quot; ACL, and &quot;comment&quot;, which uses the owner or &quot;show&quot; ACL depending on whether one is setting or retrieving the comment. If the appropriate ACL is set, it alone is checked to see if the user has access. Otherwise, &quot;destroy&quot;, &quot;get&quot;, &quot;store&quot;, &quot;show&quot;, &quot;getattr&quot;, &quot;setattr&quot;, &quot;history&quot;, and &quot;comment&quot; access is permitted if the user is authorized by the owner ACL of the object.</p>
<p>Administrators can run any command on any object or ACL except for &quot;get&quot; and &quot;store&quot;. For &quot;get&quot; and &quot;store&quot;, they must still be authorized by either the appropriate specific ACL or the owner ACL.</p>
<p>If the locked flag is set on an object, no commands can be run on that object that change data except the &quot;flags&quot; commands, nor can the &quot;get&quot; command be used on that object. &quot;show&quot;, &quot;history&quot;, &quot;getacl&quot;, &quot;getattr&quot;, and &quot;owner&quot;, &quot;expires&quot;, or &quot;comment&quot; without an argument can still be used on that object.</p>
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
<dd>Create a new object of type &lt;type&gt; with name &lt;name&gt;. The user must be listed in the default ACL for an object with that type and name, and the object will be created with that default ACL set as the object owner. <p>Normally, there's no need to run this command directly. It's automatically run when trying to get or store an object that doesn't already exist.</p> </dd> 
<dt>check &lt;type&gt; &lt;name&gt;</dt> 
<dd>Check whether an object of type &lt;type&gt; and name &lt;name&gt; already exists. If it does, prints &quot;yes&quot;; if not, prints &quot;no&quot;.</dd> 
<dt>comment &lt;type&gt; &lt;name&gt; [&lt;comment&gt;]</dt> 
<dd>If &lt;comment&gt; is not given, displays the current comment for the object identified by &lt;type&gt; and &lt;name&gt;, or &quot;No comment set&quot; if none is set. <p>If &lt;comment&gt; is given, sets the comment on the object identified by &lt;type&gt; and &lt;name&gt; to &lt;comment&gt;. If &lt;comment&gt; is the empty string, clears the comment.</p> </dd> 
<dt>create &lt;type&gt; &lt;name&gt;</dt> 
<dd>Create a new object of type &lt;type&gt; with name &lt;name&gt;. With some backends, this will trigger creation of an entry in an external system as well. The new object will have no ACLs and no owner set, so usually the administrator will want to then set an owner with &quot;owner&quot; so that the object will be usable.</dd> 
<dt>destroy &lt;type&gt; &lt;name&gt;</dt> 
<dd>Destroy the object identified by &lt;type&gt; and &lt;name&gt;. With some backends, this will trigger destruction of an object in an external system as well.</dd> 
<dt>expires &lt;type&gt; &lt;name&gt; [&lt;expires&gt;]</dt> 
<dd>If &lt;expires&gt; is not given, displays the current expiration of the object identified by &lt;type&gt; and &lt;name&gt;, or &quot;No expiration set&quot; if none is set. The expiration will be displayed in seconds since epoch. <p>If &lt;expires&gt; is given, sets the expiration on the object identified by &lt;type&gt; and &lt;name&gt; to that date (and optionally time). &lt;expires&gt; must be in some format that can be parsed by the Perl Date::Parse module. Most common formats are supported; if in doubt, use &quot;YYYY-MM-DD HH:MM:SS&quot;. If &lt;expires&gt; is the empty string, clears the expiration of the object.</p> <p>Currently, the expiration of an object is not used.</p> </dd> 
<dt>flag clear &lt;type&gt; &lt;name&gt; &lt;flag&gt;</dt> 
<dd>Clears the flag &lt;flag&gt; on the object identified by &lt;type&gt; and &lt;name&gt;.</dd> 
<dt>flag set &lt;type&gt; &lt;name&gt; &lt;flag&gt;</dt> 
<dd>Sets the flag &lt;flag&gt; on the object identified by &lt;type&gt; and &lt;name&gt;. Recognized flags are &quot;locked&quot;, which prevents all further actions on that object until the flag is cleared, and &quot;unchanging&quot;, which tells the object backend to not generate new data on get but instead return the same data as previously returned. The &quot;unchanging&quot; flag is not meaningful for objects that do not generate new data on the fly.</dd> 
<dt>get &lt;type&gt; &lt;name&gt;</dt> 
<dd>Prints to standard output the data associated with the object identified by &lt;type&gt; and &lt;name&gt;, or stores it in a file if the <b>-f</b> option was given. This may trigger generation of new data and invalidate old data for that object depending on the object type. <p>If an object with type &lt;type&gt; and name &lt;name&gt; does not already exist when this command is issued (as checked with the check interface), <b>wallet</b> will attempt to automatically create it (using autocreate).</p> </dd> 
<dt>getacl &lt;type&gt; &lt;name&gt; &lt;acl&gt;</dt> 
<dd>Prints the ACL &lt;acl&gt;, which must be one of &quot;get&quot;, &quot;store&quot;, &quot;show&quot;, &quot;destroy&quot;, or &quot;flags&quot;, for the object identified by &lt;type&gt; and &lt;name&gt;. Prints &quot;No ACL set&quot; if that ACL isn't set on that object. Remember that if the &quot;get&quot;, &quot;store&quot;, or &quot;show&quot; ACLs aren't set, authorization falls back to checking the owner ACL. See the &quot;owner&quot; command for displaying or setting it.</dd> 
<dt>getattr &lt;type&gt; &lt;name&gt; &lt;attr&gt;</dt> 
<dd>Prints the object attribute &lt;attr&gt; for the object identified by &lt;type&gt; and &lt;name&gt;. Attributes are used to store backend-specific information for a particular object type, and &lt;attr&gt; must be an attribute type known to the underlying object implementation. The attribute values, if any, are printed one per line. If the attribute is not set on this object, nothing is printed.</dd> 
<dt>history &lt;type&gt; &lt;name&gt;</dt> 
<dd>Displays the history for the object identified by &lt;type&gt; and &lt;name&gt;. This human-readable output will have two lines for each action that changes the object, plus for any get action. The first line has the timestamp of the action and the action, and the second line gives the user who performed the action and the host from which they performed it.</dd> 
<dt>owner &lt;type&gt; &lt;name&gt; [&lt;owner&gt;]</dt> 
<dd>If &lt;owner&gt; is not given, displays the current owner ACL of the object identified by &lt;type&gt; and &lt;name&gt;, or &quot;No owner set&quot; if none is set. The result will be the name of an ACL. <p>If &lt;owner&gt; is given, sets the owner of the object identified by &lt;type&gt; and &lt;name&gt; to &lt;owner&gt;. If &lt;owner&gt; is the empty string, clears the owner of the object.</p> </dd> 
<dt>setacl &lt;type&gt; &lt;name&gt; &lt;acl&gt; &lt;id&gt;</dt> 
<dd>Sets the ACL &lt;acl&gt;, which must be one of &quot;get&quot;, &quot;store&quot;, &quot;show&quot;, &quot;destroy&quot;, or &quot;flags&quot;, to &lt;id&gt; on the object identified by &lt;type&gt; and &lt;name&gt;. If &lt;id&gt; is the empty string, clears that ACL on the object.</dd> 
<dt>setattr &lt;type&gt; &lt;name&gt; &lt;attr&gt; &lt;value&gt; [&lt;value&gt; ...]</dt> 
<dd>Sets the object attribute &lt;attr&gt; for the object identified by &lt;type&gt; and &lt;name&gt;. Attributes are used to store backend-specific information for a particular object type, and &lt;attr&gt; must be an attribute type known to the underlying object implementation. To clear the attribute for this object, pass in a &lt;value&gt; of the empty string ('').</dd> 
<dt>show &lt;type&gt; &lt;name&gt;</dt> 
<dd>Displays the current object metadata for the object identified by &lt;type&gt; and &lt;name&gt;. This human-readable output will show the object type and name, the owner, any specific ACLs set on the object, the expiration if any, and the user, remote host, and time when the object was created, last stored, and last downloaded.</dd> 
<dt>store &lt;type&gt; &lt;name&gt; [&lt;data&gt;]</dt> 
<dd>Stores &lt;data&gt; for the object identified by &lt;type&gt; and &lt;name&gt; for later retrieval with &quot;get&quot;. Not all object types support this. If &lt;data&gt; is not specified on the command line, it will be read from the file specified with <b>-f</b> (if given) or from standard input. <p>If an object with type &lt;type&gt; and name &lt;name&gt; does not already exist when this command is issued (as checked with the check interface), <b>wallet</b> will attempt to automatically create it (using autocreate).</p> </dd> 
<dt>update &lt;type&gt; &lt;name&gt;</dt> 
<dd>Prints to standard output the data associated with the object identified by &lt;type&gt; and &lt;name&gt;, or stores it in a file if the <b>-f</b> option was given. This will generate new data in the object, and only works for objects that support generating new data automatically, such as keytabs or passwords. Types that do not support generating new data will fail and direct you to use get instead. <p>If an object with type &lt;type&gt; and name &lt;name&gt; does not already exist when this command is issued (as checked with the check interface), <b>wallet</b> will attempt to automatically create it (using autocreate).</p> </dd>
</dl> <h2>ATTRIBUTES</h2>
<p>Object attributes store additional properties and configuration information for objects stored in the wallet. They are displayed as part of the object data with &quot;show&quot;, retrieved with &quot;getattr&quot;, and set with &quot;setattr&quot;.</p> <h3>Keytab Attributes</h3>
<p>Keytab objects support the following attributes:</p>
<dl> 
<dt>enctypes</dt> 
<dd>Restricts the generated keytab to a specific set of encryption types. The values of this attribute must be enctype strings recognized by Kerberos (strings like &quot;aes256-cts-hmac-sha1-96&quot; or &quot;des-cbc-crc&quot;). Note that the salt should not be included; since the salt is irrelevant for keytab keys, it will always be set to &quot;normal&quot; by the wallet. <p>If this attribute is set, the specified enctype list will be passed to ktadd when <b>get()</b> is called for that keytab. If it is not set, the default set in the KDC will be used.</p> <p>This attribute is ignored if the &quot;unchanging&quot; flag is set on a keytab. Keytabs retrieved with &quot;unchanging&quot; set will contain all keys present in the KDC for that Kerberos principal and therefore may contain different enctypes than those requested by this attribute.</p> </dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>wallet</b> can optionally be configured in the system <i>krb5.conf</i>. It will read the default <i>krb5.conf</i> file for the Kerberos libraries with which it was compiled. To set an option, put the option in the [appdefaults] section. <b>wallet</b> will look for options either at the top level of the [appdefaults] section or in a subsection named &quot;wallet&quot;. For example, the following fragment of a <i>krb5.conf</i> file would set the default port to 4373 and the default server to &quot;wallet.example.org&quot;.</p>

<pre>    [appdefaults]
        wallet_port = 4373
        wallet = {
            wallet_server = wallet.example.org
        }
</pre>
<p>The supported options are:</p>
<dl> 
<dt>wallet_principal</dt> 
<dd>The service principal of the wallet server. The default is to use the &quot;host&quot; principal for the wallet server. The principal chosen must match one of the keys in the keytab used by <b>remctld</b> on the wallet server. The <b>-k</b> command-line option overrides this setting.</dd> 
<dt>wallet_port</dt> 
<dd>The port to connect to on the wallet server. The default is the default remctl port. The <b>-p</b> command-line option overrides this setting.</dd> 
<dt>wallet_server</dt> 
<dd>The wallet server to connect to. The <b>-s</b> command-line option overrides this setting. The default may be set when compiling the wallet client. If it isn't, either <b>-s</b> must be given or this parameter must be present in in <i>krb5.conf</i>.</dd> 
<dt>wallet_type</dt> 
<dd>The command prefix (remctl type) to use. Normally this is an internal implementation detail and the default (&quot;wallet&quot;) should be fine. It may sometimes be useful to use a different prefix for testing a different version of the wallet code on the server. The <b>-c</b> command-line option overrides this setting.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2008, 2010-2013 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
<p>SPDX-License-Identifier: FSFAP</p> <h2>SEE ALSO</h2>
<p><b>kadmin</b>(8), <b><a href="/docs/linux/man/1-kinit/">kinit</a></b>(1), <b><a href="/docs/linux/man/5-krb5-conf/">krb5.conf</a></b>(5), <b><a href="/docs/linux/man/1-remctl/">remctl</a></b>(1), <b><a href="/docs/linux/man/8-remctld/">remctld</a></b>(8)</p>
<p>This program is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p>
<p><b>wallet</b> uses the remctl protocol. For more information about remctl, see &lt;https://www.eyrie.org/~eagle/software/remctl/&gt;.</p>
