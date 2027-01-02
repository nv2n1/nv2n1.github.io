---
title: "STAR::DataBlock(3)"
name: "star-datablock"
section: "3"
letter: "s"
url: "/docs/linux/man/3-star-datablock/"
description: "STAR::DataBlock – Perl extension for handling DataBlock objects created by STAR::Parser."
---

<p>STAR::DataBlock – Perl extension for handling DataBlock objects created by STAR::Parser.</p> <h3>Version</h3>
<p>This documentation refers to version 0.58 of this module.</p> <h2>SYNOPSIS</h2>
<pre><code>  use STAR::DataBlock;
  
  $data_obj = STAR::DataBlock-&gt;new(-file=&gt;$ARGV[0]);  #retrieves stored file
  
  $attributes = $data_obj-&gt;get_attributes;
  print $attributes;
  @items = $data_obj-&gt;get_items;
  foreach $item ( @items ) {
      @item_data = $data_obj-&gt;get_item_data( -item=&gt;$item );
      $count{ $_ } = $#item_data + 1;
      # do something else (hopefully more useful) with @item_data...
  }</code></pre><h2>DESCRIPTION</h2>
<p>This package contains class and object methods for dealing with DataBlock objects created by STAR::Parser. They include methods for such tasks as reading objects from disk, querying their data structures or writing DataBlock objects as STAR compliant files.</p>
<p>All methods support a &quot;named parameters&quot; style for passing arguments. If only one argument is mandatory, then it may be passed in either a &quot;named parameters&quot; or &quot;unnamed parameters&quot; style, for example:</p>

<pre>       $data_obj-&gt;get_item_data( -file=&gt;$file, -save=&gt;'-' );
   or: $data_obj-&gt;get_item_data( -file=&gt;$file ); 
   or: $data_obj-&gt;get_item_data( $file );  
       # all of the above are the same, since -save=&gt;'-' is the default
       # and therefore only one parameter needs to be specified 
       # in &quot;named&quot; or &quot;unnamed&quot; parameter style
</pre>
<p>Some methods may be invoked with on $options string. Currently, only one option is supported:</p>

<pre>  l  writes program activity log to STDERR
</pre>
<p>Future versions may support additional options.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>  Usage:  $data_obj = STAR::DataBlock-&gt;new();                #creates new object
          $data_obj = STAR::DataBlock-&gt;new( -file=&gt;$file );  #retrieves previously
     OR:  $data_obj = STAR::DataBlock-&gt;new( $file );         #stored object
</pre>
<p>Overloaded constructor. Called as a no-arg constructor internally by STAR::Parser. May be called with a $file argument to retrieve an object previously stored with store (see below).</p> <h2>OBJECT METHODS</h2> <h3>store</h3>
<pre>  Usage:  $data_obj-&gt;store($file);
</pre>
<p>Saves a DataBlock object to disk. This method is in Storable.</p> <h3>get_item_data</h3>
<pre>  Usage: @item_data = $data_obj-&gt;get_item_data(-item=&gt;$item[,
                                               -save=&gt;$save_block]);
  Example:
  --------
  my @names=$data_obj-&gt;
            get_item_data(-item=&gt;&quot;_citation_author.name&quot;);
  print $names[0],&quot;\n&quot;;  #prints first citation author name
</pre>
<p>This object method returns all the data for a specified item. If the &quot;-save&quot; parameter is omitted, it is assumed that the item is not in a save block (i.e. &quot;$save='-'&quot;). This is always the case in data files, since they do not contain save blocks. However, this class is sub-classed by STAR::Dictionary, where items may be in save blocks. The data is returned as an array, which holds one or more scalars.</p> <h3>get_keys</h3>
<pre>  Usage: $keys = $data_obj-&gt;get_keys;
</pre>
<p>Returns a string with a hierarchically formatted list of hash keys (data blocks, save blocks, categories, and items) found in the data structure of the DataBlock object.</p> <h3>get_items</h3>
<pre>  Usage: @items = $data_obj-&gt;get_items;
</pre>
<p>Returns an array with all the items present in the DataBlock.</p> <h3>get_categories</h3>
<pre>  Usage: @categories = $data_obj-&gt;get_categories;
</pre>
<p>Returns an array with all the categories present in the DataBlock.</p> <h3>insert_category</h3>
<pre>  Usage: $data_obj-&gt;insert_category( -cat=&gt;$cat[,
                                     -save=&gt;$save] );
