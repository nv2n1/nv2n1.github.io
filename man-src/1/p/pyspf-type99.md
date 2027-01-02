---
title: "pyspf-type99(1)"
name: "pyspf-type99"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyspf-type99/"
description: "type99 – Python Type TXT to Type 99/SPF conversion script"
---

<p>type99 – Python Type TXT to Type 99/SPF conversion script</p> <h2>VERSION</h2>
<p>2.0.9</p>
 <h2>DESCRIPTION</h2>
<p>The type99script will convert DNS TXT strings to a binary equivalent suitable for use in a BIND zone file. Since use of DNS type SPF (99) was removed in RFC 7208, this script should be of historical interest only.</p>
 <h2>USAGE</h2>
<p>The type99 script is called from the command line as follows:</p>
<p>python type99 &quot;v=spf1 -all&quot; {Note: Use your desired SPF record instead.}</p>
<p>\# 12 0b763d73706631202d616c6c {This is the correct result for &quot;v=spf1 -all&quot;}</p>
<p>or</p>
<p>python type99 - {File name}</p>
<p>The input file format is a standard BIND Zone file. The type99 script will add a Type99 record for each TXT record found in the file.</p>
 <h2>SEE ALSO</h2>
<p>RFC 4408, &lt;http://www.openspf.org&gt;</p>
 <h2>AUTHORS</h2>
<p>This version of <b>type99</b> was written by Stuart Gathman &lt;stuart@bmsi.com&gt; and updated by Scott Kitterman &lt;scott@kitterman.com&gt;.</p>
<p>This man-page was created by Scott Kitterman &lt;scott@kitterman.com&gt;.</p>
