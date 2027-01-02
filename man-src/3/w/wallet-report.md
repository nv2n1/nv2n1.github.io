---
title: "Wallet::Report(3)"
name: "wallet-report"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-report/"
description: "Wallet::Report – Wallet system reporting interface"
---

<p>Wallet::Report – Wallet system reporting interface</p> <h2>SYNOPSIS</h2>
<pre><code>    use Wallet::Report;
    my $report = Wallet::Report-&gt;new;
    my @objects = $report-&gt;objects ('type', 'keytab');
    for my $object (@objects) {
        print "@$object\n";
    }
    @objects = $report-&gt;audit ('objects', 'name');</code></pre><h2>DESCRIPTION</h2>
<p>Wallet::Report provides a mechanism to generate lists and reports on the contents of the wallet database. The format of the results returned depend on the type of search, but will generally be returned as a list of tuples identifying objects, ACLs, or ACL entries.</p>
<p>To use this object, several configuration variables must be set (at least the database configuration). For information on those variables and how to set them, see Wallet::Config. For more information on the normal user interface to the wallet server, see Wallet::Server.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Creates a new wallet report object and connects to the database. On any error, this method throws an exception.</dd>
</dl> <h2>INSTANCE METHODS</h2>
<p>For all methods that can fail, the caller should call <b>error()</b> after a failure to get the error message. For all methods that return lists, if they return an empty list, the caller should call <b>error()</b> to distinguish between an empty report and an error.</p>
<dl> 
<dt>acls([ TYPE [, SEARCH ... ]])</dt> 
<dd>Returns a list of all ACLs matching a search type and string in the database, or all ACLs if no search information is given. There are currently four search types. &quot;duplicate&quot; returns sets of duplicate ACLs (ones with exactly the same entries). &quot;empty&quot; takes no arguments and will return only those ACLs that have no entries within them. &quot;entry&quot; takes two arguments, an entry scheme and a (possibly partial) entry identifier, and will return any ACLs containing an entry with that scheme and with an identifier containing that value. &quot;unused&quot; returns all ACLs that are not referenced by any object. <p>The return value for everything except &quot;duplicate&quot; is a list of references to pairs of ACL ID and name. For example, if there are two ACLs in the database, one with name &quot;ADMIN&quot; and ID 1 and one with name &quot;group/admins&quot; and ID 3, <b>acls()</b> with no arguments would return:</p>  <pre>    ([ 1, 'ADMIN' ], [ 3, 'group/admins' ])
    </pre> <p>The return value for the &quot;duplicate&quot; search is sets of ACL names that are duplicates (have the same entries). For example, if &quot;d1&quot;, &quot;d2&quot;, and &quot;d3&quot; are all duplicates, and &quot;o1&quot; and &quot;o2&quot; are also duplicates, the result would be:</p>  <pre>    ([ 'd1', 'd2', 'd3' ], [ 'o1', 'o2' ])
    </pre> <p>Returns the empty list on failure. An error can be distinguished from empty search results by calling <b>error()</b>. <b>error()</b> is guaranteed to return the error message if there was an error and undef if there was no error.</p> </dd> 
<dt>audit(TYPE, AUDIT)</dt> 
<dd>Audits the wallet database for violations of local policy. TYPE is the general class of thing to audit, and AUDIT is the specific audit to perform. TYPE may be either &quot;objects&quot; or &quot;acls&quot;. Currently, the only implemented audit is &quot;name&quot;. This returns a list of all objects, as references to pairs of type and name, or ACLs, as references to pairs of ID and name, that are not accepted by the <b>verify_name()</b> or <b>verify_acl_name()</b> function defined in the wallet configuration. See Wallet::Config for more information. <p>Returns the empty list on failure. An error can be distinguished from empty search results by calling <b>error()</b>. <b>error()</b> is guaranteed to return the error message if there was an error and undef if there was no error.</p> </dd> 
<dt><b>error()</b></dt> 
<dd>Returns the error of the last failing operation or undef if no operations have failed. Callers should call this function to get the error message after an undef return from any other instance method.</dd> 
<dt>objects([ TYPE [, SEARCH ... ]])</dt> 
<dd>Returns a list of all objects matching a search type and string in the database, or all objects in the database if no search information is given. <p>There are several types of searches. &quot;type&quot;, with a given type, will return only those entries where the type matches the given type. &quot;owner&quot;, with a given owner, will only return those objects owned by the given ACL name or ID. &quot;flag&quot;, with a given flag name, will only return those items with a flag set to the given value. &quot;acl&quot; operates like &quot;owner&quot;, but will return only those objects that have the given ACL name or ID on any of the possible ACL settings, not just owner. &quot;unused&quot; will return all entries for which a get command has never been issued. &quot;unstored&quot; will return all entries for which a store command has never been issued (limited to file type since storing isn't needed for other types).</p> <p>The return value is a list of references to pairs of type and name. For example, if two objects existed in the database, both of type &quot;keytab&quot; and with values &quot;host/example.com&quot; and &quot;foo&quot;, <b>objects()</b> with no arguments would return:</p>  <pre>    ([ 'keytab', 'host/example.com' ], [ 'keytab', 'foo' ])
    </pre> <p>Returns the empty list on failure. To distinguish between this and an empty search result, the caller should call <b>error()</b>. <b>error()</b> is guaranteed to return the error message if there was an error and undef if there was no error.</p> </dd> 
<dt>objects_history(TYPE)</dt> 
<dd>Returns a dump of the entire object history table. The return value is a list of references to each field in that table, in the following order:  <pre>    oh_on, oh_by, oh_type, oh_name, oh_action, oh_from
    </pre> </dd> 
<dt>objects_hostname(TYPE, HOSTNAME)</dt> 
<dd>Returns a list of all host-based objects for a given hostname. The output is identical to the general objects command, but we need to separate this out because the way it searches is very different. <p>Returns the empty list on failure. To distinguish between this and an empty search result, the caller should call <b>error()</b>. <b>error()</b> is guaranteed to return the error message if there was an error and undef if there was no error.</p> </dd> 
<dt>owners(TYPE, NAME)</dt> 
<dd>Returns a list of all ACL lines contained in owner ACLs for objects matching TYPE and NAME, which are interpreted as SQL patterns using &quot;%&quot; as a wildcard. The return value is a list of references to pairs of schema and identifier, with duplicates removed. <p>Returns the empty list on failure. To distinguish between this and no matches, the caller should call <b>error()</b>. <b>error()</b> is guaranteed to return the error message if there was an error and undef if there was no error.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>Wallet::Config</b>(3), <b>Wallet::Server</b>(3)</p>
<p>This module is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt; and Jon Robertson &lt;jonrober@stanford.edu&gt;.</p>