</pre>
<p>Inserts the category $cat into the data structure. The default save block (if none is specified) is '-'.</p> <h3>insert_item</h3>
<pre>  Usage: $data_obj-&gt;insert_item( -item=&gt;$item[,
                                 -save=&gt;$save]  );
</pre>
<p>Inserts the item $item into the data structure. The default save block (if none is specified) is '-'.</p> <h3>set_item_data</h3>
<pre>  Usage: $data_obj-&gt;set_item_data( -item=&gt;$item, 
                                   -dataref=&gt;$dataref[,
                                   -save=&gt;$save] );
</pre>
<p>Sets the data of the item $item to the array of data referenced by $dataref. If the &quot;-save&quot; parameter is omitted, the save block defaults to '-'. This is always correct for data blocks. In a dictionary (which inherits from DataBlock), the save block '-' contains information pertaining to the dictionary itself.</p> <h3>Object attributes</h3>
<p>The following five methods set or retrieve attributes of a DataBlock object. In the set mode (with argument), these methods are called internally to set the attributes of a DataBlock object. In the retrieve mode (without arguments) these methods may also be called by a user to retrieve object attributes (see the above examples).</p> <h3>file_name</h3>
<pre>  Usage:  $data_obj-&gt;file_name($name);   #set mode
          $name = $data_obj-&gt;file_name;  #get mode
</pre>
<p>Name of the file in which the DataBlock object was found</p> <h3>title</h3>
<pre>  Usage:  $data_obj-&gt;title($title);      #set mode
          $title = $data_obj-&gt;title;     #get mode
</pre>
<p>Title of the DataBlock object</p> <h3>type</h3>
<pre>  Usage:  $data_obj-&gt;type($type);        #set mode
          $type = $data_obj-&gt;type;       #get mode
</pre>
<p>Type of data contained (always 'data' for a DataBlock object, but 'dictionary' for an object in the sub class STAR::Dictionary)</p> <h3>starting_line</h3>
<pre>  Usage:  $data_obj-&gt;starting_line($startln);    #set mode
          $startln = $data_obj-&gt;starting_line;   #get mode
</pre>
<p>Line number where data block started in the file</p> <h3>ending_line</h3>
<pre>  Usage:  $data_obj-&gt;ending_line($endln);        #set mode
          $endln = $data_obj-&gt;ending_line;       #get mode
</pre>
<p>Line number where data block ended in the file</p> <h3>get_attributes</h3>
<pre>  Usage: $info = $data_obj-&gt;get_attributes;
</pre>
<p>Returns a string containing a descriptive list of attributes of the DataBlock object. Two examples of output:</p>

<pre>  RCSB011457
  File: native/1fbm.cif   Lines: 1 to 5294
  cif_mm.dic (dictionary)
  File: dictionary/mmcif_dict.txt   Lines: 89 to 38008
</pre> <h2>COMMENTS</h2>
<p>This module provides no error checking of files or objects, either against the dictionary, or otherwise. Dictionary information is not currently used in the parsing of files by STAR::Parser. So, for example, information about parent-child relationships between items is not present in a DataBlock object. Functionality related to these issues is being provided in additional modules, such as STAR::Checker, and STAR::Filter.</p> <h2>AUTHOR</h2>
<p>Wolfgang Bluhm, mail@wbluhm.com</p> <h3>Acknowledgments</h3>
<p>Thanks to Phil Bourne, Helge Weissig, Anne Kuller, Doug Greer, Michele Bluhm, and others for support, help, and comments.</p> <h2>COPYRIGHT</h2>
<p>A full copyright statement is provided with the distribution Copyright (c) 2000 University of California, San Diego</p> <h2>SEE ALSO</h2>
<p>STAR::Parser, STAR::Dictionary.</p>
