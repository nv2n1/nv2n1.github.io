---
title: "Wallet::ACL(3)"
name: "wallet-acl"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-acl/"
description: "Wallet::ACL – Implementation of ACLs in the wallet system"
---

<p>Wallet::ACL – Implementation of ACLs in the wallet system</p> <h2>SYNOPSIS</h2>
<pre><code>    my $acl = Wallet::ACL-&gt;create ('group:sysadmin');
    $acl-&gt;rename ('group:unix');
    $acl-&gt;add ('krb5', 'alice@EXAMPLE.COM', $admin, $host);
    $acl-&gt;add ('krb5', 'bob@EXAMPLE.COM', $admin, $host);
    if ($acl-&gt;check ($user)) {
        print "Permission granted\n";
        warn scalar ($acl-&gt;check_errors) if $acl-&gt;check_errors;
    }
    $acl-&gt;remove ('krb5', 'bob@EXAMPLE.COM', $admin, $host);
    my @entries = $acl-&gt;list;
    my $summary = $acl-&gt;show;
    my $history = $acl-&gt;history;
    $acl-&gt;destroy ($admin, $host);</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::ACL implements the ACL system for the wallet: the methods to create, find, rename, and destroy ACLs; the methods to add and remove entries from an ACL; and the methods to list the contents of an ACL and check a principal against it.</p>
<p>An ACL is a list of zero or more ACL entries, each of which consists of a scheme and an identifier. Each scheme is associated with a verifier module that checks Kerberos principals against identifiers for that scheme and returns whether the principal should be permitted access by that identifier. The interpretation of the identifier is entirely left to the scheme. This module maintains the ACLs and dispatches check operations to the appropriate verifier module.</p>
<p>Each ACL is identified by a human-readable name and a persistent unique numeric identifier. The numeric identifier (ID) should be used to refer to the ACL so that it can be renamed as needed without breaking external references.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(ACL, SCHEMA)</dt> 
<dd>Instantiate a new ACL object with the given ACL ID or name. Takes the Wallet::Schema object to use for retrieving metadata from the wallet database. Returns a new ACL object if the ACL was found and throws an exception if it wasn't or on any other error.</dd> 
<dt>create(NAME, SCHEMA, PRINCIPAL, HOSTNAME [, DATETIME])</dt> 
<dd>Similar to <b>new()</b> in that it instantiates a new ACL object, but instead of finding an existing one, creates a new ACL record in the database with the given NAME. NAME must not be all-numeric, since that would conflict with the automatically assigned IDs. Returns the new object on success and throws an exception on failure. PRINCIPAL, HOSTNAME, and DATETIME are stored as history information. PRINCIPAL should be the user who is creating the ACL. If DATETIME isn't given, the current time is used.</dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>add(SCHEME, INSTANCE, PRINCIPAL, HOSTNAME [, DATETIME])</dt> 
<dd>Add the given ACL entry (given by SCHEME and INSTANCE) to this ACL. Returns true on success and false on failure. On failure, the caller should call <b>error()</b> to get the error message. PRINCIPAL, HOSTNAME, and DATETIME are stored as history information. PRINCIPAL should be the user who is adding the ACL entry. If DATETIME isn't given, the current time is used.</dd> 
<dt>check(PRINCIPAL)</dt> 
<dd>Checks whether the given PRINCIPAL should be allowed access given ACL. Returns 1 if access was granted, 0 if access is declined, and undef on error. On error, the caller should call <b>error()</b> to get the error text. Any errors found by the individual ACL verifiers can be retrieved by calling <b>check_errors()</b>. Errors from individual ACL verifiers will not result in an error return from <b>check()</b>; instead, the check will continue with the next entry in the ACL. <p><b>check()</b> returns success as soon as an entry in the ACL grants access to PRINCIPAL. There is no provision for negative ACLs or exceptions.</p> </dd> 
<dt><b>check_errors()</b></dt> 
<dd>Return (as a list in array context and a string with newlines between errors and at the end of the last error in scalar context) the errors, if any, returned by ACL verifiers for the last check operation. If there were no errors from the last <b>check()</b> operation, returns the empty list in array context and undef in scalar context.</dd> 
<dt>destroy(PRINCIPAL, HOSTNAME [, DATETIME])</dt> 
<dd>Destroys this ACL from the database. Note that this will fail if the ACL is still referenced by any object; the ACL must be removed from all objects first. Returns true on success and false on failure. On failure, the caller should call <b>error()</b> to get the error message. PRINCIPAL, HOSTNAME, and DATETIME are stored as history information. PRINCIPAL should be the user who is destroying the ACL. If DATETIME isn't given, the current time is used.</dd> 
<dt><b>error()</b></dt> 
<dd>Returns the error of the last failing operation or undef if no operations have failed. Callers should call this function to get the error message after an undef return from any other instance method.</dd> 
<dt><b>history()</b></dt> 
<dd>Returns the human-readable history of this ACL. Each action that changes the ACL (not including changes to the name of the ACL) will be represented by two lines. The first line will have a timestamp of the change followed by a description of the change, and the second line will give the user who made the change and the host from which the change was made. On failure, returns undef, and the caller should call <b>error()</b> to get the error message.</dd> 
<dt><b>id()</b></dt> 
<dd>Returns the numeric system-generated ID of this ACL.</dd> 
<dt><b>list()</b></dt> 
<dd>Returns all the entries of this ACL. The return value will be a list of references to pairs of scheme and identifier. For example, for an ACL containing two entries, both of scheme &quot;krb5&quot; and with values &quot;alice@EXAMPLE.COM&quot; and &quot;bob@EXAMPLE.COM&quot;, <b>list()</b> would return:  <pre>    ([ 'krb5', 'alice@EXAMPLE.COM' ], [ 'krb5', 'bob@EXAMPLE.COM' ])
    </pre> <p>Returns the empty list on failure. To distinguish between this and the ACL containing no entries, the caller should call <b>error()</b>. <b>error()</b> is guaranteed to return the error message if there was an error and undef if there was no error.</p> </dd> 
