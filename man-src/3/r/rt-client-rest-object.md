---
title: "RT::Client::REST::Object(3)"
name: "rt-client-rest-object"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rt-client-rest-object/"
description: "RT::Client::REST::Object – base class for RT objects"
---

<p>RT::Client::REST::Object – base class for RT objects</p> <h2>VERSION</h2>
<p>version 0.73</p> <h2>SYNOPSIS</h2>
<pre><code>  # Create a new type
  package RT::Client::REST::MyType;
  use parent qw(RT::Client::REST::Object);
  sub _attributes {{
    myattribute =&gt; {
      validation =&gt; {
        type =&gt; SCALAR,
      },
    },
  }}
  sub rt_type { "mytype" }
  1;</code></pre><h2>DESCRIPTION</h2>
<p>The RT::Client::REST::Object module is a superclass providing a whole bunch of class and object methods in order to streamline the development of RT's REST client interface.</p> <h2>ATTRIBUTES</h2>
<p>Attributes are defined by method &quot;_attributes&quot; that should be defined in your class. This method returns a reference to a hash whose keys are the attributes. The values of the hash are attribute settings, which are as follows:</p>
<dl> 
<dt>list</dt> 
<dd>If set to true, this is a list attribute. See &quot;LIST ATTRIBUTE PROPERTIES&quot; below.</dd> 
<dt>validation</dt> 
<dd>A hash reference. This is passed to validation routines when associated mutator is called. See Params::Validate for reference.</dd> 
<dt>rest_name</dt> 
<dd>This specifies this attribute's REST name. For example, attribute &quot;final_priority&quot; corresponds to RT REST's &quot;FinalPriority&quot;. This option may be omitted if the two only differ in first letter capitalization.</dd> 
<dt>form2value</dt> 
<dd>Convert form value (one that comes from the server) into attribute-digestible format.</dd> 
<dt>value2form</dt> 
<dd>Convert value into REST form format.</dd>
</dl>
<p>Example:</p>

<pre>  sub _attributes {{
    id  =&gt; {
        validation  =&gt; {
            type    =&gt; SCALAR,
            regex   =&gt; qr/^\d+$/,
        },
        form2value  =&gt; sub {
            shift =~ m~^ticket/(\d+)$~i;
            return $1;
        },
        value2form  =&gt; sub {
            return 'ticket/' . shift;
        },
    },
    admin_cc        =&gt; {
        validation  =&gt; {
            type    =&gt; ARRAYREF,
        },
        list        =&gt; 1,
        rest_name   =&gt; 'AdminCc',
    },
  }}
</pre> <h2>LIST ATTRIBUTE PROPERTIES</h2>
<p>List attributes have the following properties:</p>
<ul> <li>When called as accessors, return a list of items</li> <li>When called as mutators, only accept an array reference</li> <li>Convenience methods &quot;add_attr&quot; and &quot;delete_attr&quot; are available. For example:  <pre>  # Get the list
  my @requestors = $ticket-&gt;requestors;
  # Replace with a new list
  $ticket-&gt;requestors( [qw(dude@localhost)] );
  # Add some random guys to the current list
  $ticket-&gt;add_requestors('randomguy@localhost', 'evil@local');
    </pre> </li>
</ul> <h2>SPECIAL ATTRIBUTES</h2>
<p><b>id</b> and <b>parent_id</b> are special attributes. They are used by various DB-related methods and are especially relied upon by:</p>
<dl> 
<dt>autostore</dt> 
 
<dt>autosync</dt> 
 
<dt>autoget</dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Constructor</dd> 
<dt>_generate_methods</dt> 
<dd>This class method generates accessors and mutators based on <b>_attributes</b> method which your class should provide. For items that are lists, 'add_' and 'delete_' methods are created. For instance, the following two attributes specified in <b>_attributes</b> will generate methods 'creator', 'cc', 'add_cc', and 'delete_cc':  <pre>  creator =&gt; {
    validation =&gt; { type =&gt; SCALAR },
  },
  cc =&gt; {
    list =&gt; 1,
    validation =&gt; { type =&gt; ARRAYREF },
  },
    </pre> </dd> 
