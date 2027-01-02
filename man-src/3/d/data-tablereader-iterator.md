---
title: "Data::TableReader::Iterator(3)"
name: "data-tablereader-iterator"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-tablereader-iterator/"
description: "Data::TableReader::Iterator – Base class for iterators (blessed coderefs)"
---

<p>Data::TableReader::Iterator – Base class for iterators (blessed coderefs)</p> <h2>VERSION</h2>
<p>version 0.021</p> <h2>SYNOPSIS</h2>
<pre><code>  my $iter= $record_reader-&gt;iterator;
  while (my $rec= $iter-&gt;()) {
    ...
    my $position= $iter-&gt;tell;
    print "Marking position $position"; # position stringifies to human-readable
    ...
    $iter-&gt;seek($position);
  }
  if ($iter-&gt;next_dataset) {
    # iterate some more
    while ($rec= $iter-&gt;()) {
      ...
      printf "Have processed %3d %% of the file", $iter-&gt;progress*100;
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is the abstract base class for iterators used in Data::TableReader, which are blessed coderefs that return records on each call.</p>
<p>The coderef should support a single argument of a &quot;slice&quot; to extract from the record, in case not all of the record is needed.</p> <h2>ATTRIBUTES</h2> <h3>position</h3>
<p>Return a human-readable string describing the current location within the source file. This will be something like &quot;$filename row $row&quot; or &quot;$filename $worksheet:$cell_id&quot;.</p> <h3>row</h3>
<p>A numeric 1-based row number for the current position of the current dataset. This is not affected by which row the header was found on.</p> <h3>dataset_idx</h3>
<p>A numeric 0-based dataset number. For Decoders which only support a single dataset, this is always 0.</p> <h3>progress</h3>
<p>An estimate of how much of the data has already been returned. If the stream is not seekable this may return undef.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  $iter= Data::TableReader::Iterator-&gt;new( \&amp;coderef, \%fields );
</pre>
<p>The iterator is a blessed coderef. The first argument is the coderef to be blessed, and the second argument is the magic hashref of fields to be made available as &quot;$iter-&gt;_fields&quot;.</p> <h3>tell</h3>
<p>If seeking is supported, this will return some value that can be passed to seek to come back to this point in the stream. This value will always be true. If seeking is not supported this will return undef.</p> <h3>seek</h3>
<pre>  $iter-&gt;seek($pos);
</pre>
<p>Seek to a point previously reported by &quot;tell&quot;. If seeking is not supported this will die. If $pos is any false value it means to seek to the start of the stream.</p> <h3>next_dataset</h3>
<p>If a file format supports more than one tabular group of data, this method allows you to jump to the next. Returns true if it moved to a new dataset, and false at the end of iteration.</p> <h2>AUTHOR</h2>
<p>Michael Conrad &lt;mike@nrdvana.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Michael Conrad.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
