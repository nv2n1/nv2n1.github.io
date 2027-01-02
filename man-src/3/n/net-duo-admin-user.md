---
title: "Net::Duo::Admin::User(3)"
name: "net-duo-admin-user"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-duo-admin-user/"
description: "Net::Duo::Admin::User – Representation of a Duo user"
---

<p>Net::Duo::Admin::User – Representation of a Duo user</p> <h2>SYNOPSIS</h2>
<pre><code>    my $decoded_json = get_json();
    my $user = Net::Duo::Admin::User-&gt;new($decoded_json);
    say $user-&gt;realname;</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.14 or later and the modules HTTP::Request and HTTP::Response (part of HTTP::Message), JSON, LWP (also known as libwww-perl), Perl6::Slurp, Sub::Install, and URI::Escape (part of URI), all of which are available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>A Net::Duo::Admin::User object is a Perl representation of a Duo user as returned by the Duo Admin API, usually via the <b>users()</b> method. It contains various information about the user, including their groups, phones, and tokens.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>create(DUO, DATA)</dt> 
<dd>Creates a new user in Duo and returns the resulting user as a new Net::Duo::Admin::User object. DUO is the Net::Duo object that should be used to perform the creation. DATA is a reference to a hash with the following keys:</dd>
</dl> <dl> 
<dt>email</dt> 
<dd>The email address of this user. Optional.</dd> 
<dt>notes</dt> 
<dd>Notes about this user. Optional.</dd> 
<dt>realname</dt> 
<dd>The real name of this user. Optional.</dd> 
<dt>status</dt> 
<dd>The status of this user. See the &quot;<b>status()</b>&quot; method below for the possible values. Optional, and will be set to &quot;active&quot; if no value is given.</dd> 
<dt>username</dt> 
<dd>The name of the user to create. This should be unique within this Duo account and can be used to retrieve the user object again using the <b>user()</b> method of Net::Duo::Admin. Required.</dd>
</dl> 
<dl> 
<dt>new(DUO, DATA)</dt> 
<dd>Creates a new Net::Duo::Admin::User object from a full data set. DUO is the Net::Duo object that should be used for any further actions on this object. DATA should be the data structure returned by the Duo REST API for a single user, after JSON decoding.</dd>
</dl> <h2>INSTANCE ACTION METHODS</h2>
<dl> 
<dt>add_phone(PHONE)</dt> 
<dd>Associate the Net::Duo::Admin::Phone object PHONE with this user. Other phones associated with this user will be left unchanged.</dd> 
<dt>add_token(TOKEN)</dt> 
<dd>Associate the Net::Duo::Admin::Token object TOKEN with this user. Other tokens associated with this user will be left unchanged.</dd> 
<dt>bypass_codes(DATA)</dt> 
<dd>Requests bypass codes for the user, returning them as a reference to an array. DATA is a reference to a hash of parameters chosen from the following keys, all of which are optional:</dd>
</dl> <dl> 
<dt>count</dt> 
<dd>The number of bypass codes to request. At most 10 codes (the default if &quot;codes&quot; is not given) can be created at a time. If this parameter is given, &quot;codes&quot; may not be given.</dd> 
<dt>codes</dt> 
<dd>A reference to an array of codes to set as bypass codes for this user. If this parameter is given, &quot;count&quot; may not be given.</dd> 
<dt>reuse_count</dt> 
<dd>The number of times each code in the list may be reused. Defaults to 1. If set to 0, the codes may be reused indefinitely.</dd> 
<dt>valid_secs</dt> 
<dd>The number of seconds for which these codes will be valid. If set to 0 (the default), the codes will never expire.</dd>
</dl> 
<dl> 
<dt><b>commit()</b></dt> 
<dd>Commit all changes made via the set_*() methods to Duo. Until this method is called, any changes made via set_*() are only internal to the object and not reflected in Duo. <p>After <b>commit()</b>, the internal representation of the object will be refreshed to match the new data returned by the Duo API for that object. Therefore, other fields of the object may change after <b>commit()</b> if some other user has changed other, unrelated fields in the object.</p> <p>It's best to think of this method as a synchronize operation: changed data is written back, overwriting what's in Duo, and unchanged data may be overwritten by whatever is currently in Duo, if it is different.</p> </dd> 
<dt><b>delete()</b></dt> 
<dd>Delete this user from Duo. After successful completion of this call, the Net::Duo::Admin::User object should be considered read-only, since no further changes to the object can be meaningfully sent to Duo.</dd> 
<dt><b>json()</b></dt> 
<dd>Convert the data stored in the object to JSON and return the results. The resulting JSON should match the JSON that one would get back from the Duo web service when retrieving the same object (plus any changes made locally to the object via set_*() methods). This is primarily intended for debugging dumps or for passing Duo objects to other systems via further JSON APIs.</dd> 
<dt>remove_phone(PHONE)</dt> 
<dd>Disassociate the Net::Duo::Admin::Phone object PHONE from this user. Other phones associated with this user will be left unchanged.</dd> 
<dt>remove_token(TOKEN)</dt> 
<dd>Disassociate the Net::Duo::Admin::Token object TOKEN from this user. Other tokens associated with this user will be left unchanged.</dd>
</dl> <h2>INSTANCE DATA METHODS</h2>
<p>Some fields have set_*() methods. Those methods replace the value of the field in its entirety with the new value passed in. This change is only made locally in the object until <b>commit()</b> is called.</p>
<dl> 
<dt><b>email()</b></dt> 
 
<dt>set_email(EMAIL)</dt> 
<dd>The user's email address.</dd> 
<dt><b>groups()</b></dt> 
<dd>List of groups to which this user belongs, as Net::Duo::Admin::Group objects.</dd> 
<dt><b>last_login()</b></dt> 
<dd>The last time this user logged in, as a UNIX timestamp, or undef if the user has not logged in.</dd> 
<dt><b>notes()</b></dt> 
 
<dt>set_notes(NOTES)</dt> 
<dd>Notes about this user.</dd> 
<dt><b>phones()</b></dt> 
<dd>List of phones this user can use, as Net::Duo::Admin::Phone objects.</dd> 
<dt><b>realname()</b></dt> 
 
<dt>set_realname(NAME)</dt> 
<dd>The user's real name.</dd> 
<dt><b>status()</b></dt> 
 
<dt>set_status(STATUS)</dt> 
<dd>One of the following values:</dd>
</dl> <dl> 
<dt>&quot;active&quot;</dt> 
<dd>The user must complete secondary authentication.</dd> 
<dt>&quot;bypass&quot;</dt> 
<dd>The user will bypass secondary authentication after completing primary authentication.</dd> 
<dt>&quot;disabled&quot;</dt> 
<dd>The user will not be able to log in.</dd> 
<dt>&quot;locked out&quot;</dt> 
<dd>The user has been automatically locked out due to excessive authentication attempts.</dd>
</dl> 
<dl> 
<dt><b>tokens()</b></dt> 
<dd>List of tokens this user can use, as Net::Duo::Admin::Token objects.</dd> 
<dt><b>user_id()</b></dt> 
<dd>The unique ID of this user as generated by Duo on user creation.</dd> 
<dt><b>username()</b></dt> 
 
<dt>set_username(USERNAME)</dt> 
<dd>The username of this user.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>Net::Duo::Admin</p>
<p>Duo Admin API for users &lt;https://www.duo.com/docs/adminapi#users&gt;</p>
<p>This module is part of the Net::Duo distribution. The current version of Net::Duo is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/net-duo/&gt;.</p>
