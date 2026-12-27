---
title: "Archive::Zip::MemberRead(3)"
name: "archive-zip-memberread"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive-zip-memberread/"
description: "Archive::Zip::MemberRead – A wrapper that lets you read Zip archive members as if they were files."
---

<p>Archive::Zip::MemberRead – A wrapper that lets you read Zip archive members as if they were files.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Archive::Zip;
  use Archive::Zip::MemberRead;
  $zip = Archive::Zip-&gt;new("file.zip");
  $fh  = Archive::Zip::MemberRead-&gt;new($zip, "subdir/abc.txt");
  while (defined($line = $fh-&gt;getline()))
  {
      print $fh-&gt;input_line_number . "#: $line\n";
  }
  $read = $fh-&gt;read($buffer, 32*1024);
  print "Read $read bytes as :$buffer:\n";</code></pre><h2>DESCRIPTION</h2>
<p>The Archive::Zip::MemberRead module lets you read Zip archive member data just like you read data from files.</p> <h2>METHODS</h2>
<dl> 
<dt><b>Archive::Zip::Member::readFileHandle()</b></dt> 
<dd>You can get a &quot;Archive::Zip::MemberRead&quot; from an archive member by calling &quot;readFileHandle()&quot;:  <pre>  my $member = $zip-&gt;memberNamed('abc/def.c');
  my $fh = $member-&gt;readFileHandle();
  while (defined($line = $fh-&gt;getline()))
  {
      # ...
  }
  $fh-&gt;close();
    </pre> </dd> 
<dt>Archive::Zip::MemberRead-&gt;new($zip, $fileName)</dt> 
 
<dt>Archive::Zip::MemberRead-&gt;new($zip, $member)</dt> 
 
<dt>Archive::Zip::MemberRead-&gt;new($member)</dt> 
<dd>Construct a new Archive::Zip::MemberRead on the specified member.  <pre>  my $fh = Archive::Zip::MemberRead-&gt;new($zip, 'fred.c')
    </pre> </dd> 
<dt>setLineEnd(expr)</dt> 
<dd>Set the line end character to use. This is set to \n by default except on Windows systems where it is set to \r\n. You will only need to set this on systems which are not Windows or Unix based and require a line end different from \n. This is a class method so call as &quot;Archive::Zip::MemberRead&quot;-&gt;&quot;setLineEnd($nl)&quot;</dd> 
<dt><b>rewind()</b></dt> 
<dd>Rewinds an &quot;Archive::Zip::MemberRead&quot; so that you can read from it again starting at the beginning.</dd> 
<dt>input_record_separator(expr)</dt> 
<dd>If the argument is given, input_record_separator for this instance is set to it. The current setting (which may be the global $/) is always returned.</dd> 
<dt><b>input_line_number()</b></dt> 
<dd>Returns the current line number, but only if you're using &quot;getline()&quot;. Using &quot;read()&quot; will not update the line number.</dd> 
<dt><b>close()</b></dt> 
<dd>Closes the given file handle.</dd> 
<dt>buffer_size([ $size ])</dt> 
<dd>Gets or sets the buffer size used for reads. Default is the chunk size used by Archive::Zip.</dd> 
<dt><b>getline()</b></dt> 
<dd>Returns the next line from the currently open member. Makes sense only for text files. A read error is considered fatal enough to die. Returns undef on eof. All subsequent calls would return undef, unless a <b>rewind()</b> is called. Note: The line returned has the input_record_separator (default: newline) removed.</dd> 
<dt>getline( { preserve_line_ending =&gt; 1 } )</dt> 
<dd>Returns the next line including the line ending.</dd> 
<dt>read($buffer, $num_bytes_to_read)</dt> 
<dd>Simulates a normal &quot;read()&quot; system call. Returns the no. of bytes read. &quot;undef&quot; on error, 0 on eof, <i>e.g.</i>:  <pre>  $fh = Archive::Zip::MemberRead-&gt;new($zip, &quot;sreeji/secrets.bin&quot;);
  while (1)
  {
    $read = $fh-&gt;read($buffer, 1024);
    die &quot;FATAL ERROR reading my secrets !\n&quot; if (!defined($read));
    last if (!$read);
    # Do processing.
    ....
   }
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Sreeji K. Das &lt;sreeji_k@yahoo.com&gt;</p>
<p>See Archive::Zip by Ned Konz without which this module does not make any sense!</p>
<p>Minor mods by Ned Konz.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002 Sreeji K. Das.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
