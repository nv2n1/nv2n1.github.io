---
title: "Net::Duo::Admin::Integration(3)"
name: "net-duo-admin-integration"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-duo-admin-integration/"
description: "Net::Duo::Admin::Integration – Representation of a Duo integration"
---

<p>Net::Duo::Admin::Integration – Representation of a Duo integration</p> <h2>SYNOPSIS</h2>
<pre><code>    my $decoded_json = get_json();
    my $integration = Net::Duo::Admin::Integration-&gt;new($decoded_json);
    say $integration-&gt;secret_key;</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.14 or later and the modules HTTP::Request and HTTP::Response (part of HTTP::Message), JSON, LWP (also known as libwww-perl), Perl6::Slurp, Sub::Install, and URI::Escape (part of URI), all of which are available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>An integration is Duo's name for the metadata for a system or service that is allowed to use one or more of the Duo APIs. This object is the Perl representation of a Duo integration as returned by the Duo Admin API, usually via the <b>integrations()</b> method of Net::Duo::Admin or by retrieving an integration by integration key.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>create(DUO, DATA)</dt> 
<dd>Creates a new integration in Duo and returns the resulting integration as a new Net::Duo::Admin::Integration object. DUO is the Net::Duo object that should be used to perform the creation. DATA is a reference to a hash with one or more of the following keys (the &quot;name&quot; and &quot;type&quot; keys are required):</dd>
</dl> <dl> 
<dt>adminapi_admins</dt> 
<dd>Only valid for integrations of type &quot;adminapi&quot;. Set to a true value to grant permission to use all Admin API methods. Optional and defaults to false.</dd> 
<dt>adminapis_info</dt> 
<dd>Only valid for integrations of type &quot;adminapi&quot;. Set to a true value to grant permission to use all Admin API account info methods. Optional and defaults to false.</dd> 
<dt>adminapis_integrations</dt> 
<dd>Only valid for integrations of type &quot;adminapi&quot;. Set to a true value to grant permission to use all Admin API integration methods. Optional and defaults to false.</dd> 
<dt>adminapis_read_log</dt> 
<dd>Only valid for integrations of type &quot;adminapi&quot;. Set to a true value to grant permission to use all Admin API log methods. Optional and defaults to false.</dd> 
<dt>adminapis_read_resource</dt> 
<dd>Only valid for integrations of type &quot;adminapi&quot;. Set to a true value to grant permission to use all Admin API methods that retrieve objects such as users, phones, and hardware tokens. Setting this key does not grant permission to change those objects or create new ones. Optional and defaults to false.</dd> 
<dt>adminapis_settings</dt> 
<dd>Only valid for integrations of type &quot;adminapi&quot;. Set to a true value to grant permission to use all Admin API settings methods. These control global settings for the entire Duo account. Optional and defaults to false.</dd> 
<dt>adminapis_write_resource</dt> 
<dd>Only valid for integrations of type &quot;adminapi&quot;. Set to a true value to grant permission to use all Admin API methods that create or modify objects such as as users, phones, and hardware tokens. Optional and defaults to false.</dd> 
<dt>enroll_policy</dt> 
<dd>What to do after an enrolled user passes primary authentication. See the &quot;<b>enroll_policy()</b>&quot; method below for the possible values. Optional and defaults to &quot;enroll&quot;.</dd> 
<dt>greeting</dt> 
<dd>Voice greeting read before the authentication instructions to users who authenticate with a phone callback. Optional.</dd> 
<dt>groups_allowed</dt> 
<dd>A comma-separated list of group IDs that are allowed to authenticate with the integration. Optional. By default, all groups are allowed.</dd> 
<dt>ip_whitelist</dt> 
<dd>CSV string of trusted IPs or IP ranges. Both CIDR-style ranges and ranges specified by two IP addresses separated by a dash (&quot;-&quot;) are supported. Authentications from these IP addresses will not require a second factor. <p>This can only be set for certain integrations. For the range of valid values and circumstances in which this can be used, see the Duo Admin API documentation. Optional.</p> </dd> 
<dt>ip_whitelist_enroll_policy</dt> 
<dd>What to do after a new user from a trusted IP completes primary authentication. See the &quot;<b>ip_whitelist_enroll_policy()</b>&quot; method below for the possible values. Optional and defaults to &quot;enforce&quot;.</dd> 
<dt>name</dt> 
<dd>The name of the integration. Required.</dd> 
<dt>notes</dt> 
<dd>Any further description of the integration. Optional.</dd> 
<dt>trusted_device_days</dt> 
<dd>Number of days to allow a user to trust the device they are logging in with. This can only be set for certain integrations and must be between 0 and 60. (0 disables this feature.) For the circumstances in which this can be used, see the Duo Admin API documentation. Optional.</dd> 
<dt>type</dt> 
<dd>The type of the integration. For a list of valid values, see the Duo Admin API documentation. Required.</dd> 
<dt>username_normalization_policy</dt> 
<dd>Controls whether or not usernames should be altered before trying to match them to a user account. See the &quot;<b>username_normalization_policy()</b>&quot; method below for the possible values. Optional and defaults to &quot;simple&quot;.</dd> 
<dt>visual_style</dt> 
<dd>Look and feel of web content generated by the integration. This can only be set for certain integrations. For a list of valid values and circumstances in which this can be used, see the Duo Admin API documentation. Optional.</dd>
</dl> 
<dl> 
<dt>new(DUO, DATA)</dt> 
<dd>Creates a new Net::Duo::Admin::Integration object from a full data set. DUO is the Net::Duo object that should be used for any further actions on this object. DATA should be the data structure returned by the Duo REST API for a single user, after JSON decoding. This constructor is primarily used internally by other Net::Duo::Admin methods.</dd> 
<dt>new(DUO, KEY)</dt> 
<dd>Creates a new Net::Duo::Admin::Integration object from the integration key. DUO is the Net::Duo object that is used to retrieve the integration from Duo and will be used for any subsequent operations. The KEY should be the integration key of the integration. This constructor is distinguished from the previous constructor by checking whether KEY is a reference.</dd>
</dl> <h2>INSTANCE ACTION METHODS</h2>
<dl> 
<dt><b>delete()</b></dt> 
<dd>Delete this integration from Duo. After successful completion of this call, the Net::Duo::Admin::Integration object should be considered read-only, since no further changes to the object can be meaningfully sent to Duo.</dd> 
<dt><b>json()</b></dt> 
<dd>Convert the data stored in the object to JSON and return the results. The resulting JSON should match the JSON that one would get back from the Duo web service when retrieving the same object (plus any changes made locally to the object via set_*() methods). This is primarily intended for debugging dumps or for passing Duo objects to other systems via further JSON APIs.</dd>
</dl> <h2>INSTANCE DATA METHODS</h2>
<dl> 
<dt><b>adminapi_admins()</b></dt> 
<dd>Whether this admin integration may use all Admin API methods.</dd> 
<dt><b>adminapis_info()</b></dt> 
<dd>Whether this admin integration may use all Admin API account info methods.</dd> 
<dt><b>adminapis_integrations()</b></dt> 
<dd>Whether this admin integration may use all Admin API integration methods.</dd> 
<dt><b>adminapis_read_log()</b></dt> 
<dd>Whether this admin integration may use all Admin API log methods.</dd> 
<dt><b>adminapis_read_resource()</b></dt> 
<dd>Whether this admin integration may use all Admin API methods that retrieve objects such as users, phones, and hardware tokens.</dd> 
<dt><b>adminapis_settings()</b></dt> 
<dd>Whether this admin integration may use all Admin API settings methods.</dd> 
<dt><b>adminapis_write_resource()</b></dt> 
<dd>Whether this admin integration may use all Admin API methods that create or modify objects such as as users, phones, and hardware tokens.</dd> 
<dt><b>enroll_policy()</b></dt> 
<dd>What to do after an enrolled user passes primary authentication. The value will be one of &quot;enroll&quot;, to prompt the user to enroll, &quot;allow&quot;, to allow the user to sign in without presenting an additional factor, and &quot;deny&quot;, to deny authentication for this user.</dd> 
<dt><b>greeting()</b></dt> 
<dd>Voice greeting read before the authentication instructions to users who authenticate with a phone callback.</dd> 
<dt><b>groups_allowed()</b></dt> 
<dd>A reference to an array of group IDs that are allowed to authenticate with the integration.</dd> 
<dt><b>ip_whitelist()</b></dt> 
<dd>List of trusted IPs or IP ranges. Ranges may be in the form of CIDR network blocks or ranges specified by two IP addresses separated by a dash (&quot;-&quot;) are supported. Authentications from these IP addresses will not require a second factor. Example values:  <pre>    192.0.2.8
    198.51.100.0-198.51.100.20
    203.0.113.0/24
    </pre> <p>This is only supported with certain integration types.</p> </dd> 
