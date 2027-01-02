---
title: "Net::Duo::Admin::Phone(3)"
name: "net-duo-admin-phone"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-duo-admin-phone/"
description: "Net::Duo::Admin::Phone – Representation of a Duo phone"
---

<p>Net::Duo::Admin::Phone – Representation of a Duo phone</p> <h2>SYNOPSIS</h2>
<pre><code>    my $decoded_json = get_json();
    my $phone = Net::Duo::Admin::Phone-&gt;new($decoded_json);
    say $phone-&gt;number;</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.14 or later and the modules HTTP::Request and HTTP::Response (part of HTTP::Message), JSON, LWP (also known as libwww-perl), Perl6::Slurp, Sub::Install, and URI::Escape (part of URI), all of which are available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>A Net::Duo::Admin::Phone object is a Perl representation of a Duo phone as returned by the Duo Admin API, usually via the <b>phones()</b> method or nested in a user returned by the <b>users()</b> method. It contains various information about a phone.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>create(DUO, DATA)</dt> 
<dd>Creates a new phone in Duo and returns the resulting phone as a new Net::Duo::Admin::Phone object. DUO is the Net::Duo object that should be used to perform the creation. DATA is a reference to a hash with the following keys:</dd>
</dl> <dl> 
<dt>extension</dt> 
<dd>The extension. Optional.</dd> 
<dt>name</dt> 
<dd>The name of the phone. Optional.</dd> 
<dt>number</dt> 
<dd>The phone number. Optional.</dd> 
<dt>platform</dt> 
<dd>The platform of phone for Duo Mobile, or &quot;unknown&quot; for a generic phone type. For the list of valid values, see the Duo Admin API documentation. Optional.</dd> 
<dt>postdelay</dt> 
<dd>The time (in seconds) to wait after the extension is dialed and before the speaking the prompt. Optional.</dd> 
<dt>predelay</dt> 
<dd>The time (in seconds) to wait after the number picks up and before dialing the extension. Optional.</dd> 
<dt>type</dt> 
<dd>The type of the phone. See the &quot;<b>type()</b>&quot; method below for the possible values. Optional.</dd>
</dl> 
<dl> 
<dt>new(DUO, DATA)</dt> 
<dd>Creates a new Net::Duo::Admin::Phone object from a full data set. DUO is the Net::Duo object that should be used for any further actions on this object. DATA should be the data structure returned by the Duo REST API for a single user, after JSON decoding.</dd> 
<dt>new(DUO, ID)</dt> 
<dd>Creates a new Net::Duo::Admin::Phone by ID. DUO is the Net::Duo object that is used to retrieve the phone from Duo and will be used for any subsequent operations. The ID should be the Duo identifier of the phone. This constructor is distinguished from the previous constructor by checking whether ID is a reference.</dd>
</dl> <h2>INSTANCE ACTION METHODS</h2>
<dl> 
<dt>activation_url([ARGS])</dt> 
<dd>Request activation URLs (and optionally an install URL) for this phone. ARGS is an optional reference to a hash whose keys should be chosen from the following:</dd>
</dl> <dl> 
<dt>install</dt> 
<dd>If set to a true value, request an installation URL for this phone as well as the activation URLs. This is a URL that, when opened, will prompt the user to install Duo Mobile. The default is to not request an installation URL.</dd> 
<dt>valid_secs</dt> 
<dd>The number of seconds these activation URLs should be valid for. The default is 86,400 (one day).</dd>
</dl> <p>The return value of this method will be a reference to a hash containing the following keys:</p>
<dl> 
<dt>activation_url</dt> 
<dd>Opening this URL with the Duo Mobile app will complete activation.</dd> 
<dt>activation_barcode</dt> 
<dd>URL of an image that can be scanned with Duo Mobile to complete activation. Activating with this image or with the activation URL will produce the same result.</dd> 
<dt>installation_url</dt> 
<dd>Opening this URL on the phone will prompt the user to install Duo Mobile. This will only be present if the install argument is set to a true value.</dd> 
<dt>valid_secs</dt> 
<dd>The number of seconds that the activation code is valid for. Normally this will be the same as the valid_secs argument in the request if it was present, unless Duo rejected the requested validity interval.</dd>
</dl> 
<dl> 
<dt><b>commit()</b></dt> 
<dd>Commit all changes made via the set_*() methods to Duo. Until this method is called, any changes made via set_*() are only internal to the object and not reflected in Duo. <p>After <b>commit()</b>, the internal representation of the object will be refreshed to match the new data returned by the Duo API for that object. Therefore, other fields of the object may change after <b>commit()</b> if some other user has changed other, unrelated fields in the object.</p> <p>It's best to think of this method as a synchronize operation: changed data is written back, overwriting what's in Duo, and unchanged data may be overwritten by whatever is currently in Duo, if it is different.</p> </dd> 
<dt><b>delete()</b></dt> 
<dd>Delete this phone from Duo. After successful completion of this call, the Net::Duo::Admin::Phone object should be considered read-only, since no further changes to the object can be meaningfully sent to Duo.</dd> 
<dt><b>json()</b></dt> 
<dd>Convert the data stored in the object to JSON and return the results. The resulting JSON should match the JSON that one would get back from the Duo web service when retrieving the same object (plus any changes made locally to the object via set_*() methods). This is primarily intended for debugging dumps or for passing Duo objects to other systems via further JSON APIs.</dd> 
<dt><b>send_sms_passcodes()</b></dt> 
<dd>Generate a new batch of SMS passcodes and send them to the phone in a single SMS message. The number of passcodes sent is a global setting on the Duo account.</dd>
</dl> <h2>INSTANCE DATA METHODS</h2>
<p>Some fields have set_*() methods. Those methods replace the value of the field in its entirety with the new value passed in. This change is only made locally in the object until <b>commit()</b> is called.</p>
<dl> 
<dt><b>activated()</b></dt> 
<dd>Whether the phone has been activated for Duo Mobile.</dd> 
<dt><b>capabilities()</b></dt> 
<dd>A list of phone capabilities, chosen from the following values:</dd>
</dl> <dl> 
<dt>&quot;push&quot;</dt> 
<dd>The device is activated for Duo Push.</dd> 
<dt>&quot;phone&quot;</dt> 
<dd>The device can receive phone calls.</dd> 
<dt>&quot;sms&quot;</dt> 
<dd>The device can receive batches of SMS passcodes.</dd>
</dl> 
<dl> 
<dt><b>extension()</b></dt> 
 
