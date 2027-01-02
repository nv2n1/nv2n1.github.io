---
title: "XML::Filter::Sort::BufferMgr(3)"
name: "xml-filter-sort-buffermgr"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-filter-sort-buffermgr/"
description: "XML::Filter::Sort::BufferMgr – Implementation class used by XML::Filter::Sort"
---

<p>XML::Filter::Sort::BufferMgr – Implementation class used by XML::Filter::Sort</p> <h2>DESCRIPTION</h2>
<p>The documentation is targetted at developers wishing to extend or replace this class. For user documentation, see XML::Filter::Sort.</p>
<p>Two classes are used to implement buffering records and spooling them back out in sorted order as SAX events. One instance of the <b>XML::Filter::Sort::Buffer</b> class is used to buffer each record and one or more instances of the <b>XML::Filter::Sort::BufferMgr</b> class are used to manage the buffers.</p> <h2>API METHODS</h2>
<p>The API of this module as used by <b>XML::Filter::Sort::Buffer</b> consists of the following sequence of method calls:</p>
<dl> 
<dt>1.</dt> 
<dd>When the first 'record' in a sequence is encountered, <b>XML::Filter::Sort</b> creates a <b>XML::Filter::Sort::BufferMgr</b> object using the new() method.</dd> 
<dt>2.</dt> 
<dd><b>XML::Filter::Sort</b> calls the buffer manager's new_buffer() method to get a <b>XML::Filter::Sort::Buffer</b> object and all SAX events are directed to this object until the end of the record is encountered. The following events are supported by the current buffer implementation:  <pre>  start_element()
  characters()
  comment()
  processing_instruction()
  end_element()
    </pre> </dd> 
<dt>3.</dt> 
<dd>When the end of the record is detected, <b>XML::Filter::Sort</b> calls the buffer manager's close_buffer() method, which in turn calls the buffer's close() method. The close() method returns a list of values for the sort keys and the buffer manager uses these to store the buffer for later recall. Subsequent records are handled as per step 2.</dd> 
<dt>4.</dt> 
<dd>When the last record has been buffered, <b>XML::Filter::Sort</b> calls the buffer manager's to_sax() method. The buffer manager retrieves each of the buffers in sorted order and calls the buffer's to_sax() method.</dd>
</dl>
<p>Each buffer attempts to match the sort key paths as SAX events are received. Once a value has been found for a given key, that same path match is not attempted against subsequent events. For efficiency, the code to match each key is compiled into a closure. For even more efficiency, this compilation is done once when the <b>XML::Filter::Sort</b> object is created. The compile_matches() method in the buffer manager class calls the compile_matches() method in the buffer class to achieve this.</p> <h2>DATA STRUCTURES</h2>
<p>In the current implementation, the <b>XML::Filter::Sort::BufferMgr</b> class simply uses a hash to store the buffer objects. If only one sort key was defined, only a single hash is required. The values in the hash are arrayrefs containing the list of buffers for records with identical keys.</p>
<p>If two or more sort keys are defined, the hash values will be <b>XML::Filter::Sort::BufferMgr</b> objects which in turn will contain the buffers. The following illustration may clarify the relationship (BM=buffer manager, B=buffer):</p>

<pre>                                 BM
                 +----------------+---------------+
                 |                                |
                BM                               BM
           +-----+--------+                 +-----+----------+
           |              |                 |                |
          BM             BM                BM               BM
     +-----+----+    +----+------+     +----+----+    +------+------+
     |     |    |    |    |      |     |    |    |    |      |      |
  [B,B,B] [B] [B,B] [B] [B,B] [B,B,B] [B] [B,B] [B] [B,B] [B,B,B] [B,B]
</pre>
<p>This layered storage structure is transparent to the <b>XML::Filter::Sort</b> object which instantiates and interacts with only one buffer manager (the one at the top of the tree).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002 Grant McLean &lt;grantm@cpan.org&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
