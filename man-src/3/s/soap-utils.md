---
title: "SOAP::Utils(3)"
name: "soap-utils"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-utils/"
description: "SOAP::Utils – a utility package for SOAP::Lite"
---

<p>SOAP::Utils – a utility package for SOAP::Lite</p> <h2>DESCRIPTION</h2>
<p>This class gives you access to a number of subroutines to assist in data formatting, encoding, etc. Many of the subroutines are private, and are not documented here, but a few are made public.</p> <h2>METHODS</h2>
<dl> 
<dt>format_datetime</dt> 
<dd>Returns a valid xsd:datetime string given a time object returned by Perl's localtime function. Usage:  <pre>    print SOAP::Utils::format_datetime(localtime);
    </pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2004 Paul Kulchenko. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<p>Byrne Reese (byrne@majordojo.com)</p>
