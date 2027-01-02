---
title: "wallet-report(8)"
name: "wallet-report"
section: "8"
letter: "w"
url: "/docs/linux/man/8-wallet-report/"
description: "wallet-report – Wallet server reporting interface"
---

<p>wallet-report – Wallet server reporting interface</p> <h2>SYNOPSIS</h2>
<pre><code>wallet-report type [args ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>wallet-report</b> provides a command-line interface for running reports on the wallet database. It is intended to be run on the wallet server as a user with access to the wallet database and configuration, but can also be made available via remctl to users who should have reporting privileges.</p>
<p>This program is a fairly thin wrapper around Wallet::Report that translates command strings into method calls and returns the results.</p> <h2>OPTIONS</h2>
<p><b>wallet-report</b> takes no traditional options.</p> <h2>COMMANDS</h2>
<dl> 
<dt>acls</dt> 
 
<dt>acls duplicate</dt> 
 
<dt>acls empty</dt> 
 
<dt>acls entry &lt;scheme&gt; &lt;identifier&gt;</dt> 
 
<dt>acls unused</dt> 
<dd>Returns a list of ACLs in the database. Except for the &quot;duplicate&quot; report, ACLs will be listed in the form:  <pre>    &lt;name&gt; (ACL ID: &lt;id&gt;)
    </pre> <p>where &lt;name&gt; is the human-readable name and &lt;id&gt; is the numeric ID. The numeric ID is what's used internally by the wallet system. There will be one line per ACL.</p> <p>For the &quot;duplicate&quot; report, the output will instead be one duplicate set per line. This will be a set of ACLs that all have the same entries. Only the names will be given, separated by spaces.</p> <p>If no search type is given, all the ACLs in the database will be returned. If a search type (and possible search arguments) are given, then the ACLs will be limited to those that match the search.</p> <p>The currently supported ACL search types are:</p> </dd>
</dl> <dl> 
<dt>acls duplicate</dt> 
<dd>Returns all sets of ACLs that are duplicates, meaning that they contain exactly the same entries. Each line will be the names of the ACLs in a set of duplicates, separated by spaces.</dd> 
<dt>acls empty</dt> 
<dd>Returns all ACLs which have no entries, generally so that abandoned ACLs can be destroyed.</dd> 
<dt>acls entry &lt;scheme&gt; &lt;identifier&gt;</dt> 
<dd>Returns all ACLs containing an entry with given scheme and identifier. The scheme must be an exact match, but the &lt;identifier&gt; string will match any identifier containing that string.</dd> 
<dt>acls nested &lt;acl&gt;</dt> 
<dd>Returns all ACLs that contain this ACL as a nested entry.</dd> 
<dt>acls unused</dt> 
<dd>Returns all ACLs that are not referenced by any of the objects in the wallet database, either as an owner or on one of the more specific ACLs.</dd>
</dl> 
<dl> 
<dt>audit acls name</dt> 
 
<dt>audit objects name</dt> 
<dd>Returns all ACLs or objects that violate the current site naming policy. Objects will be listed in the form:  <pre>    &lt;type&gt; &lt;name&gt;
    </pre> <p>and ACLs in the form:</p>  <pre>    &lt;name&gt; (ACL ID: &lt;id&gt;)
    </pre> <p>where &lt;name&gt; is the human-readable name and &lt;id&gt; is the numeric ID. The numeric ID is what's used internally by the wallet system. There will be one line per object or ACL.</p> </dd> 
<dt>help</dt> 
<dd>Displays a summary of all available commands.</dd> 
<dt>objects</dt> 
 
<dt>objects acl &lt;acl&gt;</dt> 
 
<dt>objects flag &lt;flag&gt;</dt> 
 
<dt>objects owner &lt;owner&gt;</dt> 
 
<dt>objects type &lt;type&gt;</dt> 
 
<dt>objects unused</dt> 
 
<dt>objects unstored</dt> 
<dd>Returns a list of objects in the database. Objects will be listed in the form:  <pre>    &lt;type&gt; &lt;name&gt;
    </pre> <p>There will be one line per object.</p> <p>If no search type is given, all objects in the database will be returned. If a search type (and possible search arguments) are given, the objects will be limited to those that match the search.</p> <p>The currently supported object search types are:</p> </dd>
</dl> <dl> 
<dt>objects acl &lt;acl&gt;</dt> 
<dd>Returns all objects for which the given ACL name or ID has any permissions. This includes those objects owned by the ACL as well as those where that ACL has any other, more limited permissions.</dd> 
<dt>objects flag &lt;flag&gt;</dt> 
<dd>Returns all objects which have the given flag set.</dd> 
<dt>objects host &lt;hostname&gt;</dt> 
<dd>Returns all objects that belong to the given host. This requires adding local configuration to identify objects that belong to a given host. See &quot;OBJECT HOST-BASED NAMES&quot; in Wallet::Config for more information.</dd> 
<dt>objects owner &lt;acl&gt;</dt> 
<dd>Returns all objects owned by the given ACL name or ID.</dd> 
<dt>objects type &lt;type&gt;</dt> 
<dd>Returns all objects of the given type.</dd> 
<dt>objects unused</dt> 
<dd>Returns all objects that have never been downloaded (have never been the target of a get command).</dd>
</dl> 
<dl> 
<dt>owners &lt;type-pattern&gt; &lt;name-pattern&gt;</dt> 
<dd>Returns a list of all ACL entries in owner ACLs for all objects matching both &lt;type-pattern&gt; and &lt;name-pattern&gt;. These can be the type or name of objects or they can be patterns using &quot;%&quot; as the wildcard character following the normal rules of SQL patterns. <p>The output will be one line per ACL line in the form:</p>  <pre>    &lt;scheme&gt; &lt;identifier&gt;
    </pre> <p>with duplicates suppressed.</p> </dd> 
<dt>schemes</dt> 
<dd>Returns a list of all registered ACL schemes.</dd> 
<dt>types</dt> 
<dd>Returns a list of all registered object types.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2016 Russ Allbery &lt;eagle@eyrie.org&gt;</p>
<p>Copyright 2008-2010, 2013, 2015 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
<p>SPDX-License-Identifier: MIT</p> <h2>SEE ALSO</h2>
<p><b>Wallet::Config</b>(3), <b>Wallet::Report</b>(3), <b>wallet-backend</b>(8)</p>
<p>This program is part of the wallet system. The current version is available from &lt;https://www.eyrie.org/~eagle/software/wallet/&gt;.</p>