<dt>_mark_dirty($attrname)</dt> 
<dd>Mark an attribute as dirty.</dd> 
<dt>_dirty</dt> 
<dd>Return the list of dirty attributes.</dd> 
<dt>_mark_dirty_cf($attrname)</dt> 
<dd>Mark an custom flag as dirty.</dd> 
<dt>_dirty_cf</dt> 
<dd>Return the list of dirty custom flags.</dd> 
<dt>to_form($all)</dt> 
<dd>Convert the object to 'form' (used by REST protocol). This is done based on <b>_attributes</b> method. If $all is true, create a form from all of the object's attributes and custom flags, otherwise use only dirty (see <b>_dirty</b> method) attributes and custom flags. Defaults to the latter.</dd> 
<dt>from_form</dt> 
<dd>Set object's attributes from form received from RT server.</dd> 
<dt>param($name, $value)</dt> 
<dd>Set an arbitrary parameter.</dd> 
<dt>cf([$name, [$value]])</dt> 
<dd>Given no arguments, returns the list of custom field names. With one argument, returns the value of custom field $name. With two arguments, sets custom field $name to $value. Given a reference to a hash, uses it as a list of custom fields and their values, returning the new list of all custom field names.</dd> 
<dt>rt</dt> 
<dd>Get or set the 'rt' object, which should be of type RT::Client::REST.</dd>
</dl> <h2>DB METHODS</h2>
<p>The following are methods that have to do with reading, creating, updating, and searching objects.</p>
<dl> 
<dt>count</dt> 
<dd>Takes the same arguments as search() but returns the actual count of the found items. Throws the same exceptions.</dd> 
<dt>retrieve</dt> 
<dd>Retrieve object's attributes. Note that 'id' attribute must be set for this to work.</dd> 
<dt>search (%opts)</dt> 
<dd>This method is used for searching objects. It returns an object of type RT::Client::REST::SearchResult, which can then be used to process results. %opts is a list of key-value pairs, which are as follows:</dd>
</dl> <dl> 
<dt>limits</dt> 
<dd>This is a reference to array containing hash references with limits to apply to the search (think SQL limits).</dd> 
<dt>orderby</dt> 
<dd>Specifies attribute to sort the result by (in ascending order).</dd> 
<dt>reverseorder</dt> 
<dd>If set to a true value, sorts by attribute specified by <b>orderby</b> in descending order.</dd>
</dl> <p>If the client cannot construct the query from the specified arguments, or if the server cannot make it out, &quot;RT::Client::REST::Object::InvalidSearchParametersException&quot; is thrown.</p> <dl> 
<dt>store</dt> 
<dd>Store the object. If 'id' is set, this is an update; otherwise, a new object is created and the 'id' attribute is set. Note that only changed (dirty) attributes are sent to the server.</dd>
</dl> <h2>CLASS METHODS</h2>
<dl> 
<dt>use_single_rt</dt> 
<dd>This method takes a single argument -- RT::Client::REST object and makes this class use it for all instantiations. For example:  <pre>  my $rt = RT::Client::REST-&gt;new(%args);
  # Make all tickets use this RT:
  RT::Client::REST::Ticket-&gt;use_single_rt($rt);
  # Now make all objects use it:
  RT::Client::REST::Object-&gt;use_single_rt($rt);
    </pre> </dd> 
<dt>use_autostore</dt> 
<dd>Turn <i>autostoring</i> on and off. <i>Autostoring</i> means that you do not have to explicitly call store() on an object - it will be called when the object goes out of scope.  <pre>  # Autostore tickets:
  RT::Client::REST::Ticket-&gt;use_autostore(1);
  my $ticket = RT::Client::REST::Ticket-&gt;new(%opts)-&gt;retrieve;
  $ticket-&gt;priority(10);
  # Don't have to call store().
    </pre> </dd> 
<dt>use_autoget</dt> 
<dd>Turn <i>autoget</i> feature on or off (off by default). When set to on, retrieve() will be automatically called from the constructor if it is called with that object's special attributes (see &quot;SPECIAL ATTRIBUTES&quot; above).  <pre>  RT::Client::Ticket-&gt;use_autoget(1);
  my $ticket = RT::Client::Ticket-&gt;new(id =&gt; 1);
  # Now all attributes are available:
  my $subject = $ticket-&gt;subject;
    </pre> </dd> 
<dt>use_autosync</dt> 
<dd>Turn <i>autosync</i> feature on or off (off by default). When set, every time an attribute is changed, store() method is invoked. This may be pretty expensive.</dd> 
<dt>be_transparent</dt> 
<dd>This turns on <b>autosync</b> and <b>autoget</b>. Transparency is a neat idea, but it may be expensive and slow. Depending on your circumstances, you may want a finer control of your objects. Transparency makes retrieve() and store() calls invisible:  <pre>  RT::Client::REST::Ticket-&gt;be_transparent($rt);
  my $ticket = RT::Client::REST::Ticket-&gt;new(id =&gt; $id); # retrieved
  $ticket-&gt;add_cc('you@localhost.localdomain'); # stored
  $ticket-&gt;status('stalled'); # stored
  # etc.
    </pre> <p>Do not forget to pass RT::Client::REST object to this method.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>RT::Client::REST::Ticket, RT::Client::REST::SearchResult.</p> <h2>AUTHOR</h2>
<p>Dean Hamstead &lt;dean@fragfest.com.au&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026, 2020 by Dmitri Tikhonov.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
