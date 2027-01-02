---
title: "Log::NullLogLite(3)"
name: "log-nullloglite"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-nullloglite/"
description: "Log::NullLogLite – The \"Log::NullLogLite\" class implements the Null Object pattern for the \"Log::LogLite\" class."
---

<p>Log::NullLogLite – The &quot;Log::NullLogLite&quot; class implements the Null Object pattern for the &quot;Log::LogLite&quot; class.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::NullLogLite;
               
  # create new Log::NullLogLite object
  my $log = new Log::NullLogLite();
  ...
  # we had an error (this entry will not be written to the log 
  # file because we use Log::NullLogLite object).
  $log-&gt;write("Could not open the file ".$file_name.": $!", 4);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Log::NullLogLite&quot; class is derived from the &quot;Log::LogLite&quot; class and implement the Null Object Pattern to let us to use the &quot;Log::LogLite&quot; class with <b>null</b> &quot;Log::LogLite&quot; objects. We might want to do that if we use a &quot;Log::LogLite&quot; object in our code, and we do not want always to actually define a &quot;Log::LogLite&quot; object (i.e. not always we want to write to a log file). In such a case we will create a &quot;Log::NullLogLite&quot; object instead of the &quot;Log::LogLite&quot; object, and will use that object instead. The object has all the methods that the &quot;Log::LogLite&quot; object has, but those methods do nothing. Thus our code will continue to run without any change, yet we will not have to define a log file path for the &quot;Log::LogLite&quot; object, and no log will be created.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( FILEPATH [,LEVEL [,DEFAULT_MESSAGE ]] )</dt> 
<dd>The constructor. The parameters will not have any affect. Returns the new Log::NullLogLite object.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>write( MESSAGE [, LEVEL ] )</dt> 
<dd>Does nothing. The parameters will not have any affect. Returns nothing.</dd> 
<dt>level( [ LEVEL ] )</dt> 
<dd>Does nothing. The parameters will not have any affect. Returns -1.</dd> 
<dt>default_message( [ MESSAGE ] )</dt> 
<dd>Does nothing. The parameters will not have any affect. Returns empty string (&quot;&quot;).</dd>
</dl> <h2>AUTHOR</h2>
<p>Rani Pinchuk, rani@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2002 Ockham Technology N.V. &amp; Rani Pinchuk. All rights reserved. This package is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Log::LogLite</b>(3), The Null Object Pattern - Bobby Woolf - PLoP96 - published in Pattern Languages of Program Design 3 (http://cseng.aw.com/book/0,,0201310112,00.html)</p>
