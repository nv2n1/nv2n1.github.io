---
title: "Net::Akamai::ResponseData(3)"
name: "net-akamai-responsedata"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-akamai-responsedata/"
description: "Net::Akamai::ResponseData – Object to hold response data"
---

<p>Net::Akamai::ResponseData – Object to hold response data</p> <h2>DESCRIPTION</h2>
<p>Data container for an akamai purge response</p> <h2>Attributes</h2> <h3>uri_index</h3>
<p>Identifies the index of the first failed URL in the array. A value of -1 indicates no bad URLs, or error before parsing them.</p> <h3>result_code</h3>
<p>Indicates sucess or failure of request</p> <h3>est_time</h3>
<p>Estimated time for request to be processed in seconds</p> <h3>session_id</h3>
<p>Unique id for request</p> <h3>result_msg</h3>
<p>Explains result code</p> <h2>Methods</h2> <h3>successful</h3>
<p>Returns true if the result code is of the 1xx (successful) variety.</p> <h3>warning</h3>
<p>Returns true if the result code is of the 2xx (warning) variety. The Akamai documentation states that &quot;The remove request has been accepted&quot; even when a warning response is sent.</p> <h3>accepted</h3>
<p>Returns true if the result code is of the 1xx (successful) or 2xx (warning) varieties. This indicates that the remove request was accepted by Akamai. You should still check to see if there was a warning, and if their was report it.</p> <h3>message</h3>
<pre> if (!$res_data-&gt;accepted()) {
        # These do the same thing:
        die &quot;$res_data&quot;;
        die $res_data-&gt;message();
 }
</pre>
<p>Returns a nicely formatted string containing the result_code and result_msg.</p> <h2>AUTHOR</h2>
<p>John Goulah &lt;jgoulah@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
