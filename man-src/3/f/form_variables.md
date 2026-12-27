---
title: "form_variables(3)"
name: "form_variables"
section: "3"
letter: "f"
url: "/docs/linux/man/3-form_variables/"
description: "TYPE_ALNUM, TYPE_ALPHA, TYPE_ENUM, TYPE_INTEGER, TYPE_IPV4, TYPE_NUMERIC, TYPE_REGEXP – form system global variables"
---

<p><b>TYPE_ALNUM</b>, <b>TYPE_ALPHA</b>, <b>TYPE_ENUM</b>, <b>TYPE_INTEGER</b>, <b>TYPE_IPV4</b>, <b>TYPE_NUMERIC</b>, <b>TYPE_REGEXP</b> - form system global variables</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
FIELDTYPE * TYPE_ALNUM;
FIELDTYPE * TYPE_ALPHA;
FIELDTYPE * TYPE_ENUM;
FIELDTYPE * TYPE_INTEGER;
FIELDTYPE * TYPE_IPV4;
FIELDTYPE * TYPE_NUMERIC;
FIELDTYPE * TYPE_REGEXP;</code></pre><h2>DESCRIPTION</h2>
<p>These are building blocks for the form library, defining fields that can be created using the <b>fieldtype</b>(3FORM) functions. Each provides functions for field- and character-validation, according to the given datatype.</p> <h3>TYPE_ALNUM</h3>
<p>This holds alphanumeric data.</p> <h3>TYPE_ALPHA</h3>
<p>This holds alphabetic data.</p> <h3>TYPE_ENUM</h3>
<p>This holds an enumerated type.</p> <h3>TYPE_INTEGER</h3>
<p>This holds a decimal integer.</p> <h3>TYPE_IPV4</h3>
<p>This holds an IPv4 internet address, e.g., &quot;127.0.0.1&quot;.</p> <h3>TYPE_NUMERIC</h3>
<p>This holds a decimal number, with optional sign and decimal point.</p> <h3>TYPE_REGEXP</h3>
<p>This holds a regular expression.</p> <h2>PORTABILITY</h2>
<p>The <b>TYPE_IPV4</b> variable is an extension not provided by older implementations of the form library.</p> <h2>SEE ALSO</h2>
<p><b>form</b>(3FORM)</p>
