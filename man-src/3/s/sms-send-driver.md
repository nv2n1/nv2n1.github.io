---
title: "SMS::Send::Driver(3)"
name: "sms-send-driver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sms-send-driver/"
description: "SMS::Send::Driver – Base class for SMS::Send drivers"
---

<p>SMS::Send::Driver – Base class for SMS::Send drivers</p> <h2>DESCRIPTION</h2>
<p>The &quot;SMS::Send::Driver&quot; class provides an abstract base class for all SMS::Send driver classes.</p>
<p>At this time it does not provide any implementation code for drivers (although this may change in the future) with the exception of some methods provided to trigger &quot;does not implement method&quot; errors.</p>
<p>However, it does serve as something you should sub-class your driver from to identify it as a SMS::Send driver.</p>
<p>Please note that if your driver class not <b>not</b> return true for &quot;$driver-&quot;isa('SMS::Send::Driver')&gt; then the SMS::Send constructor will refuse to use your class as a driver.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The &quot;new&quot; constructor is required to be implemented by your driver subclass.</p>
<p>It recieves a set of arbitrary paired params. The values of these params are assumed to be driver-specific (this is expected to change).</p>
<p>If your driver will need to login to some system, locate hardware, or do some other form of initialisation to validate the SMS delivery mechanism exists, it should do so in &quot;new&quot;.</p>
<p>Should return a new SMS::Send::Driver-subclass object, or die on error.</p> <h3>send_sms</h3>
<p>The &quot;send_sms&quot; method is required to be implemented by your driver subclass.</p>
<p>It recieves a set of param pairs as documented in SMS::Send.</p>
<p>Should return true for either success or fire-and-forget with unknown result, defined-but-false ('' or 0) for a failed message send, or die on a fatal error.</p> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=SMS-Send&gt;</p>
<p>For other issues, contact the author.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
