---
title: "MIME::Field::ParamVal(3)"
name: "mime-field-paramval"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-field-paramval/"
description: "MIME::Field::ParamVal – subclass of Mail::Field, for structured MIME fields"
---

<p>MIME::Field::ParamVal – subclass of Mail::Field, for structured MIME fields</p> <h2>SYNOPSIS</h2>
<pre><code>    # Create an object for a content-type field:
    $field = new Mail::Field 'Content-type';
    # Set some attributes:
    $field-&gt;param('_'        =&gt; 'text/html');
    $field-&gt;param('charset'  =&gt; 'us-ascii');
    $field-&gt;param('boundary' =&gt; '---ABC---');
    # Same:
    $field-&gt;set('_'        =&gt; 'text/html',
                'charset'  =&gt; 'us-ascii',
                'boundary' =&gt; '---ABC---');
    # Get an attribute, or undefined if not present:
    print "no id!"  if defined($field-&gt;param('id'));
    # Same, but use empty string for missing values:
    print "no id!"  if ($field-&gt;paramstr('id') eq '');
    # Output as string:
    print $field-&gt;stringify, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This is an abstract superclass of most MIME fields. It handles fields with a general syntax like this:</p>

<pre>    Content-Type: Message/Partial;
        number=2; total=3;
        id=&quot;oc=jpbe0M2Yt4s@thumper.bellcore.com&quot;
</pre>
<p>Comments are supported <i>between</i> items, like this:</p>

<pre>    Content-Type: Message/Partial; (a comment)
        number=2  (another comment) ; (yet another comment) total=3;
        id=&quot;oc=jpbe0M2Yt4s@thumper.bellcore.com&quot;
</pre> <h2>PUBLIC INTERFACE</h2>
<dl> 
<dt>set [\%PARAMHASH | KEY=&gt;VAL,...,KEY=&gt;VAL]</dt> 
<dd><i>Instance method.</i> Set this field. The paramhash should contain parameter names in <i>all lowercase</i>, with the special &quot;_&quot; parameter name signifying the &quot;default&quot; (unnamed) parameter for the field:  <pre>   # Set up to be...
   #
   #     Content-type: Message/Partial; number=2; total=3; id=&quot;ocj=pbe0M2&quot;
   #
   $conttype-&gt;set('_'       =&gt; 'Message/Partial',
                  'number'  =&gt; 2,
                  'total'   =&gt; 3,
                  'id'      =&gt; &quot;ocj=pbe0M2&quot;);
    </pre> <p>Note that a single argument is taken to be a <i>reference</i> to a paramhash, while multiple args are taken to be the elements of the paramhash themselves.</p> <p>Supplying undef for a hashref, or an empty set of values, effectively clears the object.</p> <p>The self object is returned.</p> </dd> 
<dt>parse_params STRING</dt> 
<dd><i>Class/instance utility method.</i> Extract parameter info from a structured field, and return it as a hash reference. For example, here is a field with parameters:  <pre>    Content-Type: Message/Partial;
        number=2; total=3;
        id=&quot;oc=jpbe0M2Yt4s@thumper.bellcore.com&quot;
    </pre> <p>Here is how you'd extract them:</p>  <pre>    $params = $class-&gt;parse_params('content-type');
    if ($$params{'_'} eq 'message/partial') {
        $number = $$params{'number'};
        $total  = $$params{'total'};
        $id     = $$params{'id'};
    }
    </pre> <p>Like field names, parameter names are coerced to lowercase. The special '_' parameter means the default parameter for the field.</p> <p><b>NOTE:</b> This has been provided as a public method to support backwards compatibility, but you probably shouldn't use it.</p> </dd> 
<dt>parse STRING</dt> 
<dd><i>Class/instance method.</i> Parse the string into the instance. Any previous information is wiped. The self object is returned. <p>May also be used as a constructor.</p> </dd> 
<dt>param PARAMNAME,[VALUE]</dt> 
<dd><i>Instance method.</i> Return the given parameter, or undef if it isn't there. With argument, set the parameter to that VALUE. The PARAMNAME is case-insensitive. A &quot;_&quot; refers to the &quot;default&quot; parameter.</dd> 
<dt>paramstr PARAMNAME,[VALUE]</dt> 
<dd><i>Instance method.</i> Like <b>param()</b>: return the given parameter, or <i>empty</i> if it isn't there. With argument, set the parameter to that VALUE. The PARAMNAME is case-insensitive. A &quot;_&quot; refers to the &quot;default&quot; parameter.</dd> 
<dt>stringify</dt> 
<dd><i>Instance method.</i> Convert the field to a string, and return it.</dd> 
<dt>tag</dt> 
<dd><i>Instance method, abstract.</i> Return the tag for this field.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Mail::Field</p>
