---
title: "ldapx(3)"
name: "ldapx"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldapx/"
description: "ldapx – LDAP extended object interface"
---

<p>ldapx – LDAP extended object interface</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require ldapx ?1.3?</p><p>e reset</p><p>e dn ?newdn?</p><p>e rdn</p><p>e superior</p><p>e print</p><p>se isempty</p><p>se get attr</p><p>se get1 attr</p><p>se set attr values</p><p>se set1 attr value</p><p>se add attr values</p><p>se add1 attr value</p><p>se del attr ?values?</p><p>se del1 attr value</p><p>se getattr</p><p>se getall</p><p>se setall avpairs</p><p>se backup ?other?</p><p>se swap</p><p>se restore ?other?</p><p>se apply centry</p><p>ce change ?new?</p><p>ce diff new ?old?</p><p>la error ?newmsg?</p><p>la connect url ?binddn? ?bindpw? ?starttls?</p><p>la disconnect</p><p>la traverse base filter attrs entry body</p><p>la search base filter attrs</p><p>la read base filter entry ... entry</p><p>la commit entry ... entry</p><p>li channel chan</p><p>li error ?newmsg?</p><p>li read entry</p><p>li write entry</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>ldapx</b> package provides an extended Tcl interface to LDAP directores and LDIF files. The <b>ldapx</b> package is built upon the <b>ldap</b> package in order to get low level LDAP access.</p>
<p>LDAP access is compatible with RFC 2251 (<i>http://www.rfc-editor.org/rfc/rfc2251.txt</i>). LDIF access is compatible with RFC 2849 (<i>http://www.rfc-editor.org/rfc/rfc2849.txt</i>).</p> <h2>OVERVIEW</h2>
<p>The <b>ldapx</b> package provides objects to interact with LDAP directories and LDIF files with an easy to use programming interface. It implements three <b>snit</b>::type classes.</p>
<p>The first class, <b>entry</b>, is used to store individual entries. Two different formats are available: the first one is the <i>standard</i> format, which represents an entry as read from the directory. The second format is the <i>change</i> format, which stores differences between two standard entries.</p>
<p>With these entries, an application which wants to modify an entry in a directory needs to read a (standard) entry from the directory, create a fresh copy into a new (standard) entry, modify the new copy, and then compute the differences between the two entries into a new (change) entry, which may be commited to the directory.</p>
<p>Such kinds of modifications are so heavily used that standard entries may contain their own copy of the original data. With such a copy, the application described above reads a (standard) entry from the directory, backs-up the original data, modifies the entry, and computes the differences between the entry and its backup. These differences are then commited to the directory.</p>
<p>Methods are provided to compute differences between two entries, to apply differences to an entry in order to get a new entry, and to get or set attributes in standard entries.</p>
<p>The second class is the <b>ldap</b> class. It provides a method to <b>connect</b> and bind to the directory with a uniform access to LDAP and LDAPS through an URL (ldap:// or ldaps://). The <b>traverse</b> control structure executes a body for each entry found in the directory. The <b>commit</b> method applies some changes (represented as <b>entry</b> objects) to the directory. Since some attributes are represented as UTF-8 strings, the option <b>-utf8</b> controls which attributes must be converted and which attributes must not be converted.</p>
<p>The last class is the <b>ldif</b> class. It provides a method to associate a standard Tcl <i>channel</i> to an LDIF object. Then, methods <b>read</b> and <b>write</b> read or write entries from or to this channel. This class can make use of standard or change entries, according to the type of the LDIF file which may contain either standard entries or change entries (but not both at the same time). The option <b>-utf8</b> works exactly as with the <b>ldap</b> class.</p> <h2>ENTRY CLASS</h2> <h3>ENTRY INSTANCE DATA</h3>
<p>An instance of the <b>entry</b> class keeps the following data:</p>
<dl> 
<dt>dn</dt> 
<dd>This is the DN of the entry, which includes (in LDAP terminology) the RDN (relative DN) and the Superior parts.</dd> 
<dt>format</dt> 
<dd>The format may be <i>uninitialized</i> (entry not yet used), <i>standard</i> or <i>change</i>. Most methods check the format of the entry, which can be reset with the <b>reset</b> method.</dd> 
<dt>attrvals</dt> 
<dd>In a <i>standard</i> entry, this is where the attributes and associated values are stored. Many methods provide access to these informations. Attribute names are always converted into lower case.</dd> 
<dt>backup</dt> 
<dd>In a <i>standard</i> entry, the backup may contain a copy of the dn and all attributes and values. Methods <b>backup</b> and <b>restore</b> manipulate these data, and method <b>diff</b> may use this backup.</dd> 
<dt>change</dt> 
<dd>In a <i>change</i> entry, these data represent the modifications. Such modifications are handled by specialized methods such as <b>apply</b> or <b>commit</b>. Detailed format should not be used directly by programs. <p>Internally, modifications are represented as a list of elements, each element has one of the following formats (which match the corresponding LDAP operations):</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>{<b>add</b> {attr1 {val1...valn} attr2 {...} ...}} <p>Addition of a new entry.</p> </dd> 
<dt>[2]</dt> 
<dd>{<b>mod</b> {modop {attr1 ?val1...valn?} attr2 ...} {modop ...} ...} <p>Modification of one or more attributes and/or values, where &lt;modop&gt; can be <b>modadd</b>, <b>moddel</b> or <b>modrepl</b> (see the LDAP modify operation).</p> </dd> 
<dt>[3]</dt> 
<dd>{<b>del</b>} <p>Deletion of an old entry.</p> </dd> 
<dt>[4]</dt> 
<dd>{<b>modrdn</b> newrdn deleteoldrdn ?newsuperior?} <p>Renaming of an entry.</p> </dd>
</dl> <h3>ENTRY OPTIONS</h3>
<p>No option is defined by this class.</p> <h3>METHODS FOR ALL KINDS OF ENTRIES</h3>
<dl> 
<dt><i>e</i> <b>reset</b></dt> 
<dd>This method resets the entry to an uninitialized state.</dd> 
<dt><i>e</i> <b>dn</b> ?<i>newdn</i>?</dt> 
<dd>This method returns the current DN of the entry. If the optional <i>newdn</i> is specified, it replaces the current DN of the entry.</dd> 
<dt><i>e</i> <b>rdn</b></dt> 
<dd>This method returns the RDN part of the DN of the entry.</dd> 
<dt><i>e</i> <b>superior</b></dt> 
<dd>This method returns the superior part of the DN of the entry.</dd> 
<dt><i>e</i> <b>print</b></dt> 
<dd>This method returns the entry as a string ready to be printed.</dd>
</dl> <h3>METHODS FOR STANDARD ENTRIES ONLY</h3>
<p>In all methods, attribute names are converted in lower case.</p>
<dl> 
<dt><i>se</i> <b>isempty</b></dt> 
<dd>This method returns 1 if the entry is empty (i.e. without any attribute).</dd> 
<dt><i>se</i> <b>get</b> <i>attr</i></dt> 
<dd>This method returns all values of the attribute <i>attr</i>, or the empty list if the attribute is not fond.</dd> 
<dt><i>se</i> <b>get1</b> <i>attr</i></dt> 
<dd>This method returns the first value of the attribute.</dd> 
<dt><i>se</i> <b>set</b> <i>attr</i> <i>values</i></dt> 
<dd>This method sets the values (list <i>values</i>) of the attribute <i>attr</i>. If the list is empty, this method deletes all</dd> 
<dt><i>se</i> <b>set1</b> <i>attr</i> <i>value</i></dt> 
<dd>This method sets the values of the attribute <i>attr</i> to be an unique value <i>value</i>. Previous values, if any, are replaced by the new value.</dd> 
<dt><i>se</i> <b>add</b> <i>attr</i> <i>values</i></dt> 
<dd>This method adds all elements the list <i>values</i> to the values of the attribute <i>attr</i>.</dd> 
<dt><i>se</i> <b>add1</b> <i>attr</i> <i>value</i></dt> 
<dd>This method adds a single value given by the parameter <i>value</i> to the attribute <i>attr</i>.</dd> 
<dt><i>se</i> <b>del</b> <i>attr</i> ?<i>values</i>?</dt> 
<dd>If the optional list <i>values</i> is specified, this method deletes all specified values from the attribute <i>attr</i>. If the argument <i>values</i> is not specified, this method deletes all values.</dd> 
<dt><i>se</i> <b>del1</b> <i>attr</i> <i>value</i></dt> 
<dd>This method deletes a unique <i>value</i> from the attribute <i>attr</i>.</dd> 
<dt><i>se</i> <b>getattr</b></dt> 
<dd>This method returns all attributes names.</dd> 
<dt><i>se</i> <b>getall</b></dt> 
<dd>This method returns all attributes and values from the entry, packed in a list of pairs &lt;attribute, list of values&gt;.</dd> 
<dt><i>se</i> <b>setall</b> <i>avpairs</i></dt> 
<dd>This method sets at once all attributes and values. The format of the <i>avpairs</i> argument is the same as the one returned by method <b>getall</b>.</dd> 
<dt><i>se</i> <b>backup</b> ?<i>other</i>?</dt> 
<dd>This method stores in an <i>other</i> standard entry object a copy of the current DN and attributes/values. If the optional <i>other</i> argument is not specified, copy is done in the current entry (in a specific place, see section <b>OVERVIEW</b>).</dd> 
<dt><i>se</i> <b>swap</b></dt> 
<dd>This method swaps the current and backup contexts of the entry.</dd> 
<dt><i>se</i> <b>restore</b> ?<i>other</i>?</dt> 
<dd>If the optional argument <i>other</i> is given, which must then be a <i>standard</i> entry, this method restores the current entry into the <i>other</i> entry. If the argument <i>other</i> argument is not specified, this methods restores the current entry from its internal backup (see section <b>OVERVIEW</b>).</dd> 
<dt><i>se</i> <b>apply</b> <i>centry</i></dt> 
<dd>This method applies changes defined in the <i>centry</i> argument, which must be a <i>change</i> entry.</dd>
</dl> <h3>METHODS FOR CHANGE ENTRIES ONLY</h3>
<dl> 
<dt><i>ce</i> <b>change</b> ?<i>new</i>?</dt> 
<dd>If the optional argument <i>new</i> is specified, this method modifies the change list (see subsection <b>Entry Instance Data</b> for the exact format). In both cases, current change list is returned. Warning: values returned by this method should only be used by specialized methods such as <b>apply</b> or <b>commit</b>.</dd> 
<dt><i>ce</i> <b>diff</b> <i>new</i> ?<i>old</i>?</dt> 
<dd>This method computes the differences between the <i>new</i> and <i>old</i> entries under the form of a change list, and stores this list into the current <i>change</i> entry. If the optional argument <i>old</i> is not specified, difference is computed from the entry and its internal backup (see section <b>OVERVIEW</b>). Return value is the computed change list.</dd>
</dl> <h3>ENTRY EXAMPLE</h3> <pre>    package require ldapx
    #
    # Create an entry and fill it as a standard entry with
    # attributes and values
    #
    ::ldapx::entry create e
    e dn &quot;uid=joe,ou=people,o=mycomp&quot;
    e set1 &quot;uid&quot;             &quot;joe&quot;
    e set  &quot;objectClass&quot;     {person anotherObjectClass}
    e set1 &quot;givenName&quot;       &quot;Joe&quot;
    e set1 &quot;sn&quot;              &quot;User&quot;
    e set  &quot;telephoneNumber&quot; {+31415926535 +2182818}
    e set1 &quot;anotherAttr&quot;     &quot;This is a beautiful day, isn't it?&quot;
    puts stdout &quot;e\n[e print]&quot;
    #
    # Create a second entry as a backup of the first, and
    # make some changes on it.
    # Entry is named automatically by snit.
    #
    set b [::ldapx::entry create %AUTO%]
    e backup $b
    puts stdout &quot;$b\n[$b print]&quot;
    $b del  &quot;anotherAttr&quot;
    $b del1 &quot;objectClass&quot; &quot;anotherObjectClass&quot;
    #
    # Create a change entry, a compute differences between first
    # and second entry.
    #
    ::ldapx::entry create c
    c diff e $b
    puts stdout &quot;$c\n[$c print]&quot;
    #
    # Apply changes to first entry. It should be the same as the
    # second entry, now.
    #
    e apply c
    ::ldapx::entry create nc
    nc diff e $b
    puts stdout &quot;nc\n[nc print]&quot;
    #
    # Clean-up
    #
    e destroy
    $b destroy
    c destroy
    nc destroy
</pre> <h2>LDAP CLASS</h2> <h3>LDAP INSTANCE DATA</h3>
<p>An instance of the <b>ldap</b> class keeps the following data:</p>
<dl> 
<dt>channel</dt> 
<dd>This is the channel used by the <b>ldap</b> package for communication with the LDAP server.</dd> 
<dt>lastError</dt> 
<dd>This variable contains the error message which appeared in the last method of the <b>ldap</b> class (this string is modified in nearly all methods). The <b>error</b> method may be used to fetch this message.</dd>
</dl> <h3>LDAP OPTIONS</h3>
<p>Options are configured on <b>ldap</b> instances using the <b>configure</b> method.</p>
<p>The first option is used for TLS parameters:</p>
<dl> 
<dt><b>-tlsoptions</b> <i>list</i></dt> 
<dd>Specify the set of TLS options to use when connecting to the LDAP server (see the <b>connect</b> method). For the list of valid options, see the <b>LDAP</b> package documentation. <p>The default is <b>-request 1 -require 1 -ssl2 no -ssl3 no -tls1 yes -tls1.1 yes -tls1.2 yes</b>.</p> <p>Example:</p>  </dd>
</dl> <pre>$l configure -tlsoptions {-request yes -require yes}</pre> <p>A set of options of the <b>ldap</b> class is used during search operations (methods <b>traverse</b>, <b>search</b> and <b>read</b>, see below).</p>
<dl> 
<dt><b>-scope</b> <b>base</b>|<b>one</b>|<b>sub</b></dt> 
<dd>Specify the scope of the LDAP search to be one of <b>base</b>, <b>one</b> or <b>sub</b> to specify a base object, one-level or subtree search. <p>The default is <b>sub</b>.</p> </dd> 
<dt><b>-derefaliases</b> <b>never</b>|<b>seach</b>|<b>find</b>|<b>always</b></dt> 
<dd>Specify how aliases dereferencing is handled: <b>never</b> is used to specify that aliases are never derefenced, <b>always</b> that aliases are always derefenced, <b>search</b> that aliases are dereferenced when searching, or <b>find</b> that aliases are dereferenced only when locating the base object for the search. <p>The default is <b>never</b>.</p> </dd> 
<dt><b>-sizelimit</b> integer</dt> 
<dd>Specify the maximum number of entries to be retreived during a search. A value of <b>0</b> means no limit. <p>Default is <b>0</b>.</p> </dd> 
<dt><b>-timelimit</b> integer</dt> 
<dd>Specify the time limit for a search to complete. A value of <b>0</b> means no limit. <p>Default is <b>0</b>.</p> </dd> 
<dt><b>-attrsonly</b> <b>0</b>|<b>1</b></dt> 
<dd>Specify if only attribute names are to be retrieved (value <b>1</b>). Normally (value <b>0</b>), attribute values are also retrieved. <p>Default is <b>0</b>.</p> </dd>
</dl>
<p>The last option is used when getting entries or committing changes in the directory:</p>
<dl> 
<dt><b>-utf8</b> pattern-yes pattern-no</dt> 
<dd>Specify which attribute values are encoded in UTF-8. This information is specific to the LDAP schema in use by the application, since some attributes such as jpegPhoto, for example, are not encoded in UTF-8. This option takes the form of a list with two regular expressions suitable for the <b>regexp</b> command (anchored by ^ and $). The first specifies which attribute names are to be UTF-8 encoded, and the second selects, among those, the attribute names which will not be UTF-8 encoded. It is thus possible to say: convert all attributes, except jpegPhoto. <p>Default is {{.*} {}}, meaning: all attributes are converted, without exception.</p> </dd>
</dl> <h3>LDAP METHODS</h3>
<dl> 
<dt><i>la</i> <b>error</b> ?<i>newmsg</i>?</dt> 
<dd>This method returns the error message that occurred in the last call to a <b>ldap</b> class method. If the optional argument <i>newmsg</i> is supplied, it becomes the last error message.</dd> 
<dt><i>la</i> <b>connect</b> <i>url</i> ?<i>binddn</i>? ?<i>bindpw</i>? ?<i>starttls</i>?</dt> 
<dd>This method connects to the LDAP server using given URL (which can be of the form <i>ldap://host:port</i> or <i>ldaps://host:port</i>). If an optional <i>binddn</i> argument is given together with the <i>bindpw</i> argument, the <b>connect</b> binds to the LDAP server using the specified DN and password. <p>If the <i>starttls</i> argument is given a true value (<b>1</b>, <b>yes</b>, etc.) and the URL uses the <i>ldap://</i> scheme, a TLS negotiation is initiated with the newly created connection, before LDAP binding. Default value: <b>no</b>.</p> <p>This method returns 1 if connection was successful, or 0 if an error occurred (use the <b>error</b> method to get the message).</p> </dd> 
<dt><i>la</i> <b>disconnect</b></dt> 
<dd>This method disconnects (and unbinds, if necessary) from the LDAP server.</dd> 
<dt><i>la</i> <b>traverse</b> <i>base</i> <i>filter</i> <i>attrs</i> <i>entry</i> <i>body</i></dt> 
<dd>This method is a new control structure. It searches the LDAP directory from the specified base DN (given by the <i>base</i> argument) and selects entries based on the argument <i>filter</i>. For each entry found, this method fetches attributes specified by the <i>attrs</i> argument (or all attributes if it is an empty list), stores them in the <i>entry</i> instance of class <b>entry</b> and executes the script defined by the argument <i>body</i>. Options are used to refine the search. <p>Caution: when this method is used, the script <i>body</i> cannot perform another LDAP search (methods <b>traverse</b>, <b>search</b> or <b>read</b>).</p> </dd> 
<dt><i>la</i> <b>search</b> <i>base</i> <i>filter</i> <i>attrs</i></dt> 
<dd>This method searches the directory using the same way as method <b>traverse</b>. All found entries are stored in newly created instances of class <b>entry</b>, which are returned in a list. The newly created instances should be destroyed when they are no longer used.</dd> 
<dt><i>la</i> <b>read</b> <i>base</i> <i>filter</i> <i>entry</i> ... <i>entry</i></dt> 
<dd>This method reads one or more entries, using the same search criteria as methods <b>traverse</b> and <b>search</b>. All attributes are stored in the entries. This method provides a quick way to read some entries. It returns the number of entries found in the directory (which may be more than the number of read entries). If called without any <i>entry</i> argument, this method just returns the number of entries found, without returning any data.</dd> 
<dt><i>la</i> <b>commit</b> <i>entry</i> ... <i>entry</i></dt> 
<dd>This method commits the changes stored in the <i>entry</i> arguments. Each <i>entry</i> may be either a <i>change</i> entry, or a <i>standard</i> entry with a backup. <p>Note: in the future, this method should use the LDAP transaction extension provided by OpenLDAP 2.3 and later.</p> </dd>
</dl> <h3>LDAP EXAMPLE</h3> <pre>    package require ldapx
    #
    # Connects to the LDAP directory using StartTLS
    #
    ::ldapx::ldap create l
    l configure -tlsoptions {-cadir /etc/ssl/certs -request yes -require yes}
    set url &quot;ldap://server.mycomp.com&quot;
    if {! [l connect $url &quot;cn=admin,o=mycomp&quot; &quot;mypasswd&quot; yes]} then {
	puts stderr &quot;error: [l error]&quot;
	exit 1
    }
    #
    # Search all entries matching some criterion
    #
    l configure -scope one
    ::ldapx::entry create e
    set n 0
    l traverse &quot;ou=people,o=mycomp&quot; &quot;(sn=Joe*)&quot; {sn givenName} e {
	puts &quot;dn: [e dn]&quot;
	puts &quot;  sn:        [e get1 sn]&quot;
	puts &quot;  givenName: [e get1 givenName]&quot;
	incr n
    }
    puts &quot;$n entries found&quot;
    e destroy
    #
    # Add a telephone number to some entries
    # Note this modification cannot be done in the &quot;traverse&quot; operation.
    #
    set lent [l search &quot;ou=people,o=mycomp&quot; &quot;(sn=Joe*)&quot; {}]
    ::ldapx::entry create c
    foreach e $lent {
	$e backup
	$e add1 &quot;telephoneNumber&quot; &quot;+31415926535&quot;
	c diff $e
	if {! [l commit c]} then {
	    puts stderr &quot;error: [l error]&quot;
	    exit 1
	}
	$e destroy
    }
    c destroy
    l disconnect
    l destroy
</pre> <h2>LDIF CLASS</h2> <h3>LDIF INSTANCE DATA</h3>
<p>An instance of the <b>ldif</b> class keeps the following data:</p>
<dl> 
<dt>channel</dt> 
<dd>This is the Tcl channel used to retrieve or store LDIF file contents. The association between an instance and a channel is made by the method <b>channel</b>. There is no need to disrupt this association when the LDIF file operation has ended.</dd> 
<dt>format</dt> 
<dd>LDIF files may contain <i>standard</i> entries or <i>change</i> entries, but not both. This variable contains the detected format of the file (when reading) or the format of entries written to the file (when writing).</dd> 
<dt>lastError</dt> 
<dd>This variable contains the error message which appeared in the last method of the <b>ldif</b> class (this string is modified in nearly all methods). The <b>error</b> method may be used to fetch this message.</dd> 
<dt>version</dt> 
<dd>This is the version of the LDIF file. Only version 1 is supported: the method <b>read</b> can only read from version 1 files, and method <b>write</b> only creates version 1 files.</dd>
</dl> <h3>LDIF OPTIONS</h3>
<p>This class defines two options:</p>
<dl> 
<dt><b>-ignore</b> list-of-attributes</dt> 
<dd>This option is used to ignore certain attribute names on reading. For example, to read OpenLDAP replica files (replog), one must ignore <b>replica</b> and <b>time</b> attributes since they do not conform to the RFC 2849 standard for LDIF files. <p>Default is empty list: no attribute is ignored.</p> </dd> 
<dt><b>-utf8</b> pattern-yes pattern-no</dt> 
<dd>Specify which attribute values are encoded in UTF-8. This information is specific to the LDAP schema in use by the application, since some attributes such as jpegPhoto, for example, are not encoded in UTF-8. This option takes the form of a list with two regular expressions suitable for the <b>regexp</b> command (anchored by ^ and $). The first specifies which attribute names are to be UTF-8 encoded, and the second selects, among those, the attribute names which will not be UTF-8 encoded. It is thus possible to say: convert all attributes, except jpegPhoto. <p>Default is {{.*} {}}, meaning: all attributes are converted, without exception.</p> </dd>
</dl> <h3>LDIF METHODS</h3>
<dl> 
<dt><i>li</i> <b>channel</b> <i>chan</i></dt> 
<dd>This method associates the Tcl channel named <i>chan</i> with the LDIF instance. It resets the type of LDIF object to <i>uninitialized</i>.</dd> 
<dt><i>li</i> <b>error</b> ?<i>newmsg</i>?</dt> 
<dd>This method returns the error message that occurred in the last call to a <b>ldif</b> class method. If the optional argument <i>newmsg</i> is supplied, it becomes the last error message.</dd> 
<dt><i>li</i> <b>read</b> <i>entry</i></dt> 
<dd>This method reads the next entry from the LDIF file and stores it in the <i>entry</i> object of class <b>entry</b>. The entry may be a <i>standard</i> or <i>change</i> entry.</dd> 
<dt><i>li</i> <b>write</b> <i>entry</i></dt> 
<dd>This method writes the entry given in the argument <i>entry</i> to the LDIF file.</dd>
</dl> <h3>LDIF EXAMPLE</h3> <pre>    package require ldapx
    # This examples reads a LDIF file containing entries,
    # compare them to a LDAP directory, and writes on standard
    # output an LDIF file containing changes to apply to the
    # LDAP directory to match exactly the LDIF file.
    ::ldapx::ldif create liin
    liin channel stdin
    ::ldapx::ldif create liout
    liout channel stdout
    ::ldapx::ldap create la
    if {! [la connect &quot;ldap://server.mycomp.com&quot;]} then {
	puts stderr &quot;error: [la error]&quot;
	exit 1
    }
    la configure -scope one
    # Reads LDIF file
    ::ldapx::entry create e1
    ::ldapx::entry create e2
    ::ldapx::entry create c
    while {[liin read e1] != 0} {
	set base [e1 superior]
	set id [e1 rdn]
	if {[la read $base &quot;($id)&quot; e2] == 0} then {
	    e2 reset
	}
	c diff e1 e2
	if {[llength [c change]] != 0} then {
	    liout write c
	}
    }
    la disconnect
    la destroy
    e1 destroy
    e2 destroy
    c destroy
    liout destroy
    liin destroy
</pre>  <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>ldap</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>directory access, internet, ldap, ldap client, ldif, protocol, rfc 2251, rfc 2849</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2006-2018 Pierre David &lt;pdav@users.sourceforge.net&gt;
</pre>
