---
title: "Mail::Mbox::MessageParser::Grep(3)"
name: "mail-mbox-messageparser-grep"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mbox-messageparser-grep/"
description: "Mail::Mbox::MessageParser::Grep – A GNU grep-based mbox folder reader"
---

<p>Mail::Mbox::MessageParser::Grep – A GNU grep-based mbox folder reader</p> <h2>SYNOPSIS</h2>
<pre><code>  #!/usr/bin/perl
  use Mail::Mbox::MessageParser;
  my $filename = 'mail/saved-mail';
  my $filehandle = new FileHandle($filename);
  my $folder_reader =
    new Mail::Mbox::MessageParser( {
      'file_name' =&gt; $filename,
      'file_handle' =&gt; $filehandle,
      'enable_grep' =&gt; 1,
    } );
  die $folder_reader unless ref $folder_reader;
  # Any newlines or such before the start of the first email
  my $prologue = $folder_reader-&gt;prologue;
  print $prologue;
  # This is the main loop. It's executed once for each email
  while(!$folder_reader-&gt;end_of_file());
  {
    my $email = $folder_reader-&gt;read_next_email();
    print $email;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a GNU grep-based mbox folder reader. It can only be used when GNU grep is installed on the system. Users must not instantiate this class directly--use Mail::Mbox::MessageParser instead. The base MessageParser module will automatically manage the use of grep and non-grep implementations.</p> <h3>METHODS AND FUNCTIONS</h3>
<p>The following methods and functions are specific to the Mail::Mbox::MessageParser::Grep package. For additional inherited ones, see the Mail::Mbox::MessageParser documentation.</p>
<dl> 
<dt>$ref = new( { 'file_name' =&gt; &lt;mailbox file name&gt;, 'file_handle' =&gt; &lt;mailbox file handle&gt; });</dt> 
<dd> <pre>    &lt;file_name&gt; - The full filename of the mailbox
    &lt;file_handle&gt; - An opened file handle for the mailbox
    </pre> <p>The constructor for the class takes two parameters. The <i>file_name</i> parameter is the filename of the mailbox. The <i>file_handle</i> argument is the opened file handle to the mailbox.</p> <p>Returns a reference to a Mail::Mbox::MessageParser object, or a string describing the error.</p> </dd> 
<dt><b>end_of_file()</b></dt> 
 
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
