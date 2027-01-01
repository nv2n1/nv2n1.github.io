---
title: "Mail::Mbox::MessageParser::Cache(3)"
name: "mail-mbox-messageparser-cache"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mbox-messageparser-cache/"
description: "Mail::Mbox::MessageParser::Cache – A cache-based mbox folder reader"
---

<p>Mail::Mbox::MessageParser::Cache – A cache-based mbox folder reader</p> <h2>SYNOPSIS</h2>
<pre><code>  #!/usr/bin/perl
  use Mail::Mbox::MessageParser;
  my $filename = 'mail/saved-mail';
  my $filehandle = new FileHandle($filename);
  # Set up cache
  Mail::Mbox::MessageParser::SETUP_CACHE(
    { 'file_name' =&gt; '/tmp/cache' } );
  my $folder_reader =
    new Mail::Mbox::MessageParser( {
      'file_name' =&gt; $filename,
      'file_handle' =&gt; $filehandle,
      'enable_cache' =&gt; 1,
    } );
  die $folder_reader unless ref $folder_reader;
  
  warn "No cached information"
    if $Mail::Mbox::MessageParser::Cache::UPDATING_CACHE;
  # Any newlines or such before the start of the first email
  my $prologue = $folder_reader-&gt;prologue;
  print $prologue;
  # This is the main loop. It's executed once for each email
  while(!$folder_reader-&gt;end_of_file());
  {
    my $email = $folder_reader-&gt;read_next_email();
    print $email;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a cached-based mbox folder reader. It can only be used when cache information already exists. Users must not instantiate this class directly--use Mail::Mbox::MessageParser instead. The base MessageParser module will automatically manage the use of cache and non-cache implementations.</p> <h3>METHODS AND FUNCTIONS</h3>
<p>The following methods and functions are specific to the Mail::Mbox::MessageParser::Cache package. For additional inherited ones, see the Mail::Mbox::MessageParser documentation.</p>
<dl> 
<dt>$ref = new( { 'file_name' =&gt; &lt;mailbox file name&gt;, 'file_handle' =&gt; &lt;mailbox file handle&gt;, });</dt> 
<dd> <pre>    &lt;file_name&gt; - The full filename of the mailbox
    &lt;file_handle&gt; - An opened file handle for the mailbox
    </pre> <p>The constructor for the class takes two parameters. <i>file_name</i> is the filename of the mailbox. This will be used as the cache key, so it's important that it fully defines the path to the mailbox. The <i>file_handle</i> argument is the opened file handle to the mailbox. Both arguments are required.</p> <p>Returns a reference to a Mail::Mbox::MessageParser object, or a string describing the error.</p> </dd> 
<dt><b>reset()</b></dt> 
 
<dt><b>read_next_email()</b></dt> 
<dd>These methods are overridden in this subclass of Mail::Mbox::MessageParser.</dd>
</dl> <h2>BUGS</h2>
<p>No known bugs.</p>
<p>Contact david@coppit.org for bug reports and suggestions.</p> <h2>AUTHOR</h2>
<p>David Coppit &lt;david@coppit.org&gt;.</p> <h2>LICENSE</h2>
<p>This code is distributed under the GNU General Public License (GPL) Version 2. See the file LICENSE in the distribution for details.</p> <h2>HISTORY</h2>
<p>This code was originally part of the grepmail distribution. See http://grepmail.sf.net/ for previous versions of grepmail which included early versions of this code.</p> <h2>SEE ALSO</h2>
<p>Mail::Mbox::MessageParser</p>
