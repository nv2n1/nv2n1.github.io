---
title: "SOAP::Client(3)"
name: "soap-client"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-client/"
description: "SOAP::Client – exists purely as a superclass for client classes declared by the various SOAP::Lite transport modules."
---

<p>SOAP::Client – exists purely as a superclass for client classes declared by the various SOAP::Lite transport modules.</p> <h2>DESCRIPTION</h2>
<p>The SOAP::Client class exists purely as a superclass for client classes declared by the various SOAP::Lite transport modules. The methods it provides are all simple accessors; they return the current value when called with no arguments or set the attribute value and return the object reference when called with an argument. These attributes include:</p> <h2>METHODS</h2>
<dl> 
<dt>code, message, status</dt> 
<dd>Stores the response code, message, and status from the most-recent send attempt. For some protocols, such as FTP, the same value is used for all three because of the lack of finer-grained detail (the default is to ensure that all three attributes contain data, even if redundant). Other protocols (such as HTTP) have distinct values in each.</dd> 
<dt>endpoint</dt> 
<dd>Identifies the current endpoint to which messages are being sent. This should match the value of the transport method from the SOAP::Transport class, but setting this doesn't propagate to the transport object. It is better to use the transport object (or the shortcut via the SOAP::Lite object itself) when setting this.</dd> 
<dt>is_success</dt> 
<dd>The success or failure of the most-recent transmission is noted here as a boolean value.</dd> 
<dt>options</dt> 
<dd>The options attribute keeps a hash-table reference of additional options and their values. At present, only one option is used by any of the transport modules:</dd>
</dl> <dl> 
<dt>compress_threshold</dt> 
<dd>The value of this option should be a numerical value. If set, and if the Compress::Zlib library is available, messages whose size in bytes exceeds this value will be compressed before sending. Both ends of the conversation must have it enabled.</dd>
</dl> <p>Other options may be defined using this mechanism. Note that setting the options using this accessor requires a full hash reference be passed. To set just one or a few values, consider retrieving the current reference value and using it to set the key(s).</p> <h2>SEE ALSO</h2>
<p>SOAP::Server</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Special thanks to O'Reilly publishing which has graciously allowed SOAP::Lite to republish and redistribute large excerpts from <i>Programming Web Services with Perl</i>, mainly the SOAP::Lite reference found in Appendix B.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2004 Paul Kulchenko. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<p>Paul Kulchenko (paulclinger@yahoo.com)</p>
<p>Randy J. Ray (rjray@blackperl.com)</p>
<p>Byrne Reese (byrne@majordojo.com)</p>
