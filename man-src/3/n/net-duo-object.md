---
title: "Net::Duo::Object(3)"
name: "net-duo-object"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-duo-object/"
description: "Net::Duo::Object – Helper base class for Duo objects"
---

<p>Net::Duo::Object – Helper base class for Duo objects</p> <h2>SYNOPSIS</h2>
<pre><code>    package Net::Duo::Admin::Token 1.00;
    use parent qw(Net::Duo::Object);
    sub fields {
        return {
            token_id =&gt; 'simple',
            type     =&gt; 'simple',
            serial   =&gt; 'simple',
            users    =&gt; 'Net::Duo::Admin::User',
        };
    }
    Net::Duo::Admin::Token-&gt;install_accessors;</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.14 or later and the modules HTTP::Request and HTTP::Response (part of HTTP::Message), JSON, LWP (also known as libwww-perl), Perl6::Slurp, Sub::Install, and URI::Escape (part of URI), all of which are available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>The Duo API contains a variety of objects, represented as JSON objects with multiple fields. This objects often embed other objects inside them. To provide a nice Perl API with getters, setters, and commit and delete methods on individual objects, we want to wrap these Duo REST API objects in Perl classes.</p>
<p>This module serves as a base class for such objects and does the dirty work of constructing an object from decoded JSON data and building the accessors automatically from a field specification.</p>
<p>This class should normally be considered an internal implementation detail of the Net::Duo API. Only developers of the Net::Duo modules should need to worry about it. Callers can use other Net::Duo API objects without knowing anything about how this class works.</p> <h2>FIELD SPECIFICATION</h2>
<p>Any class that wants to use Net::Duo::Object to construct itself must provide a field specification. This is a data structure that describes all the data fields in that object. It is used by the generic Net::Duo::Object constructor to build the Perl data structure for an object, and by the <b>install_accessors()</b> class method to create the accessors for the class.</p>
<p>The client class must provide a class method named <b>_fields()</b> that returns a reference to a hash. The keys of the hash are the field names of the data stored in an object of that class. The values specify the type of data stored in that field. Each value may be either a simple string or a reference to an array, in which case the first value is the type and the remaining values are flags. The types must be chosen from the following:</p>
<dl> 
<dt>&quot;array&quot;</dt> 
<dd>An array of simple text, number, or boolean values.</dd> 
<dt>&quot;simple&quot;</dt> 
<dd>A simple text, number, or boolean field,</dd> 
<dt><i>class</i></dt> 
<dd>The name of a class. This field should then contain an array of zero or more instances of that class, and the constructor for that class will be called with the resulting structures.</dd>
</dl>
<p>The flags must be chosen from the following:</p>
<dl> 
<dt>&quot;boolean&quot;</dt> 
<dd>This is a boolean field. Convert all values to &quot;true&quot; or &quot;false&quot; before sending the data to Duo. Only makes sense with a field of type &quot;simple&quot;.</dd> 
<dt>&quot;set&quot;</dt> 
<dd>Generate a setter for this field. <b>install_accessors()</b> will, in addition to adding a method to retrieve the value, will add a method named after the field but prefixed with &quot;set_&quot; that will set the value of that field and remember that it's been changed locally. Changed fields will then be pushed back to Duo via the <b>commit()</b> method.</dd> 
<dt>&quot;zero_or_one&quot;</dt> 
<dd>This is a boolean field that wants values of 0 or 1. Convert all values to 1 or 0 before sending the data to Duo. Only makes sense with a field of type &quot;simple&quot;.</dd>
</dl> <h2>CLASS METHODS</h2>
<dl> 
<dt>create(DUO, URI, DATA)</dt> 
<dd>A general constructor for creating a new object in Duo. Takes a Net::Duo object, the URI of the REST endpoint for object creation, and a reference to a hash of object data. This method should be overridden by subclasses to provide the URI and only expose the DUO and DATA arguments to the caller. Returns the newly-blessed object containing the data returned by Duo.</dd> 
<dt><b>install_accessors()</b></dt> 
<dd>Using the field specification, creates accessor functions for each data field that return copies of the data stored in that field, or undef if there is no data.</dd> 
<dt>new(DUO, DATA)</dt> 
<dd>A general constructor for Net::Duo objects. Takes a Net::Duo object and a reference to a hash, which contains the data for an object of the class being constructed. Using the field specification for that class, the data will be copied out of the object into a Perl data structure, converting nested objects to other Net::Duo objects as required.</dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>commit(URI)</dt> 
<dd>A general method for committing changes to an object to Duo. Takes the URI of the REST endpoint for object modification. This method should be overridden by subclasses to provide the URI and only expose an argument-less method. <p>After <b>commit()</b>, the internal representation of the object will be refreshed to match the new data returned by the Duo API for that object. Therefore, other fields of the object may change after <b>commit()</b> if some other user has changed other, unrelated fields in the object.</p> <p>It's best to think of this method as a synchronize operation: changed data is written back, overwriting what's in Duo, and unchanged data may be overwritten by whatever is currently in Duo, if it is different.</p> </dd> 
<dt><b>json()</b></dt> 
<dd>Convert the data stored in the object to JSON and return the results. The resulting JSON should match the JSON that one would get back from the Duo web service when retrieving the same object (plus any changes made locally to the object via set_*() methods). This is primarily intended for debugging dumps or for passing Duo objects to other systems via further JSON APIs.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Copyright 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>Net::Duo</p>
<p>This module is part of the Net::Duo distribution. The current version of Net::Duo is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/net-duo/&gt;.</p>
