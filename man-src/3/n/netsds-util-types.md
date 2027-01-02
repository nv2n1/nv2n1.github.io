---
title: "NetSDS::Util::Types(3)"
name: "netsds-util-types"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-util-types/"
description: "NetSDS::Util::Types – type checking routines"
---

<p>NetSDS::Util::Types – type checking routines</p> <h2>SYNOPSIS</h2>
<pre><code>        use NetSDS::Util::Types;
        # Check if variable contains integer value
        if (is_int($var)) {
                $var++;
        } else {
                print "Value is not integer!";
        }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetSDS::Util::Types&quot; module contains functions for checking data for being of exact data types.</p> <h2>EXPORTED FUNCTIONS</h2>
<dl> 
<dt><b>is_int($var)</b> - check if parameter is integer</dt> 
<dd>Check if given parameter is integer</dd> 
<dt><b>is_float([...])</b> - check if parameter is float number</dt> 
<dd>Check if given parameter is float number</dd> 
<dt><b>is_date([...])</b> - check if parameter is date string</dt> 
<dd>Return 1 if parameter is date string</dd> 
<dt><b>is_binary([...])</b> - check for binary content</dt> 
<dd>Return 1 if parameter is non text.</dd> 
<dt><b>is_ref_scalar($ref)</b> - check if reference to scalar value</dt> 
<dd>Return true if parameter is a scalar reference.  <pre>        my $var = 'Scalar string';
        if (is_ref_scalar(\$var)) {
                print &quot;It's scalar value&quot;;
        }
    </pre> </dd> 
<dt><b>is_ref_array($ref)</b> - check if reference to array</dt> 
<dd>Return true if parameter is an array reference.</dd> 
<dt><b>is_ref_hash($ref)</b> - check if hashref</dt> 
<dd>Return true if parameter is a hash reference.</dd> 
<dt><b>is_ref_code($ref)</b> - check if code reference</dt> 
<dd>Return true if parameter is a code reference.</dd> 
<dt><b>is_ref_obj($ref, [$class_name])</b> - check if blessed object</dt> 
<dd>Return true if parameter is an object.</dd>
</dl> <h2>EXAMPLES</h2>
<p>None</p> <h2>BUGS</h2>
<p>None</p> <h2>TODO</h2>
<p>Add more functions.</p> <h2>SEE ALSO</h2>
<p>None.</p> <h2>AUTHORS</h2>
<p>Valentyn Solomko &lt;pere@pere.org.ua&gt;</p>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p>
