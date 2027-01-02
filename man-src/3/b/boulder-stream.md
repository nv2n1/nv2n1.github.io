---
title: "Boulder::Stream(3)"
name: "boulder-stream"
section: "3"
letter: "b"
url: "/docs/linux/man/3-boulder-stream/"
description: "Boulder::Stream – Read and write tag/value data from an input stream"
---

<p>Boulder::Stream – Read and write tag/value data from an input stream</p> <h2>SYNOPSIS</h2>
<pre><code>   #!/bin/perl
   # Read a series of People records from STDIN.
   # Add an "Eligible" tag to all those whose
   # Age &gt;= 35 and Friends list includes "Fred"
   use Boulder::Stream;
   
   # filestream way:
   my $stream = Boulder::Stream-&gt;newFh;
   while ( my $record = &lt;$stream&gt; ) {
      next unless $record-&gt;Age &gt;= 35;
      my @friends = $record-&gt;Friends;
      next unless grep {$_ eq 'Fred'} @friends;
      $record-&gt;insert(Eligible =&gt; 'yes');
      print $stream $record;
    }
    # object oriented way:
   my $stream = Boulder::Stream-&gt;new;
   while (my $record = $stream-&gt;get ) {
      next unless $record-&gt;Age &gt;= 35;
      my @friends = $record-&gt;Friends;
      next unless grep {$_ eq 'Fred'} @friends;
      $record-&gt;insert(Eligible =&gt; 'yes');
      print $stream $record;
    }</code></pre><h2>DESCRIPTION</h2>
<p>Boulder::Stream provides stream-oriented access to Boulder IO hierarchical tag/value data. It can be used in a magic tied filehandle mode, as shown in the synopsis, or in object-oriented mode. Using tied filehandles, Stone objects are read from input using the standard &lt;&gt; operator. Stone objects printed to the tied filehandle appear on the output stream in Boulder format.</p>
<p>By default, data is read from the magic ARGV filehandle (STDIN or a list of files provided on the command line) and written to STDOUT. This can be changed to the filehandles of your choice.</p> <h3>Pass through behavior</h3>
<p>When using the object-oriented form of Boulder::Stream, tags which aren't specifically requested by the <b>get()</b> method are passed through to output unchanged. This allows pipes of programs to be constructed easily. Most programs will want to put the tags back into the boulder stream once they're finished, potentially adding their own. Of course some programs will want to behave differently. For example, a database query program will generate but not read a <b>boulderio</b> stream, while a report generator will read but not write the stream.</p>
<p>This convention allows the following type of pipe to be set up:</p>

<pre>  query_database | find_vector | find_dups | \
    | blast_sequence | pick_primer | mail_report
</pre>
<p>If all the programs in the pipe follow the conventions, then it will be possible to interpose other programs, such as a repetitive element finder, in the middle of the pipe without disturbing other components.</p> <h2>SKELETON BOULDER PROGRAM</h2>
<p>Here is a skeleton example.</p>

<pre>   #!/bin/perl
   use Boulder::Stream;
   
   my $stream = Boulder::Stream-&gt;newFh;
   
   while ( my $record = &lt;$stream&gt; ) {
      next unless $record-&gt;Age &gt;= 35;
      my @friends = $record-&gt;Friends;
      next unless grep {$_ eq 'Fred'} @friends;
      $record-&gt;insert(Eligible =&gt; 'yes');
      print $stream $record;
    }
</pre>
<p>The code starts by creating a <b>Boulder::Stream</b> object to handle the I/O. It reads from the stream one record at a time, returning a Stone object. We recover the <i>Age</i> and <i>Friends</i> tags, and continue looping unless the Age is greater or equal to 35, and the list of Friends contains &quot;Fred&quot;. If these criteria match, then we insert a new tag named Eligible and print the record to the stream. The output may look like this:</p>

<pre>  Name=Janice
  Age=36
  Eligible=yes
  Friends=Susan
  Friends=Fred
  Friends=Ralph
  =
  Name=Ralph
  Age=42
  Eligible=yes
  Friends=Janice
  Friends=Fred
  =
  Name=Susan
  Age=35
  Eligible=yes
  Friends=Susan
  Friends=Fred
  =
</pre>
<p>Note that in this case only records that meet the criteria are echoed to standard output. The object-oriented version of the program looks like this:</p>

<pre>   #!/bin/perl
   use Boulder::Stream;
   
   my $stream = Boulder::Stream-&gt;new;
   
   while ( my $record = $stream-&gt;get('Age','Friends') ) {
      next unless $record-&gt;Age &gt;= 35;
      my @friends = $record-&gt;Friends;
      next unless grep {$_ eq 'Fred'} @friends;
      $record-&gt;insert(Eligible =&gt; 'yes');
      $stream-&gt;put($record);
    }
