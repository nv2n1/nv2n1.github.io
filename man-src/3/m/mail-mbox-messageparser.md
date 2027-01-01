---
title: "Mail::Mbox::MessageParser(3)"
name: "mail-mbox-messageparser"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mbox-messageparser/"
description: "Mail::Mbox::MessageParser – A fast and simple mbox folder reader"
---

<p>Mail::Mbox::MessageParser – A fast and simple mbox folder reader</p> <h2>SYNOPSIS</h2>
<pre><code>  #!/usr/bin/perl
  use Mail::Mbox::MessageParser;
  # Compression support
  my $file_name = 'mail/saved-mail.xz';
  my $file_handle = new FileHandle($file_name);
  # Set up cache. (Not necessary if enable_cache is false.)
  Mail::Mbox::MessageParser::SETUP_CACHE(
    { 'file_name' =&gt; '/tmp/cache' } );
  my $folder_reader =
    new Mail::Mbox::MessageParser( {
      'file_name' =&gt; $file_name,
      'file_handle' =&gt; $file_handle,
      'enable_cache' =&gt; 1,
      'enable_grep' =&gt; 1,
    } );
  die $folder_reader unless ref $folder_reader;
  # Any newlines or such before the start of the first email
  my $prologue = $folder_reader-&gt;prologue;
  print $prologue;
  # This is the main loop. It's executed once for each email
  while(!$folder_reader-&gt;end_of_file())
  {
    my $email = $folder_reader-&gt;read_next_email();
    print $$email;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a fast but simple mbox folder reader. One of three implementations (Cache, Grep, Perl) will be used depending on the wishes of the user and the system configuration. The first implementation is a cached-based one which stores email information about mailboxes on the file system. Subsequent accesses will be faster because no analysis of the mailbox will be needed. The second implementation is one based on GNU grep, and is significantly faster than the Perl version for mailboxes which contain very large (10MB) emails. The final implementation is a fast Perl-based one which should always be applicable.</p>
<p>The Cache implementation is about 6 times faster than the standard Perl implementation. The Grep implementation is about 4 times faster than the standard Perl implementation. If you have GNU grep, it's best to enable both the Cache and Grep implementations. If the cache information is available, you'll get very fast speeds. Otherwise, you'll take about a 1/3 performance hit when the Grep version is used instead.</p>
<p>The overriding requirement for this module is speed. If you wish more sophisticated parsing, use Mail::MboxParser (which is based on this module) or Mail::Box.</p> <h3>METHODS AND FUNCTIONS</h3>
<dl> 
<dt>SETUP_CACHE(...)</dt> 
<dd> <pre>  SETUP_CACHE( { 'file_name' =&gt; &lt;cache file name&gt; } );
  &lt;cache file name&gt; - the file name of the cache
    </pre> <p>Call this function once to set up the cache before creating any parsers. You must provide the location to the cache file. There is no default value.</p> </dd> 
<dt>new(...)</dt> 
<dd> <pre>  new( { 'file_name' =&gt; &lt;mailbox file name&gt;,
    'file_handle' =&gt; &lt;mailbox file handle&gt;,
    'enable_cache' =&gt; &lt;1 or 0&gt;,
    'enable_grep' =&gt; &lt;1 or 0&gt;,
    'force_processing' =&gt; &lt;1 or 0&gt;,
    'debug' =&gt; &lt;1 or 0&gt;,
  } );
  &lt;mailbox file name&gt; - the file name of the mailbox
  &lt;mailbox file handle&gt; - the already opened file handle for the mailbox
  &lt;enable_cache&gt; - true to attempt to use the cache implementation
  &lt;enable_grep&gt; - true to attempt to use the grep implementation
  &lt;force_processing&gt; - true to force processing of files that look invalid
  &lt;debug&gt; - true to print some debugging information to STDERR
    </pre> <p>The constructor takes either a file name or a file handle, or both. If the file handle is not defined, Mail::Mbox::MessageParser will attempt to open the file using the file name. You should always pass the file name if you have it, so that the parser can cache the mailbox information.</p> <p>This module will automatically decompress the mailbox as necessary. If a filename is available but the file handle is undef, the module will call bzip, bzip2, gzip, lzip, xz to decompress the file in memory if the filename ends with the appropriate suffix. If the file handle is defined, it will detect the type of compression and apply the correct decompression program.</p> <p>The Cache, Grep, or Perl implementation of the parser will be loaded, whichever is most appropriate. For example, the first time you use caching, there will be no cache. In this case, the grep implementation can be used instead. The cache will be updated in memory as the grep implementation parses the mailbox, and the cache will be written after the program exits. The file name is optional, in which case <i>enable_cache</i> and <i>enable_grep</i> must both be false.</p> <p><i>force_processing</i> will cause the module to process folders that look to be binary, or whose text data doesn't look like a mailbox.</p> <p>Returns a reference to a Mail::Mbox::MessageParser object on success, and a scalar desribing an error on failure. (&quot;Not a mailbox&quot;, &quot;Can't open &lt;filename&gt;: &lt;system error&gt;&quot;, &quot;Can't execute &lt;uncompress command&gt; for file &lt;filename&gt;&quot;</p> </dd> 
<dt><b>reset()</b></dt> 
<dd>Reset the filehandle and all internal state. Note that this will not work with filehandles which are streams. If there is enough demand, I may add the ability to store the previously read stream data internally so that <i></i><b><i>reset()</i></b><i></i> will work correctly.</dd> 
<dt><b>endline()</b></dt> 
<dd>Returns &quot;\n&quot; or &quot;\r\n&quot;, depending on the file format.</dd> 
<dt><b>prologue()</b></dt> 
<dd>Returns any newlines or other content at the start of the mailbox prior to the first email.</dd> 
<dt><b>end_of_file()</b></dt> 
<dd>Returns true if the end of the file has been encountered.</dd> 
<dt><b>line_number()</b></dt> 
<dd>Returns the line number for the start of the last email read.</dd> 
<dt><b>number()</b></dt> 
<dd>Returns the number of the last email read. (i.e. The first email will have a number of 1.)</dd> 
<dt><b>length()</b></dt> 
<dd>Returns the length of the last email read.</dd> 
<dt><b>offset()</b></dt> 
<dd>Returns the byte offset of the last email read.</dd> 
<dt><b>read_next_email()</b></dt> 
<dd>Returns a reference to a scalar holding the text of the next email in the mailbox, or undef at the end of the file.</dd>
</dl> <h2>BUGS</h2>
<p>No known bugs.</p>
<p>Contact david@coppit.org for bug reports and suggestions.</p> <h2>AUTHOR</h2>
<p>David Coppit &lt;david@coppit.org&gt;.</p> <h2>LICENSE</h2>
<p>This code is distributed under the GNU General Public License (GPL) Version 2. See the file LICENSE in the distribution for details.</p> <h2>HISTORY</h2>
<p>This code was originally part of the grepmail distribution. See http://grepmail.sf.net/ for previous versions of grepmail which included early versions of this code.</p> <h2>SEE ALSO</h2>
<p>Mail::MboxParser, Mail::Box</p>
