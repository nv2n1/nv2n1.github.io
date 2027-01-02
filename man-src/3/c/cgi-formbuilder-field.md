---
title: "CGI::FormBuilder::Field(3)"
name: "cgi-formbuilder-field"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-formbuilder-field/"
description: "CGI::FormBuilder::Field – Base class for FormBuilder fields"
---

<p>CGI::FormBuilder::Field – Base class for FormBuilder fields</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI::FormBuilder::Field;
    # delegated straight from FormBuilder
    my $f = CGI::FormBuilder::Field-&gt;new($form, name =&gt; 'whatever');
    # attribute functions
    my $n = $f-&gt;name;         # name of field
    my $n = "$f";             # stringify to $f-&gt;name
    my $t = $f-&gt;type;         # auto-type
    my @v = $f-&gt;value;        # auto-stickiness
    my @o = $f-&gt;options;      # options, aligned and sorted
    my $l = $f-&gt;label;        # auto-label
    my $h = $f-&gt;tag;          # field XHTML tag (name/type/value)
    my $s = $f-&gt;script;       # per-field JS validation script
    my $m = $f-&gt;message;      # error message if invalid
    my $m = $f-&gt;jsmessage;    # JavaScript error message
    my $r = $f-&gt;required;     # required?
    my $k = $f-&gt;validate;     # run validation check
    my $v = $f-&gt;tag_value;    # value in tag (stickiness handling)
    my $v = $f-&gt;cgi_value;    # CGI value if any
    my $v = $f-&gt;def_value;    # manually-specified value
    $f-&gt;field(opt =&gt; 'val');  # FormBuilder field() call</code></pre><h2>DESCRIPTION</h2>
<p>This module is internally used by <b>FormBuilder</b> to create and maintain field information. Usually, you will not want to directly access this set of data structures. However, one big exception is if you are going to micro-control form rendering. In this case, you will need to access the field objects directly.</p>
<p>To do so, you will want to loop through the fields in order:</p>

<pre>    for my $field ($form-&gt;field) {
        # $field holds an object stringified to a field name
        if ($field =~ /_date$/) {
            $field-&gt;sticky(0);  # clear CGI value
            print &quot;Enter $field here:&quot;, $field-&gt;tag;
        } else {
            print $field-&gt;label, ': ', $field-&gt;tag;
        }
    }
</pre>
<p>As illustrated, each $field variable actually holds a stringifiable object. This means if you print them out, you will get the field name, allowing you to check for certain fields. However, since it is an object, you can then run accessor methods directly on that object.</p>
<p>The most useful method is tag(). It generates the HTML input tag for the field, including all option and type handling, and returns a string which you can then print out or manipulate appropriately.</p>
<p>Second to this method is the &quot;script&quot; method, which returns the appropriate JavaScript validation routine for that field. This is useful at the top of your form rendering, when you are printing out the leading &quot;&lt;head&gt;&quot; section of your HTML document. It is called by the $form method of the same name.</p>
<p>The following methods are provided for each $field object.</p> <h2>METHODS</h2> <h3>new($form, %args)</h3>
<p>This creates a new $field object. The first argument must be a reference to the top-level $form object, for callbacks. The remaining arguments should be hash, of which one &quot;key/value&quot; pair must specify the &quot;name&quot; of the field. Normally you should not touch this method. Ever.</p> <h3>field(%args)</h3>
<p>This is a delegated field call. This is how <b>FormBuilder</b> tweaks its fields. Once you have a $field object, you call this method the exact same way that you would call the main field() method, minus the field name. Again you should use the top-level call instead.</p> <h3>inflate($subref)</h3>
<p>This sets the inflate attribute: subroutine reference used to inflate values returned by <b>value()</b> into objects or whatever you want. If no parameter, returns the inflate subroutine reference that is set. For example:</p>

<pre> use DateTime::Format::Strptime;
 my $date_format = DateTime::Format::Strptime-&gt;new(
    pattern   =&gt; '%D',    # for MM/DD/YYYY american dates
    locale    =&gt; 'en_US',
    time_zone =&gt; 'America/Los_Angeles',
 );
 $field-&gt;inflate( sub { return $date_format-&gt;format_datetime(shift) } );
