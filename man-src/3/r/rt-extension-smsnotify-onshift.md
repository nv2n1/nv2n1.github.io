---
title: "RT::Extension::SMSNotify::OnShift(3)"
name: "rt-extension-smsnotify-onshift"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rt-extension-smsnotify-onshift/"
description: "RT::Extension::SMSNotify::IsOnShift – enable notifications based on shifts"
---

<p>RT::Extension::SMSNotify::IsOnShift – enable notifications based on shifts</p> <h2>DESCRIPTION</h2>
<p>An example that uses a 'ShiftCode' custom field on users to look shift definitions up from the RT config file and return user phone numbers only if they are currently on shift.</p> <h2>CONFIGURATION</h2>
<p>This module must be specified as a phone number lookup function by passing the module name. RT::Extension::SMSNotify will look for a function named &quot;GetPhoneForUser&quot; in the module as per the docs for $SMSNotifyGetPhoneForUserFn.</p>

<pre>  Set($SMSNotifyGetPhoneForUserFn, 'RT::Extension::SMSNotify::IsOnShift');
</pre>
<p>Now the RT config $SMSNotifyShiftMap must be set to a hashref pointing to a hash where the shift names are keys and the values are arrayrefs pointing to two-element arrays of integers. Each key is a shift code that matches the ShiftCode custom field values. Both values are integers representing minutes since midnight UTC and are in the range 0 &lt;= x &lt; 1440. For example:</p>

<pre>  Set($SMSNotifyShiftMap, {
      'AU' =&gt; [22*60+0, 4*60+0],
      'UK' =&gt; [8*60+30, 17*60+30]
  });
</pre>
<p>Be careful to avoid leading zeroes, since Perl will interpret the value as octal:</p>

<pre> $ perl -e 'print 0600 . &quot;\n&quot;';
 384
</pre>
<p>At this point there's no provision for special notification rules if no users are found on shift, since the filter function only sees one user at a time. Make sure you define your shifts and user assignments carefully.</p> <h2>AUTHOR</h2>
<p>Craig Ringer &lt;craig@2ndquadrant.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013 2ndQuadrant</p>
<p>Released under the same license as Perl its self.</p> <h3>GetPhoneForUser</h3>
<p>Look up the PagerPhone field of the specified user and return it only if the user is currently on shift according to their 'ShiftCode' custom field as looked up in the RT configuration 'SMSNotifyShiftMap'.</p>
<p>See the configuration section and RT::Extension::SMSNotify.</p>
