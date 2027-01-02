---
title: "VUser::Google::Provisioning::V2_0(3)"
name: "vuser-google-provisioning-v2_0"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vuser-google-provisioning-v2_0/"
description: "VUser::Google::Provisioning::V2_0 – Support for version 2.0 of the Google Provisioning API"
---

<p>VUser::Google::Provisioning::V2_0 – Support for version 2.0 of the Google Provisioning API</p> <h2>SYNOPSIS</h2>
<pre><code> use VUser::Google::ApiProtocol::V2_0;
 use VUser::Google::Provisioning::V2_0;
 
 my $google = VUser::Google::ApiProtocol::V2_0-&gt;new(
     domain   =&gt; 'example.com',
     admin    =&gt; 'admin_user',
     password =&gt; 'secret',
 );
 
 my $api = VUser::Google::Provisioning::V2_0-&gt;new(
     google =&gt; $google,
 );
 
 ## Create user
 my $new_user = $api-&gt;CreateUser(
     userName    =&gt; 'fflintstone',
     givenName   =&gt; 'Fred',
     familyName  =&gt; 'Flintstone',
     password    =&gt; 'I&lt;3Wilma',
 );
 
 ## Retrieve a user
 my $user = $api-&gt;RetrieveUser('fflintstone');
 
 ## Retrieve all userr
 my @users = $api-&gt;RetrieveAllUsers();
 
 ## Update a user
 my $updated = $api-&gt;UpdateUser(
     userName   =&gt; 'fflintstone',
     givenName  =&gt; 'Fredrock',
     familyName =&gt; 'FlintStone',
     suspended  =&gt; 1,
     quota      =&gt; 2048,
 );
 
 ## Change password
 $updated = $api-&gt;ChangePassword('fflintstone', 'new-pass');
 
 $updated = $api-&gt;ChangePassword(
     'fflintstone',
     '51eea05d46317fadd5cad6787a8f562be90b4446',
     'SHA-1',
 );
 
 $updated = $api-&gt;ChangePassword(
     'fflintstone',
     'd27117a019717502efe307d110f5eb3d',
     'MD5',
 );
 
 ## Delete a user
 my $rc = $api-&gt;DeleteUser('fflintstone');</code></pre><h2>DESCRIPTION</h2>
<p>VUser::Google::Provisioning::V2_0 provides support for managing users using version 2.0 of the Google Provisioning API.</p>
<p>In order to use the Google Provisioning API, you must turn on API support from the Google Apps for Your Domain control panel. The user that is used to create the VUser::Google::ApiProtocol object must have administrative privileges on the domain.</p>
<p><b>Note:</b> It's a good idea to log into the web control panel at least once as the API user in order to accept the the terms of service and admin terms. If you don't, you'll get intermittent authentication errors when trying to use the API.</p> <h3>METHODS</h3>
<p>Unless stated otherwise, these methods will <b>die()</b> if there is an API error.</p>
<p><i>CreateUser</i></p>
<p><b>CreateUser()</b> takes a hash of create options and returns a VUser::Google::Provisioning::UserEntry object if the account was created. <b>CreateUser()</b> will <b>die()</b> if there is an error.</p>
<p>The keys of the hash are:</p>
<dl> 
<dt>userName (required)</dt> 
<dd>The user name of the account to create</dd> 
<dt>givenName (required)</dt> 
<dd>The user's given name</dd> 
<dt>familyName (required)</dt> 
<dd>The user's family name</dd> 
<dt>password (required)</dt> 
<dd>The user's password. If hashFunctionName is also set, this is the base16-encoded hash of the password. Otherwise, this is the user's plaintext password. <p>Google required that passwords be, at least, six characters.</p> </dd> 
<dt>hashFunctionName</dt> 
<dd>hashFunctionName must be <i>SHA-1</i> or <i>MD5</i>. If this is set, password is the base16-encoded password hash.</dd> 
<dt>quota</dt> 
<dd>The user's quota in MB. <p>Not all domains will be allowed to set users' quotas. If that's the case, creation will still succeed but the quota will be set to the default for your domain.</p> </dd> 
<dt>changePasswordAtNextLogin</dt> 
<dd>If set to a true value, e.g. 1, the user will be required to change their password the next time they login in. This is the default. You may turn this off by setting changePasswordAtNextLogin to 0.</dd> 
<dt>admin</dt> 
<dd>If set to a true value, e.g. 1, the user will be granted administrative privileges. A false value, e.g. 0, admin rights will be revoked. By default, users will not be granted admin rights.</dd>
</dl>
<p><i>RetrieveUser</i></p>

