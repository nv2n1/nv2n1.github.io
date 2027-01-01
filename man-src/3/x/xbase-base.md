---
title: "XBase::Base(3)"
name: "xbase-base"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xbase-base/"
description: "XBase::Base – Base input output module for XBase suite"
---

<p>XBase::Base – Base input output module for XBase suite</p> <h2>SYNOPSIS</h2>
<pre><code>Used indirectly, via XBase or XBase::Memo.</code></pre><h2>DESCRIPTION</h2>
<p>This module provides catch-all I/O methods for other XBase classes, should be used by people creating additional XBase classes/methods. There is nothing interesting in here for users of the <b>XBase</b>(3) module. Methods in XBase::Base return nothing (undef) on error and the error message can be retrieved using the <b>errstr</b> method.</p>
<p>Methods are:</p>
<dl> 
<dt>new</dt> 
<dd>Constructor. Creates the object and if the file name is specified, opens the file.</dd> 
<dt>open</dt> 
<dd>Opens the file and using method read_header reads the header and sets the object's data structure. The read_header should be defined in the derived class, there is no default.</dd> 
<dt>close</dt> 
<dd>Closes the file, doesn't destroy the object.</dd> 
<dt>drop</dt> 
<dd>Unlinks the file.</dd> 
<dt>create_file</dt> 
<dd>Creates file of given name. Second (optional) parameter is the permission specification for the file.</dd>
</dl>
<p>The reading/writing methods assume that the file has got header of length header_len bytes (possibly 0) and then records of length record_len. These two values should be set by the read_header method.</p>
<dl> 
<dt>seek_to, seek_to_record</dt> 
<dd>Seeks to absolute position or to the start of the record.</dd> 
<dt>read_record, read_from</dt> 
<dd>Reads data from specified position (offset) or from the given record. The second parameter (optional for <b>read_record</b>) is the length to read. It can be negative, and at that case the read will not complain if the file is shorter than requested.</dd> 
<dt>write_to, write_record</dt> 
<dd>Writes data to the absolute position or to specified record position. The data is not padded to record_len, just written out.</dd>
</dl>
<p>General locking methods are <b>locksh</b>, <b>lockex</b> and <b>unlock</b>, they call <b>_locksh</b>, <b>_lockex</b> and <b>_unlock</b> which can be redefined to allow any way for locking (not only the default flock). The user is responsible for calling the lock if he needs it.</p>
<p>No more description -- check the source code if you need to know more.</p> <h2>VERSION</h2>
<p>1.02</p> <h2>AVAILABLE FROM</h2>
<p>http://www.adelton.com/perl/DBD-XBase/</p> <h2>AUTHOR</h2>
<p>(c) 1997--2011 Jan Pazdziora.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>XBase</b>(3)</p>
