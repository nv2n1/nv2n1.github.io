---
title: "Data::CompactReadonly(3)"
name: "data-compactreadonly"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-compactreadonly/"
description: "Data::CompactReadonly – create and read Compact Read Only Databases"
---

<p>Data::CompactReadonly – create and read Compact Read Only Databases</p> <h2>DESCRIPTION</h2>
<p>A Compact Read Only Database that consumes very little memory. Once created a database can not be practically updated except by re-writing the whole thing. The aim is for random-access read performance to be on a par with DBM::Deep and for files to be much smaller.</p> <h2>VERSION 'NUMBERS'</h2>
<p>This module uses semantic versioning. That means that the version 'number' isn't really a number but has three parts: &quot;major.minor.patch&quot;.</p>
<p>The &quot;major&quot; number will increase when the API changes incompatibly;</p>
<p>The &quot;minor&quot; number will increase when backward-compatible additions are made to the API;</p>
<p>The &quot;patch&quot; number will increase when bugs are fixed backward-compatibly.</p> <h2>FILE FORMAT VERSIONS</h2>
<p>All versions so far support file format version 0 only.</p>
<p>See Data::CompactReadonly::V0::Format for details of what that means.</p> <h2>METHODS</h2> <h3>create</h3>
<p>Takes two arguments, the name of file into which to write a database, and some data. The data can be undef, a number, some text, or a reference to an array or hash that in turn consists of undefs, numbers, text, references to arrays or hashes, and so on ad infinitum.</p>
<p>This method may be very slow. It constructs a file by making lots of little writes and <b>seek()</b>ing all over the place. It doesn't do anything clever to figure out what pointer size to use, it just tries the shortest first, and then if that's not enough tries again, and again, bigger each time. See Data::CompactReadonly::Format for more on pointer sizes. It may also eat <b>lots</b> of memory. It keeps a cache of everything it has seen while building your database, so that it can re-use data by just pointing at it instead of writing multiple copies of the same data into the file.</p>
<p>It tries really hard to preserve data types. So for example, 60000 is stored and read back as an integer, but &quot;60000&quot; is stored and read back as a string. This means that you can correctly store and retrieve &quot;007&quot; but that 007 will have the leading zeroes removed before Data::CompactReadonly ever sees it and so will be treated as exactly equivalent to 7. The same applies to floating point values too. &quot;7.10&quot; is stored as a four byte string, but 7.10 is stored the same as 7.1, as an eight byte IEEE754 double precision float. Note that perl parses values like 7.0 as floating point, and thus so does this module.</p>
<p>Finally, while the file format permits numeric keys and Booleans in hashes, this method always coerces them to text. It does that to numbers because if you allow numeric keys, numbers that can't be represented in an &quot;int&quot;, such as 1e100 or 3.14 will be subject to floating point imprecision, and so it is unlikely that you will ever be able to retrieve them as no exact match is possible. And it does it to Booleans because when you un-serialise them on an older perl they may be confused with strings, leading to loss of data if those strings are also present as keys in the dictionary.</p> <h3>read</h3>
<p>Takes a single compulsory argument, which is a filename or an already open file handle, and some options.</p>
<p>If the first argument is a filehandle, the current file pointer should be at the start of the database (not necessarily at the start of the file; the database could be in a &quot;__DATA__&quot; segment) and <b>must</b> have been opened in &quot;just the bytes ma'am&quot; mode.</p>
<p>It is a fatal error to pass in a filehandle which was not opened correctly or the name of a file that can't be opened or which doesn't contain a valid database.</p>
<p>The options are name/value pairs. Valid options are:</p>
<dl> 
<dt>tie</dt> 
<dd>If true return tied objects instead of normal objects. This means that you will be able to access data by de-referencing and pretending to access elements directly. Under the bonnet this wraps around the objects as documented below, so is just a layer of indirection. On modern hardware you probably won't notice the concomittant slow down but may appreciate the convenience.</dd> 
<dt>fast_collections</dt> 
<dd>If true Dictionary keys and values will be permanently cached in memory the first time they are seen, instead of being fetched from the file when needed. Yes, this means that objects will grow in memory, potentially very large. Only use this if if it an acceptable pay-off for much faster access. <p>This is not yet implemented for Arrays.</p> </dd>
</dl>
<p>Returns the &quot;root node&quot; of the database. If that root node is a number, some piece of text, True, False, or Null, then it is decoded and the value returned. Otherwise an object (possibly a tied object) representing an Array or a Dictionary is returned.</p> <h2>OBJECTS</h2>
<p>If you asked for normal objects to be returned instead of tied objects, then these are sub-classes of either &quot;Data::CompactReadonly::Array&quot; or &quot;Data::CompactReadonly::Dictionary&quot;. Both implement the following three methods:</p> <h3>id</h3>
<p>Returns a unique id for this object within the database. Note that circular data structures are supported, and looking at the &quot;id&quot; is the only way to detect them.</p>
<p>This is not accessible when using tied objects.</p> <h3>count</h3>
<p>Returns the number of elements in the structure.</p> <h3>indices</h3>
<p>Returns a list of all the available indices in the structure.</p> <h3>element</h3>
<p>Takes a single argument, which must match one of the values that would be returned by &quot;indices&quot;, and returns the associated data.</p>
<p>If the data is a number, Null, or text, the value will be returned directly. If the data is in turn another array or dictionary, an object will be returned.</p> <h3>exists</h3>
<p>Takes a single argument and tell you whether an index exists for it. It will still die if you ask it fomr something stupid such as a floating point array index or a Null dictionary entry.</p> <h2>UNSUPPORTED PERL TYPES</h2>
<p>Globs, Regexes, References (except to Arrays and Dictionaries).</p>
<p>Booleans are only supported on perl version 5.35.7 or later. On earlier perls, a Boolean in the database will be decoded as a true or false <i>value</i>, but its type will be numeric or string. And a older perls will never write a True or False node to the database, they'll always write numbers or strings with true/false values, which other implementations will decode as numbers or strings.</p> <h2>BUGS/FEEDBACK</h2>
<p>Please report bugs by at &lt;https://github.com/DrHyde/perl-modules-Data-CompactReadonly/issues&gt;, including, if possible, a test case.</p> <h2>SEE ALSO</h2>
<p>DBM::Deep if you need updateable databases.</p> <h2>SOURCE CODE REPOSITORY</h2>
<p>&lt;git://github.com/DrHyde/perl-modules-Data-CompactReadonly.git&gt;</p> <h2>AUTHOR, COPYRIGHT and LICENCE</h2>
<p>Copyright 2023 David Cantrell &lt;<i>david@cantrell.org.uk</i>&gt;</p>
<p>This software is free-as-in-speech software, and may be used, distributed, and modified under the terms of either the GNU General Public Licence version 2 or the Artistic Licence. It's up to you which one you use. The full text of the licences can be found in the files GPL2.txt and ARTISTIC.txt, respectively.</p> <h2>CONSPIRACY</h2>
<p>This module is also free-as-in-mason software.</p>
