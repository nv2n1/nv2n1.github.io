---
title: "VUser::Google::ProvisioningAPI::V1_0(3)"
name: "vuser-google-provisioningapi-v1_0"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vuser-google-provisioningapi-v1_0/"
description: "VUser::Google::ProvisioningAPI::V1_0 – Perl module that implements version 1.0 of the Google Apps for Your Domain Provisioning API"
---

<p>VUser::Google::ProvisioningAPI::V1_0 – Perl module that implements version 1.0 of the Google Apps for Your Domain Provisioning API</p> <h2>SYNOPSIS</h2>
<pre><code>  use VUser::Google::ProvisioningAPI;
  my $google = new VUser::Google::ProvisioningAPI($domain,$admin,$password);
  $google-&gt;CreateAccount($userName, $firstName, $lastName, $password);
  $google-&gt;RetrieveAccount($userName);</code></pre><h2>REQUIREMENTS</h2>
<p>VUser::Google::ProvisioningAPI requires the following modules to be installed:</p>
<ul> <li>&quot;LWP::UserAgent&quot;</li> <li>&quot;HTTP::Request&quot;</li> <li>&quot;Encode&quot;</li> <li>&quot;XML::Simple&quot;</li>
</ul> <h2>DESCRIPTION</h2>
<p>VUser::Google::ProvisioningAPI provides a simple interface to the Google Apps for Your Domain Provisioning API. It uses the &quot;LWP::UserAgent&quot; module for the HTTP transport, and the &quot;HTTP::Request&quot; module for the HTTP request and response.</p> <h3>Examples</h3>
<p>For a complete description of the meaning of the following methods, see the Google API documentation referenced in the SEE ALSO section.</p>

<pre>        #create the object
        $google = new Google:ProvisioningAPI($domain,$admin,$password) || die &quot;Cannot create google object&quot;;
        
        print 'Module version: ' . $google-&gt;VERSION . &quot;\nAPI Version: &quot; . $google-&gt;version() . &quot;\n&quot;;
        
        #create a hosted account
        if( $google-&gt;CreateAccount( $userName, $firstName, $lastName, $password ) ) 
        {
                print &quot;Account created!\N&quot;;
        }
        
        #add email services to the account
        $google-&gt;UpdateAccountEmail($userName);
        
        #retrieving account data
        if($google-&gt;RetrieveAccount($userName))
        {
                print 'Username: ' . $google-&gt;{result}-&gt;{RetrievalSection}-&gt;{userName} . &quot;\n&quot;;
                print 'firstName: ' . $google-&gt;{result}-&gt;{RetrievalSection}-&gt;{firstName} . &quot;\n&quot;;
                print 'lastName: ' . $google-&gt;{result}-&gt;{RetrievalSection}-&gt;{lastName} . &quot;\n&quot;;
                print 'accountStatus: ' . $google-&gt;{result}-&gt;{RetrievalSection}-&gt;{accountStatus} . &quot;\n&quot;;
                
        }
        
        #see what the result hash after a request looks like
        use Data::Dumper;
        print Dumper($google-&gt;{result});
        
        #delete an account
        $ret = DeleteAccount($userName);
        
        #accessing the HTML data as it was received from the Google servers:
        print $google-&gt;replyheaders();
        print $google-&gt;replycontent();
</pre> <h2>CONSTRUCTOR</h2>
<p>new ( $domain, $admin, $adminpassword )</p>
<p>This is the constructor for a new VUser::Google::ProvisioningAPI object. $domain is the domain name registered with Google Apps For Your Domain, $admin is an account in the above domain that has the right to manage that domain, and $adminpassword is the password for that account.</p>
<p>Note that the constructor will NOT attempt to perform the 'ClientLogin' call to the Google Provisioning API (see below). Authentication happens automatically when the first API call is performed. The token will be remembered for the duration of the object, and will be automatically refreshed as needed. If you want to verify that you can get a valid token before performing any operations, follow the constructor with a call to <b>IsAuthenticated()</b> as such:</p>