</pre>
<p>The <b>get()</b> method is used to fetch Stones containing one or more of the indicated tags. The <b>put()</b> method is used to send the result to standard output. The pass-through behavior might produce a set of records like this one:</p>

<pre>  Name=Janice
  Age=36
  Eligible=yes
  Friends=Susan
  Friends=Fred
  Friends=Ralph
  =
  Name=Phillip
  Age=30
  =
  Name=Ralph
  Age=42
  Eligible=yes
  Friends=Janice
  Friends=Fred
  =
  Name=Barbara
  Friends=Agatha
  Friends=Janice
  =
  Name=Susan
  Age=35
  Eligible=yes
  Friends=Susan
  Friends=Fred
  =
</pre>
<p>Notice that there are now two records (&quot;Phillip&quot; and &quot;Barbara&quot;) that do not contain the Eligible tag.</p> <h2>Boulder::Stream METHODS</h2> <h3>$stream = Boulder::Stream-&gt;new(*IN,*OUT)</h3> <h3>$stream = Boulder::Stream-&gt;new(-in=&gt;*IN,-out=&gt;*OUT)</h3>
<p>The <b></b><b>new()</b><b></b> method creates a new <b>Boulder::Stream</b> object. You can provide input and output filehandles. If you leave one or both undefined <b></b><b>new()</b><b></b> will default to standard input or standard output. You are free to use files, pipes, sockets, and other types of file handles. You may provide the filehandle arguments as bare words, globs, or glob refs. You are also free to use the named argument style shown in the second heading.</p> <h3>$fh = Boulder::Stream-&gt;newFh(-in=&gt;*IN, -out=&gt;*OUT)</h3>
<p>Returns a filehandle object tied to a Boulder::Stream object. Reads on the filehandle perform a <b>get()</b>. Writes invoke a <b>put()</b>.</p>
<p>To retrieve the underlying Boulder::Stream object, call Perl's built-in <b>tied()</b> function:</p>

<pre>  $stream = tied $fh;
</pre> <h3>$stone = $stream-&gt;get(@taglist)</h3> <h3>@stones = $stream-&gt;get(@taglist)</h3>
<p>Every time <b>get()</b> is called, it will return a new Stone object. The Stone will be created from the input stream, using just the tags provided in the argument list. Pass no tags to receive whatever tags are present in the input stream.</p>
<p>If none of the tags that you specify are in the current boulder record, you will receive an empty <b>Stone</b>. At the end of the input stream, you will receive <b>undef</b>.</p>
<p>If called in an array context, <b>get()</b> returns a list of all stones from the input stream that contain one or more of the specified tags.</p> <h3>$stone = $stream-&gt;read_record(@taglist)</h3>
<p>Identical to get(&gt;, but the name is longer.</p> <h3>$stream-&gt;put($stone)</h3>
<p>Write a <b>Stone</b> to the output filehandle.</p> <h3>$stream-&gt;write_record($stone)</h3>
<p>Identical to <b>put()</b>, but the name is longer.</p> <h3>Useful State Variables in a <b>Boulder::Stream</b></h3>
<p>Every Boulder::Stream has several state variables that you can adjust. Fix them in this fashion:</p>

<pre>        $a = new Boulder::Stream;
        $a-&gt;{delim}=':';
        $a-&gt;{record_start}='[';
        $a-&gt;{record_end}=']';
        $a-&gt;{passthru}=undef;
</pre>
<ul> <li>delim <p>This is the delimiter character between tags and values, &quot;=&quot; by default.</p> </li> <li>record_start <p>This is the start of nested record character, &quot;{&quot; by default.</p> </li> <li>record_end <p>This is the end of nested record character, &quot;}&quot; by default.</p> </li> <li>passthru <p>This determines whether unrecognized tags should be passed through from the input stream to the output stream. This is 'true' by default. Set it to undef to override this behavior.</p> </li>
</ul> <h2>BUGS</h2>
<p>Because the delim, record_start and record_end characters in the <b>Boulder::Stream</b> object are used in optimized (once-compiled) pattern matching, you cannot change these values once <b>get()</b> has once been called. To change the defaults, you must create the Boulder::Stream, set the characters, and only then begin reading from the input stream. For the same reason, different Boulder::Stream objects cannot use different delimiters.</p> <h2>AUTHOR</h2>
<p>Lincoln D. Stein &lt;lstein@cshl.org&gt;, Cold Spring Harbor Laboratory, Cold Spring Harbor, NY. This module can be used and distributed on the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Boulder, Boulder::Blast, Boulder::Genbank, Boulder::Medline, Boulder::Unigene, Boulder::Omim, Boulder::SwissProt</p>