</pre> <h3>invalid</h3>
<p>This returns the opposite value that validate() would return, with some extra magic that keeps state for form rendering purposes.</p> <h3><b>jsfunc()</b></h3>
<p>Returns the appropriate JavaScript validation code (see above).</p> <h3>label($str)</h3>
<p>This sets and returns the field's label. If unset, it will be generated from the name of the field.</p> <h3>tag($type)</h3>
<p>Returns an XHTML form input tag (see above). By default it renders the tag based on the type set from the top-level field method:</p>

<pre>    $form-&gt;field(name =&gt; 'poetry', type =&gt; 'textarea');
</pre>
<p>However, if you are doing custom rendering you can override this temporarily by passing in the type explicitly. This is usually not useful unless you have a custom rendering module that forcibly overrides types for certain fields.</p> <h3>type($type)</h3>
<p>This sets and returns the field's type. If unset, it will automatically generate the appropriate field type, depending on the number of options and whether multiple values are allowed:</p>

<pre>    Field options?
        No = text (done)
        Yes:
            Less than 'selectnum' setting?
                No = select (done)
                Yes:
                    Is the 'multiple' option set?
                    Yes = checkbox (done)
                    No:
                        Have just one single option?
                            Yes = checkbox (done)
                            No = radio (done)
</pre>
<p>For an example, view the inside guts of this module.</p> <h3>validate($pattern)</h3>
<p>This returns 1 if the field passes the validation pattern(s) and &quot;required&quot; status previously set via <b>required()</b> and (possibly) the top-level <b>new()</b> call in FormBuilder. Usually running per-field <b>validate()</b> calls is not what you want. Instead, you want to run the one on $form, which in turn calls each individual field's and saves some temp state.</p> <h3>value($val)</h3>
<p>This sets the field's value. It also returns the appropriate value: CGI if set, otherwise the manual default value. Same as using field() to retrieve values.</p> <h3><b>tag_value()</b></h3>
<p>This obeys the &quot;sticky&quot; flag to give a different interpretation of CGI values. <b>Use this to get the value if generating your own tag.</b> Otherwise, ignore it completely.</p> <h3><b>cgi_value()</b></h3>
<p>This always returns the CGI value, regardless of &quot;sticky&quot;.</p> <h3><b>def_value()</b></h3>
<p>This always returns the default value, regardless of &quot;sticky&quot;.</p> <h3><b>tag_name()</b></h3>
<p>This returns the tag name of the current item. This was added so you could subclass, say, &quot;CGI::FormBuilder::Field::select&quot; and change the HTML tag to &quot;&lt;b:select&gt;&quot; instead. This is an experimental feature and subject to change wildly (suggestions welcome).</p> <h3>accessors</h3>
<p>In addition to the above methods, accessors are provided for directly manipulating values as if from a field() call:</p>

<pre>    Accessor                Same as...                        
    ----------------------- -----------------------------------
    $f-&gt;force(0|1)          $form-&gt;field(force =&gt; 0|1)
    $f-&gt;options(\@opt)      $form-&gt;field(options =&gt; \@opt)
    $f-&gt;multiple(0|1)       $form-&gt;field(multiple =&gt; 0|1)
    $f-&gt;message($mesg)      $form-&gt;field(message =&gt; $mesg)
    $f-&gt;jsmessage($mesg)    $form-&gt;field(jsmessage =&gt; $mesg)
    $f-&gt;jsclick($code)      $form-&gt;field(jsclick =&gt; $code)
    $f-&gt;sticky(0|1)         $form-&gt;field(sticky =&gt; 0|1);
    $f-&gt;force(0|1)          $form-&gt;field(force =&gt; 0|1);
    $f-&gt;growable(0|1)       $form-&gt;field(growable =&gt; 0|1);
    $f-&gt;other(0|1)          $form-&gt;field(other =&gt; 0|1);
</pre> <h2>SEE ALSO</h2>
<p>CGI::FormBuilder</p> <h2>REVISION</h2>
<p>$Id: Field.pm 100 2007-03-02 18:13:13Z nwiger $</p> <h2>AUTHOR</h2>
<p>Copyright (c) Nate Wiger &lt;http://nateware.com&gt;. All Rights Reserved.</p>
<p>This module is free software; you may copy this under the terms of the GNU General Public License, or the Artistic License, copies of which should have accompanied your Perl kit.</p>
