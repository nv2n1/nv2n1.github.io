---
title: "Mail::Box::Parser::Perl(3)"
name: "mail-box-parser-perl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-parser-perl/"
description: "Mail::Box::Parser::Perl – reading messages from file using Perl"
---

<p>Mail::Box::Parser::Perl – reading messages from file using Perl</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::Parser::Perl
   is a Mail::Box::Parser
   is a Mail::Reporter
</pre>  <h2>DESCRIPTION</h2>
<p>The &quot;Mail::Box::Parser::Perl&quot; implements parsing of messages in Perl. This may be a little slower than the &quot;C&quot; based parser Mail::Box::Parser::C, but will also work on platforms where no C compiler is available.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Box::Parser.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Box::Parser.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Box::Parser.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;METHODS&quot; in Mail::Box::Parser  <pre> -Option           --Defined in       --Default
  file                                  undef
  filename                              &lt;required&gt;
  fix_header_errors  Mail::Box::Parser  false
  mode                                  'r'
  trusted            Mail::Box::Parser  false
    </pre> </dd>
</dl> <dl> 
<dt>file =&gt; $filehandle</dt> 
<dd>Any IO::File or &quot;GLOB&quot; $filehandle which can be used to read the data from. In case this option is specified, the &quot;filename&quot; is informational only.</dd> 
<dt>filename =&gt; FILENAME</dt> 
<dd>The name of the file to be read.</dd> 
<dt>fix_header_errors =&gt; BOOLEAN</dt> 
 
<dt>mode =&gt; $mode</dt> 
<dd>File open $mode, which defaults to 'r', which means `read-only'. See &quot;perldoc -f open&quot; for possible modes. Only applicable when no &quot;file&quot; is specified.</dd> 
<dt>trusted =&gt; BOOLEAN</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Box::Parser.</p>
<dl> 
<dt>$any-&gt;<b>defaultParserType</b>( [$class] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Parser</dd> 
<dt>$obj-&gt;<b>file</b>()</dt> 
 
<dt>$obj-&gt;<b>filename</b>()</dt> 
<dd>Returns the name of the file this parser is working on.</dd> 
<dt>$obj-&gt;<b>fixHeaderErrors</b>( [BOOLEAN] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Parser</dd> 
<dt>$obj-&gt;<b>openMode</b>()</dt> 
 
<dt>$obj-&gt;<b>trusted</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Parser</dd>
</dl> <h3>Parsing</h3>
<p>Extends &quot;Parsing&quot; in Mail::Box::Parser.</p>
<dl> 
<dt>$obj-&gt;<b>bodyAsFile</b>( $fh [$chars, [$lines]] )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Box::Parser</dd> 
<dt>$obj-&gt;<b>bodyAsList</b>( [$chars, [$lines]] )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Box::Parser</dd> 
<dt>$obj-&gt;<b>bodyAsString</b>( [$chars, [$lines]] )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Box::Parser</dd> 
<dt>$obj-&gt;<b>bodyDelayed</b>( [$chars, [$lines]] )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Box::Parser</dd> 
<dt>$obj-&gt;<b>closeFile</b>()</dt> 
<dd>Close the file which was being parsed.</dd> 
<dt>$obj-&gt;<b>fileChanged</b>()</dt> 
<dd>Returns whether the file which is parsed has changed after the last time <b>takeFileInfo()</b> was called.</dd> 
<dt>$obj-&gt;<b>filePosition</b>( [$position] )</dt> 
<dd>Returns the location of the next byte to be used in the file which is parsed. When a $position is specified, the location in the file is moved to the indicated spot first.</dd> 
<dt>$obj-&gt;<b>lineSeparator</b>()</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Box::Parser</dd> 
<dt>$obj-&gt;<b>openFile</b>(%options)</dt> 
<dd>Open the file to be parsed.</dd> 
<dt>$obj-&gt;<b>readHeader</b>()</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Box::Parser</dd> 
<dt>$obj-&gt;<b>restart</b>(%options)</dt> 
<dd>Restart the parser on a certain file, usually because the content has changed. The %options are passed to <b>openFile()</b>.</dd> 
<dt>$obj-&gt;<b>start</b>(%options)</dt> 
<dd>Start the parser by opening a file.  <pre> -Option--Default
  file    undef
    </pre> </dd>
</dl> <dl> 
<dt>file =&gt; FILEHANDLE|undef</dt> 
<dd>The file is already open, for instance because the data must be read from STDIN.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>stop</b>()</dt> 
<dd>Stop the parser, which will include a close of the file. The lock on the folder will not be removed (is not the responsibility of the parser). Improves base, see &quot;Parsing&quot; in Mail::Box::Parser</dd> 
<dt>$obj-&gt;<b>takeFileInfo</b>()</dt> 
<dd>Capture some data about the file being parsed, to be compared later.</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Box::Parser.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Box::Parser.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: filename or handle required to create a parser.</dt> 
<dd>Cast by new()</dd> 
<dt>Error: parser $type does not extend $pkg.</dt> 
<dd>Cast by defaultParserType()</dd> 
<dt>Warning: unexpected end of header in $file:\n $line</dt> 
<dd>Cast by readHeader()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
