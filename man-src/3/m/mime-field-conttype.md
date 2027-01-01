---
title: "MIME::Field::ContType(3)"
name: "mime-field-conttype"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-field-conttype/"
description: "MIME::Field::ContType – a \"Content-type\" field"
---

<p>MIME::Field::ContType – a &quot;Content-type&quot; field</p> <h2>DESCRIPTION</h2>
<p>A subclass of Mail::Field.</p>
<p><i>Don't use this class directly... its name may change in the future!</i> Instead, ask Mail::Field for new instances based on the field name!</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Field;
    use MIME::Head;
    # Create an instance from some text:
    $field = Mail::Field-&gt;new('Content-type',
                              'text/HTML; charset="US-ASCII"');
    # Get the MIME type, like 'text/plain' or 'x-foobar'.
    # Returns 'text/plain' as default, as per RFC 2045:
    my ($type, $subtype) = split('/', $field-&gt;type);
    # Get generic information:
    print $field-&gt;name;
    # Get information related to "message" type:
    if ($type eq 'message') {
        print $field-&gt;id;
        print $field-&gt;number;
        print $field-&gt;total;
    }
    # Get information related to "multipart" type:
    if ($type eq 'multipart') {
        print $field-&gt;boundary;            # the basic value, fixed up
        print $field-&gt;multipart_boundary;  # empty if not a multipart message!
    }
    # Get information related to "text" type:
    if ($type eq 'text') {
        print $field-&gt;charset;      # returns 'us-ascii' as default
    }</code></pre><h2>PUBLIC INTERFACE</h2>
<dl> 
<dt>boundary</dt> 
<dd>Return the boundary field. The boundary is returned exactly as given in the &quot;Content-type:&quot; field; that is, the leading double-hyphen (&quot;--&quot;) is <i>not</i> prepended. <p>(Well, <i>almost</i> exactly... from RFC 2046:</p>  <pre>   (If a boundary appears to end with white space, the white space
   must be presumed to have been added by a gateway, and must be deleted.)
    </pre> <p>so we oblige and remove any trailing spaces.)</p> <p>Returns the empty string if there is no boundary, or if the boundary is illegal (e.g., if it is empty after all trailing whitespace has been removed).</p> </dd> 
<dt>multipart_boundary</dt> 
<dd>Like boundary(), except that this will also return the empty string if the message is not a multipart message. In other words, there's an automatic sanity check.</dd> 
<dt>type</dt> 
<dd>Try real hard to determine the content type (e.g., &quot;text/plain&quot;, &quot;image/gif&quot;, &quot;x-weird-type&quot;, which is returned in all-lowercase. <p>A happy thing: the following code will work just as you would want, even if there's no subtype (as in &quot;x-weird-type&quot;)... in such a case, the $subtype would simply be the empty string:</p>  <pre>    ($type, $subtype) = split('/', $head-&gt;mime_type);
    </pre> <p>If the content-type information is missing, it defaults to &quot;text/plain&quot;, as per RFC 2045:</p>  <pre>    Default RFC 2822 messages are typed by this protocol as plain text in
    the US-ASCII character set, which can be explicitly specified as
    &quot;Content-type: text/plain; charset=us-ascii&quot;.  If no Content-Type is
    specified, this default is assumed.
    </pre> <p><b>Note:</b> under the &quot;be liberal in what we accept&quot; principle, this routine no longer syntax-checks the content type. If it ain't empty, just downcase and return it.</p> </dd>
</dl> <h2>NOTES</h2>
<p>Since nearly all (if not all) parameters must have non-empty values to be considered valid, we just return the empty string to signify missing fields. If you need to get the <i>real</i> underlying value, use the inherited param() method (which returns undef if the parameter is missing).</p> <h2>SEE ALSO</h2>
<p>MIME::Field::ParamVal, Mail::Field</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>), ZeeGee Software Inc (<i>http://www.zeegee.com</i>). Dianne Skoll (dianne@skoll.ca)</p>
