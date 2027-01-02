---
title: "VUser::Google::ProvisioningAPI::V2_0(3)"
name: "vuser-google-provisioningapi-v2_0"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vuser-google-provisioningapi-v2_0/"
description: "VUser::Google::ProvisioningAPI::V2_0 – Perl module that implements version 2.0 of the Google Apps for Your Domain Provisioning API"
---

<p>VUser::Google::ProvisioningAPI::V2_0 – Perl module that implements version 2.0 of the Google Apps for Your Domain Provisioning API</p> <h2>SYNOPSIS</h2>
<pre><code> use VUser::Google::ProvisioningAPI;
 my $google = new VUser::Google::ProvisioningAPI($domain, $admin, $passwd, '2.0');
 
 $google-&gt;CreateUser($userName, $givenName, $familyName, $password, $quotaMB);
 my $user = $google-&gt;RetrieveUser($userName);</code></pre><h2>REQUIREMENTS</h2>
<p>VUser::Google::ProvisioningAPI requires the following modules to be installed:</p>
<ul> <li>&quot;LWP::UserAgent&quot;</li> <li>&quot;HTTP::Request&quot;</li> <li>&quot;Encode&quot;</li> <li>&quot;XML::Simple&quot;</li>
</ul> <h2>DESCRIPTION</h2>
<p>VUser::Google::ProvisioningAPI provides a simple interface to the Google Apps for Your Domain Provisioning API. It uses the &quot;LWP::UserAgent&quot; module for the HTTP transport, and the &quot;HTTP::Request&quot; module for the HTTP request and response.</p> <h3>Examples</h3>
<p>Adding a user:</p>

<pre> use VUser::Google::ProvisioningAPI;
 my $google = VUser::Google::ProvisioningAPI-&gt;new('yourdomain.com',
                                          'admin',
                                          'your password',
                                          '2.0');
 my $entry = $google-&gt;CreateUser('joeb', 'Joe', 'Blow', 'joespassword');
 if (defined $entry) {
   print $entry-&gt;User, &quot; created\n&quot;;
 } else {
   die &quot;Add failed: &quot;.$google-&gt;{result}{reason};
 }
</pre>
<p>Updating a user:</p>

<pre> my $new_entry = VUser::Google::ProvisioningAPI::V2_0::UserEntry-&gt;new();
 $new_entry-&gt;Password('heresmynewpassword');
 $new_entry-&gt;GivenName('Joseph');
 my $entry = $google-&gt;UpdateUser('joeb', $new_entry);
</pre>
<p>Delete a user:</p>

<pre> my $rc = $google-&gt;DeleteUser('joeb');
 if (not $rc) {
   die &quot;Can't delete user: &quot;.$google-&gt;{result}{reason};
 }
</pre> <h2>CONSTRUCTOR</h2>
<p>new ($domain, $admin, $adminpasswd)</p>
<p>This is the constructor for a new VUser::Google::ProvisioningAPI object. $domain is the domain name registered with Google Apps For Your Domain, $admin is an account in the above domain that has the right to manage that domain, and $adminpassword is the password for that account.</p>
<p>Note that the constructor will NOT attempt to perform the 'ClientLogin' call to the Google Provisioning API (see below). Authentication happens automatically when the first API call is performed. The token will be remembered for the duration of the object, and will be automatically refreshed as needed. If you want to verify that you can get a valid token before performing any operations, follow the constructor with a call to <b>IsAuthenticated()</b> as such:</p>

<pre>        print &quot;Authentication OK\n&quot; unless not $google-&gt;IsAuthenticated();
</pre> <h2>METHODS</h2>
<p>Below are all the methods available on the object. For the Google API specific methods, see the Google API documentation for more details.</p>
<p>When a request is properly handed by Google's API engine, the results of the action are returned as the content of the request.</p>
<p>If the request fails (as determined by the &quot;HTTP::Request&quot; method <b>is_success()</b>), it could mean a couple of things. If it's a failure within the Google API, the content will contain an XML encoded error message. All other HTTP errors are still possible.</p> <h3>Checking Authentication</h3>
<p><b>IsAuthenticated()</b></p>

