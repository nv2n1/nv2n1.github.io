---
title: "Font::TTF::Table(3)"
name: "font-ttf-table"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-table/"
description: "Font::TTF::Table – Superclass for tables and used for tables we don't have a class for"
---

<p>Font::TTF::Table – Superclass for tables and used for tables we don't have a class for</p> <h2>DESCRIPTION</h2>
<p>Looks after the purely table aspects of a TTF table, such as whether the table has been read before, locating the file pointer, etc. Also copies tables from input to output.</p> <h2>INSTANCE VARIABLES</h2>
<p>Instance variables start with a space</p>
<dl> 
<dt>read</dt> 
<dd>Flag which indicates that the table has already been read from file.</dd> 
<dt>dat</dt> 
<dd>Allows the creation of unspecific tables. Data is simply output to any font file being created.</dd> 
<dt>nocompress</dt> 
<dd>If set, overrides the font default for WOFF table compression. Is a scalar integer specifying a table size threshold below which this table will not be compressed. Set to -1 to never compress; 0 to always compress.</dd> 
<dt>INFILE</dt> 
<dd>The read file handle</dd> 
<dt>OFFSET</dt> 
<dd>Location of the file in the input file</dd> 
<dt>LENGTH</dt> 
<dd>Length in the input directory</dd> 
<dt>ZLENGTH</dt> 
<dd>Compressed length of the table if a WOFF font. 0 &lt; ZLENGTH &lt; LENGTH implies table is compressed.</dd> 
<dt>CSUM</dt> 
<dd>Checksum read from the input file's directory</dd> 
<dt>PARENT</dt> 
<dd>The Font::TTF::Font that table is part of</dd>
</dl> <h2>METHODS</h2> <h3>Font::TTF::Table-&gt;new(%parms)</h3>
<p>Creates a new table or subclass. Table instance variables are passed in at this point as an associative array.</p> <h3>$t-&gt;read</h3>
<p>Reads the table from the input file. Acts as a superclass to all true tables. This method marks the table as read and then just sets the input file pointer but does not read any data. If the table has already been read, then returns &quot;undef&quot; else returns $self</p>
<p>For WOFF-compressed tables, the table is first decompressed and a replacement file handle is created for reading the decompressed data. In this case ORIGINALOFFSET will preserve the original value of OFFSET for applications that care.</p> <h3>$t-&gt;read_dat</h3>
<p>Reads the table into the &quot;dat&quot; instance variable for those tables which don't know any better</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes out the table to the font file. If there is anything in the &quot;dat&quot; instance variable then this is output, otherwise the data is copied from the input file to the output</p> <h3>$t-&gt;out_xml($context)</h3>
<p>Outputs this table in XML format. The table is first read (if not already read) and then if there is no subclass, then the data is dumped as hex data</p> <h3>$t-&gt;XML_element</h3>
<p>Output a particular element based on its contents.</p> <h3>$t-&gt;XML_end($context, $tag, %attrs)</h3>
<p>Handles the default type of &lt;data&gt; for those tables which aren't subclassed</p> <h3>$t-&gt;<b>minsize()</b></h3>
<p>Returns the minimum size this table can be. If it is smaller than this, then the table must be bad and should be deleted or whatever.</p> <h3>$t-&gt;dirty($val)</h3>
<p>This sets the dirty flag to the given value or 1 if no given value. It returns the value of the flag</p> <h3>$t-&gt;update</h3>
<p>Each table knows how to update itself. This consists of doing whatever work is required to ensure that the memory version of the table is consistent and that other parameters in other tables have been updated accordingly. I.e. by the end of sending &quot;update&quot; to all the tables, the memory version of the font should be entirely consistent.</p>
<p>Some tables which do no work indicate to themselves the need to update themselves by setting isDirty above 1. This method resets that accordingly.</p> <h3>$t-&gt;empty</h3>
<p>Clears a table of all data to the level of not having been read</p> <h3>$t-&gt;release</h3>
<p>Releases ALL of the memory used by this table, and all of its component/child objects. This method is called automatically by 'Font::TTF::Font-&gt;release' (so you don't have to call it yourself).</p>
<p><b>NOTE</b>, that it is important that this method get called at some point prior to the actual destruction of the object. Internally, we track things in a structure that can result in circular references, and without calling '&quot;release()&quot;' these will not properly get cleaned up by Perl. Once this method has been called, though, don't expect to be able to do anything with the &quot;Font::TTF::Table&quot; object; it'll have <b>no</b> internal state whatsoever.</p>
<p><b>Developer note:</b> As part of the brute-force cleanup done here, this method will throw a warning message whenever unexpected key values are found within the &quot;Font::TTF::Table&quot; object. This is done to help ensure that any unexpected and unfreed values are brought to your attention so that you can bug us to keep the module updated properly; otherwise the potential for memory leaks due to dangling circular references will exist.</p> <h2>BUGS</h2>
<p>No known bugs</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
