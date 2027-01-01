---
title: "MIME::Field::ConTraEnc(3)"
name: "mime-field-contraenc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-field-contraenc/"
description: "MIME::Field::ConTraEnc – a \"Content-transfer-encoding\" field"
---

<p>MIME::Field::ConTraEnc – a &quot;Content-transfer-encoding&quot; field</p> <h2>DESCRIPTION</h2>
<p>A subclass of Mail::Field.</p>
<p><i>Don't use this class directly... its name may change in the future!</i> Instead, ask Mail::Field for new instances based on the field name!</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Field;
    use MIME::Head;
    # Create an instance from some text:
    $field = Mail::Field-&gt;new('Content-transfer-encoding', '7bit');
    # Get the encoding.
    #    Possible values: 'binary', '7bit', '8bit', 'quoted-printable',
    #    'base64' and '' (unspecified).  Note that there can't be a
    #    single default for this, since it depends on the content type!
    $encoding = $field-&gt;encoding;</code></pre><h2>SEE ALSO</h2>
<p>MIME::Field::ParamVal, Mail::Field</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>), ZeeGee Software Inc (<i>http://www.zeegee.com</i>). Dianne Skoll (dianne@skoll.ca)</p>