<p>will check if the object has been able to authenticate with Google's api engine, and get an authentication ticket. Returns 1 if successful, 0 on failure. To see why it may fail, see the $@ variable, and the $google-&gt;{results}-&gt;{reason} hash, and parse the returned page (see the 'content' and 'header' variables.)</p>
<p><b>Relogin()</b></p>

<p>Performs a login if required. <b>Relogin()</b> will be called but the API methods and <b>IsAuthenticated()</b>. You should not need to call this directly.</p> <h3>User Methods</h3>
<p>These are the acutual API calls. These calls match up with the client library methods described for the .Net and Java libraries.</p>
<p>CreateUser($userName, $givenName, $familyName, $password, $quota, $forceChange, $hashName)</p>

<p>Creates a user in your Google Apps domain. The first four arguments are required. The $quota argument is optional and may not do anything unless your agreement with Google allows you to change quotas.</p><p>If $forceChange is true, the user will be required to change their password after log in.</p>
<p>$hashName, if set, must be <i>sha-1</i> or <i>md5</i>.</p>
<p><b>CreateUser()</b> returns a &quot;VUser::Google::ProvisioningAPI::V2_0::UserEntry&quot; object if the request was successful and &quot;undef&quot; otherwise.</p> <p>RetrieveUser($userName)</p>

<p>Get the passed user from Google. Returns a &quot;VUser::Google::ProvisioningAPI::V2_0::UserEntry&quot; object.</p>
<p><b>RetrieveAllUsers()</b></p>

<p>Returns a list of all users in your domain. The entries are &quot;VUser::Google::ProvisioningAPI::V2_0::UserEntry&quot; objects.</p>
<p>RetrievePageOfUsers($startUser)</p>

<p>Google Provisioning API 2.0 supports returning lists of users 100 at a time. $startUser is optional. When used, it will be the list will start at that user. Otherwise, it will return the first 100 users.</p><p><b>RetrievePageOfUsers()</b> returns a list of &quot;VUser::Google::ProvisioningAPI::V2_0::UserEntry&quot; objects.</p> <p>UpdateUser($userName, $newUserEntry)</p>

<p>$userName is the mandatory name of the user account. $newUserEntry is a &quot;VUser::Google::ProvisioningAPI::V2_0::UserEntry&quot; object with the changes to the account. You only need to set the elements of $newUserEntry that are being changed. <b>Note:</b> According to the Google API docs, you should not set the password unless you are actually changing the password.</p>
<p>SuspendUser($userName)</p>

<p>$userName is the name of the user that you want to suspend.</p><p>Returns a &quot;VUser::Google::ProvisioningAPI::V2_0::UserEntry&quot; object if successful.</p> <p>RestoreUser($userName)</p>

<p>Unsuspend the user's account. $userName is required.</p><p>Returns a &quot;VUser::Google::ProvisioningAPI::V2_0::UserEntry&quot; object if successful.</p> <p>DeleteUser($userName)</p>

<p>$userName is the required user name to delete.</p><p>Returns '1' on success.</p> <p><i>Nickname methods</i></p>
<p>CreateNickname($userName, $nickName)</p>

<p>Creates a nickname (or alias) for a user. $userName is the existing user and $nickName is the user's new nickname.</p><p>Returns a &quot;VUser::Google::ProvisioningAPI::V2_0::NicknameEntry&quot; object on success.</p> <p>RetrieveNickname($nickName)</p>

<p>Returns a &quot;VUser::Google::ProvisioningAPI::V2_0::NicknameEntry&quot; if the $nickName exists.</p>
<p>RetrieveNicknames($userName)</p>

<p>Get all nicknames for $userName.</p><p>Returns a list of &quot;VUser::Google::ProvisioningAPI::V2_0::NicknameEntry&quot; objects.</p> <p><b>RetrieveAllNicknames()</b></p>

<p>Get all of the nick names for your domain.</p><p>Returns a list of &quot;VUser::Google::ProvisioningAPI::V2_0::NicknameEntry&quot; objects.</p> <p>RetrievePageOfNicknames($startNick)</p>