<pre>        print &quot;Authentication OK\n&quot; unless not $google-&gt;IsAuthenticated();
</pre> <h2>METHODS</h2>
<p>Below are all the methods available on the object. For the Google API specific methods, see the Google API documentation for more details. When a request is properly handled by Google's API engine, the webpost to the API succeeds. This results in a valid page being returned. The content of this page then defines whether the request succeeded or not. All pages returing the 'Success(2000)' status code will result in the API method succeeding, and returning a 1. All failures return 0. Please see the section below on how to access the result data, and how to determine the reasons for errors.</p>
<p>If the web post fails (as determined by the &quot;HTTP::Request&quot; method <b>IsSuccess()</b> ), the method returns 0, and the {reason} hash is set to a descriptive error. You can then examine the raw data to get an idea of what went wrong.</p> <h3>Checking Authentication</h3>
<p><b>IsAuthenticated()</b></p>

<p>will check if the object has been able to authenticate with Google's api engine, and get an authentication ticket. Returns 1 if successful, 0 on failure. To see why it may fail, see the $@ variable, and the $google-&gt;{results}-&gt;{reason} hash, and parse the returned page (see the 'content' and 'header' variables.)</p> <h3>Methods to Create/Retrieve/Delete</h3>
<p><i>'Hosted account' methods</i></p>
<p>CreateAccountEmail( $userName, $firstName, $lastName, $password, $quota )</p>

<p>Creates a hosted account with email services in your domains name space. The first 4 arguments are required. The $quota argument is optional. If $quota is given, the &lt;quota&gt; tag will be sent with the request, otherwize is will be omitted. See the Google API docs for the API call for more details.</p>
<p>CreateAccount( $userName, $firstName, $lastName, $password )</p>

<p>Creates a hosted account in your domains name space. This account does NOT have email services by default. You need to call <b>UpdateAccountEmail()</b> to add email services. NOTE: this API call may be discontinued! See <b>CreateAccountEmail()</b> for a replacement.</p>
<p>UpdateAccount( $username, $firstName, $lastName, $password )</p>

<p>$username is the mandatory name of the hosted account. The remaining paramaters are optional, and can be set to 'undef' if you do not wish to change them Eg. to change the password on an account, call this as;</p>

<pre>        UpdateAccount( $username, undef, undef, 'newpassword' );
</pre>

<p>to change names only, you would call it as such:</p>

<pre>        UpdateAccount( $username, 'newfirstname', 'newlastname', undef );
</pre>
<p>UpdateAccountEmail( $userName )</p>

<p>Adds email services to a hosted account created with <b>CreateAccount()</b>. NOTE: this API call may be discontinued! See <b>CreateAccountEmail()</b> for a replacement.</p>
<p>UpdateAccountStatus( $userName, $status )</p>

<p>$status is either 'locked' or 'unlocked'</p>
<p>RetrieveAccount( $userName )</p>
<p>DeleteAccount( $userName )</p>
<p>RenameAccount( $oldName, $newName, $alias )</p>

<p>$alias is either '1' or '0'</p><p>WARNING: this method is derived from the Python sample code provided by Google: (Ie. this may not work yet) &quot;Username change. Note that this feature must be explicitly enabled by the domain administrator, and is not enabled by default. Args:</p>

<p>oldname: user to rename newname: new username to set for the user alias: if 1, create an alias of oldname for newname&quot;</p> 
<p><i>'Alias' methods</i></p>
<p>CreateAlias( $userName, $alias )</p>
<p>RetrieveAlias( $userName );</p>
<p>DeleteAlias( $alias );</p>
<p><i>'Mailing List' methods</i></p>
<p>CreateMailingList( $mailingListName )</p>
<p>UpdateMailingList( $mailingListName, $userName, $listOperation )</p>

<p>$listOperation is either 'add' or 'remove'</p>
<p>RetrieveMailingList( $mailingListName )</p>
<p>DeleteMailingList( $mailingListName )</p> <h3>Methods to set/get variables</h3>
<p>After creating the object you can get/set the administrator account and set the password with these methods. Note this will cause a re-authentication next time a Google API method is called.</p>
<p>admin( $admin )</p>

