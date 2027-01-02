---
title: "Wallet::Object::Base(3)"
name: "wallet-object-base"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-object-base/"
description: "Wallet::Object::Base – Generic parent class for wallet objects"
---

<p>Wallet::Object::Base – Generic parent class for wallet objects</p> <h2>SYNOPSIS</h2>
<pre><code>    package Wallet::Object::Simple;
    @ISA = qw(Wallet::Object::Base);
    sub get {
        my ($self, $user, $host, $time) = @_;
        $self-&gt;log_action ('get', $user, $host, $time) or return;
        return "Some secure data";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::Object::Base is the generic parent class for wallet objects (data types that can be stored in the wallet system). It provides default functions and behavior, including handling generic object settings. All handlers for objects stored in the wallet should inherit from it. It is not used directly.</p> <h2>PUBLIC CLASS METHODS</h2>
<p>The following methods are called by the rest of the wallet system and should be implemented by all objects stored in the wallet. They should be called with the desired wallet object class as the first argument (generally using the Wallet::Object::Type-&gt;new syntax).</p>
<dl> 
<dt>new(TYPE, NAME, DBH)</dt> 
<dd>Creates a new object with the given object type and name, based on data already in the database. This method will only succeed if an object of the given TYPE and NAME is already present in the wallet database. If no such object exits, throws an exception. Otherwise, returns an object blessed into the class used for the <b>new()</b> call (so subclasses can leave this method alone and not override it). <p>Takes a Wallet::Schema object, which is stored in the object and used for any further operations.</p> </dd> 
<dt>create(TYPE, NAME, DBH, PRINCIPAL, HOSTNAME [, DATETIME])</dt> 
<dd>Similar to <b>new()</b> but instead creates a new entry in the database. This method will throw an exception if an entry for that type and name already exists in the database or if creating the database record fails. Otherwise, a new database entry will be created with that type and name, no owner, no ACLs, no expiration, no flags, and with created by, from, and on set to the PRINCIPAL, HOSTNAME, and DATETIME parameters. If DATETIME isn't given, the current time is used. The database handle is treated as with <b>new()</b>.</dd>
</dl> <h2>PUBLIC INSTANCE METHODS</h2>
<p>The following methods may be called on instantiated wallet objects. Normally, the only methods that a subclass will need to override are <b>get()</b>, <b>store()</b>, <b>show()</b>, and <b>destroy()</b>.</p>
<p>If the locked flag is set on an object, no actions may be performed on that object except for the flag methods and <b>show()</b>. All other actions will be rejected with an error saying the object is locked.</p>
<dl> 
<dt>acl(TYPE [, ACL, PRINCIPAL, HOSTNAME [, DATETIME]])</dt> 
<dd>Sets or retrieves a given object ACL as a numeric ACL ID. TYPE must be one of &quot;get&quot;, &quot;store&quot;, &quot;show&quot;, &quot;destroy&quot;, or &quot;flags&quot;, corresponding to the ACLs kept on an object. If no other arguments are given, returns the current ACL setting as an ACL ID or undef if that ACL isn't set. If other arguments are given, change that ACL to ACL and return true on success and false on failure. Pass in the empty string for ACL to clear the ACL. The other arguments are used for logging and history and should indicate the user and host from which the change is made and the time of the change.</dd> 
<dt>attr(ATTRIBUTE [, VALUES, PRINCIPAL, HOSTNAME [, DATETIME]])</dt> 
<dd>Sets or retrieves a given object attribute. Attributes are used to store backend-specific information for a particular object type and ATTRIBUTE must be an attribute type known to the underlying object implementation. The default implementation of this method rejects all attributes as unknown. <p>If no other arguments besides ATTRIBUTE are given, returns the values of that attribute, if any, as a list. On error, returns the empty list. To distinguish between an error and an empty return, call <b>error()</b> afterward. It is guaranteed to return undef unless there was an error.</p> <p>If other arguments are given, sets the given ATTRIBUTE values to VALUES, which must be a reference to an array (even if only one value is being set). Pass a reference to an empty array to clear the attribute values. The other arguments are used for logging and history and should indicate the user and host from which the change is made and the time of the change. Returns true on success and false on failure.</p> </dd> 
<dt><b>attr_show()</b></dt> 
<dd>Returns a formatted text description of the type-specific attributes of the object, or undef on error. The default implementation of this method always returns the empty string. If there are any type-specific attributes set, this method should return that metadata, formatted as key: value pairs with the keys right-aligned in the first 15 characters, followed by a space, a colon, and the value.</dd> 
<dt>comment([COMMENT, PRINCIPAL, HOSTNAME [, DATETIME]])</dt> 
<dd>Sets or retrieves the comment associated with an object. If no arguments are given, returns the current comment or undef if no comment is set. If arguments are given, change the comment to COMMENT and return true on success and false on failure. Pass in the empty string for COMMENT to clear the comment. <p>The other arguments are used for logging and history and should indicate the user and host from which the change is made and the time of the change.</p> </dd> 
<dt>destroy(PRINCIPAL, HOSTNAME [, DATETIME])</dt> 
<dd>Destroys the object by removing all record of it from the database. The Wallet::Object::Base implementation handles the generic database work, but any subclass should override this method to do any deletion of files or entries in external databases and any other database entries and then call the parent method to handle the generic database cleanup. Returns true on success and false on failure. The arguments are used for logging and history and should indicate the user and host from which the change is made and the time of the change.</dd> 
<dt>error([ERROR ...])</dt> 
<dd>Returns the error of the last failing operation or undef if no operations have failed. Callers should call this function to get the error message after an undef return from any other instance method. <p>For the convenience of child classes, this method can also be called with one or more error strings. If so, those strings are concatenated together, trailing newlines are removed, any text of the form &quot; at \S+ line \d+\.?&quot; at the end of the message is stripped off, and the result is stored as the error. Only child classes should call this method with an error string.</p> </dd> 
<dt>expires([EXPIRES, PRINCIPAL, HOSTNAME [, DATETIME]])</dt> 
<dd>Sets or retrieves the expiration date of an object. If no arguments are given, returns the current expiration or undef if no expiration is set. If arguments are given, change the expiration to EXPIRES and return true on success and false on failure. EXPIRES must be in the format &quot;YYYY-MM-DD HH:MM:SS&quot;, although the time portion may be omitted. Pass in the empty string for EXPIRES to clear the expiration date. <p>The other arguments are used for logging and history and should indicate the user and host from which the change is made and the time of the change.</p> </dd> 
<dt>flag_check(FLAG)</dt> 
<dd>Check whether the given flag is set on an object. Returns true if set, 0 if not set, and undef on error.</dd> 
<dt>flag_clear(FLAG, PRINCIPAL, HOSTNAME [, DATETIME])</dt> 
<dd>Clears FLAG on an object. Returns true on success and false on failure. The other arguments are used for logging and history and should indicate the user and host from which the change is made and the time of the change.</dd> 
<dt><b>flag_list()</b></dt> 
<dd>List the flags set on an object. If no flags are set, returns the empty list. On failure, returns an empty list. To distinguish between the empty response and an error, the caller should call <b>error()</b> after an empty return. It is guaranteed to return undef if there was no error.</dd> 
<dt>flag_set(FLAG, PRINCIPAL, HOSTNAME [, DATETIME])</dt> 
<dd>Sets FLAG on an object. Returns true on success and false on failure. The other arguments are used for logging and history and should indicate the user and host from which the change is made and the time of the change.</dd> 
<dt>get(PRINCIPAL, HOSTNAME [, DATETIME])</dt> 
<dd>An object implementation must override this method with one that returns either the data of the object or undef on some error, using the provided arguments to update history information. The Wallet::Object::Base implementation just throws an exception.</dd> 
<dt><b>history()</b></dt> 
<dd>Returns the formatted history for the object. There will be two lines for each action on the object. The first line has the timestamp of the action and the action, and the second line gives the user who performed the action and the host from which they performed it (based on the trace information passed into the other object methods).</dd> 
<dt><b>name()</b></dt> 
<dd>Returns the object's name.</dd> 
<dt>owner([OWNER, PRINCIPAL, HOSTNAME [, DATETIME]])</dt> 
<dd>Sets or retrieves the owner of an object as a numeric ACL ID. If no arguments are given, returns the current owner ACL ID or undef if none is set. If arguments are given, change the owner to OWNER and return true on success and false on failure. Pass in the empty string for OWNER to clear the owner. The other arguments are used for logging and history and should indicate the user and host from which the change is made and the time of the change.</dd> 
<dt><b>show()</b></dt> 
<dd>Returns a formatted text description of the object suitable for human display, or undef on error. All of the base metadata about the object, formatted as key: value pairs with the keys aligned in the first 15 characters followed by a space, a colon, and the value. The <b>attr_show()</b> method of the object is also called and any formatted output it returns will be included. If any ACLs or an owner are set, after this data there is a blank line and then the information for each unique ACL, separated by blank lines.</dd> 
<dt>store(DATA, PRINCIPAL, HOSTNAME [, DATETIME])</dt> 
<dd>Store user-supplied data into the given object. This may not be supported by all backends (for instance, backends that automatically generate the data will not support this). The default implementation rejects all <b>store()</b> calls with an error message saying that the object is immutable.</dd> 
<dt><b>type()</b></dt> 
<dd>Returns the object's type.</dd>
</dl> <h2>UTILITY METHODS</h2>
<p>The following instance methods should not be called externally but are provided for subclasses to call to implement some generic actions.</p>
<dl> 
<dt>log_action (ACTION, PRINCIPAL, HOSTNAME, DATETIME)</dt> 
<dd>Updates the history tables and trace information appropriately for ACTION, which should be either &quot;get&quot; or &quot;store&quot;. No other changes are made to the database, just updates of the history table and trace fields with the provided data about who performed the action and when. <p>This function commits its transaction when complete and therefore should not be called inside another transaction. Normally it's called as a separate transaction after the data is successfully stored or retrieved.</p> </dd> 
<dt>log_set (FIELD, OLD, NEW, PRINCIPAL, HOSTNAME, DATETIME)</dt> 
<dd>Updates the history tables for the change in a setting value for an object. FIELD should be one of &quot;owner&quot;, &quot;acl_get&quot;, &quot;acl_store&quot;, &quot;acl_show&quot;, &quot;acl_destroy&quot;, &quot;acl_flags&quot;, &quot;expires&quot;, &quot;flags&quot;, or a value starting with &quot;type_data&quot; followed by a space and a type-specific field name. The last form is the most common form used by a subclass. OLD is the previous value of the field or undef if the field was unset, and NEW is the new value of the field or undef if the field should be unset. <p>This function does not commit and does not catch database exceptions. It should normally be called as part of a larger transaction that implements the change in the setting.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>wallet-backend</b>(8)</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p>
