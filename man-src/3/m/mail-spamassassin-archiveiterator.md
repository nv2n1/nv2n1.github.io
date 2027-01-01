---
title: "Mail::SpamAssassin::ArchiveIterator(3)"
name: "mail-spamassassin-archiveiterator"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-archiveiterator/"
description: "Mail::SpamAssassin::ArchiveIterator – find and process messages one at a time"
---

<p>Mail::SpamAssassin::ArchiveIterator – find and process messages one at a time</p> <h2>SYNOPSIS</h2>
<pre><code>  my $iter = Mail::SpamAssassin::ArchiveIterator-&gt;new(
    { 
      'opt_max_size' =&gt; 500 * 1024,  # 0 implies no limit
      'opt_cache' =&gt; 1,
    }
  );
  $iter-&gt;set_functions( \&amp;wanted, sub { } );
  eval { $iter-&gt;run(@ARGV); };
  sub wanted {
    my($class, $filename, $recv_date, $msg_array) = @_;
    ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>The Mail::SpamAssassin::ArchiveIterator module will go through a set of mbox files, mbx files, and directories (with a single message per file) and generate a list of messages. It will then call the &quot;wanted_sub&quot; and &quot;result_sub&quot; functions appropriately per message.</p> <h2>METHODS</h2>
<dl> 
<dt>$item = Mail::SpamAssassin::ArchiveIterator-&gt;new( [ { opt =&gt; val, ... } ] )</dt> 
<dd>Constructs a new &quot;Mail::SpamAssassin::ArchiveIterator&quot; object. You may pass the following attribute-value pairs to the constructor. The pairs are optional unless otherwise noted.</dd>
</dl> <dl> 
<dt>opt_max_size</dt> 
<dd>A value of option <i>opt_max_size</i> determines a limit (number of bytes) beyond which a message is considered large and is skipped by ArchiveIterator. <p>A value 0 implies no size limit, all messages are examined. An undefined value implies a default limit of 500 KiB.</p> </dd> 
<dt>opt_all</dt> 
<dd>Setting this option to true implicitly sets <i>opt_max_size</i> to 0, i.e. no limit of a message size, all messages are processes by ArchiveIterator. For compatibility with SpamAssassin versions older than 3.4.0 which lacked option <i>opt_max_size</i>.</dd> 
<dt>opt_scanprob</dt> 
<dd>Randomly select messages to scan, with a probability of N, where N ranges from 0.0 (no messages scanned) to 1.0 (all messages scanned). Default is 1.0. <p>This setting can be specified separately for each target.</p> </dd> 
<dt>opt_before</dt> 
<dd>Only use messages which are received after the given time_t value. Negative values are an offset from the current time, e.g. -86400 = last 24 hours; or as parsed by Time::ParseDate (e.g. '-6 months') <p>This setting can be specified separately for each target.</p> </dd> 
<dt>opt_after</dt> 
<dd>Same as opt_before, except the messages are only used if after the given time_t value. <p>This setting can be specified separately for each target.</p> </dd> 
<dt>opt_want_date</dt> 
<dd>Set to 1 (default) if you want the received date to be filled in in the &quot;wanted_sub&quot; callback below. Set this to 0 to avoid this; it's a good idea to set this to 0 if you can, as it imposes a performance hit.</dd> 
<dt>opt_skip_empty_messages</dt> 
<dd>Set to 1 if you want to skip corrupt, 0-byte messages. The default is 0.</dd> 
<dt>opt_cache</dt> 
<dd>Set to 0 (default) if you don't want to use cached information to help speed up ArchiveIterator. Set to 1 to enable. This setting requires &quot;opt_cachedir&quot; also be set.</dd> 
<dt>opt_cachedir</dt> 
<dd>Set to the path of a directory where you wish to store cached information for &quot;opt_cache&quot;, if you don't want to mix them with the input files (as is the default). The directory must be both readable and writable.</dd> 
<dt>wanted_sub</dt> 
<dd>Reference to a subroutine which will process message data. Usually set via <b>set_functions()</b>. The routine will be passed 5 values: class (scalar), filename (scalar), received date (scalar), message content (array reference, one message line per element), and the message format key ('f' for file, 'm' for mbox, 'b' for mbx). <p>Note that if &quot;opt_want_date&quot; is set to 0, the received date scalar will be undefined.</p> </dd> 
<dt>result_sub</dt> 
<dd>Reference to a subroutine which will process the results of the wanted_sub for each message processed. Usually set via <b>set_functions()</b>. The routine will be passed 3 values: class (scalar), result (scalar, returned from wanted_sub), and received date (scalar). <p>Note that if &quot;opt_want_date&quot; is set to 0, the received date scalar will be undefined.</p> </dd> 
<dt>scan_progress_sub</dt> 
<dd>Reference to a subroutine which will be called intermittently during the 'scan' phase of the mass-check. No guarantees are made as to how frequently this may happen, mind you.</dd> 
<dt>opt_from_regex</dt> 
<dd>This setting allows for flexibility in specifying the mbox format From separator. <p>It defaults to the regular expression:</p> <p>/^From \S+ ?(\S\S\S \S\S\S .?\d .?\d:\d\d:\d\d \d{4}|.?\d-\d\d-\d{4}_\d\d:\d\d:\d\d_)/</p> <p>Some SpamAssassin programs such as sa-learn will use the configuration option 'mbox_format_from_regex' to override the default regular expression.</p> </dd>
</dl> 
<dl> 
<dt>set_functions( \&amp;wanted_sub, \&amp;result_sub )</dt> 
<dd>Sets the subroutines used for message processing (wanted_sub), and result reporting. For more information, see <b><i>new()</i></b><i></i> above.</dd> 
<dt>run ( @target_paths )</dt> 
<dd>Generates the list of messages to process, then runs each message through the configured wanted subroutine. <p>Compressed files are detected and uncompressed automatically regardless of file extension. Supported formats are &quot;gzip&quot;, &quot;bzip2&quot;, &quot;xz&quot;, &quot;lz4&quot;, &quot;lzip&quot;, &quot;lzo&quot;. Gzip is uncompressed via IO::Zlib module, others use their specific command line tool (bzip2/xz/lz4/lzip/lzop). Compressed mailbox/mbox files are not supported.</p> <p>The target_paths array is expected to be either one element per path in the following format: &quot;class:format:raw_location&quot;, or a hash reference containing key-value option pairs and a 'target' key with a value in that format.</p> <p>The key-value option pairs that can be used are: opt_scanprob, opt_after, opt_before. See the constructor method's documentation for more information on their effects.</p> <p><b>run()</b> returns 0 if there was an error (can't open a file, etc,) and 1 if there were no errors.</p> </dd>
</dl> <dl> 
<dt>class</dt> 
<dd>Either 'h' for ham or 's' for spam. If the class is longer than 1 character, it will be truncated. If blank, 'h' is default.</dd> 
<dt>format</dt> 
<dd>Specifies the format of the raw_location. &quot;dir&quot; is a directory whose files are individual messages, &quot;file&quot; a file with a single message, &quot;mbox&quot; an mbox formatted file, or &quot;mbx&quot; for an mbx formatted directory. <p>&quot;detect&quot; can also be used. This assumes &quot;mbox&quot; for any file whose path contains the pattern &quot;/\.mbox/i&quot;, &quot;file&quot; anything that is not a directory, or &quot;directory&quot; otherwise.</p> </dd> 
<dt>raw_location</dt> 
<dd>Path to file or directory. File globbing is allowed using the standard csh-style globbing (see &quot;perldoc -f glob&quot;). &quot;~&quot; at the front of the value will be replaced by the &quot;HOME&quot; environment variable. Escaped whitespace is protected as well. <p><b>NOTE:</b> &quot;~user&quot; is not allowed.</p> <p><b>NOTE 2:</b> &quot;-&quot; is not allowed as a raw location. To have ArchiveIterator deal with STDIN, generate a temp file.</p> </dd>
</dl>  <h2>SEE ALSO</h2>
<p><b>Mail::SpamAssassin</b>(3) <b><a href="/docs/linux/man/1-spamassassin/">spamassassin</a></b>(1) <b>mass-check</b>(1)</p>
