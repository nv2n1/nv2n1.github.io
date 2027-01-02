---
title: "GD::Graph::Error(3)"
name: "gd-graph-error"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd-graph-error/"
description: "GD::Graph::Error – Error handling for GD::Graph classes"
---

<p>GD::Graph::Error – Error handling for GD::Graph classes</p> <h2>SYNOPSIS</h2>
<pre><code>use GD::Graph::Error_subclass;</code></pre><h2>DESCRIPTION</h2>
<p>This class is a parent for all GD::Graph classes, including GD::Graph::Data, and offers error and warning handling and some debugging control.</p>
<p>Errors are stored in a lexical hash in this package, so the implementation of the subclass should be irrelevant.</p> <h2>PUBLIC METHODS</h2>
<p>These methods can be used by users of any of the subclasses of GD::Graph::Error to get at the errors of objects or classes.</p> <h3>$object-&gt;<b>error()</b> OR Class-&gt;<b>error()</b></h3>
<p>Returns a list of all the errors that the current object has accumulated. In scalar context, returns the last error. If called as a class method it works at a class level. This is handy when a constructor fails, for example:</p>

<pre>  my $data = GD::Graph::Data-&gt;new()    
      or die GD::Graph::Data-&gt;error;
  $data-&gt;read(file =&gt; '/foo/bar.data') 
      or die $data-&gt;error;
</pre>
<p>or if you really are only interested in the last error:</p>

<pre>  $data-&gt;read(file =&gt; '/foo/bar.data') 
      or die scalar $data-&gt;error;
</pre>
<p>This implementation does not clear the error list, so if you don't die on errors, you will need to make sure to never ask for anything but the last error (put this in scalar context) or to call &quot;clear_error()&quot; now and again.</p>
<p>Errors are more verbose about where the errors originated if the $GD::Graph::Error::Debug variable is set to a true value, and even more verbose if this value is larger than 5.</p>
<p>If $Debug is larger than 3, both of these will always return the full list of errors and warnings (although the meaning of &quot;has_warning&quot; and &quot;has_error&quot; does not change).</p> <h3>$object-&gt;<b>has_error()</b> OR Class-&gt;<b>has_error()</b></h3> <h3>$object-&gt;<b>has_warning()</b> OR Class-&gt;<b>has_warning()</b></h3>
<p>Returns true if there are pending errors (warnings) for the object (or class). To be more precise, it returns a list of errors in list context, and the number of errors in scalar context.</p>
<p>This allows you to check for errors and warnings after a large number of operations which each might fail:</p>

<pre>  $data-&gt;read(file =&gt; '/foo/bar.data') or die $data-&gt;error;
  while (my @foo = $sth-&gt;fetchrow_array)
  {
      $data-&gt;add_point(@foo);
  }
  $data-&gt;set_x(12, 'Foo');
  $data-&gt;has_warning and warn $data-&gt;warning;
  $data-&gt;has_error   and die  $data-&gt;error;
</pre>
<p>The reason to call this, instead of just calling &quot;error()&quot; or &quot;warning()&quot; and looking at its return value, is that this method is much more efficient and fast.</p>
<p>If you want to count anything as bad, just set $ErrorLevel to 0, after which you only need to call &quot;has_error&quot;.</p> <h3>$object-&gt;<b>clear_errors()</b> or Class-&gt;<b>clear_errors()</b></h3>
<p>Clears all outstanding errors.</p> <h2>PROTECTED METHODS</h2>
<p>These methods are only to be called from within this class and its Subclasses.</p> <h3>$object-&gt;_set_error(<i>arg</i>) or Class-&gt;_set_error(<i>arg</i>)</h3> <h3>$object-&gt;_set_warning(<i>arg</i>) or Class-&gt;_set_warning(<i>arg</i>)</h3>
<p>Subclasses call this to set an error. The argument can be a reference to an array, of which the first element should be the error level, and the second element the error message. Alternatively, it can just be the message, in which case the error level will be assumed to be $ErrorLevel.</p>
<p>If the error level is &gt;= $CriticalLevel the program will die, using Carp::croak to display the current message, as well as all the other error messages pending.</p>
<p>In the current implementation these are almost identical when called with a scalar argument, except that the default error level is different. When called with an array reference, they are identical in function. This may change in the future. They're mainly here for code clarity.</p> <h3>$object-&gt;_move_errors</h3>
<p>Move errors from an object into the class it belongs to. This can be useful if something nasty happens in the constructor, while instantiating one of these objects, and you need to move these errors into the class space before returning. (see GD::Graph::Data::new for an example)</p> <h2>VARIABLES</h2> <h3>$GD::Graph::Error::Debug</h3>
<p>The higher this value, the more verbose error messages will be. At the moment, any true value will cause the line number and source file of the caller at the top of the stack to be included, a value of more than 2 will include the error severity, and a value of more than 5 will also include the direct caller's (i.e. the spot where the error message was generated) line number and package. Default: 0.</p> <h3>$GD::Graph::Error::ErrorLevel</h3>
<p>Errors levels below this value will be counted as warnings, and error levels above (and inclusive) up to $CriticalLevel will be counted as errors. This is also the default error level for the &quot;_set_error()&quot; method. This value should be 0 or larger, and smaller than $CriticalLevel. Default: 5.</p> <h3>$GD::Graph::Error::CriticalLevel</h3>
<p>Any errorlevel of or above this level will immediately cause the program to die with the specified message, using Carp::croak. Default: 10.</p> <h2>NOTES</h2>
<p>As with all Modules for Perl: Please stick to using the interface. If you try to fiddle too much with knowledge of the internals of this module, you could get burned. I may change them at any time.</p> <h2>AUTHOR</h2>
<p>Martien Verbruggen &lt;mgjv@tradingpost.com.au&gt;</p> <h3>Copyright</h3>
<p>(c) Martien Verbruggen.</p>
<p>All rights reserved. This package is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>GD::Graph, GD::Graph::Data</p>