<dt><b>ip_whitelist_enroll_policy()</b></dt> 
<dd>What to do after a new user from a trusted IP completes primary authentication. The value will be either &quot;enforce&quot;, meaning that the user will be subject to the normal enrollment policy as returned by <b>enroll_policy()</b>, or &quot;allow&quot;, which means that the user will be successfully authenticated without being required to enroll, skipping any enrollment policy.</dd> 
<dt><b>integration_key()</b></dt> 
<dd>The identifier of this integration. For &quot;adminapi&quot;, &quot;accountsapi&quot;, &quot;rest&quot;, and &quot;verify&quot; integrations, this is the key used as the &quot;integration_key&quot; value when constructing a Net::Duo object.</dd> 
<dt><b>name()</b></dt> 
<dd>The name of the integration.</dd> 
<dt><b>notes()</b></dt> 
<dd>Any further description of the integration.</dd> 
<dt><b>secret_key()</b></dt> 
<dd>Secret used when configuring systems to use this integration. For &quot;adminapi&quot;, &quot;accountsapi&quot;, &quot;rest&quot;, and &quot;verify&quot; integrations, this is the key used as the &quot;secret_key&quot; value when constructing a Net::Duo object. This is equivalent to a password and should be treated with the same care.</dd> 
<dt><b>trusted_device_days()</b></dt> 
<dd>Number of days to allow a user to trust the device they are logging in with, or 0 if this is disabled. This setting only has an effect for certain integrations.</dd> 
<dt><b>type()</b></dt> 
<dd>The type of the integration. For a list of possible values, see the Duo Admin API documentation.</dd> 
<dt><b>username_normalization_policy()</b></dt> 
<dd>Controls whether or not usernames should be altered before trying to match them to a user account. The value will be either &quot;none&quot;, indicating no normalization, or &quot;simple&quot;, in which &quot;DOMAIN\username&quot; and &quot;username@example.com&quot; will be converted to &quot;username&quot; before authentication is attempted.</dd> 
<dt><b>visual_style()</b></dt> 
<dd>Look and feel of web content generated by the integration. This only has an effect for some integrations. For a list of valid values, see the Duo Admin API documentation.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>Net::Duo::Admin</p>
<p>Duo Admin API for integrations &lt;https://www.duo.com/docs/adminapi#integrations&gt;</p>
<p>This module is part of the Net::Duo distribution. The current version of Net::Duo is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/net-duo/&gt;.</p>
