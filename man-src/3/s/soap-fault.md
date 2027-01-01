---
title: "SOAP::Fault(3)"
name: "soap-fault"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-fault/"
description: "SOAP::Fault – encapsulates SOAP faults prior to their serialization or after their deserialization"
---

<p>SOAP::Fault – encapsulates SOAP faults prior to their serialization or after their deserialization</p> <h2>DESCRIPTION</h2>
<p>This class encapsulates SOAP faults prior to their serialization or after their deserialization. The methods available are a constructor and four accessors. Each accessor creates an object on demand, just as the other classes do, when called as a static method. Like other accessors in the SOAP::Lite package, they return the object itself when setting the attribute.</p> <h2>GENERATING A SOAP FAULT</h2>
<p>To generate a SOAP Fault simply issue a Perl die command on the server side as you might normally. The SOAP processor will intercept the die command and return a SOAP Fault, using the string passed to the die command as the faultstring, to the client making the call. If you require having more control over the SOAP Fault returned to the client, then simply pass a SOAP::Fault object to the die command and the SOAP processor will behave accordingly. For example:</p>

<pre>  die SOAP::Fault-&gt;faultcode('Server.Custom') # will be qualified
                 -&gt;faultstring('Died in server method')
                 -&gt;faultdetail(bless {code =&gt; 1} =&gt; 'BadError')
                 -&gt;faultactor('http://www.soaplite.com/custom');
</pre> <h2>METHODS</h2>
<dl> 
<dt>new(optional data)</dt> 
<dd> <pre>    $fault = SOAP::Fault-&gt;new(faultcode =&gt; 'Server');
    </pre> <p>Explicitly creates a new SOAP::Fault object. Any of the four attributes represented next by accessor methods may be passed in the argument list with values immediately following their attribute name.</p> </dd> 
<dt>faultcode(optional value)</dt> 
<dd> <pre>    $fault-&gt;faultcode('MethodUnknown');
    </pre> <p>Returns the current fault code or sets it if a value is given.</p> </dd> 
<dt>faultstring(optional value)</dt> 
<dd> <pre>    $fault-&gt;faultstring(&quot;There is no $method here&quot;);
    </pre> <p>Returns or sets the fault string.</p> </dd> 
<dt>faultactor(optional value)</dt> 
<dd> <pre>    $fault-&gt;faultcode($header-&gt;actor);
    </pre> <p>Returns or sets the fault-actor element. Note that the actor isn't always required in a SOAP fault.</p> </dd> 
<dt>faultdetail(optional value)</dt> 
<dd> <pre>    $fault-&gt;faultcode(bless { proxy =&gt; $ip }, 'Err');
    </pre> <p>Returns or sets the fault's detail element. Like the actor, this isn't always a required element. Note that fault detail content in a message is represented as tag blocks. Thus, the values passed to this accessor when setting the value are either SOAP::Data objects, or more general blessed hash references.</p> </dd>
</dl>
<p>In addition to these methods, the SOAP::Fault package also provides detail as an alias for faultdetail. The former is the actual name of the element with SOAP faults, but the latter name is less ambiguous when regarded with the rest of the SOAP::Lite package. Objects of this class also have a special stringification enabled. If an object is printed or otherwise stringified, the value produced is faultcode: faultstring, with the attribute values of the object.</p> <h2>SEE ALSO</h2>
<p>SOAP::Data, SOAP::Header, SOAP::SOM</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Special thanks to O'Reilly publishing which has graciously allowed SOAP::Lite to republish and redistribute large excerpts from <i>Programming Web Services with Perl</i>, mainly the SOAP::Lite reference found in Appendix B.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2004 Paul Kulchenko. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<p>Paul Kulchenko (paulclinger@yahoo.com)</p>
<p>Randy J. Ray (rjray@blackperl.com)</p>
<p>Byrne Reese (byrne@majordojo.com)</p>