<p>Get 100 of the nick names for your domain. If $startNick is defined, the list will start with that nick name, otherwise, the first 100 nicks will be returned.</p><p>Returns a list of &quot;VUser::Google::ProvisioningAPI::V2_0::NicknameEntry&quot; objects.</p> <p>DeleteNickname($nickName)</p>

<p>Delete $nickName from your domain. Returns 1 if the request succeeds.</p>
<p><i>Email list methods</i></p>
<p>CreateEmailList($listName)</p>

<p>Create an email list named $listName.</p><p>Returns a &quot;VUser::Google::ProvisioningAPI::V2_0::EmailListEntry&quot; on success.</p> <p>RetrieveEmailLists($recipient)</p>

<p>Get a list of all local email lists that $recipient is subscribed to. $recipient is limited to users at your domain.</p><p>Returns a list of &quot;VUser::Google::ProvisioningAPI::V2_0::EmailListEntry&quot; objects.</p> <p><b>RetrieveAllEmailLists()</b></p>

<p>Get a list of all email lists for your domain.</p><p>Returns a list of &quot;VUser::Google::ProvisioningAPI::V2_0::EmailListEntry&quot; objects.</p> <p>RetrievePageOfEmailLists($startList)</p>

<p>Get a single page (100 lists) of email lists.</p>
<p>DeleteEmailList($emailList)</p>

<p>Delete $emailList from your domain.</p><p>Returns 1 on success.</p> <p>AddRecipientToEmailList($recipient, $emailList)</p>

<p>Adds a recipient to a mail list. $recipient is the address you want to add and $emailList is the list to add to.</p><p>Returns a &quot;VUser::Google::ProvisioningAPI::V2_0::EmailListRecipientEntry&quot; object on success.</p> <p>RetrieveAllRecipients($emailList)</p>

<p>Get a list of the recipients of the specified email list.</p><p>Returns a list of &quot;VUser::Google::ProvisioningAPI::V2_0::EmailListRecipientEntry&quot; objects.</p> <p>RetrievePageOfRecipients($emailList, $startRecpt)</p>

<p>Get a page of recipients for that given list (&quot;$emailList)&quot; starting with $startRecpt or the beginning if $startRecpt is not defined.</p><p>Returns a list of &quot;VUser::Google::ProvisioningAPI::V2_0::EmailListRecipientEntry&quot; objects.</p> <p>RemoveRecipientFromEmailList($recipient, $emailList)</p>

<p>Remove $recipient from the given email list ($emailList).</p><p>Returns 1 in success.</p> <h2>ACCESSING RESULTING DATA</h2>
<p>Most API calls return an object so that you don't have to screw around with the XML data. The parsed XML (by XML::Simple) is available in &quot;$google-&quot;{result}&gt;.</p> <h2>EXPORT</h2>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>The perldocs for VUser::Google::ProvisioningAPI::V2_0::UserEntry; VUser::Google::ProvisioningAPI::V2_0::NicknameEntry; VUser::Google::ProvisioningAPI::V2_0::EmailListEntry; and VUser::Google::ProvisioningAPI::V2_0::EmailListRecipientEntry.</p>
<p>The official Google documentation can be found at http://code.google.com/apis/apps-for-your-domain/google_apps_provisioning_api_v2.0_reference.html</p>
<p>http://code.google.com/apis/apps/gdata_provisioning_api_v2.0_reference.html</p>
<p>For support, see the Google Group at http://groups.google.com/group/apps-for-your-domain-apis</p>
<p>For additional support specific to this modules, email me at johan at reinalda dot net.</p> <h2>AUTHOR</h2>
<p>Johan Reinalda, johan at reinalda dot net Randy Smith, perlstalker at vuser dot org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006 by Johan Reinalda, johan at reinalda dot net Copyright (C) 2007 by Randy Smith, perlstalker at vuser dot org</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.5 or, at your option, any later version of Perl 5 you may have available.</p>
<p>If you make useful modification, kindly consider emailing then to me for inclusion in a future version of this module.</p>