<p>set the administrative user, and will return administator username.</p>
<p>password( $string )</p>

<p>set the password, returns an empty string</p> <h3>Miscelleaneous statistics methods</h3>
<p>There are a few methods to access some statistics data that is collected while the object performing Google API calls.</p>
<p><b>authtime()</b></p>

<p>returns the time of last authentication, as generated by the <b>time()</b> function</p>
<p><b>ctime()</b></p>

<p>returns the create time of the object, as generated by the <b>time()</b> function</p>
<p><b>rtime()</b></p>

<p>returns the time of the most recent request, as generated by the <b>time()</b> function</p>
<p><b>logins()</b></p>

<p>returns the number of API logins that have been performed</p>
<p><b>requests()</b></p>

<p>returns the numbers of API requests that have been submitted to Google</p>
<p><b>success()</b></p>

<p>returns the numbers of successful api request performed</p>
<p>And finally,</p>
<p><b>version()</b></p>

<p>returns a string with the api version implemented. This is currently '1.0'</p> <h2>ACCESSING RESULTING DATA</h2>
<p>Valid return data from Google is parsed into a hash named 'result', available through the object. In this hash you can find all elements as returned by Google. This hash is produced by XML::Simple. See the Google API documentation in the SEE ALSO section for complete details. Some of the more useful elements you may need to look at are:</p>

<pre>        $google-&gt;{result}-&gt;{reason}             #this typically has the textual reason for a failure
        $google-&gt;{result}-&gt;{extendedMessage}    #a more extensive description of the failure reason may be here
        $google-&gt;{result}-&gt;{result}             #typically empty!
        $google-&gt;{result}-&gt;{type}               #should be same of query type, eg 'Account', 'Alias', 'MailingList'
</pre>
<p>The retrieval section contains data when you are querying. Here is what this section looks like when you call the RetrieveAccount method:</p>

<pre>        $google-&gt;{result}-&gt;{RetrievalSection}-&gt;{firstName}
        $google-&gt;{result}-&gt;{RetrievalSection}-&gt;{lastName}
        $google-&gt;{result}-&gt;{RetrievalSection}-&gt;{accountStatus}
        $google-&gt;{result}-&gt;{RetrievalSection}-&gt;{aliases}-&gt;{alias}
        $google-&gt;{result}-&gt;{RetrievalSection}-&gt;{emailLists}-&gt;{emailList}
</pre>
<p>To see the structure of the result hash, use the Data::Dumper module as such:</p>

<pre>        use Data::Dumper;
        print Dumper($google-&gt;{result});
</pre> <h2>ACCESSING RAW GOOGLE POST AND RESULT DATA</h2>
<p>The data from the most recent post to the Google servers is available. You can access it as:</p>

<pre>        print $google-&gt;requestcontent();
</pre>
<p>The most recent received HTML data is stored in two parts, the headers and the content. Both are strings. They can be accessed as such:</p>

<pre>        print $google-&gt;replyheaders();
        print $google-&gt;replycontent();
</pre>
<p>Note the headers are new-line separated and can easily be parsed:</p>

<pre>        foreach my $headerline ( split/\n/, $g-&gt;replyheaders() )
        {
                my ($header, $value) = split/:/, $headerline;
        }
</pre> <h2>EXPORT</h2>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>The official Google documentation can be found at http://code.google.com/apis/apps-for-your-domain/google_apps_provisioning_api_v1.0_reference.html</p>
<p>For support, see the Google Group at http://groups.google.com/group/apps-for-your-domain-apis</p>
<p>For additional support specific to this modules, email me at johan at reinalda dot net.</p> <h2>AUTHOR</h2>
<p>Johan Reinalda, johan at reinalda dot net</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006 by Johan Reinalda, johan at reinalda dot net</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.5 or, at your option, any later version of Perl 5 you may have available.</p>
<p>If you make useful modification, kindly consider emailing then to me for inclusion in a future version of this module.</p>