<dt><b>name()</b></dt> 
<dd>Returns the human-readable name of this ACL.</dd> 
<dt>remove(SCHEME, INSTANCE, PRINCIPAL, HOSTNAME [, DATETIME])</dt> 
<dd>Remove the given ACL line (given by SCHEME and INSTANCE) from this ACL. Returns true on success and false on failure. On failure, the caller should call <b>error()</b> to get the error message. PRINCIPAL, HOSTNAME, and DATETIME are stored as history information. PRINCIPAL should be the user who is removing the ACL entry. If DATETIME isn't given, the current time is used.</dd> 
<dt>rename(NAME)</dt> 
<dd>Rename this ACL. This changes the name used for human convenience but not the system-generated ACL ID that is used to reference this ACL. The new NAME must not be all-numeric, since that would conflict with system-generated ACL IDs. Returns true on success and false on failure. On failure, the caller should call <b>error()</b> to get the error message. <p>Note that <b>rename()</b> operations are not logged in the ACL history.</p> </dd> 
<dt>replace(ID)</dt> 
<dd>Replace this ACL with another. This goes through each object owned by the ACL and changes its ownership to the new ACL, leaving this ACL owning nothing (and probably then needing to be deleted). Returns true on success and false on failure. On failure, the caller should call <b>error()</b> to get the error message.</dd> 
<dt><b>show()</b></dt> 
<dd>Returns a human-readable description of this ACL, including its membership. This method should only be used for display of the ACL to humans. Use the <b>list()</b>, <b>name()</b>, and <b>id()</b> methods instead to get ACL information for use in other code. On failure, returns undef, and the caller should call <b>error()</b> to get the error message.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>Wallet::ACL::Base</b>(3), <b>wallet-backend</b>(8)</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p>