<pre> my $user = $api-&gt;RetrieveUser('fflintstone');
</pre>
<p>Retrieves a specified user by the user name. RetieveUser will return a VUser::Google::Provisioning::UserEntry if the user exists and undef if it doesn't.</p>
<p><i>RetrieveUsers</i></p>

<pre> my @users = ();
 
 my %results = $api-&gt;RetrieveUsers();
 @users = @{ $results{entries} };
 
 while ($results{next}) {
     %results = $api-&gt;RetrieveUsers($results{next});
     push @users, @{ $results{entries} };
 }
</pre>
<p>Fetches one page of users starting at a given user name. Currently, a page is defined as 100 users. This is useful if you plan on paginating the results yourself or if you have a very large number of users.</p>
<p>The returned result is a hash with the following keys:</p>
<dl> 
<dt>entries</dt> 
<dd>A list reference containing the user accounts. Each entry is a VUser::Google::Provisioning::UserEntry object.</dd> 
<dt>next</dt> 
<dd>The user name for the start of the next page. This will be undefined (&quot;undef&quot;) if there are no more pages.</dd>
</dl>
<p>See <b>RetrieveAllUsers()</b> if you want to fetch all of the accounts at once.</p>
<p><i>RetrievePageOfUsers</i></p>
<p>This is a synonym for <b>RetrieveUsers()</b></p>
<p><i>RetrieveAllUsers</i></p>

<pre> my @users = $api-&gt;RetrieveAllUsers();
</pre>
<p>Get a list of all the users for the domain. The entries in the list are VUser::Google::Provisioning::UserEntry objects.</p>
<p><i>UpdateUser</i></p>

<pre> my $updated = $api-&gt;UpdateUser(
     userName  =&gt; 'fflintstone',
     givenName =&gt; 'Fred',
     # ... other options
 );
</pre>
<p>Updates an account. UpdateUser takes the same options as <b>CreateUser()</b> but only userName is required.</p>
<p><b>UpdateUser()</b> cannot be used to rename an account. See <b>RenameUser()</b>.</p>
<p><i>RenameUser</i></p>

<pre> my $user_user = $api-&gt;RenameUser($oldname, $newname);
</pre>
<p>Rename an account. The first parameter is the old user name; the second is the new user name. <b>RenameUser()</b> will die if the old name does not exist.</p>
<p><i>DeleteUser</i></p>

<pre> my $rc = $api-&gt;DeleteUser('fflintstone');
</pre>
<p>Deletes a given user. Returns true if the delete succeded and dies if there was an error.</p>
<p><i>ChangePassword</i></p>

<pre> $updated = $api-&gt;ChangePassword('fflintstone', 'new-pass');
 
 $updated = $api-&gt;ChangePassword(
     'fflintstone',
     '51eea05d46317fadd5cad6787a8f562be90b4446',
     'SHA-1',
 );
 
 $updated = $api-&gt;ChangePassword(
     'fflintstone',
     'd27117a019717502efe307d110f5eb3d',
     'MD5',
 );
</pre>
<p>Change a users password.</p>
<p>ChangePassword takes the user name, password and, optionally, a hash function name. If the hash function name is set, the password, is the base16-encoded password, otherwise it is the clear text password.</p>
<p>Accepted values for the has function name are <i>MD5</i> and <i>SHA-1</i>.</p>
<p>There is no difference between using this and using UpdateUser to change the user's password.</p> <h2>SEE ALSO</h2>
<ul> <li>VUser::Google::Provisioning</li> <li>VUser::Google::ApiProtocol::V2_0</li> <li>VUser::Google::EmailSettings::V2_0</li> <li>http://code.google.com/apis/apps/gdata_provisioning_api_v2.0_developers_protocol.html <p>item *</p> <p>http://code.google.com/apis/apps/gdata_provisioning_api_v2.0_reference.html</p> </li>
</ul> <h2>BUGS</h2>
<p>Bugs may be reported at http://code.google.com/p/vuser/issues/list.</p> <h2>AUTHOR</h2>
<p>Randy Smith &lt;perlstalker@vuser.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009 Randall Smith</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p>
