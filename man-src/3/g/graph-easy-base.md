---
title: "Graph::Easy::Base(3)"
name: "graph-easy-base"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-base/"
description: "Graph::Easy::Base – base class for Graph::Easy objects like nodes, edges etc"
---

<p>Graph::Easy::Base – base class for Graph::Easy objects like nodes, edges etc</p> <h2>SYNOPSIS</h2>
<pre><code>        package Graph::Easy::My::Node;
        use Graph::Easy::Base;
        @ISA = qw/Graph::Easy::Base/;</code></pre><h2>DESCRIPTION</h2>
<p>Used automatically and internally by Graph::Easy - should not be used directly.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<pre>        my $object = Graph::Easy::Base-&gt;new();
</pre>
<p>Create a new object, and call &quot;_init()&quot; on it.</p> <h3><b>error()</b></h3>
<pre>        $last_error = $object-&gt;error();
        $object-&gt;error($error);                 # set new messages
        $object-&gt;error('');                     # clear the error
</pre>
<p>Returns the last error message, or '' for no error.</p>
<p>When setting a new error message, &quot;$self-&gt;_croak($error)&quot; will be called unless &quot;$object-&gt;no_fatal_errors()&quot; is true.</p> <h3><b>error_as_html()</b></h3>
<pre>        my $error = $object-&gt;error_as_html();
</pre>
<p>Returns the same error message as <b>error()</b>, but properly escaped as HTML so it is safe to output to the client.</p> <h3><b>warn()</b></h3>
<pre>        $object-&gt;warn('Warning!');
</pre>
<p>Warn on STDERR with the given message.</p> <h3><b>no_fatal_errors()</b></h3>
<pre>        $object-&gt;no_fatal_errors(1);
</pre>
<p>Set the flag that determines whether setting an error message via &quot;error()&quot; is fatal, e.g. results in a call to &quot;_croak()&quot;.</p>
<p>A true value will make errors non-fatal. See also fatal_errors.</p> <h3><b>fatal_errors()</b></h3>
<pre>        $fatal = $object-&gt;fatal_errors();
        $object-&gt;fatal_errors(0);               # turn off
        $object-&gt;fatal_errors(1);               # turn on
</pre>
<p>Set/get the flag that determines whether setting an error message via &quot;error()&quot; is fatal, e.g. results in a call to &quot;_croak()&quot;.</p>
<p>A true value makes errors fatal.</p> <h3><b>catch_errors()</b></h3>
<pre>        my $catch_errors = $object-&gt;catch_errors();     # query
        $object-&gt;catch_errors(1);                       # enable
        $object-&gt;...();                                 # some error
        if ($object-&gt;error())
          {
          my @errors = $object-&gt;errors();               # retrieve
          }
</pre>
<p>Enable/disable catching of all error messages. When enabled, all previously caught error messages are thrown away, and from this poin on new errors are non-fatal and stored internally. You can retrieve these errors later with the <b>errors()</b> method.</p> <h3><b>catch_warnings()</b></h3>
<pre>        my $catch_warns = $object-&gt;catch_warnings();    # query
        $object-&gt;catch_warnings(1);                     # enable
        $object-&gt;...();                                 # some error
        if ($object-&gt;warning())
          {
          my @warnings = $object-&gt;warnings();           # retrieve
          }
</pre>
<p>Enable/disable catching of all warnings. When enabled, all previously caught warning messages are thrown away, and from this poin on new warnings are stored internally. You can retrieve these errors later with the <b>errors()</b> method.</p> <h3><b>catch_messages()</b></h3>
<pre>        # catch errors and warnings
        $object-&gt;catch_messages(1);
        # stop catching errors and warnings
        $object-&gt;catch_messages(0);
</pre>
<p>A true parameter is equivalent to:</p>

<pre>        $object-&gt;catch_warnings(1);
        $object-&gt;catch_errors(1);
</pre>
<p>See also: <b>catch_warnings()</b> and <b>catch_errors()</b> as well as <b>errors()</b> and <b>warnings()</b>.</p> <h3><b>errors()</b></h3>
<pre>        my @errors = $object-&gt;errors();
</pre>
<p>Return all error messages that occurred after <b>catch_messages()</b> was called.</p> <h3><b>warnings()</b></h3>
<pre>        my @warnings = $object-&gt;warnings();
</pre>
<p>Return all warning messages that occurred after <b>catch_messages()</b> or <b>catch_errors()</b> was called.</p> <h3><b>self()</b></h3>
<pre>        my $self = $object-&gt;self();
</pre>
<p>Returns the object itself.</p> <h3><b>class()</b></h3>
<pre>        my $class = $object-&gt;class();
</pre>
<p>Returns the full class name like &quot;node.cities&quot;. See also &quot;sub_class&quot;.</p> <h3><b>sub_class()</b></h3>
<pre>        my $sub_class = $object-&gt;sub_class();
</pre>
<p>Returns the sub class name like &quot;cities&quot;. See also &quot;class&quot;.</p> <h3><b>main_class()</b></h3>
<pre>        my $main_class = $object-&gt;main_class();
</pre>
<p>Returns the main class name like &quot;node&quot;. See also &quot;sub_class&quot;.</p> <h2>EXPORT</h2>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2008 by Tels &lt;http://bloodgate.com&gt;.</p>
<p>See the LICENSE file for more details.</p>
