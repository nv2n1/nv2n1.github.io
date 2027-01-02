---
title: "CGI::Application::Plugin::Stream(3)"
name: "cgi-application-plugin-stream"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-stream/"
description: "CGI::Application::Plugin::Stream – CGI::Application Plugin for streaming files"
---

<p>CGI::Application::Plugin::Stream – CGI::Application Plugin for streaming files</p> <h2>SYNOPSIS</h2>
<pre><code>  use CGI::Application::Plugin::Stream (qw/stream_file/);
  sub runmode {
    # ...
    # Set up any headers you want to set explicitly
    # using header_props() or header_add() as usual
    #...
    if ( $self-&gt;stream_file( $file ) ) {
      return;
    } else {
      return $self-&gt;error_mode();
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>This plugin provides a way to stream a file back to the user.</p>
<p>This is useful if you are creating a PDF or Spreadsheet document dynamically to deliver to the user.</p>
<p>The file is read and printed in small chunks to keep memory consumption down.</p>
<p>This plugin is a consumer, as in your runmode shouldn't try to do any output or anything afterwards. This plugin affects the HTTP response headers, so anything you do afterwards will probably not work. If you pass along a filehandle, we'll make sure to close it for you.</p>
<p>It's recommended that you increment $| (or set it to 1), which will autoflush the buffer as your application is streaming out the file.</p> <h2>METHODS</h2> <h3><b>stream_file()</b></h3>
<pre>  $self-&gt;stream_file($fh);
  $self-&gt;stream_file( '/path/to/file',2048);
</pre>
<p>This method can take two parameters, the first the path to the file or a filehandle and the second, an optional number of bytes to determine the chunk size of the stream. It defaults to 1024.</p>
<p>It will either stream a file to the user or return false if it fails, perhaps because it couldn't find the file you referenced.</p>
<p>We highly recommend you provide a file name if passing along a filehandle, as we won't be able to deduce the file name, and will use 'FILE' by default. Example:</p>

<pre> $self-&gt;header_add( -attachment =&gt; 'my_file.txt' );
</pre>
<p>With both a file handle or file name, we will try to determine the correct content type by using File::MMagic. A default of 'application/octet-stream' will be used if File::MMagic can't figure it out.</p>
<p>The size will be calculated and added to the headers as well.</p>
<p>Again, you can set these explicitly if you want as well:</p>

<pre> $self-&gt;header_add(
      -type                     =&gt;      'text/plain',
      -Content_Length   =&gt;      42, # bytes
 );
</pre> <h2>AUTHOR</h2>
<p>Jason Purdy, &lt;Jason@Purdy.INFO&gt;, with inspiration from Tobias Henoeckl and tremendous support from the cgiapp mailing list.</p>
<p>Mark Stosberg also contributed to this module.</p> <h2>SEE ALSO</h2>
<p>CGI::Application, &lt;http://www.cgi-app.org&gt;, &quot;CREATING A STANDARD HTTP HEADER&quot; in CGI.pm, &lt;http://www.mail-archive.com/cgiapp@lists.erlbaum.net/msg02660.html&gt;, File::Basename, &quot;$|&quot; in perlvar</p> <h2>LICENSE</h2>
<p>Copyright (C) 2004-2005 Jason Purdy, &lt;Jason@Purdy.INFO&gt;</p>
<p>This library is free software. You can modify and or distribute it under the same terms as Perl itself.</p>
