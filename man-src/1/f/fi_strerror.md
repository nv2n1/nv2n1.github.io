---

title: "fi_strerror(1)"
name: "fi_strerror"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fi_strerror/"
description: "fi_strerror – display libfabric error strings"
---

<p>fi_strerror – display libfabric error strings</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>fi_strerror FI_ERROR_CODE
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Display the error string for the given numeric FI_ERROR_CODE. FI_ERROR_CODE may be a hexadecimal, octal, or decimal constant. Although the fi_strerror(3) library function only accepts positive error values, for convenience this utility accepts both positive and negative error values.</p>
<p>This is primarily a convenience tool for developers.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-fabric/">fabric</a>(7) fi_errno(3)</p> <h2>AUTHORS</h2>
<p>OpenFabrics.</p>
