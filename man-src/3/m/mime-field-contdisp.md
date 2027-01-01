---
title: "MIME::Field::ContDisp(3)"
name: "mime-field-contdisp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-field-contdisp/"
description: "MIME::Field::ContDisp – a \"Content-disposition\" field"
---

<p>MIME::Field::ContDisp – a &quot;Content-disposition&quot; field</p> <h2>DESCRIPTION</h2>
<p>A subclass of Mail::Field.</p>
<p><i>Don't use this class directly... its name may change in the future!</i> Instead, ask Mail::Field for new instances based on the field name!</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Field;
    use MIME::Head;
    # Create an instance from some text:
    $field = Mail::Field-&gt;new('Content-disposition', $text);
    # Inline or attachment?
    $type = $field-&gt;type;
    # Recommended filename?
    $filename = $field-&gt;filename;</code></pre><h2>SEE ALSO</h2>
<p>MIME::Field::ParamVal, Mail::Field</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>), ZeeGee Software Inc (<i>http://www.zeegee.com</i>). Dianne Skoll (dianne@skoll.ca)</p>