<dt>set_extension(EXTENSION)</dt> 
<dd>The extension for this phone, if any.</dd> 
<dt><b>name()</b></dt> 
 
<dt>set_name(NAME)</dt> 
<dd>The name of this phone.</dd> 
<dt><b>number()</b></dt> 
 
<dt>set_number(NUMBER)</dt> 
<dd>The number for this phone, without any extension.</dd> 
<dt><b>phone_id()</b></dt> 
<dd>The unique ID of this phone as generated by Duo on phone creation.</dd> 
<dt><b>platform()</b></dt> 
 
<dt>set_platform(PLATFORM)</dt> 
<dd>The platform of phone for Duo Mobile, or &quot;unknown&quot; for a generic phone type. For the list of valid values, see the Duo Admin API documentation.</dd> 
<dt><b>postdelay()</b></dt> 
 
<dt>set_postdelay(POSTDELAY)</dt> 
<dd>The time (in seconds) to wait after the extension is dialed and before the speaking the prompt.</dd> 
<dt><b>predelay()</b></dt> 
 
<dt>set_predelay(PREDELAY)</dt> 
<dd>The time (in seconds) to wait after the number picks up and before dialing the extension.</dd> 
<dt><b>sms_passcodes_sent()</b></dt> 
<dd>Whether SMS passcodes have been sent to this phone.</dd> 
<dt><b>type()</b></dt> 
 
<dt>set_type(TYPE)</dt> 
<dd>The type of phone, chosen from &quot;unknown&quot;, &quot;mobile&quot;, or &quot;landline&quot;.</dd> 
<dt><b>users()</b></dt> 
<dd>The users associated with this phone as a list of Net::Duo::Admin::User objects.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>Net::Duo::Admin</p>
<p>Duo Admin API for phones &lt;https://www.duo.com/docs/adminapi#phones&gt;</p>
<p>This module is part of the Net::Duo distribution. The current version of Net::Duo is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/net-duo/&gt;.</p>
